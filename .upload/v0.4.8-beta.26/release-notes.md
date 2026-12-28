GaiaOS 0.4.8-beta.26 — Wi-Fi and Bluetooth system update

Includes the matching launcher with working Settings → Internet and Settings → Bluetooth, plus the system parts they need: drivers for common Atheros, Broadcom, MediaTek, Marvell and other Wi-Fi/Bluetooth adapters, regional channel rules, Bluetooth headphones and speakers, and detection of connections without internet.

Saved networks and Bluetooth pairings are now kept on the data partition, so later system updates keep them. Networks saved on an older system version must be entered once more after this update.

To detect whether the internet works, the system regularly requests a small page from a Debian server.

For installs that already use A/B system updates. The console restarts to finish. Old Beta 4 installs still need reinstalling from corrected media.

The image was started in a virtual machine with a simulated Wi-Fi radio. Real Wi-Fi, controllers, headphones, update and rollback acceptance are pending Chris.
