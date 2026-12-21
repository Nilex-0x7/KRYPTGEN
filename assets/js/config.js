(function () {
  "use strict";

  const keyProfiles = Object.freeze({
    "4096": Object.freeze({ type: "rsa", rsaBits: 4096 }),
    "8192": Object.freeze({ type: "rsa", rsaBits: 8192 }),
    "ecc-curve25519": Object.freeze({ type: "ecc", curve: "curve25519" }),
    "ecc-nistP384": Object.freeze({ type: "ecc", curve: "nistP384" }),
    "ecc-nistP521": Object.freeze({ type: "ecc", curve: "nistP521" }),
    "ecc-brainpoolP256r1": Object.freeze({ type: "ecc", curve: "brainpoolP256r1" }),
    "ecc-brainpoolP384r1": Object.freeze({ type: "ecc", curve: "brainpoolP384r1" }),
    "ecc-brainpoolP512r1": Object.freeze({ type: "ecc", curve: "brainpoolP512r1" }),
  });

  window.KRYPTGENConfig = Object.freeze({
    appVersion: "v1.6.0",
    showUpdateNotice: true,
    libraryLabels: Object.freeze({
      jszip: "JSZip v3.10.2",
      openpgp: "OpenPGP.js v6.3.3",
    }),
    updateNoticeFromVersion: "v1.5.0",
    updateNoticeId: "v1.6.0-header-settings-panel",
    updateNoticeStorageKey: "kryptgen_seen_update_notice",
    copyrightYear: 2026,
    keyProfiles,
  });
})();
