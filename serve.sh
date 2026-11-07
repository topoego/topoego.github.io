#!/bin/sh
# private local preview: http://localhost:8765/
cd "$(dirname "$0")" && python3 -m http.server 8765
