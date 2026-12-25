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

def _split(label):
    for sep in (" — ", " - "):
        if sep in label:
            a,b=label.split(sep,1); return a.strip(), b.strip()
    return label, ""

def _trunc(t, n):
    return t if len(t)<=n else t[:n-1].rstrip()+"…"

def svg(now, recent):
    connected = now != "Not connected yet"
    title, artist = _split(now)
    if not connected:
        title, artist = "Connect Apple Music", "Last.fm scrobbling will light this up"
    rows=[]
    y=254
    items=list(recent[:5])
    while len(items)<5: items.append("")
