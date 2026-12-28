# AEGIS Browser

AEGIS is an Android browser built on Mozilla GeckoView (the Firefox rendering engine) with a native Android browser interface. It is under active alpha development.

## Current direction

Version 0.4.0-alpha adds a native add-on manager on top of the tabbed browser: installed extension inventory, enable/disable, removal, Mozilla-signed XPI import from AMO URLs or local files, and explicit permission prompts for installs, updates and optional access requests. Extensions are blocked from private tabs by default. Camera, microphone, location and WebRTC remain restricted by default.

The browser also includes regular/private tabs, history, bookmarks, downloads, file upload, desktop site mode, text zoom, page search, print/PDF and GeckoView tracking protection. It is not yet a full Firefox/Chrome replacement.

## Build and verification

GitHub Actions reconstructs the source archive, verifies its checksum, runs static security checks, checks the pinned Guava dependency, builds arm64-v8a and armeabi-v7a debug APKs, runs Android Lint and uploads the APK artifact. Open the latest successful run in [GitHub Actions](https://github.com/celovekajca182-debug/gooda/actions) and download `aegis-browser-debug-apks`. These are debug builds, not production-release signed builds.

## Security scope

This remains an alpha prototype. Static checks and compilation are not a penetration test. Physical-device compatibility, real-world web extension behavior, packet capture, TLS/DNS leak checks and independent security review remain outstanding. AEGIS does not include VPN/Tor or hide the public IP address. See `AEGIS-Browser/SECURITY.md` and `AEGIS-Browser/THREAT_MODEL.md` for the detailed risk register.
