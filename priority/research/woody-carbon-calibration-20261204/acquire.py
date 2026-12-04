"""Download the pinned public source into an external cache and verify its MD5."""
import argparse
import concurrent.futures
import hashlib
import json
from pathlib import Path
import time
import urllib.request

ROOT = Path(__file__).resolve().parent


def md5(path):
    h = hashlib.md5()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--workers', type=int, default=8)
    args = parser.parse_args()
    assert 1 <= args.workers <= 16
    config = json.loads((ROOT / 'config.json').read_text())
    args.out.mkdir(exist_ok=True, parents=True)
    dest = args.out / config['source_filename']
    if dest.exists() and dest.stat().st_size == config['source_bytes'] and md5(dest) == config['source_md5']:
        print('Existing source verified:', dest)
        return
    parts = args.out / (config['source_md5'] + '-parts')
    parts.mkdir(exist_ok=True)
    size = config['source_bytes']
    step = 65536

    def fetch(start):
        end = min(start + step, size) - 1
        path = parts / f'{start:012d}.part'
        if path.exists() and path.stat().st_size == end - start + 1:
            return
        for attempt in range(3):
            try:
                request = urllib.request.Request(config['source_url'], headers={'Range': f'bytes={start}-{end}'})
                with urllib.request.urlopen(request, timeout=20) as response:
                    assert response.status == 206
                    assert response.headers['Content-Range'] == f'bytes {start}-{end}/{size}'
                    data = response.read()
                assert len(data) == end - start + 1
                partial = path.with_suffix('.partial')
                partial.write_bytes(data)
                partial.replace(path)
                return
            except Exception:
                if attempt == 2:
                    raise
                time.sleep(1)

    offsets = list(range(0, size, step))
    pool = concurrent.futures.ThreadPoolExecutor(args.workers)
    try:
        for i, _ in enumerate(pool.map(fetch, offsets)):
            if i % 200 == 0:
                print('parts', i, '/', len(offsets), flush=True)
    finally:
        pool.shutdown(wait=True, cancel_futures=True)
    partial = dest.with_suffix(dest.suffix + '.partial')
    with partial.open('wb') as f:
        for start in offsets:
            f.write((parts / f'{start:012d}.part').read_bytes())
    assert partial.stat().st_size == size and md5(partial) == config['source_md5']
    partial.replace(dest)
    print('Complete source matches producer MD5:', dest)


if __name__ == '__main__':
    main()
