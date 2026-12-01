"""Record only the version confirmed by the public Chrome Web Store listing."""
from datetime import datetime, timezone
from html import unescape
from pathlib import Path
from urllib.request import Request, urlopen
import json
import re

ROOT = Path(__file__).resolve().parents[1]
STORE = 'https://chromewebstore.google.com/detail/markspace/hchbjfgdblmjefgmemealomnbmpnleoa'
VERSION = re.compile(r'^\d{1,5}(?:\.\d{1,5}){2,3}$')

def extract_version(html):
    if 'hchbjfgdblmjefgmemealomnbmpnleoa' not in html or 'MarkSpace' not in html:
        raise ValueError('The response is not the expected store listing.')
    versions = set(re.findall(
        r'<div\b[^>]*>\s*Version\s*</div>\s*<div\b[^>]*>\s*(\d+(?:\.\d+){2,3})\s*</div>',
        unescape(html), flags=re.IGNORECASE,
    ))
    if len(versions) != 1:
        raise ValueError('Could not confirm one published store version; retaining the last confirmed value.')
    version = versions.pop()
    if not VERSION.fullmatch(version) or any(int(part) > 65535 for part in version.split('.')):
        raise ValueError('Invalid Chrome extension version.')
    return version

def update_file(version, destination, observed_at=None):
    if destination.exists():
        current = json.loads(destination.read_text())
        if current.get('version') == version and current.get('storeUrl') == STORE:
            return False
    data = {
        'version': version,
        'channel': 'published',
        'storeUrl': STORE,
        'observedAt': observed_at or datetime.now(timezone.utc).isoformat(timespec='seconds'),
    }
    destination.write_text(json.dumps(data, indent=2) + '\n')
    return True

def main():
    request = Request(STORE + '?hl=en', headers={'User-Agent': 'Mozilla/5.0 MarkSpaceGuide/1.0'})
    with urlopen(request, timeout=20) as response:
        html = response.read(4 * 1024 * 1024).decode('utf-8')
    version = extract_version(html)
    changed = update_file(version, ROOT / 'docs/release.json')
    print(f'Published store version: {version}; {"updated" if changed else "unchanged"}.')

if __name__ == '__main__':
    main()
