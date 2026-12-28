# AEGIS Browser

Privacy-first Android browser prototype. No AI features, no account system, no analytics backend.

## Source
The complete Android project is stored in [AEGIS-Browser-source.zip](./AEGIS-Browser-source.zip). Extract it to inspect the Gradle project under `AEGIS-Browser/`.

## Build
The GitHub Actions workflow in this repository extracts the source archive, runs static security checks, checks the pinned Guava dependency and builds debug APKs for ARM64 and ARMv7. Open **Actions → Build AEGIS Android APK** and download the `aegis-browser-debug-apks` artifact after a successful run.

The APKs are **debug builds**, not production-release signed builds. No signing key is stored in this repository.

## Security scope
This is an alpha prototype, not an independently audited security product. It applies GeckoView privacy controls and a restrictive navigation/permissions policy. It does not provide VPN/Tor anonymity, and browser protections cannot hide the user's public IP from websites. DNS-over-HTTPS is not a VPN.

Review `SECURITY.md` and `THREAT_MODEL.md` inside the source archive before use. Do not rely on this alpha for high-risk activity.
