import os
import sys
from pathlib import Path

TEXT = 'I told you the cat was on my shoes. She’s off them now; unfortunately, she’s sitting on the only trousers I own.'


def output_dir() -> Path:
    return Path(os.environ.get('MAKEFUN_OUTPUT_DIR', os.environ.get('OUTPUT_DIR', '/output')))


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / 'entry.txt').write_bytes(TEXT.encode('utf-8'))
    print(len(TEXT), file=sys.stderr)


if __name__ == '__main__':
    main()
