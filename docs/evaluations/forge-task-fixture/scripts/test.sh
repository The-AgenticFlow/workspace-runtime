#!/bin/sh
set -eu
exec .venv/bin/python -m unittest discover -s tests -p 'test_*.py'
