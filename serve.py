#!/usr/bin/env python3
"""Private local preview on the loopback interface only: http://localhost:8765/

Plain `python -m http.server` sends no Cache-Control, so browsers keep an old
index.html / video for days (heuristic freshness). This one forbids caching.
"""
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer


class NoCache(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
        super().end_headers()


os.chdir(os.path.dirname(os.path.abspath(__file__)))
ThreadingHTTPServer(("127.0.0.1", 8765), NoCache).serve_forever()
