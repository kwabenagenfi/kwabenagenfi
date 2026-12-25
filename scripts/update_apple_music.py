# Apple Music SVG: Last.fm live, else Tunesimo seed rotation (RECENT, not live)
# Flat style on purpose: GitHub web editor mangles indented Python when typed.
# Cover art: iTunes Search lookup for featured song, embedded base64 in SVG.
import base64,json,os,time,urllib.parse as P,urllib.request as R
from functools import lru_cache
from xml.sax.saxutils import escape as E
ROOT=os.path.join(os.path.dirname(__file__),"..")
OUT=os.path.join(ROOT,"assets/apple-music.svg")
sp=lambda s:next(((a.strip(),b.strip()) for d in (" — "," - ") if d in s for a,b in [s.split(d,1)]),(s,""))
tr=lambda t,n:t if len(t)<=n else t[:n-1].rstrip()+"…"
_j=lambda u:json.load(R.urlopen(u,timeout=15))
_arturl=lambda ti,ar:next((r["artworkUrl100"].replace("100x100","300x300") for r in _j("https://itunes.apple.com/search?"+P.urlencode({"term":ti+" "+ar,"entity":"song","limit":1})).get("results",[])),"")
art=lru_cache(maxsize=None)(lambda ti,ar:("data:image/jpeg;base64,"+base64.b64encode(R.urlopen(u,timeout=15).read()).decode()) if (u:=_arturl(ti,ar)) else "")
cover=lambda ti,ar:(f'<clipPath id="c"><rect x="52" y="104" width="88" height="88" rx="16"/></clipPath><image href="{art(ti,ar)}" x="52" y="104" width="88" height="88" clip-path="url(#c)" preserveAspectRatio="xMidYMid slice"/><rect x="52" y="104" width="88" height="88" rx="16" fill="none" stroke="#ffffff33"/>') if art(ti,ar) else '<rect x="52" y="104" width="88" height="88" rx="16" fill="#fc3c44"/><path d="M100 124v44" stroke="#fff" stroke-width="6" stroke-linecap="round"/><ellipse cx="89" cy="170" rx="12" ry="9" fill="#fff" transform="rotate(-18 89 170)"/>'row=lambda i,t,y:f'<g opacity="{1 if t else .38}"><text class="n" x="52" y="{y}">{i:02d}</text><text class="s" x="92" y="{y}">{E(tr(sp(t)[0]+("  ·  "+sp(t)[1] if sp(t)[1] else ""),64)) if t else "—"}</text></g>'+(f'<path d="M92 {y+13}H708" stroke="#ffffff12"/>' if i<5 else "")
row=lambda i,t,y:f'<g opacity="{1 if t else .38}"><text class="n" x="52" y="{y}">{i:02d}</text><text class="s" x="92" y="{y}">{E(tr(sp(t)[0]+("  ·  "+sp(t)[1] if sp(t)[1] else ""),64)) if t else "—"}</text></g>'+(f'<path d="M92 {y+13}H708" stroke="#ffffff12"/>' if i<5 else "")
rows=lambda rec:"".join(row(i,t,254+27*(i-1)) for i,t in enumerate((list(rec[:5])+[""]*5)[:5],1))
svg=lambda now,rec,pill,label,sub:f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400"><style>text{{font-family:-apple-system,"Segoe UI",Helvetica,Arial,sans-serif}}.h{{font-size:17px;font-weight:600;fill:#fff}}.m{{font-size:12.5px;fill:#ffffff85}}.l{{font-size:10.5px;font-weight:600;letter-spacing:2.2px;fill:#ffffff73}}.b{{font-size:26px;font-weight:600;letter-spacing:-.5px;fill:#fff}}.a{{font-size:15px;fill:#ffffff94}}.n{{font-size:11px;font-weight:500;fill:#ffffff61}}.s{{font-size:14.5px;fill:#ffffffe0}}.p{{font-size:10px;font-weight:600;letter-spacing:1.8px;fill:#7dffcb}}</style>
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0a1712"/><stop offset=".55" stop-color="#060d0a"/><stop offset="1" stop-color="#0d0a12"/></linearGradient><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".13"/><stop offset=".5" stop-color="#fff" stop-opacity=".06"/><stop offset="1" stop-color="#fff" stop-opacity=".035"/></linearGradient></defs>
<g><rect width="760" height="400" fill="url(#bg)"/><rect x="18" y="18" width="724" height="364" rx="28" fill="url(#g)" stroke="#ffffff33"/><path d="M70 18.75H690" stroke="#ffffffbf" stroke-width="1.5" stroke-linecap="round"/></g>
<rect x="44" y="40" width="46" height="46" rx="13" fill="#fc3c44"/><path d="M68 52v20.5" stroke="#fff" stroke-width="3.4" stroke-linecap="round"/><path d="M68 52c4.5 1 7.5 3.4 8.5 7-3-2.8-5.8-4-8.5-4.2z" fill="#fff"/><ellipse cx="62.5" cy="73.5" rx="6" ry="4.6" fill="#fff" transform="rotate(-18 62.5 73.5)"/>
<text class="h" x="104" y="60">Apple Music</text><text class="m" x="104" y="79">{E(sub)}</text>
<rect x="{716-(88 if pill=="RECENT" else 74)}" y="44" width="{88 if pill=="RECENT" else 74}" height="26" rx="13" fill="#ffffff14" stroke="#ffffff29"/><circle cx="{716-(88 if pill=="RECENT" else 74)+17}" cy="57" r="3.5" fill="#3dff9e"/><text class="p" x="{716-(88 if pill=="RECENT" else 74)+27}" y="61">{pill}</text>
{cover(sp(now)[0],sp(now)[1])}
<text class="l" x="156" y="126">{label}</text><g fill="#3dff9e"><rect x="664" y="116" width="4" height="14" rx="2"/><rect x="674" y="108" width="4" height="22" rx="2"/><rect x="684" y="120" width="4" height="10" rx="2"/><rect x="694" y="112" width="4" height="18" rx="2"/></g>
<text class="b" x="156" y="158">{E(tr(sp(now)[0],34))}</text><text class="a" x="156" y="184">{E(tr(sp(now)[1],46))}</text>
<path d="M52 206H708" stroke="#ffffff12"/><text class="l" x="52" y="226">LAST FIVE</text>{rows(rec)}</svg>'''
_live=lambda u,k:(t:=_j("https://ws.audioscrobbler.com/2.0/?"+P.urlencode({"method":"user.getrecenttracks","user":u,"api_key":k,"format":"json","limit":6})).get("recenttracks",{}).get("track",[]),t:=[t] if isinstance(t,dict) else t,lab:=[x.get("name","Unknown")+" — "+x.get("artist",{}).get("#text","Unknown artist") for x in t],live:=bool(t and t[0].get("@attr",{}).get("nowplaying")=="true"),svg(lab[0],lab[1:6],"LIVE" if live else "RECENT","NOW PLAYING" if live else "RECENTLY PLAYED","Now playing & last five"))[-1]
_seed=lambda:(songs:=json.load(open(os.path.join(ROOT,"data/seed.json")))["songs"],i:=int(time.time()//900)%len(songs),svg(songs[i],[songs[(i-j)%len(songs)] for j in range(1,6)],"RECENT","ON ROTATION","Tunesimo history · rotating preview"))[-1]
main=lambda:open(OUT,"w").write(_live(os.getenv("LASTFM_USERNAME"),os.getenv("LASTFM_API_KEY")) if os.getenv("LASTFM_USERNAME") and os.getenv("LASTFM_API_KEY") else _seed())
main() if __name__=="__main__" else None
