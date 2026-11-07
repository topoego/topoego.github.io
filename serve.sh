#!/bin/sh
# private local preview: http://localhost:8765/ (no-cache headers, see serve.py)
exec python3 "$(dirname "$0")/serve.py"
