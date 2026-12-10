import argparse
import json
from pathlib import Path

from .reader import load_rows


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument('path')
    args = parser.parse_args(argv)
    rows = load_rows(Path(args.path).read_text(encoding='utf-8'))
    print(json.dumps(rows, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
