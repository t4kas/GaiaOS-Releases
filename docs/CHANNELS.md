# Channel manifest contract, schema 1

Each channel has an independent JSON feed. Clients request only their selected feed.
The channel in the response must match the requested channel. Schema versions other
than 1 must be rejected until supported. `release: null` means no available release.

A nonempty release has:

- `version`: numeric major.minor.patch; Beta appends `-beta.N` (N starts at 1).
- `tag`: `v` followed by that exact version.
- `published_at`: UTC RFC 3339 timestamp ending in Z.
- `source_commit`: exact 40-character lowercase Git source commit SHA.
- `minimum_updater_version` and `minimum_base_version`: required compatibility floors.
- `release_notes`: plain release-note text.
- `assets`: one or more launcher assets with unique platform/architecture targets.

Each asset specifies component (`launcher`), platform (`linux-debian-13` initially),
architecture (`x86_64` initially), filename, HTTPS GitHub release download URL, positive
byte size and SHA-256. URLs must point to this repository's `/releases/download/<tag>/`
path and match the filename/tag. A checksum identifies the package bytes; it is not
an authenticity signature. Trusted signing/verification will be finalized with the
installer before any package is accepted for installation. Schema additions must be
versioned if they change the validation contract.

## System feeds and pieces

`channels/system-<channel>-v2.json` is read by updater 2.2 and later. Its asset may add `parts`,
an ordered list of `{file_name, url, size_bytes, sha256}` named `<bundle>.part01`, `.part02`, ...
The asset then describes the joined bundle, whose URL is not a file, and
`minimum_updater_version` is at least 2.2.0. The signed `SHA256SUMS` lists the bundle and its pieces.

It may also add `map` (`url`, `sha256`): a signed description of the bundle with which updater 2.3 and later fetch only
the blocks a console does not have. Older updaters ignore it. The plain system feed never has one.

`channels/system-<channel>.json` is for older updaters: single files only. When a release has
pieces it stays at the last single-file release, the step that older consoles need first.
It must never be ahead of the v2 feed; `tools/validate_channels.py` checks this.

No channel, manifest version or tag example guarantees that a package is compatible.
The updater must enforce supported platform/architecture, base/updater floors, version
ordering, integrity/authenticity, disk-space checks and installation recovery.
Channel switching should check the new feed and let the user choose an available
compatible update; it must not silently downgrade an installed newer version.

Beta and Stable are distribution choices. This repository does not choose the default
channel for a freshly installed Gaia device; that product setting will be implemented
with the update UI. "Beta by default" here refers to publishing new development builds.
