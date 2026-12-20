#!/usr/bin/env python3
"""Build- und Integritaetspruefung fuer KRYPTGEN.

Aufruf im Repo-Root:  python tools/build.py

1. Prueft die Vendor-Dateien in assets/js/vendor/ gegen vendor-integrity.json.
2. Prueft die in vendor-integrity.json referenzierten Lizenzdateien.
3. Prueft die in KRYPTGEN.html eingebetteten Bibliotheken (script[data-library]).
4. Berechnet die CSP-SHA-256-Hashes aller Inline-Skripte neu (inkl. der
   eingebetteten Vendor-Bibliotheken) und ersetzt das komplette CSP-Meta-Tag,
   damit keine Direktiven doppelt entstehen.
5. Bricht bei Abweichung mit Fehler ab (exit 1).
"""
import base64
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HTML = ROOT / "KRYPTGEN.html"
VENDOR = ROOT / "assets" / "js" / "vendor"
INTEGRITY = ROOT / "vendor-integrity.json"

VENDOR_FILES = {
    "OpenPGP.js": VENDOR / "openpgp.min.js",
    "JSZip.js": VENDOR / "jszip.min.js",
}


def sha256(text: str) -> str:
    # Normalisieren: fuehrende/abschliessende Leerzeichen (z. B. Zeilenumbruch)
    # duerfen den Hash nicht veraendern.
    return hashlib.sha256(text.strip().encode()).hexdigest()


def main() -> int:
    errors = []
    integrity = json.loads(INTEGRITY.read_text(encoding="utf-8"))
    pinned = integrity["libraries"]

    for name, path in VENDOR_FILES.items():
        if not path.exists():
            errors.append(f"Vendor-Datei fehlt: {path}")
            continue
        digest = sha256(path.read_text(encoding="utf-8"))
        if digest != pinned[name]["sha256"]:
            errors.append(f"Vendor-Hash mismatch: {name} - erwartet {pinned[name]['sha256']}, ist {digest}")

    for component in integrity.get("bundledComponents", []):
        license_paths = [
            component.get("licenseText"),
            *component.get("additionalLicenseTexts", []),
        ]
        for license_path in filter(None, license_paths):
            if not (ROOT / license_path).is_file():
                errors.append(
                    f"Lizenzdatei fehlt: {component['name']} - {license_path}"
                )

    html = HTML.read_text(encoding="utf-8")
    blocks = re.findall(r"<script([^>]*)>(.*?)</script>", html, re.DOTALL)
    embedded = {}
    for attrs, body in blocks:
        m = re.search(r'data-library="([^"]+)"', attrs)
        if m:
            embedded[m.group(1)] = body
    for name, spec in pinned.items():
        body = embedded.get(name)
        if body is None:
            errors.append(f"Eingebettete Bibliothek fehlt in HTML: {name}")
            continue
        digest = sha256(body)
        if digest != spec["sha256"]:
            errors.append(f"Eingebetteter Hash mismatch: {name} - erwartet {spec['sha256']}, ist {digest}")

    # Alle Inline-Skripte hashen, auch data-library (Vendor), sonst blockiert die CSP sie.
    inline = [body for attrs, body in blocks]
    hashes = [f"'sha256-{base64.b64encode(hashlib.sha256(b.encode()).digest()).decode()}'" for b in inline]
    new_csp = ("default-src 'none'; script-src " + " ".join(hashes) +
               "; style-src 'unsafe-inline'; img-src 'self' data:; font-src 'self' data:; connect-src 'none'; form-action 'none'; base-uri 'none'; object-src 'none'")
    # Gesamten content-Attributwert ersetzen, nicht nur das script-src-Fragment,
    # damit bei wiederholten Laeufen keine Direktiven dupliziert werden.
    html_new, n = re.subn(
        r'(<meta http-equiv="Content-Security-Policy" content=")[^"]*(")',
        lambda m: m.group(1) + new_csp + m.group(2),
        html,
        count=1,
    )
    if n == 0:
        errors.append("CSP-Meta-Tag nicht gefunden/aktualisiert")
    else:
        html = html_new

    if errors:
        for e in errors:
            print("FEHLER:", e, file=sys.stderr)
        return 1

    HTML.write_text(html, encoding="utf-8")
    print(f"OK: {len(pinned)} Vendor-Bibliotheken geprueft, {len(inline)} Inline-Skripte gehasht, CSP aktualisiert.")
    print(f"SHA-256 der HTML: {hashlib.sha256(html.encode()).hexdigest()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())