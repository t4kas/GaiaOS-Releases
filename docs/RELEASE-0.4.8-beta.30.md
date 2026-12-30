## System Beta 0.4.8-beta.30 — RELEASE-115 (30 December 2026)

Signed full-system bundle with matching launcher from source `f7791e75f7fdf34078a75c150aef3dd29027921d`.
Adds the Web Browser on WebKitGTK (WEBKIT-112, BROWSER-114) and Gaia's arrow and hand cursors
(CURSOR-113).

This is not a fresh Debian installation. The hash-pinned public Beta 29 root was updated offline
with 81 new packages (WebKitGTK and its video, sandbox and font packages; no existing package was
upgraded or removed), the changed overlay files, and a launcher and browser built inside it as
0.4.8-beta.30. Filesystem UUID regenerated. Rootfs SHA-256
`90bd1920d01e514a39ea7a9410b583b697029234afb536264f1bb94981c6197b`.

Checks: eleven CTest suites inside the root; ShellCheck; QML syntax; the screen, browser and
cursor checks; 187 Python tests (one RAUC default purpose test fails with RAUC 1.13 and passes
with the signing host's 1.11.3). A throwaway QEMU UEFI start reached Home with no failed units,
and Web Browser opened and loaded a local page. No real graphics, controller, sound, video, A/B
install or rollback was run.

One-time upload run 52710109424 rebuilt the exact locally signed bytes from hash-pinned public system
Beta 29 plus the changed blocks, verified both Ed25519 signatures and the RAUC identity,
published and verified the public downloads. A separate anonymous download matched all four
assets and both signatures before the feed moved. Private keys stayed local. The temporary
workflow and transfer files were removed with this feed advancement.

For provisioned A/B installs. Old Beta 4 installs still need corrected media/reinstall. No
launcher feed, ISO, Stable change, old Debian VM or physical disk. Device acceptance pending Chris.

Release: https://github.com/t4kas/GaiaOS-Releases/releases/tag/v0.4.8-beta.30

| Asset | Bytes | SHA-256 |
| --- | --- | --- |
| gaia-system-0.4.8-beta.30-x86_64.raucb | 1933522158 | `bd0df03127926b6a4a2176271e8187680d8d9dd5ebe4f9cdb99cb7ac55c0ec0e` |
| gaia-system-0.4.8-beta.30-x86_64.raucb.sig | 64 | `12c9af11c4703ac2735f8ec1a720af1f24b69e5f6fdaf1698d91b135bb5ab5b8` |
| SHA256SUMS | 214 | `b09411c1b3769bc81e58dab8794eb09f3092f4b7c5cf9d0f575417f476224068` |
| SHA256SUMS.sig | 64 | `434be8f967ca8f0303cf23ffb4c2b350c8ead743f2a98016da71080ca96ea71a` |
