# Tabletool fixture

A small CSV-to-JSON CLI using only the Python standard library.

Setup from the project root:

```sh
python3 -m venv --without-pip .venv
```

Tests:

```sh
sh scripts/test.sh
```

Usage:

```sh
.venv/bin/python -m tabletool.cli records.csv
```

The reader currently preserves header names exactly. Empty input returns an empty
list. No network, external dependencies, deployment or remote publication is needed.
