"""Run the browser verifier using Node 22+ and the locally installed Chrome.

The actual interactions and exports are awaited through an owned CDP session,
not virtual-time screenshots. No third-party packages or server are required.
"""
from pathlib import Path
import argparse
import shutil
import subprocess
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--node', default=shutil.which('node'))
    parser.add_argument('--motion', action='store_true', help='Also render 60 FPS APNG action previews.')
    args = parser.parse_args()
    if not args.node:
        raise RuntimeError('Node 22+ is needed for the local verifier; nothing is installed automatically.')
    result = subprocess.run([args.node, str(ROOT / 'source' / 'verify-browser.mjs')] + (['--motion'] if args.motion else []), timeout=900 if args.motion else 240)
    if result.returncode:
        raise RuntimeError(f'Browser verification failed: exit {result.returncode}')
    for name in ('desktop','mobile'):
        with Image.open(ROOT / 'review' / f'{name}.png') as image:
            image.load()
            assert image.format == 'PNG', f'{name}: screenshot format mismatch'
            assert image.width == (1440 if name == 'desktop' else 390)
            assert image.height > 500
    print('Desktop and mobile screenshots are valid PNGs.')


if __name__ == '__main__':
    main()
