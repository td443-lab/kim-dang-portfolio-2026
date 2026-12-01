"""Import the published portfolio assets once, checking their exact hashes."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).parent
ORIGIN = 'https://kim-dang-portfolio-2027-nov11.kimdang1710.chatgpt.site'


def download(item):
    name, expected = item
    relative = Path(name)
    if relative.is_absolute() or '..' in relative.parts:
        raise ValueError('Invalid asset path')
    request = Request(ORIGIN + '/' + quote(name), headers={
        'User-Agent': 'Kim-Dang-Portfolio-Migration',
        'Accept': 'application/octet-stream',
    })
    with urlopen(request, timeout=120) as response:
        data = response.read()
    if sha256(data).hexdigest() != expected:
        raise ValueError(f'Asset verification failed: {name}')
    target = ROOT / 'docs' / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    return name


if __name__ == '__main__':
    manifest = json.loads((ROOT / 'asset-manifest.json').read_text())
    with ThreadPoolExecutor(max_workers=6) as pool:
        completed = list(pool.map(download, manifest.items()))
    print(f'Imported and verified {len(completed)} published assets.')
