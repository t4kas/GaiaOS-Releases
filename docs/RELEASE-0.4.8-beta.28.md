## System Beta 0.4.8-beta.28 — RELEASE-106 (29 December 2026)

Signed full-system bundle with matching launcher from source `ad5957eae9e4b4c986abd40abd360d14f8c9d06c`.
Adds `usb-modeswitch` (CONNECT-105), so "driver free" USB Wi-Fi/Bluetooth adapters that start as
a CD drive (Realtek `0bda:1a2b`) switch to Wi-Fi and Bluetooth.

This is not a fresh Debian installation. The hash-pinned public Beta 27 root was updated offline
with usb-modeswitch 2.6.1-4+b2, usb-modeswitch-data 20191128-7, libjim0.83 0.83-2 and a launcher
built inside it as 0.4.8-beta.28. A file comparison showed only those changes, version files and
caches. Filesystem UUID regenerated. All other packages are identical to Beta 27.
Rootfs SHA-256 `b89b1ff91d9887d660439c0c3ac7d28be5198c2434f362e7c9592c67e005ccc4`.

Checks: 181 Python tests on the source; nine CTest suites inside the root; service path
permissions, no private keys, clean read-only ext4 check. A throwaway QEMU start reached the
launcher with no failed units. A simulated adapter stayed in CD mode without the new rule and
switched in about 2 s with it, both when already plugged in and when hot-plugged; btusb,
rtw88_8821cu and the Bluetooth service then came up. One earlier run, on a machine busy with
signing, had not loaded the Wi-Fi driver after 12 s; an unloaded repeat had it within 5 s.
The simulation has no radio. No real adapter, A/B install or rollback was run.

One-time upload run 52614286232 rebuilt the exact locally signed bytes from hash-pinned public system
Beta 27 plus the changed blocks, verified both Ed25519 signatures and the RAUC identity,
published and verified the public downloads. A separate anonymous download matched all four
assets and both signatures before the feed moved. Private keys stayed local. The temporary
workflow and transfer files were removed with this feed advancement.

For provisioned A/B installs. Old Beta 4 installs still need corrected media/reinstall. No
launcher feed, ISO, Stable change, old Debian VM or physical disk. Device acceptance pending Chris.

Release: https://github.com/t4kas/GaiaOS-Releases/releases/tag/v0.4.8-beta.28

| Asset | Bytes | SHA-256 |
| --- | --- | --- |
| gaia-system-0.4.8-beta.28-x86_64.raucb | 1709638893 | `db1cccec976c8fabd62ab69b1a95ad23d0564cc0d04554058375aa857cd471c6` |
| gaia-system-0.4.8-beta.28-x86_64.raucb.sig | 64 | `088eb4454c653529bfd7e9ecc55b9b071358ee48de05fe32fd7a81c94aff26a5` |
| SHA256SUMS | 214 | `d3c91caa8c3c9e3412876e10e394e7f5f1b6bd8c3eb68716e097a1435117eafe` |
| SHA256SUMS.sig | 64 | `34623245ca22a4b68d39d68af9f0d3b6850b8e31d0ebae0e25cfdf7b6afd3135` |
