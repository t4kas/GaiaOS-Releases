## System Beta 0.4.8-beta.29 — RELEASE-111 (30 December 2026)

Signed full-system bundle with matching launcher from source `5fe055a05c4036a72ab28188bac640a605cee9f2`.
Adds sharp text and icons (CRISP-107), HDMI/DisplayPort sound output switching (AUDIO-108), the
supplied sound-device, no-Wi-Fi and controller icons (ICONS-110), and the Apps page in place of
Media. The web browser is not included: Debian 13 gives no security updates for its engine, so
the Apps page lists nothing.

This is not a fresh Debian installation. The hash-pinned public Beta 28 root was updated offline
with alsa-ucm-conf 1.2.14-1, qt6-base-private-dev 6.8.2+dfsg-9+deb13u2 and the development
packages it pulls in (no existing package was upgraded or removed), the changed sway.conf and a
launcher built inside it as 0.4.8-beta.29. firmware-sof-signed was already in Beta 28.
Filesystem UUID regenerated. Rootfs SHA-256 `dacd7f57a5b0504a7f20592f01d704043178401dfc70b6ca5809a4f65a7641d1`.

Checks: ten CTest suites inside the root; QML syntax and ShellCheck; 181 Python tests (three
that fail when run inside a Gaia image passed with its installed files hidden; one RAUC default
purpose test fails with RAUC 1.13 and passes with the signing host's 1.11.3); check-ui,
quick-menu, connectivity, files, notifications, artwork, graphics, settings/files QML and
headless Sway quick-overlay. check-ui needs a window manager under Xvfb. A throwaway QEMU UEFI
start reached Home with no failed units. No sound hardware, real display, A/B install or
rollback was run.

One-time upload run 52646765466 rebuilt the exact locally signed bytes from hash-pinned public system
Beta 28 plus the changed blocks, verified both Ed25519 signatures and the RAUC identity,
published and verified the public downloads. A separate anonymous download matched all four
assets and both signatures before the feed moved. Private keys stayed local. The temporary
workflow and transfer files were removed with this feed advancement.

For provisioned A/B installs. Old Beta 4 installs still need corrected media/reinstall. No
launcher feed, ISO, Stable change, old Debian VM or physical disk. Device acceptance pending Chris.

Release: https://github.com/t4kas/GaiaOS-Releases/releases/tag/v0.4.8-beta.29

| Asset | Bytes | SHA-256 |
| --- | --- | --- |
| gaia-system-0.4.8-beta.29-x86_64.raucb | 1762710766 | `1dff5bc0931b2384d3ee6aaa9d649514fc30d5bb4752b3c05e293f7706617b80` |
| gaia-system-0.4.8-beta.29-x86_64.raucb.sig | 64 | `6c584a676014c9af965502ec91950a3a3d60d7a2cd5bb0ce0a67b76535914278` |
| SHA256SUMS | 214 | `8272106e2b7a8b56bffd47b010085a0f6c6119c09b1a29c5e2b64172a0afcee0` |
| SHA256SUMS.sig | 64 | `fc042bf27335b3b2a5e932c4eee6bfd8a207a1dd73d39e21968548e8f258c5aa` |
