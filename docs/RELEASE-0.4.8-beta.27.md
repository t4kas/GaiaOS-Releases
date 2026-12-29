## System Beta 0.4.8-beta.27 — RELEASE-104 (29 December 2026)

Signed full-system bundle with matching launcher from source
`2f2884c58ba054dfa1cc5511ff427b001ab2cd4d`. Fresh Debian 13 amd64 root from the tracked
package recipe, overlay and image hook. Adds the Gaia boot screen (BOOT-103): no Linux text
during startup, restart or power-off. Package set and versions are identical to system Beta 26.
Rootfs SHA-256 `ded10817606944e0e4c6e71dd0140cb2b2bb34b4f3968d8711c0e7740b8bd464`.

The restart check rejected two earlier, unpublished images: the login service's "The system will
reboot now!" broadcast flashed on screen before the icon. Fixed in the source before signing.

Checks: 181 Python, 40 QML and nine CTest suites (builder and inside the root), check-ui and
quick-menu replays, service path permissions, no private keys, clean read-only ext4 check.
The final image was recorded in QEMU software emulation: UEFI start and restart, BIOS start and
power-off, 1920x1080. After firmware text only black, the boot animation, Home and the icon
appeared; no failed units. System Beta 26's own keyring and update key accept the bundle. This is
not real hardware, and no A/B install or rollback was run.

One-time upload run 52565579857 rebuilt the exact locally signed bytes from hash-pinned public
system Beta 26 plus the changed blocks, verified both Ed25519 signatures and the RAUC identity,
published and verified the public downloads. A separate anonymous download matched all four
assets and both signatures before the feed moved. Private keys stayed local. The temporary
workflow and transfer files were removed with this feed advancement.

For provisioned A/B installs. The boot partition is not updated, so BIOS machines may still show
GRUB's one-line greeting. Old Beta 4 installs still need corrected media/reinstall. No launcher
feed, ISO, Stable change, old Debian VM or physical disk. Device acceptance pending Chris.

Release: https://github.com/t4kas/GaiaOS-Releases/releases/tag/v0.4.8-beta.27

| Asset | Bytes | SHA-256 |
| --- | --- | --- |
| gaia-system-0.4.8-beta.27-x86_64.raucb | 1703314670 | `1918946d54268a9de42868c342daf53888b66e25ab76cd7e323235cccfacbd32` |
| gaia-system-0.4.8-beta.27-x86_64.raucb.sig | 64 | `945488945ed8fe8fca1c74430ac4c0dc9cb8a9519c056bc95f1c9cca4f6bd3e9` |
| SHA256SUMS | 214 | `c009e8a189f8c1ceb168b134491c2bad1292ebd13f5c8cc562ed23753492767d` |
| SHA256SUMS.sig | 64 | `0174a03c6f962032f837151e83c6114c62a8ad62d3075897f8e21713cd49779f` |
