## Launcher Beta 0.4.8-beta.25 — RELEASE-101 (28 December 2026)

Signed launcher from source `f2ec34856846c3e284d3b2a65eec6e84decc2c50`, built fresh in a
Debian 13 amd64 chroot. Ships CONNECT-100: working Settings → Internet and Settings →
Bluetooth over NetworkManager and BlueZ. Published together with system Beta 26, as Chris
decided, because more adapter drivers, Bluetooth sound, internet detection and keeping
networks/pairings across system updates are operating system changes.

Checks: 168 Python tests, 40 QML syntax checks and nine CTest suites in the release build;
connectivity tests and screens against simulated NetworkManager/BlueZ. The signed package
was installed over Beta 24 with the unchanged system Beta 15 updater.

One-time upload run 52389795851 verified the locally signed bytes, published them and
verified the public downloads; a separate anonymous download matched all four assets and
both signatures. Real Wi-Fi, controllers, headphones and device acceptance remain pending
Chris. Stable is unchanged.

Release: https://github.com/t4kas/GaiaOS-Releases/releases/tag/v0.4.8-beta.25

| Asset | Bytes | SHA-256 |
| --- | --- | --- |
| gaia-launcher-0.4.8-beta.25-x86_64.tar.zst | 14007558 | `7a03218b21630500454510ac2e73e79cb5f9f061cc686d0d73d397b774331f29` |
| gaia-launcher-0.4.8-beta.25-x86_64.tar.zst.sig | 64 | `a22b5b8f29a972b6aa897f856220672b22dfcefe618215c222aa542723dc6277` |
| SHA256SUMS | 222 | `330f267c18282d0cdeace521a92042224ef7817a9147f71289bafe5729194c13` |
| SHA256SUMS.sig | 64 | `973a51b84159fa868791ee84e8141b9a65fe14685d1f89100be9f1e763d31605` |
