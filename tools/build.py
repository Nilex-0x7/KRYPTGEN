#!/usr/bin/env python3
"""Build- und Integritaetspruefung fuer den PGP-Keygenerator.

Aufruf im Repo-Root:  python tools/build.py

Was es macht:
1. Prueft die Vendor-Dateien in assets/js/vendor/ gegen vendor-integrity.json.
2. Prueft, dass die in PGP-Keygenerator.html eingebetteten Bibliotheken
   (script[data-library]) exakt den gepinnten SHA-256-Hashes entsprechen.
3. Berechnet die CSP-SHA-256-Hashes aller Inline-Skripte neu und traegt
   sie in das CSP-Meta-Tag ein.
4. Bricht bei jeder Abweichung mit Fehler ab (exit 1).
"""
import base64
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HTML = ROOT / "PGP-Keygenerator.html"
VENDOR = ROOT / "assets" / "js" / "vendor"
INTEGRITY = ROOT / "vendor-integrity.json"

VENDOR_FILES = {
    "OpenPGP.js": VENDOR / "openpgp.min.js",
    "JSZip.js": VENDOR / "jszip.min.js",
}


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def main() -> int:
    errors = []

    integrity = json.loads(INTEGRITY.read_text(encoding="utf-8"))
    pinned = integrity["libraries"]

    # 1) Vendor-Dateien auf dem Datentraeger gegen die gepinnten Hashes
    for name, path in VENDOR_FILES.items():
        if not path.exists():
            errors.append(f"Vendor-Datei fehlt: {path}")
            continue
        digest = sha256(path.read_text(encoding="utf-8"))
        if digest != pinned[name]["sha256"]:
            errors.append(
                f"Vendor-Hash mismatch: {name} ({path.name}) - "
                f"erwartet {pinned[name]['sha256']}, ist {digest}"
            )

    # 2) Eingebettete Bibliotheken in der HTML gegen die gepinnten Hashes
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
            errors.append(
                f"Eingebetteter Hash mismatch: {name} - "
                f"erwartet {spec['sha256']}, ist {digest}"
            )

    # 3) CSP-Hashes der Inline-Skripte neu berechnen und eintragen
    inline = [body for attrs, body in blocks if "data-library" not in attrs]
    hashes = [f"'sha256-{base64.b64encode(hashlib.sha256(b.encode()).digest()).decode()}'"
              for b in inline]
    new_csp = "default-src 'none'; script-src " + " ".join(hashes) + "; style-src 'unsafe-inline'; img-src 'self' data:; font-src 'self' data:; connect-src 'none'; form-action 'none'; base-uri 'none'"
    if "script-src" in html:
        html_new, n = re.subn(
            r'content="default-src \'none\'; script-src [^;]+;',
            f'content="{new_csp};', html, count=1)
        if n == 0:
            errors.append("CSP-Meta-Tag nicht gefunden/aktualisiert")
        else:
            html = html_new
    else:
        errors.append("CSP-Meta-Tag nicht gefunden")

    if errors:
        for e in errors:
            print("FEHLER:", e, file=sys.stderr)
        return 1

    HTML.write_text(html, encoding="utf-8")
    print(f"OK: {len(pinned)} Vendor-Bibliotheken geprueft, "
          f"{len(inline)} Inline-Skripte gehasht, CSP aktualisiert.")
    print(f"SHA-256 der HTML: {sha256(html)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())