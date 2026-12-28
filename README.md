# AEGIS Browser

AEGIS is an Android browser built on Mozilla GeckoView, the Firefox web engine. The app implements its own native Android browser interface; GeckoView is the rendering engine, not a browser UI.

## Browser features

- Native new-tab page instead of loading DuckDuckGo as the browser's home screen.
- Regular tabs and separate private tabs.
- Address/search bar, back/forward, reload, home, tab switcher and support for opening HTTP/HTTPS links from other apps.
- Local bookmarks and browsing history.
- Downloads to Android Downloads/AEGIS on Android 10+.
- DuckDuckGo, Google, Bing and Startpage search choices.
- Gecko Enhanced Tracking Protection STRICT, Safe Browsing defaults, HTTPS-only mode, strict DNS-over-HTTPS via Quad9, partitioned site storage, fingerprinting protection and site permissions denied by default.

## Source and build

The Android Gradle project is stored as ordered Base64 text segments because the initial source upload path does not support binary files directly. The Actions workflow reconstructs the archive, verifies its SHA-256, runs static security checks, checks the selected Guava dependency, builds arm64-v8a and armeabi-v7a debug APKs, runs Android Lint and uploads the APK artifact.

Open [GitHub Actions](https://github.com/celovekajca182-debug/gooda/actions), choose the latest successful **Build AEGIS Android APK** run and download `aegis-browser-debug-apks`. Most modern Android devices use the arm64-v8a APK.

The APKs are **debug builds**, not production-release signed builds. No signing key is stored in this repository.

## Limitations

This remains an alpha browser, not a Firefox/Chrome replacement or independently audited security product. It does not include VPN/Tor, sync/account services, malware scanning for downloads, full uBlock/EasyList filtering, file-upload picker, or support for pop-up/new-window browsing. WebRTC and site permissions are intentionally disabled; this can break voice/video calls and some websites. Private-tab URLs are not written to local history, but files downloaded from a private tab remain in Android Downloads. Website compatibility, download handling and privacy behavior still require physical-device testing and network capture.

See `AEGIS-Browser/README.md`, `SECURITY.md` and `THREAT_MODEL.md` in the reconstructed source tree for detailed controls and residual risks.
