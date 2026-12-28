## System Beta 0.4.8-beta.26 — RELEASE-101 (28 December 2026)

Signed full-system bundle with matching launcher from source
`2ae63d67ba7150069bf351ecab639ef031d161dd`. Fresh Debian 13 amd64 root from the tracked
package recipe, overlay and image hook. Adds Wi-Fi/Bluetooth firmware, regional channel
rules, Bluetooth audio, internet detection and saved networks/pairings on the data partition.

Key packages: NetworkManager 1.52.1-1, BlueZ 5.82-1.1, wpasupplicant 2:2.10-24+deb13u2,
PipeWire 1.4.2-1, Qt 6.8.2, RAUC 1.13-3+deb13u1, Dolphin 2503+dfsg-1+deb13u1.
Rootfs SHA-256 `ebdd9ae21c596bb0c271670927eb67b8e05e2d80765c4025f8e131232186e4e6`.

The release gate rejected the first image: `/etc/polkit-1/rules.d` was not readable by
polkitd, which would have blocked later in-Gaia system updates. The hook was fixed and the
image rebuilt before signing.

Checks: nine CTest suites inside the root, all recipe packages present, service path
permissions, no private keys, clean read-only ext4 check. A throwaway QEMU start of the
image reached the launcher with no failed units; a simulated Wi-Fi radio was seen, radio
off/on, rescan and adding a network were allowed, and connectivity storage was mounted from
/data. This is not real hardware and no A/B install or rollback was run.

One-time upload run 52396905313 rebuilt the exact locally signed bytes from hash-pinned
public system Beta 15 plus the changed blocks, verified both Ed25519 signatures and the RAUC
identity, published and verified the public downloads (a first run, 52394563445, stalled during
upload and was cancelled with an empty private draft). A separate anonymous download matched
all four assets and both signatures before the feeds moved. Private keys stayed local. The
temporary workflows and transfer files were removed with this feed advancement.

For provisioned A/B installs. Networks saved on an older system must be entered once more.
Old Beta 4 installs still need corrected media/reinstall. No ISO, Stable change, old Debian
VM or physical disk. Real Wi-Fi, Bluetooth, update/reboot/rollback acceptance remain
pending Chris.

Release: https://github.com/t4kas/GaiaOS-Releases/releases/tag/v0.4.8-beta.26

| Asset | Bytes | SHA-256 |
| --- | --- | --- |
| gaia-system-0.4.8-beta.26-x86_64.raucb | 1702102254 | `0757b9c483c1c9d4d42234297bb596a7e5fabc3c7dbdbf7937d975827bc1ceab` |
| gaia-system-0.4.8-beta.26-x86_64.raucb.sig | 64 | `5f13b7cb13e609f42e2d9617e023fcfae825f49f00101644466886d015514bc0` |
| SHA256SUMS | 214 | `c729d8eb773767694ef523e61afd2912810f4727405149075753f0cd6e672b2f` |
| SHA256SUMS.sig | 64 | `84ade53e5df72adc305cdbb98e6555c41f8182229cc184fe462c5e14761ffa20` |
