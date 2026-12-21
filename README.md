<div align="center">

<img src="assets/img/favicon.png" alt="KRYPTGEN Logo" width="80">

<h1><strong>KRYPTGEN</strong></h1>

<p><strong>Deine Schlüssel. Deine Daten. Lokal erzeugt.</strong></p>

<p>Ein Werkzeug zum Erzeugen von PGP-Schlüsselpaaren (OpenPGP) direkt in deinem Browser. Vollständig lokal, ohne Server, ohne Cloud und ohne externe Dienste. Die Benutzeroberfläche ist in Deutsch und Englisch verfügbar.</p>

<p>
  <a href="https://nilex-0x7.github.io/KRYPTGEN/KRYPTGEN.html"><img src="assets/img/button-kryptgen-direct.svg?v=chevrons-small-20261221" alt="KRYPTGEN direkt öffnen" width="180" height="32"></a>
  <a href="https://github.com/Nilex-0x7/KRYPTGEN/releases"><img src="assets/img/button-releases-downloads.svg?v=chevrons-small-20261221" alt="Releases und Downloads" width="180" height="32"></a>
</p>

<img src="assets/img/1.png" alt="Produktbild 1" width="500">

</div>

## Funktionen

**Schlüsselerzeugung**
- RSA - 4096 Bit
- RSA - 8192 Bit
- ECC - NIST P-384
- ECC - NIST P-521
- ECC - Brainpool P256r1
- ECC - Brainpool P384r1
- ECC - Brainpool P512r1
- ECC - Ed25519/Curve25519

**Ausblick:** Post-Quanten-Kryptografie (PQC) ist mit [RFC 9980](https://www.rfc-editor.org/info/rfc9980/) als Erweiterung zu [RFC 9580](https://www.rfc-editor.org/info/rfc9580/) standardisiert, in der eingebetteten OpenPGP.js v6.3.3 jedoch noch nicht enthalten. Eine Unterstützung in KRYPTGEN kann ergänzt werden, sobald OpenPGP.js die benötigten Algorithmen in einer stabilen Version bereitstellt.

**Passwort & Gültigkeit**
- Passwortlänge: mindestens 16 Zeichen
- Erstellungs- und Ablaufdatum des Schlüsselpaares, inklusive Hinweistext

**Export & Bedienung**
- Kopieren in die Zwischenablage mit einem Klick
- Anzeige von Fingerprint und Long Key ID
- Zurücksetzen der Eingabe- und Ergebnisfelder der Schlüsselerzeugung mit Best-Effort-Überschreiben sensibler Inhalte
- Öffentlicher und privater Schlüssel als ZIP-Datei oder einzeln exportierbar
- Widerrufszertifikat wird automatisch mit erzeugt und ist kopierbar, einzeln exportierbar und in der ZIP-Datei enthalten

**Plattformen & Sprachen**
- Windows, Linux, macOS und Mobil mit einem aktuellen Browser und Web-Crypto-Unterstützung; `KRYPTGEN.html` herunterladen und lokal im Browser öffnen
- Benutzeroberfläche auf Deutsch und Englisch
- Einstellungspanel im Header mit den Bereichen Sprachauswahl, Einstellungen und Über (neu in v1.6.0)

**Datenschutz & Technik**
- Lokale Schlüsselerzeugung und lokale Exporte; `connect-src 'none'` blockiert skriptgesteuerte Netzwerk-APIs wie Fetch, XMLHttpRequest, WebSocket, EventSource und sendBeacon
- Als einzelne HTML-Datei nach dem Download in einem aktuellen Browser offline nutzbar
- Als einzelne HTML-Datei nutzbar, OpenPGP.js v6.3.3 und JSZip v3.10.2 eingebettet

## Wofür nutzbar?

- **E-Mail-Verschlüsselung und -Signatur** – Nachrichten und Anhänge mit einem kompatiblen Client verschlüsseln und signieren, beispielsweise mit Thunderbird. Outlook und Apple Mail benötigen zusätzliche OpenPGP-Komponenten.
- **Verschlüsselter Posteingang** – Posteo oder mailbox.org können neue eingehende E-Mails serverseitig mit deinem öffentlichen Schlüssel verschlüsseln. Das ersetzt keine Ende-zu-Ende-Verschlüsselung; zum Entschlüsseln benötigst du den passenden privaten Schlüssel.
- **Releases und Git** – Dateien, Tags und Commits signieren, beispielsweise mit `git tag -s` und `git commit -S`. Die Signatur allein beweist nicht die reale Identität; dafür muss der Fingerprint verlässlich zugeordnet werden.
- **Dateien und Backups** – Dateien mit dem öffentlichen Schlüssel verschlüsseln, beispielsweise mit `gpg -e -r <KEY-ID>`. Ordner vorher archivieren und Backups vor dem Cloud-Upload verschlüsseln. `gpg -c` verwendet nur eine Passphrase, nicht das Schlüsselpaar.
- **Passwort-Manager** – `pass` mit dem in GnuPG importierten Schlüssel verwenden, sofern das gewählte Profil unterstützt wird.
- **Dokumente signieren** – PDF-, Office- oder Textdateien mit einer abgetrennten Signatur versehen, beispielsweise mit `gpg --detach-sign`, damit Empfänger nachträgliche Änderungen erkennen können.
- **Mehrere Empfänger** – Dateien gleichzeitig für mehrere öffentliche Schlüssel verschlüsseln, sodass jede berechtigte Person mit ihrem eigenen privaten Schlüssel entschlüsseln kann.
- **Schlüssel zertifizieren** – Nach verlässlicher Prüfung von Fingerprint und Identität andere OpenPGP-Schlüssel signieren und so zum Web of Trust beitragen.
- **SSH mit Zusatzkonfiguration** – SSH-Logins erst nach dem Hinzufügen eines passenden Authentication-Subkeys und der Konfiguration von `gpg-agent`, nicht mit der unveränderten Standardstruktur.
- **Kompatibilität** – Die Nutzbarkeit hängt vom gewählten Schlüsselprofil und der Zielanwendung ab; vor produktiver Nutzung Import und Funktionen in der konkreten Software testen.

## Sicherheit

- **Content-Security-Policy (CSP):** `default-src 'none'`, `script-src` ausschließlich mit sieben SHA-256-Hashes, `style-src 'unsafe-inline'`, `img-src 'self' data:`, `font-src 'self' data:`, `connect-src 'none'`, `form-action 'none'`, `base-uri 'none'` und `object-src 'none'`. `connect-src 'none'` blockiert skriptgesteuerte Verbindungen wie `fetch`, `XMLHttpRequest`, `WebSocket`, `EventSource` und `sendBeacon`, das hash-basierte `script-src` nicht freigegebene Skripte und `form-action 'none'` das Absenden von Formularen.
- **Inline-Skripte nur mit Hash-Freigabe:** Alle sieben Skriptblöcke (OpenPGP.js, JSZip, Bibliotheksprüfung, Konfiguration, Übersetzungen, Anwendungscode sowie Panel-/Einstellungscode) sind in der HTML-Datei eingebettet; ihre SHA-256-Hashes stehen in `script-src`. Code, dessen Hash nicht in `script-src` freigegeben ist, wird vom Browser blockiert. `tools/build.py` berechnet diese Hashes neu und ersetzt das CSP-Meta-Tag. Es prüft außerdem die Vendor-Dateien und eingebetteten Vendor-Bibliotheken gegen `vendor-integrity.json`, vergleicht aber nicht sämtliche getrennten Anwendungsquelldateien mit der HTML-Einbettung.
- **Keine Verwendung genannter Netzwerk-APIs:** In HTML und JS wurden statisch keine Verwendungen von `fetch`, `XMLHttpRequest`, `WebSocket`, `sendBeacon` oder `EventSource` gefunden. Dies ist ein Codebefund, keine Garantie gegen jeden denkbaren Netzwerkzugriff.
- **Widerrufszertifikat:** Wird bei der Schlüsselerzeugung automatisch mit erstellt und kann kopiert, einzeln als `.asc`-Datei gespeichert oder in den ZIP-Export übernommen werden.
- **Keine persistente Speicherung von Schlüsselmaterial durch KRYPTGEN:** Schlüssel, Passphrasen und Eingaben des Schlüsselerzeugungsformulars werden nicht in `localStorage`, `sessionStorage`, `indexedDB` oder Cookies gespeichert. Sie werden während der Nutzung im Speicher des Browser-Tabs verarbeitet; Browser, Betriebssystem, Swap, Zwischenablage und Absturzwiederherstellung liegen außerhalb der Kontrolle von KRYPTGEN. Gespeichert werden die gewählte Sprache (`kryptgen_language`) und der bereits angezeigte Update-Hinweis (`kryptgen_seen_update_notice`) jeweils in `localStorage` mit `sessionStorage` als Fallback sowie die Option zum automatischen Leeren der Passphrase (`kryptgen_clear_passphrase`) in `localStorage`. Reset und `pagehide` leeren sensible Felder nur nach bestem Bemühen.
- **Zufallszahlen und Schlüsselerzeugung:** Im eigenen Anwendungscode wird kein `Math.random` verwendet. Das eingebettete JSZip enthält einmal `Math.random` für eine `setImmediate`-Kennung, nicht für die Schlüsselerzeugung. Diese erfolgt durch OpenPGP.js v6.3.3; je nach gewähltem Algorithmus wird WebCrypto oder eine eingebettete Implementierung verwendet.
- **Bibliotheks-Prüfung:** `assets/js/library-check.js` prüft beim Start das Vorhandensein erforderlicher OpenPGP.js-Methoden und von WebCrypto; JSZip wird über `zipReady` separat geprüft. Integrität, Versionen und korrekte kryptografische Funktion werden nicht verifiziert.
- **Export nur auf ausdrücklichen Wunsch:** Schlüssel und Widerrufszertifikat werden ausschließlich auf Klick in die Zwischenablage kopiert oder als einzelne `.asc`-Datei beziehungsweise gemeinsam als ZIP exportiert.

## Lizenz

Der **eigene Programmcode** dieses Projekts unterliegt den Bedingungen in [LICENSE](LICENSE): Er darf nicht bearbeitet oder verändert werden. Die Weitergabe und Wiederveröffentlichung ist nur in **unveränderter Form** gestattet, unter Beibehaltung der ursprünglichen Bezeichnung sowie aller Urheberrechts- und Lizenzhinweise. Eine Veröffentlichung veränderter Fassungen oder unter einem anderen Namen ist nicht gestattet. Aufgrund dieser Einschränkungen ist der Keygenerator **nicht als Open Source im Sinne der OSI-Definition** eingestuft, der Quellcode ist öffentlich einsehbar (source available).

Für die eingebetteten Bibliotheken und Komponenten gelten deren jeweilige Lizenzbedingungen. Deren Rechte und zwingende gesetzliche Befugnisse bleiben von den Bedingungen für den eigenen Code unberührt:

- **OpenPGP.js v6.3.3**: LGPL-3.0-or-later, [LGPL-Text](licenses/OpenPGP.js-LICENSE.txt) und [zugehöriger GPL-3.0-Text](licenses/GPL-3.0-LICENSE.txt).
- **JSZip v3.10.2**: duale Lizenz MIT oder GPL-3.0-or-later, hier unter MIT verwendet, [Lizenztext](licenses/JSZip-LICENSE.markdown).
- **@noble/ciphers 1.3.0**, **@noble/curves 1.9.7** und **@noble/hashes 1.8.0** (Bestandteile von OpenPGP.js): MIT, Lizenztexte unter [noble-ciphers](licenses/noble-ciphers-LICENSE.txt), [noble-curves](licenses/noble-curves-LICENSE.txt) und [noble-hashes](licenses/noble-hashes-LICENSE.txt).
- **@openpgp/web-stream-tools 0.3.1**, **fflate 0.8.3**, **argon2id 1.0.1** und **@openpgp/unbzip2-stream 2.1.0** (Bestandteile von OpenPGP.js): MIT, Lizenztexte unter [web-stream-tools](licenses/openpgp-web-stream-tools-LICENSE.txt), [fflate](licenses/fflate-LICENSE.txt), [argon2id](licenses/argon2id-LICENSE.txt) und [unbzip2-stream](licenses/openpgp-unbzip2-stream-LICENSE.txt).
- **@openpgp/tweetnacl 1.0.4-2** (Bestandteil von OpenPGP.js): Unlicense, [Lizenztext](licenses/openpgp-tweetnacl-LICENSE.txt).
- **lie 3.3.0**, **immediate 3.0.6** und **setimmediate 1.0.5** (Bestandteile von JSZip): MIT, Lizenztexte unter [lie](licenses/lie-LICENSE.txt), [immediate](licenses/immediate-LICENSE.txt) und [setimmediate](licenses/setimmediate-LICENSE.txt).
- **pako 1.0.5** (Bestandteil von JSZip): MIT AND Zlib, [MIT-Lizenztext](licenses/pako-LICENSE.txt) und [Zlib-Lizenztext](licenses/pako-ZLIB-LICENSE.txt).

Der im JSZip-Bundle enthaltene pako-Code ist gegenüber der ursprünglichen Quellfassung minifiziert und damit verändert. Die Copyright- und Lizenzhinweise sowie dieser Veränderungshinweis werden in [NOTICE](NOTICE) und [KRYPTGEN.html](KRYPTGEN.html) mitgeführt.

**Offener LGPL-Prüfpunkt:** Bei der Weitergabe des kombinierten Programms sind die Anforderungen aus [LGPL-3.0 Abschnitt 4](https://www.gnu.org/licenses/lgpl-3.0.txt) insgesamt noch zu prüfen. Dazu gehören insbesondere, dass die Bedingungen die Veränderung der OpenPGP.js-Anteile und Reverse Engineering zum Debuggen dieser Veränderungen nicht effektiv einschränken, eine prominente Kennzeichnung der Verwendung und Lizenzierung von OpenPGP.js, die Mitgabe von GNU GPL und LGPL sowie erforderliche Copyright-Hinweise. Außerdem ist eine der Optionen aus Abschnitt 4d nachzuweisen: Minimal Corresponding Source und Corresponding Application Code in einer Form, die Rekombination oder Relinking mit einer modifizierten OpenPGP.js-Version ermöglicht (4d0), oder ein geeigneter Shared-Library-Mechanismus (4d1). Gegebenenfalls sind Installation Information nach Abschnitt 4e erforderlich. Dieser Punkt ist derzeit offen; die allgemeinen Quellcode-Links und die eingebetteten Lizenztexte allein schließen die Prüfung nicht ab.

Die Copyright- und Quellenhinweise stehen in [NOTICE](NOTICE). Die `NOTICE` und die vollständigen Lizenztexte sind zusätzlich in einem standardmäßig eingeklappten Abschnitt direkt in [KRYPTGEN.html](KRYPTGEN.html) enthalten, damit auch die einzeln weitergegebene HTML-Datei diese Hinweise mitführt. Die kompakte Übersicht zu JSZip und OpenPGP.js ist direkt in die Dropdown-Zeile integriert; eine separate Komponentenliste wird nicht doppelt geführt.
