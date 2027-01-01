#!/usr/bin/env python3
"""Validate local channel feeds; does not download or publish anything."""
import argparse
from datetime import datetime
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
VERSION = r'(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)'

def require(condition, message):
    if not condition:
        raise ValueError(message)

def keys(obj, expected):
    require(isinstance(obj, dict) and set(obj) == set(expected), 'Unexpected or missing fields')

FILE_LIMIT = 2 * 1024**3 - 1

def numbers(version):
    match = re.fullmatch(rf'({VERSION})(?:-beta\.([0-9]+))?', version)
    return (*map(int, match[1].split('.')), int(match[2] or 0))

def validate(data, expected_channel, expected_component="launcher", pieces=False):
    """pieces: the -v2 system feed, read by updaters that can join a package from parts."""
    require(expected_component in ('launcher', 'system'), 'Unsupported component')
    keys(data, ['schema_version', 'channel', 'release'])
    require(type(data['schema_version']) is int and data['schema_version'] == 1, 'Unsupported schema version')
    require(expected_channel in ('stable', 'beta') and data['channel'] == expected_channel, 'Channel mismatch')
    release = data['release']
    if release is None:
        return
    keys(release, ['version', 'tag', 'published_at', 'source_commit', 'minimum_updater_version', 'minimum_base_version', 'release_notes', 'assets'])
    suffix = r'-beta\.[1-9][0-9]*' if expected_channel == 'beta' else ''
    require(isinstance(release['version'], str) and re.fullmatch(VERSION + suffix, release['version']), 'Invalid version for channel')
    require(release['tag'] == 'v' + release['version'], 'Tag/version mismatch')
    stamp = release['published_at']
    require(isinstance(stamp, str) and re.fullmatch(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z', stamp), 'Invalid UTC timestamp')
    datetime.fromisoformat(stamp.replace('Z', '+00:00'))
    require(isinstance(release['source_commit'], str) and re.fullmatch('[0-9a-f]{40}', release['source_commit']), 'Invalid source commit')
    for name in ['minimum_updater_version', 'minimum_base_version']:
        require(isinstance(release[name], str) and re.fullmatch(VERSION, release[name]), 'Invalid compatibility version')
    if expected_component == 'system':
        require(tuple(map(int, release['minimum_updater_version'].split('.'))) >= (2, 0, 0), 'System updates require protocol 2')
    require(isinstance(release['release_notes'], str) and release['release_notes'].strip(), 'Missing release notes')
    require(isinstance(release['assets'], list) and release['assets'], 'Missing assets')
    targets, names = set(), set()
    for asset in release['assets']:
        split = pieces and isinstance(asset, dict) and 'parts' in asset
        mapped = pieces and isinstance(asset, dict) and 'map' in asset
        keys(asset, ['component', 'platform', 'architecture', 'file_name', 'url', 'size_bytes', 'sha256'] + ['parts'] * split + ['map'] * mapped)
        require(asset['component'] == expected_component and asset['platform'] == 'linux-debian-13' and asset['architecture'] == 'x86_64', 'Unsupported target')
        name = asset['file_name']
        require(isinstance(name, str) and re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*', name), 'Invalid filename')
        if expected_component == 'system':
            require(name.endswith('.raucb'), 'System updates require a RAUC bundle')
        url = f"https://github.com/t4kas/GaiaOS-Releases/releases/download/{release['tag']}/{name}"
        require(asset['url'] == url, 'Wrong repository, tag or asset URL')
        require(type(asset['size_bytes']) is int and asset['size_bytes'] > 0, 'Invalid asset size')
        require(isinstance(asset['sha256'], str) and re.fullmatch('[0-9a-f]{64}', asset['sha256']), 'Invalid checksum')
        if mapped:
            # Updaters from 2.3 fetch only what changed with it; older ones ignore it.
            keys(asset['map'], ['url', 'sha256'])
            require(asset['map']['url'] == url + '.map', 'Wrong map URL')
            require(isinstance(asset['map']['sha256'], str) and re.fullmatch('[0-9a-f]{64}', asset['map']['sha256']), 'Invalid map checksum')
        if split:
            parts = asset['parts']
            require(tuple(map(int, release['minimum_updater_version'].split('.'))) >= (2, 2, 0), 'Pieces require updater 2.2')
            require(isinstance(parts, list) and 2 <= len(parts) <= 99, 'Invalid pieces')
            for number, part in enumerate(parts, 1):
                keys(part, ['file_name', 'url', 'size_bytes', 'sha256'])
                require(part['file_name'] == f'{name}.part{number:02d}' and part['url'] == f'{url}.part{number:02d}', 'Invalid piece name or URL')
                require(type(part['size_bytes']) is int and 0 < part['size_bytes'] <= FILE_LIMIT, 'Invalid piece size')
                require(isinstance(part['sha256'], str) and re.fullmatch('[0-9a-f]{64}', part['sha256']), 'Invalid piece checksum')
            require(sum(part['size_bytes'] for part in parts) == asset['size_bytes'], 'Pieces do not add up')
        else:
            require(asset['size_bytes'] <= FILE_LIMIT, 'Too large for one release file')
        target = (asset['component'], asset['platform'], asset['architecture'])
        require(target not in targets and name not in names, 'Duplicate asset target or filename')
        targets.add(target)
        names.add(name)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        for component, prefix in [('launcher', ''), ('system', 'system-')]:
            for channel in ['stable', 'beta']:
                path = args.root / 'channels' / f'{prefix}{channel}.json'
                if component == 'system' and not path.exists():
                    continue
                validate(json.loads(path.read_text()), channel, component)
                print(f'{prefix}{channel}: valid')
                if component == 'system':
                    newer = args.root / 'channels' / f'{prefix}{channel}-v2.json'
                    old = json.loads(path.read_text())['release']
                    require(newer.exists() or old is None, f'{newer.name} is missing')
                    if newer.exists():
                        data = json.loads(newer.read_text())
                        validate(data, channel, component, pieces=True)
                        require(old is None or data['release'] and numbers(data['release']['version']) >= numbers(old['version']), f'{newer.name} is behind {path.name}')
                        print(f'{prefix}{channel}-v2: valid')
    except (ValueError, OSError, TypeError) as error:
        parser.exit(1, f'Invalid channel metadata: {error}\n')

if __name__ == '__main__':
    main()
