#!/usr/bin/env python3
"""Build demo/board.html: the real page (skills/plan-board/index.html) with sample data and a stand-in for the
claude.ai database, so anyone can open it in a browser. Run: python3 demo/build.py"""
import json, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
DEMO_TODAY = "2026-12-02"
subprocess.run([sys.executable, "-I", str(HERE / "make_data.py")], cwd=HERE, check=True)
page = (HERE.parent / "skills" / "plan-board" / "index.html").read_text()
data = json.loads((HERE / "sample.json").read_text())
inject = (f"<script>window.__PB_TODAY__={json.dumps(DEMO_TODAY)};window.__PB_DATA__={json.dumps(data)};</script>"
          f"<script>{(HERE / 'mock.js').read_text()}</script>")
# The page is a fragment (the artifact server wraps it); the demo wraps it the same way.
out = ("<!doctype html><html><head><meta charset=utf-8><meta name=viewport content=\"width=device-width,initial-scale=1\">"
       "</head><body>" + inject + page + "</body></html>")
(HERE / "board.html").write_text(out)
print("wrote", HERE / "board.html")
