#!/usr/bin/env python3
"""Generate an Apple Music now-playing + last-5 SVG from Last.fm scrobbles.

No secrets are stored in this repo. In GitHub Actions, set:
  LASTFM_USERNAME (repository variable or secret)
  LASTFM_API_KEY  (repository secret)
Apple Music itself has no token-free public now-playing feed: MusicKit
requires a developer token + Music User Token. A Last.fm scrobbler app on
iPhone/Mac bridges Apple Music -> Last.fm, then this script reads Last.fm.
Without credentials it writes a clean placeholder and exits successfully.
"""
import json, os, sys, urllib.parse, urllib.request
from xml.sax.saxutils import escape

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "apple-music.svg")

def svg(now, recent):
    rows = []
    y = 176
    for i, t in enumerate(recent[:5], 1):
        rows.append(f'<text x="44" y="{y}" class="track">{i}. {escape(t)}</text>')
        y += 26
    if not rows:
        rows.append('<text x="44" y="176" class="track">Connect Last.fm scrobbling to show recent songs</text>')
    body = chr(10).join(rows)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="760" height="310" viewBox="0 0 760 310" role="img" aria-label="Apple Music listening">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b3d2a"/><stop offset=".45" stop-color="#062e1f"/><stop offset="1" stop-color="#021a12"/></linearGradient><linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity=".38"/><stop offset=".35" stop-color="#ffffff" stop-opacity=".14"/><stop offset=".7" stop-color="#7dffcb" stop-opacity=".10"/><stop offset="1" stop-color="#ffffff" stop-opacity=".22"/></linearGradient><linearGradient id="edge" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity=".95"/><stop offset=".5" stop-color="#ffffff" stop-opacity=".25"/><stop offset="1" stop-color="#00e676" stop-opacity=".7"/></linearGradient><radialGradient id="glow1" cx=".18" cy=".05" r=".65"><stop offset="0" stop-color="#00ff9d" stop-opacity=".55"/><stop offset="1" stop-color="#00ff9d" stop-opacity="0"/></radialGradient><radialGradient id="glow2" cx=".92" cy=".15" r=".55"><stop offset="0" stop-color="#ff5fa2" stop-opacity=".45"/><stop offset="1" stop-color="#ff5fa2" stop-opacity="0"/></radialGradient><filter id="blur"><feGaussianBlur stdDeviation="18"/></filter><filter id="shadow" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#000" flood-opacity=".45"/></filter></defs>
<style>.title{{{{font:700 24px -apple-system,Segoe UI,sans-serif;fill:#fff}}}}.now{{{{font:600 20px -apple-system,Segoe UI,sans-serif;fill:#b9ffd9}}}}.label{{{{font:700 12px -apple-system,Segoe UI,sans-serif;fill:#ffb3d1;letter-spacing:2.5px}}}}.track{{{{font:16px -apple-system,Segoe UI,sans-serif;fill:#eafff3}}}}</style>
<rect width="760" height="310" rx="36" fill="url(#bg)"/><circle cx="130" cy="20" r="190" fill="url(#glow1)" filter="url(#blur)"/><circle cx="700" cy="40" r="170" fill="url(#glow2)" filter="url(#blur)"/>
<rect x="14" y="14" width="732" height="282" rx="32" fill="url(#glass)" stroke="url(#edge)" stroke-width="1.6" filter="url(#shadow)"/><path d="M46 22 Q380 -18 714 30 Q380 62 46 48 Z" fill="#fff" opacity=".20"/><rect x="28" y="28" width="704" height="254" rx="26" fill="#ffffff" opacity=".06" stroke="#ffffff" stroke-opacity=".18"/>
