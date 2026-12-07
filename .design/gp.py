"""Brand Doctor Nº05 (rebuilt) — 'The 3-second test': a customer searches coffee nearby and picks the competitor.
Three fixes are applied live to YOUR listing until the thumb taps you. Fictional cafés (Kanál Kávézó vs Mák Café).
Generic maps-style UI, no platform logos."""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).parent
W = pathlib.Path("/home/claude/work/gp"); W.mkdir(parents=True, exist_ok=True)
LOGO = pathlib.Path("/home/claude/azrimstudio/img/logo.png").as_uri()
FPS, SEC = 30, 22.0
RED, GOLD, INK, PAPER, GREEN, GREY = "#D8432A", "#C9A84C", "#151515", "#EFEBE1", "#188038", "#5f6368"

def photo(kind, w, h):
    s = f"width:{w}px;height:{h}px;position:relative;overflow:hidden;flex:none;border-radius:10px"
    if kind == "cup":
        return (f'<div style="{s};background:#6b3e26"><div style="position:absolute;left:50%;top:50%;width:{h*.62}px;height:{h*.62}px;margin:-{h*.31}px 0 0 -{h*.31}px;border-radius:50%;background:#f4ede4">'
                f'<div style="position:absolute;inset:14%;border-radius:50%;background:#a8693f"><div style="position:absolute;left:30%;top:28%;width:40%;height:40%;background:#f4ede4;border-radius:50% 50% 0 50%;transform:rotate(45deg)"></div></div></div></div>')
    if kind == "cake":
        return (f'<div style="{s};background:#f2c6c0"><div style="position:absolute;left:22%;top:34%;width:56%;height:44%;background:#fff3e6;clip-path:polygon(0 100%,100% 100%,100% 30%,10% 0)"></div>'
                f'<div style="position:absolute;left:22%;top:34%;width:56%;height:12%;background:#c0392b;clip-path:polygon(10% 0,100% 70%,100% 100%,0 40%)"></div></div>')
    if kind == "room":
        return (f'<div style="{s};background:#2f3b33"><div style="position:absolute;left:14%;top:16%;width:44%;height:60%;background:#ffd58a;box-shadow:0 0 40px #ffd58a"></div>'
                f'<div style="position:absolute;left:14%;top:44%;width:44%;height:4%;background:#2f3b33"></div><div style="position:absolute;left:35%;top:16%;width:3%;height:60%;background:#2f3b33"></div>'
                f'<div style="position:absolute;right:12%;bottom:0;width:22%;height:46%;background:#4e7a4f;border-radius:50% 50% 0 0"></div></div>')
    if kind == "xmas":
        dots = "".join(f'<div style="position:absolute;left:{8+i*12}%;top:{30+(i%2)*10}%;width:7%;height:{w*.07/h*100:.0f}%;border-radius:50%;background:{["#ffd58a","#ff6b5b","#fff"][i%3]};box-shadow:0 0 10px #ffd58a"></div>' for i in range(7))
        return f'<div style="{s};background:#173a2b">{dots}<div style="position:absolute;left:40%;bottom:12%;width:20%;height:30%;background:#c0392b"></div></div>'
    return f'<div style="{s};background:#dadce0"></div>'

def card(cid, name, rating, n, photos_html, hours_html, review_html, extra=""):
    return f'''<div id={cid} class=card>
 <div class=ph id={cid}ph>{photos_html}</div>
 <div class=nm>{name}</div>
 <div class=rt><b>{rating}</b> <span style="color:#fbbc04">★★★★★</span> <span style="color:{GREY}">({n}) · Café · 350 m</span></div>
 <div class=hr id={cid}hr>{hours_html}</div>
 <div class=rv id={cid}rv>{review_html}</div>{extra}
</div>'''

THEIRS = card("k2", "Mák Café", "4.7", "126",
              photo("room", 290, 230) + photo("cup", 201, 230) + photo("xmas", 201, 230),
              f'<span style="color:{GREEN}">Open</span> · Christmas hours updated',
              f'<span class=q>“Lovely place, great cake.”</span><div class=rep>Owner: Thank you, see you soon! ☕</div>')
MINE_PH = (f'<div id=noph style="position:absolute;inset:0;background:#e3e5e8;border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:30px;color:#80868b">No photos yet</div>'
           + f'<div id=pa class=pp>{photo("cup", 290, 230)}</div><div id=pb class=pp style="left:300px">{photo("cake", 201, 230)}</div><div id=pc class=pp style="left:511px">{photo("room", 201, 230)}</div>')
MINE = card("k1", "Kanál Kávézó", "4.6", "12", MINE_PH,
            f'<span id=hbad style="color:#d93025">Hours might differ</span><span id=hgood style="color:{GREEN};position:absolute;left:0;top:0;white-space:nowrap">Open · Dec 24: 8–14</span>',
            f'<span class=q>“Waited 20 minutes, nobody came.”</span><div class=rep id=rep1>Owner: Sorry, Peter — we’ve added a second barista. Coffee’s on us next time.</div>')

STEPS = [(4.4, "Fix 01", "Add real photos.", "Ten honest photos: coffee, cake, the room."),
         (8.0, "Fix 02", "Set Christmas hours.", "“Hours might differ” sends people elsewhere."),
         (11.6, "Fix 03", "Reply to every review.", "Even the bad one. Especially the bad one.")]
hdr = "".join(f'<div class="x lab" id=sn{k} style="top:150px;left:76px;color:{RED}">{n} / 03</div>'
              f'<div class="x hd" id=st{k} style="top:196px;left:72px">{t}</div>'
              f'<div class="x sub" id=ss{k} style="top:300px;left:76px">{s}</div>' for k, (t0, n, t, s) in enumerate(STEPS))

html = f"""<!doctype html><html><head><link rel=stylesheet href="v2.css"><style>
html,body{{width:1080px;height:1920px;overflow:hidden;margin:0;background:{PAPER}}}
.x{{position:absolute}} .lab{{font-family:RC;font-size:26px;letter-spacing:.1em;text-transform:uppercase}}
.hd{{font-family:IT;font-weight:800;font-size:84px;line-height:1.08;letter-spacing:-.02em;color:{INK}}}
.sub{{font-family:IT;font-weight:400;font-size:36px;line-height:1.3;color:#5e5a52}}
#phone{{position:absolute;left:110px;top:430px;width:860px;height:1600px;background:#111;border-radius:70px;padding:22px;box-shadow:0 40px 80px -30px rgba(0,0,0,.5)}}
#scr{{position:absolute;inset:22px;background:#f1f3f4;border-radius:52px;overflow:hidden;font-family:IT}}
#search{{position:absolute;left:28px;right:28px;top:40px;height:96px;background:#fff;border-radius:48px;box-shadow:0 2px 8px rgba(0,0,0,.15);display:flex;align-items:center;padding:0 36px;font-size:34px;color:#202124}}
#list{{position:absolute;left:28px;right:28px;top:160px}}
.card{{position:relative;background:#fff;border-radius:28px;padding:22px 24px 26px;margin-bottom:24px;box-shadow:0 2px 6px rgba(0,0,0,.08)}}
.ph{{position:relative;display:flex;gap:10px;height:230px}}
.pp{{position:absolute;top:0;left:0}}
.nm{{font-size:44px;font-weight:600;margin-top:20px;color:#202124}}
.rt{{font-size:30px;margin-top:8px;color:#202124}}
.hr{{position:relative;font-size:30px;margin-top:10px;height:40px}}
.rv{{font-size:28px;margin-top:14px;color:#3c4043}}
.q{{font-style:normal}}
.rep{{margin-top:10px;padding:14px 18px;background:#f1f3f4;border-radius:14px;font-size:26px;color:#3c4043;line-height:1.3}}
#tap{{position:absolute;width:130px;height:130px;margin:-65px 0 0 -65px;border-radius:50%;background:rgba(255,255,255,.55);border:5px solid rgba(21,21,21,.35);z-index:20}}
#rip{{position:absolute;width:130px;height:130px;margin:-65px 0 0 -65px;border-radius:50%;border:6px solid {RED};z-index:19;opacity:0}}
</style></head><body>
<div class="x lab" id=tag style="top:96px;left:76px;color:#8a857a">Brand Doctor · Nº05 · Google profile</div>
<img src="{LOGO}" style="position:absolute;top:80px;right:72px;width:56px">
<div class="x hd" id=h1 style="top:170px;left:72px;font-size:88px">They googled coffee.<br><span style="color:{RED}">They chose them.</span></div>
<div class="x hd" id=h2 style="top:170px;left:72px;font-size:92px">3 seconds.<br>Here’s why.</div>
{hdr}
<div class="x hd" id=h3 style="top:170px;left:72px;font-size:92px">Same search.<br><span style="color:{GREEN}">Now they choose you.</span></div>
<div id=phone><div id=scr>
 <div id=search><span style="color:{GREY};margin-right:20px">⌕</span><span id=q></span><span id=caret style="display:inline-block;width:3px;height:40px;background:#1a73e8;margin-left:4px"></span></div>
 <div id=list>{THEIRS}{MINE}</div>
 <div id=tap></div><div id=rip></div>
</div></div>
<div id=cta class=x style="inset:0;background:{INK};opacity:0">
 <div class="x hd" id=c1 style="top:300px;left:72px;font-size:104px;color:{PAPER}">Is your Google<br>profile ready<br>for Christmas?</div>
 <div class="x sub" id=c2 style="top:700px;left:76px;width:900px;color:#d9d3c5">Comment GOOGLE. I’ll check yours and send you the one fix that matters most. Free.</div>
 <div class="x" id=c3 style="top:930px;left:72px;font-family:AN;font-size:210px;line-height:1.05;color:{GOLD}">GOOGLE</div>
 <div class="x sub" id=c4 style="top:1210px;left:76px;font-size:32px;color:#8c877c">Írd kommentbe: GOOGLE — ingyen átnézem a profilod.</div>
 <svg class=x style="left:0;top:0" width=1080 height=1920><path id=thr d="M-5 1536 C 270 1506, 540 1566, 810 1536 S 1085 1536 1085 1536" stroke="{GOLD}" stroke-width="7" fill="none" stroke-linecap="round"/></svg>
 <div class="x lab" id=c5 style="top:1680px;left:76px;color:#bdb6a6">Azrim Studio · @azrimstudio_bp</div>
 <img src="{LOGO}" id=c6 style="position:absolute;top:1660px;right:72px;width:64px">
</div>
<script>
const $=id=>document.getElementById(id);
const E=t=>t<=0?0:t>=1?1:1-Math.pow(1-t,3);
const IO=t=>t<=0?0:t>=1?1:(t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2);
const BK=t=>{{if(t<=0)return 0;if(t>=1)return 1;const c=1.70158;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)}};
let T=0;
function win(id,a,b,d=.3,dy=40){{const k=E((T-a)/d),q=E((T-b)/.22),el=$(id);el.style.opacity=Math.max(0,k-q);el.style.translate=`0 ${{dy*(1-k)-24*q}}px`}}
function pop(id,s,d=.4){{const k=BK((T-s)/d),el=$(id);el.style.opacity=Math.min(1,Math.max(0,(T-s)/.1));el.style.scale=.6+.4*k}}
const STEPS={[s[0] for s in STEPS]}, REPLAY=15.2, END=18.0;
const Q='coffee near me';
// thumb path keyframes (screen coords inside #scr)
function thumb(t){{
  const K=[[0,640,1500,0],[1.0,600,700,1],[1.5,600,560,1],[REPLAY+.3,600,1400,1],[REPLAY+1.1,560,1060,1],[END,560,1060,0]];
  let a=K[0],b=K[K.length-1];for(let i=0;i<K.length-1;i++)if(t>=K[i][0]&&t<K[i+1][0]){{a=K[i];b=K[i+1];break}}
  const k=IO((t-a[0])/Math.max(.001,b[0]-a[0]));return [a[1]+(b[1]-a[1])*k,a[2]+(b[2]-a[2])*k];
}}
window.setT=t=>{{T=t;
 // typing
 const n=Math.max(0,Math.min(Q.length,Math.floor((t-.05)/.045)));$('q').textContent=Q.slice(0,n);$('caret').style.opacity=(Math.floor(t*3)%2||n<Q.length)?1:0;
 // headlines
 win('h1',0,2.15,.25,40);win('h2',2.3,STEPS[0]-.1,.25,40);
 STEPS.forEach((s,k)=>{{const e=k<2?STEPS[k+1]-.1:REPLAY-.1;win('sn'+k,s,e,.25,20);win('st'+k,s,e,.3,40);win('ss'+k,s+.2,e,.3,20)}});
 win('h3',REPLAY,END-.1,.3,40);
 // thumb + taps
 const [x,y]=thumb(t);$('tap').style.left=x+'px';$('tap').style.top=y+'px';
 const tapOn=(t>.6&&t<2.3)||(t>REPLAY&&t<END-.2);$('tap').style.opacity=tapOn?1:0;
 const tp=t<REPLAY?1.55:REPLAY+1.15, r=(t-tp)/.5;$('rip').style.left=x+'px';$('rip').style.top=y+'px';
 $('rip').style.opacity=r>0&&r<1?1-r:0;$('rip').style.scale=1+1.4*Math.max(0,r);
 $('tap').style.scale=(t>tp-.08&&t<tp+.12)?.85:1;
 // their card highlight on first tap; mine on replay
 $('k2').style.outline=(t>1.55&&t<2.4)?'6px solid {RED}':'none';
 $('k1').style.outline=(t>REPLAY+1.15&&t<END)?'6px solid {GREEN}':'none';
 // 'why' phase: dim theirs vs mine highlight problems
 const why=t>2.4&&t<STEPS[0];
 ['noph','hbad'].forEach(id=>$(id).style.boxShadow='none');
 // fix 1 photos
 [['pa',0],['pb',.12],['pc',.24]].forEach(([id,d])=>{{const k=BK((t-STEPS[0]-.5-d)/.45);const el=$(id);el.style.opacity=Math.min(1,Math.max(0,(t-STEPS[0]-.5-d)/.1));el.style.translate=`0 ${{(1-k)*-260}}px`;el.style.rotate=`${{(1-k)*-8}}deg`}});
 $('noph').style.opacity=t>STEPS[0]+.5?0:1;
 // fix 2 hours
 const h0=E((t-STEPS[1]-.6)/.18),h=E((t-STEPS[1]-.8)/.25);$('hbad').style.opacity=1-h0;$('hbad').style.translate=`0 ${{-30*h0}}px`;$('hgood').style.opacity=h;$('hgood').style.translate=`0 ${{30*(1-h)}}px`;
 // fix 3 reply
 {{const k=E((t-STEPS[2]-.6)/.4),el=$('rep1');el.style.opacity=k;el.style.maxHeight=(160*k)+'px';el.style.marginTop=(10*k)+'px';el.style.padding=`${{14*k}}px 18px`}}
 // order: during fixes scroll list so MY card is on top
 const sw=IO((t-2.5)/.6), back=IO((t-REPLAY)/.5);
 const h2=$('k2').offsetHeight+24, h1=$('k1').offsetHeight+24;
 const up=sw*(1-back);
 $('k2').style.translate=`0 ${{up*h1}}px`; $('k1').style.translate=`0 ${{-up*h2}}px`;
 $('k2').style.opacity=1-.55*up;
 // highlight what changed
 [['k1ph',STEPS[0]+.9],['k1hr',STEPS[1]+.9],['rep1',STEPS[2]+.9]].forEach(([id,s0])=>{{const on=t>s0&&t<s0+1.8,el=$(id);el.style.outline=on?'5px solid {GREEN}':'none';el.style.outlineOffset='6px';el.style.borderRadius='12px'}});
 // CTA
 $('cta').style.opacity=Math.min(1,Math.max(0,(t-END)/.25));
 win('c1',END+.2,99,.35,40);win('c2',END+.5,99,.35,20);pop('c3',END+.8,.45);win('c4',END+1.1,99,.3,15);win('c5',END+1.3,99,.3,10);win('c6',END+1.3,99,.3,0);
 {{const p=$('thr'),L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L*(1-E((t-END-.9)/1.2))}}
}};
</script></body></html>"""

async def main(only=None):
    out = W/"fr"; out.mkdir(exist_ok=True)
    (D/"_gp.html").write_text(html)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto((D/"_gp.html").as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(600)
        for i in (only if only is not None else range(int(FPS*SEC))):
            await pg.evaluate(f"setT({i/FPS})")
            await pg.screenshot(path=str(out/f"f{i:04d}.jpg"), type="jpeg", quality=93)
        await b.close()
if __name__ == "__main__":
    asyncio.run(main([int(round(float(x)*FPS)) for x in sys.argv[1:]] if len(sys.argv) > 1 else None))
