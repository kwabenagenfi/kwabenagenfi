# Apple Music SVG via Last.fm
import json,os,urllib.parse as P,urllib.request as R
from xml.sax.saxutils import escape as E
OUT=os.path.dirname(__file__)+"/../assets/apple-music.svg"
def sp(s):
 for d in (" — "," - "):
  if d in s:a,b=s.split(d,1);return a.strip(),b.strip()
 return s,""
def tr(t,n):return t if len(t)<=n else t[:n-1].rstrip()+"…"
def svg(now,rec):
 ok=now!="Not connected yet";ti,ar=sp(now)
 if not ok:ti,ar="Connect Apple Music","Last.fm scrobbling will light this up"
 rows="";y=254
 for i,t in enumerate((list(rec[:5])+[ ""]*5)[:5],1):
  n,a=sp(t) if t else ("—","");lab=tr(n+(f"  ·  {a}" if a else ""),64)
  rows+=f'<g opacity="{1 if t else .38}"><text class="n" x="52" y="{y}">{i:02d}</text><text class="s" x="92" y="{y}">{E(lab)}</text></g>'
  if i<5:rows+=f'<path d="M92 {y+13}H708" stroke="#ffffff12"/>'
  y+=27
 pill,pw=("LIVE",74) if ok else ("SETUP",88)
 return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400"><style>text{{font-family:-apple-system,"Segoe UI",Helvetica,Arial,sans-serif}}.h{{font-size:17px;font-weight:600;fill:#fff}}.m{{font-size:12.5px;fill:#ffffff85}}.l{{font-size:10.5px;font-weight:600;letter-spacing:2.2px;fill:#ffffff73}}.b{{font-size:27px;font-weight:600;letter-spacing:-.5px;fill:#fff}}.a{{font-size:15px;fill:#ffffff94}}.n{{font-size:11px;font-weight:500;fill:#ffffff61}}.s{{font-size:14.5px;fill:#ffffffe0}}.p{{font-size:10px;font-weight:600;letter-spacing:1.8px;fill:#7dffcb}}</style>
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0a1712"/><stop offset=".55" stop-color="#060d0a"/><stop offset="1" stop-color="#0d0a12"/></linearGradient><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".13"/><stop offset=".5" stop-color="#fff" stop-opacity=".06"/><stop offset="1" stop-color="#fff" stop-opacity=".035"/></linearGradient></defs>
<g><rect width="760" height="400" fill="url(#bg)"/><rect x="18" y="18" width="724" height="364" rx="28" fill="url(#g)" stroke="#ffffff33"/><path d="M70 18.75H690" stroke="#ffffffbf" stroke-width="1.5" stroke-linecap="round"/></g>
<rect x="44" y="40" width="46" height="46" rx="13" fill="#fc3c44"/><path d="M68 52v20.5" stroke="#fff" stroke-width="3.4" stroke-linecap="round"/><path d="M68 52c4.5 1 7.5 3.4 8.5 7-3-2.8-5.8-4-8.5-4.2z" fill="#fff"/><ellipse cx="62.5" cy="73.5" rx="6" ry="4.6" fill="#fff" transform="rotate(-18 62.5 73.5)"/>
<text class="h" x="104" y="60">Apple Music</text><text class="m" x="104" y="79">Now playing &amp; last five</text>
<rect x="{716-pw}" y="44" width="{pw}" height="26" rx="13" fill="#ffffff14" stroke="#ffffff29"/><circle cx="{716-pw+17}" cy="57" r="3.5" fill="#3dff9e"/><text class="p" x="{716-pw+27}" y="61">{pill}</text>
<text class="l" x="52" y="128">NOW PLAYING</text><g fill="#3dff9e"><rect x="664" y="116" width="4" height="14" rx="2"/><rect x="674" y="108" width="4" height="22" rx="2"/><rect x="684" y="120" width="4" height="10" rx="2"/><rect x="694" y="112" width="4" height="18" rx="2"/></g>
<text class="b" x="52" y="162">{E(tr(ti,42))}</text><text class="a" x="52" y="186">{E(tr(ar,58))}</text>
<path d="M52 206H708" stroke="#ffffff12"/><text class="l" x="52" y="226">LAST FIVE</text>{rows}</svg>'''
def main():
 u,k=os.getenv("LASTFM_USERNAME"),os.getenv("LASTFM_API_KEY");now,rec="Not connected yet",[]
 if u and k:
  q=P.urlencode({"method":"user.getrecenttracks","user":u,"api_key":k,"format":"json","limit":6})
  d=json.load(R.urlopen(f"https://ws.audioscrobbler.com/2.0/?{q}",timeout=20))
  t=d.get("recenttracks",{}).get("track",[]);t=[t] if isinstance(t,dict) else t
  lab=[f"{x.get('name','Unknown')} — {x.get('artist',{}).get('#text','Unknown artist')}" for x in t]
  now,rec=(lab[0],lab[1:6]) if t and t[0].get("@attr",{}).get("nowplaying")=="true" else ("Nothing playing right now",lab[:5])
 open(OUT,"w").write(svg(now,rec));print(now)
if __name__=="__main__":main()
