<a id="readme-top"></a>

<div align="center">

<img src="assets/img/favicon.png" alt="KRYPTGEN Logo" width="80">

<h1><strong>KRYPTGEN</strong></h1>

<p><strong>Your keys. Your data. Generated locally.</strong></p>

<p>A tool for generating PGP key pairs (OpenPGP) directly in your browser. Fully local, with no server, no cloud, and no external services. The user interface is available in German and English.</p>

<p>
  <a href="https://nilex-0x7.github.io/KRYPTGEN/KRYPTGEN.html" aria-label="Open KRYPTGEN directly"><img src="assets/img/button-kryptgen-direct.svg?v=chevrons-small-20261221" alt="" width="180" height="32"></a>
  <a href="https://github.com/Nilex-0x7/KRYPTGEN/releases" aria-label="Releases and downloads"><img src="assets/img/button-releases-downloads.svg?v=chevrons-small-20261221" alt="" width="180" height="32"></a>
</p>

<img src="assets/img/1.png" alt="Product image 1" width="500">

</div>

## Features

**Key generation**
- RSA - 4096 bit
- RSA - 8192 bit
- ECC - NIST P-384
- ECC - NIST P-521
- ECC - Brainpool P256r1
- ECC - Brainpool P384r1
- ECC - Brainpool P512r1
- ECC - Ed25519/Curve25519

**Outlook:** Post-quantum cryptography (PQC) is standardized with [RFC 9980](https://www.rfc-editor.org/info/rfc9980/) as an extension to [RFC 9580](https://www.rfc-editor.org/info/rfc9580/), but is not yet included in the embedded OpenPGP.js v6.3.3. Support in KRYPTGEN can be added once OpenPGP.js provides the required algorithms in a stable release.

**Password & validity**
- Password length: at least 16 characters
- Creation and expiration dates of the key pair, including explanatory text

**Export & usage**
- Copy to the clipboard with one click
- Display of the fingerprint and long key ID
- Reset of the key generation input and result fields with best-effort overwriting of sensitive content
- Public and private keys can be exported as a ZIP file or individually
- The revocation certificate is generated automatically and can be copied, exported individually, and included in the ZIP file

**Platforms & languages**
- Windows, Linux, macOS, and mobile devices with a current browser and Web Crypto support; download `KRYPTGEN.html` and open it locally in your browser
- User interface in German and English
- Settings panel in the header with language selection, settings, and about sections (new in v1.6.0)

**Privacy & technology**
- Local key generation and local exports; `connect-src 'none'` blocks script-driven network APIs such as Fetch, XMLHttpRequest, WebSocket, EventSource, and sendBeacon
- Can be used offline as a single HTML file after downloading it and opening it in a current browser
- Can be used as a single HTML file, with OpenPGP.js v6.3.3 and JSZip v3.10.2 embedded

## What can it be used for?

- **Email encryption and signatures:** Encrypt and sign messages and attachments with a compatible client, such as Thunderbird. Outlook and Apple Mail require additional OpenPGP components.
- **Encrypted inbox:** Posteo or mailbox.org can encrypt new incoming emails on the server with your public key. This does not replace end-to-end encryption; you need the corresponding private key to decrypt them.
- **Releases and Git:** Sign files, tags, and commits, for example with `git tag -s` and `git commit -S`. A signature alone does not prove real identity; the fingerprint must be reliably associated with that identity.
- **Files and backups:** Encrypt files with the public key, for example with `gpg -e -r <KEY-ID>`. Archive folders beforehand and encrypt backups before uploading them to the cloud. `gpg -c` uses only a passphrase, not the key pair.
- **Password managers:** Use `pass` with the key imported into GnuPG, provided the selected profile is supported.
- **Signing documents:** Sign PDF, Office, or text files with a detached signature, for example with `gpg --detach-sign`, so recipients can detect subsequent changes.
- **Multiple recipients:** Encrypt files simultaneously for multiple public keys so that each authorized person can decrypt them with their own private key.
- **Certifying keys:** After reliably verifying the fingerprint and identity, sign other OpenPGP keys and contribute to the Web of Trust.
- **SSH with additional configuration:** SSH logins only after adding a suitable authentication subkey and configuring `gpg-agent`, not with the unchanged default structure.
- **Compatibility:** Usability depends on the selected key profile and the target application; test importing and functionality in the specific software before productive use.

## Security

- **Content Security Policy (CSP):** `default-src 'none'`, `script-src` with only seven SHA-256 hashes, `style-src 'unsafe-inline'`, `img-src 'self' data:`, `font-src 'self' data:`, `connect-src 'none'`, `form-action 'none'`, `base-uri 'none'`, and `object-src 'none'`. `connect-src 'none'` blocks script-driven connections such as `fetch`, `XMLHttpRequest`, `WebSocket`, `EventSource`, and `sendBeacon`; hash-based `script-src` blocks scripts that have not been approved, and `form-action 'none'` blocks form submissions.
- **Inline scripts only with hash approval:** All seven script blocks (OpenPGP.js, JSZip, library check, configuration, translations, application code, and panel/settings code) are embedded in the HTML file; their SHA-256 hashes are listed in `script-src`. Code whose hash has not been approved in `script-src` is blocked by the browser. `tools/build.py` recalculates these hashes and replaces the CSP meta tag. It also checks the vendor files and embedded vendor libraries against `vendor-integrity.json`, but does not compare all separate application source files with the HTML embedding.
- **No use of the named network APIs:** No static uses of `fetch`, `XMLHttpRequest`, `WebSocket`, `sendBeacon`, or `EventSource` were found in HTML and JS. This is a code finding, not a guarantee against every conceivable network access.
- **Revocation certificate:** Automatically created during key generation and can be copied, saved individually as an `.asc` file, or included in the ZIP export.
- **No persistent storage of key material by KRYPTGEN:** Keys, passphrases, and inputs from the key generation form are not stored in `localStorage`, `sessionStorage`, `indexedDB`, or cookies. They are processed in the browser tab's memory during use; the browser, operating system, swap, clipboard, and crash recovery are outside KRYPTGEN's control. The selected language (`kryptgen_language`) and the update notice already displayed (`kryptgen_seen_update_notice`) are stored in `localStorage` with `sessionStorage` as a fallback, as is the option to automatically clear the passphrase (`kryptgen_clear_passphrase`) in `localStorage`. Reset and `pagehide` clear sensitive fields only on a best-effort basis.
- **Random numbers and key generation:** The application's own code does not use `Math.random`. The embedded JSZip contains one instance of `Math.random` for a `setImmediate` identifier, not for key generation. Key generation is performed by OpenPGP.js v6.3.3; depending on the selected algorithm, WebCrypto or an embedded implementation is used.
- **Library check:** `assets/js/library-check.js` checks at startup for the required OpenPGP.js methods and WebCrypto; JSZip is checked separately via `zipReady`. Integrity, versions, and correct cryptographic functionality are not verified.
- **Export only on explicit request:** Keys and the revocation certificate are copied to the clipboard or exported as individual `.asc` files or together as a ZIP only when clicked.

## License

KRYPTGEN's own program code is subject to the source-available license described in [LICENSE](LICENSE). The source code is publicly visible (source available). Modifications and publication of modified versions are not permitted. The project is therefore not open source within the meaning of the OSI definition.

The respective license terms apply to embedded components; their rights remain unaffected by the license for the original code. The authoritative component, copyright, and license notices are contained in [LICENSE](LICENSE), [NOTICE](NOTICE), and [licenses/](licenses/). They are also included directly in KRYPTGEN.html under “Important Notes”.

---

<p align="center">Made with 💚 · <a href="https://github.com/Nilex-0x7/KRYPTGEN#readme-top">Back to top ↑</a></p>
