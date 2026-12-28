# AEGIS Browser

Privacy-first Android browser prototype. No AI features, no account system, no analytics backend.

## Source

The source archive is committed as ordered Base64 text segments because the GitHub file writer used for this initial upload does not support binary blobs directly. After cloning the repository, reconstruct and extract it:

```bash
cat AEGIS-source.seg-* > /tmp/aegis-source.tar.xz.b64
base64 --decode /tmp/aegis-source.tar.xz.b64 > /tmp/aegis-source.tar.xz
tar -xJf /tmp/aegis-source.tar.xz
```

This produces the `AEGIS-Browser/` Gradle project. The exact archive SHA-256 is checked by CI before extraction.

## Build and APKs

Latest successful build: [GitHub Actions run #33](https://github.com/celovekajca182-debug/gooda/actions/runs/52262447467).

Open the run and download the `aegis-browser-debug-apks` artifact for ARM64 and ARMv7. Download `aegis-browser-lint-report` for the static-analysis report.

The APKs are **debug builds** for testing, not production-release signed builds. No release signing key is stored in this repository.

## Security scope

This is an alpha prototype, not an independently audited security product. It applies GeckoView privacy controls and a restrictive navigation/permissions policy. It does not provide VPN/Tor anonymity, and browser protections cannot hide the user's public IP from websites. DNS-over-HTTPS is not a VPN.

See `SECURITY.md` and `THREAT_MODEL.md` in the extracted source tree before use. Do not rely on this alpha for high-risk activity.
