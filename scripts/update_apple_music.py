# Apple Music SVG: Last.fm live, else Tunesimo seed rotation (RECENT, not live)
import base64,json,os,time,urllib.parse as P,urllib.request as R
from xml.sax.saxutils import escape as E
ROOT=os.path.join(os.path.dirname(__file__),"..")
OUT=os.path.join(ROOT,"assets/apple-music.svg")
def sp(s):
 for d in (" — "," - "):
  if d in s:a,b=s.split(d,1);return a.strip(),b.strip()
 return s,""
def tr(t,n):return t if len(t)<=n else t[:n-1].rstrip()+"…"
def art(ti,ar):
 try:
  q=P.urlencode({"term":f"{ti} {ar}","entity":"song","limit":1})
  d=json.load(R.urlopen(f"https://itunes.apple.com/search?{q}",timeout=15))
  u=d["results"][0]["artworkUrl100"].replace("100x100","300x300")
  b=R.urlopen(u,timeout=15).read()
  return "data:image/jpeg;base64,"+base64.b64encode(b).decode()
 except Exception:return ""
 def svg(now,rec,pill,label,sub):
 ti,ar=sp(now);a=art(ti,ar) cover=(f'<clipPath id="c"><rect x="52" y="104" width="88" height="88" rx="16"/></clipPath>'
  f'<image href="{a}" x="52" y="104" width="88" height="88" clip-path="url(#c)" preserveAspectRatio="xMidYMid slice"/>'
  f'<rect x="52" y="104" width="88" height="88" rx="16" fill="none" stroke="#ffffff33"/>') if a else (
  '<rect x="52" y="104" width="88" height="88" rx="16" fill="#fc3c44"/>'
  '<path d="M100 124v44" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
  '<ellipse cx="89" cy="170" rx="12" ry="9" fill="#fff" transform="rotate(-18 89 170)"/>')
 rows="";y=254 for i,t in enumerate((list(rec[:5])+[""]*5)[:5],1):
  n,x=sp(t) if t else ("—","");lab=tr(n+(f"  ·  {x}" if x else ""),64)
  rows+=f'<g opacity="{1 if t else .38}"><text class="n" x="52" y="{y}">{i:02d}</text><text class="s" x="92" y="{y}">{E(lab)}</text></g>'
  if i<5:rows+=f'<path d="M92 {y+13}H708" stroke="#ffffff12"/>'
  y+=27
 pw=88 if pill=="RECENT" else 74
 return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400"><style>text{{font-family:-apple-system,"Segoe UI",Helvetica,Arial,sans-serif}}.h{{font-size:17px;font-weight:600;fill:#fff}}.m{{font-size:12.5px;fill:#ffffff85}}.l{{font-size:10.5px;font-weight:600;letter-spacing:2.2px;fill:#ffffff73}}.b{{font-size:26px;font-weight:600;letter-spacing:-.5px;fill:#fff}}.a{{font-size:15px;fill:#ffffff94}}.n{{font-size:11px;font-weight:500;fill:#ffffff61}}.s{{font-size:14.5px;fill:#ffffffe0}}.p{{font-size:10px;font-weight:600;letter-spacing:1.8px;fill:#7dffcb}}</style>
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0a1712"/><stop offset=".55" stop-color="#060d0a"/><stop offset="1" stop-color="#0d0a12"/></linearGradient><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".13"/><stop offset=".5" stop-color="#fff" stop-opacity=".06"/><stop offset="1" stop-color="#fff" stop-opacity=".035"/></linearGradient></defs>
<g><rect width="760" height="400" fill="url(#bg)"/><rect x="18" y="18" width="724" height="364" rx="28" fill="url(#g)" stroke="#ffffff33"/><path d="M70 18.75H690" stroke="#ffffffbf" stroke-width="1.5" stroke-linecap="round"/></g>
<rect x="44" y="40" width="46" height="46" rx="13" fill="#fc3c44"/><path d="M68 52v20.5" stroke="#fff" stroke-width="3.4" stroke-linecap="round"/><path d="M68 52c4.5 1 7.5 3.4 8.5 7-3-2.8-5.8-4-8.5-4.2z" fill="#fff"/><ellipse cx="62.5" cy="73.5" rx="6" ry="4.6" fill="#fff" transform="rotate(-18 62.5 73.5)"/>
<text class="h" x="104" y="60">Apple Music</text><text class="m" x="104" y="79">{E(sub)}</text>
<rect x="{716-pw}" y="44" width="{pw}" height="26" rx="13" fill="#ffffff14" stroke="#ffffff29"/><circle cx="{716-pw+17}" cy="57" r="3.5" fill="#3dff9e"/><text class="p" x="{716-pw+27}" y="61">{pill}</text>{cover}
<text class="l" x="156" y="126">{label}</text><g fill="#3dff9e"><rect x="664" y="116" width="4" height="14" rx="2"/><rect x="674" y="108" width="4" height="22" rx="2"/><rect x="684" y="120" width="4" height="10" rx="2"/><rect x="694" y="112" width="4" height="18" rx="2"/></g>
<text class="b" x="156" y="158">{E(tr(ti,34))}</text><text class="a" x="156" y="184">{E(tr(ar,46))}</text>
<path d="M52 206H708" stroke="#ffffff12"/><text class="l" x="52" y="226">LAST FIVE</text>{rows}</svg>'''def main():
 u,k=os.getenv("LASTFM_USERNAME"),os.getenv("LASTFM_API_KEY")
 if u and k:
  q=P.urlencode({"method":"user.getrecenttracks","user":u,"api_key":k,"format":"json","limit":6})
  d=json.load(R.urlopen(f"https://ws.audioscrobbler.com/2.0/?{q}",timeout=20))
  t=d.get("recenttracks",{}).get("track",[]);t=[t] if isinstance(t,dict) else t
  lab=[f"{x.get('name','Unknown')} — {x.get('artist',{}).get('#text','Unknown artist')}" for x in t]
  live=bool(t and t[0].get("@attr",{}).get("nowplaying")=="true")
  now,rec=(lab[0],lab[1:6]) if live else (lab[0],lab[1:6])
  out=svg(now,rec,"LIVE" if live else "RECENT","NOW PLAYING" if live else "RECENTLY PLAYED","Now playing & last five") else:
  songs=json.load(open(os.path.join(ROOT,"data/seed.json")))["songs"]
  i=int(time.time()//900)%len(songs)
  now=songs[i];rec=[songs[(i-j)%len(songs)] for j in range(1,6)]
  out=svg(now,rec,"RECENT","ON ROTATION","Tunesimo history · rotating preview")
 open(OUT,"w").write(out);print(now)
if __name__=="__main__":main()
