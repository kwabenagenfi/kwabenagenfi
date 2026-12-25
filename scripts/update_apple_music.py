import base64,json,os,time,urllib.parse as P,urllib.request as R
from xml.sax.saxutils import escape as E
ROOT=os.path.join(os.path.dirname(__file__),"..")
OUT=os.path.join(ROOT,"assets/apple-music.svg")
sp=lambda s:next(((a.strip(),b.strip()) for d in (" — "," - ") if d in s for a,b in [s.split(d,1)]),(s,""))
tr=lambda t,n:t if len(t)<=n else t[:n-1]+"…"
_j=lambda u:json.load(R.urlopen(u,timeout=15))
_au=lambda ti,ar:next((r["artworkUrl100"].replace("100x100","300x300") for r in _j("https://itunes.apple.com/search?"+P.urlencode({"term":ti+" "+ar,"entity":"song","limit":1})).get("results",[])),"")
art=lambda ti,ar,ov="":("data:image/jpeg;base64,"+base64.b64encode(R.urlopen(u,timeout=15).read()).decode()) if (u:=ov or _au(ti,ar)) else ""
cover=lambda ti,ar,ov="":(lambda a:f'<clipPath id="c"><rect x="52" y="104" width="88" height="88" rx="16"/></clipPath><image href="{a}" x="52" y="104" width="88" height="88" clip-path="url(#c)" preserveAspectRatio="xMidYMid slice"/>' if a else '<rect x="52" y="104" width="88" height="88" rx="16" fill="#fc3c44"/>')(art(ti,ar,ov))
row=lambda i,t,y:f'<text class="n" x="52" y="{y}">{i:02d}</text><text class="s" x="92" y="{y}">{E(tr(sp(t)[0]+("  ·  "+sp(t)[1] if sp(t)[1] else ""),64)) if t else "—"}</text>'+(f'<path d="M92 {y+13}H708" stroke="#ffffff12"/>' if i<5 else "")
rows=lambda rec:"".join(row(i,t,254+27*(i-1)) for i,t in enumerate((list(rec[:5])+[""]*5)[:5],1))
svg=lambda now,rec,pill,label,sub,ov="":f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400"><style>text{{font-family:-apple-system,Helvetica,Arial,sans-serif}}.h{{font-size:17px;font-weight:600;fill:#fff}}.m{{font-size:12.5px;fill:#ffffff85}}.l{{font-size:10.5px;font-weight:600;letter-spacing:2.2px;fill:#ffffff73}}.b{{font-size:26px;font-weight:600;fill:#fff}}.a{{font-size:15px;fill:#ffffff94}}.n{{font-size:11px;fill:#ffffff61}}.s{{font-size:14.5px;fill:#ffffffe0}}.p{{font-size:10px;font-weight:600;letter-spacing:1.8px;fill:#7dffcb}}</style>
<rect width="760" height="400" fill="#07120d"/><rect x="18" y="18" width="724" height="364" rx="28" fill="#ffffff14" stroke="#ffffff33"/><path d="M70 18.75H690" stroke="#ffffffbf" stroke-width="1.5" stroke-linecap="round"/>
<rect x="44" y="40" width="46" height="46" rx="13" fill="#fc3c44"/><ellipse cx="62" cy="74" rx="6" ry="5" fill="#fff"/>
<text class="h" x="104" y="60">Apple Music</text><text class="m" x="104" y="79">{E(sub)}</text>
<rect x="628" y="44" width="88" height="26" rx="13" fill="#ffffff14" stroke="#ffffff29"/><circle cx="645" cy="57" r="3.5" fill="#3dff9e"/><text class="p" x="655" y="61">{pill}</text>
{cover(sp(now)[0],sp(now)[1],ov)}
<text class="l" x="156" y="126">{label}</text>
<text class="b" x="156" y="158">{E(tr(sp(now)[0],34))}</text><text class="a" x="156" y="184">{E(tr(sp(now)[1],46))}</text>
<path d="M52 206H708" stroke="#ffffff12"/><text class="l" x="52" y="226">LAST FIVE</text>{rows(rec)}</svg>'''
_live=lambda u,k:(t:=_j("https://ws.audioscrobbler.com/2.0/?"+P.urlencode({"method":"user.getrecenttracks","user":u,"api_key":k,"format":"json","limit":6})).get("recenttracks",{}).get("track",[]),t:=[t] if isinstance(t,dict) else t,lab:=[x.get("name","?")+" — "+x.get("artist",{}).get("#text","?") for x in t],live:=bool(t and t[0].get("@attr",{}).get("nowplaying")=="true"),svg(lab[0],lab[1:6],"LIVE" if live else "RECENT","NOW PLAYING" if live else "RECENTLY PLAYED","Now playing & last five"))[-1]
_seed=lambda:(seed:=json.load(open(os.path.join(ROOT,"data/seed.json"))),songs:=seed["songs"],i:=(int(time.time()//900)+int(seed.get("rotation_offset",0)))%len(songs),svg(songs[i],[songs[(i-j)%len(songs)] for j in range(1,6)],"RECENT","ON ROTATION","Tunesimo history · rotating preview",seed.get("cover_overrides",{}).get(songs[i],"")))[-1]
main=lambda:open(OUT,"w").write(_live(os.getenv("LASTFM_USERNAME"),os.getenv("LASTFM_API_KEY")) if os.getenv("LASTFM_USERNAME") and os.getenv("LASTFM_API_KEY") else _seed())
main() if __name__=="__main__" else None
