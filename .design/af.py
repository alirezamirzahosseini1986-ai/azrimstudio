"""Logo Stories Nº05 — 'ADVENT' Christmas-tree stand (fictional). Pipacs-style: claim in second 0, morph proves it.
Idea: the A of ADVENT is already a Christmas tree (apex = star, crossbar = garland, counter = branches).
Published on the 3rd Sunday of Advent (13 Dec): three letters light up like the three candles of the wreath.
Custom heavy geometric caps from one 24-unit stroke, deep pine green + red + gold."""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).parent
W = pathlib.Path("/home/claude/work/af"); W.mkdir(parents=True, exist_ok=True)
LOGO = pathlib.Path("/home/claude/azrimstudio/img/logo.png").as_uri()
FPS, SEC = 30, 19.0
PINE, INK, PAPER, RED, GOLD, KRAFT, FLAME = "#1F4D3A", "#151515", "#EFEBE1", "#C8352B", "#D4A63A", "#C59A6A", "#F26A1B"
S, G = 24, 20
LET = {
 "A": (110, "M2 0 L55 -104 L108 0"),
 "D": (92,  "M14 0 L14 -110 M2 -98 L46 -98 C 96 -98, 96 -12, 46 -12 L2 -12"),
 "V": (104, "M2 -110 L52 -4 L102 -110"),
 "E": (80,  "M80 -98 L14 -98 L14 -12 L80 -12 M14 -55 L70 -55"),
 "N": (92,  "M12 0 L12 -110 M10 -106 L82 -4 M80 0 L80 -110"),
 "T": (96,  "M0 -98 L96 -98 M48 -98 L48 0"),
}
def word(txt, pre, col=PINE):
    out, x, pos = [], 0, []
    for i, ch in enumerate(txt):
        w, d = LET[ch]
        out.append(f'<g id="{pre}{i}" transform="translate({x},0)"><path clip-path="url(#cl)" d="{d}" stroke="{col}" stroke-width="{S}" fill="none" stroke-linejoin="miter" stroke-miterlimit="10"/></g>')
        pos.append(x); x += w + G
    return "".join(out), x - G, pos
WW, WWID, POS = word("ADVENT", "w")
def tree_parts(pre, col=PINE):
    # extra layers on top of the A (x 0..110): tiers, garland, star, trunk  (opacity/scale driven by JS)
    return (f'<g id="{pre}tiers">'
            f'<polygon points="55,-104 108,0 2,0" fill="{col}"/></g>'
            f'<path id="{pre}gar" d="M30 -40 Q 55 -26 80 -40" stroke="{GOLD}" stroke-width="8" fill="none" stroke-linecap="round"/>'
            f'<path id="{pre}gar2" d="M22 -18 Q 55 -2 88 -18" stroke="{RED}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<polygon id="{pre}star" points="55,-132 60,-118 75,-118 63,-109 67,-95 55,-103 43,-95 47,-109 35,-118 50,-118" fill="{GOLD}"/>'
            f'<rect id="{pre}trunk" x="47" y="0" width="16" height="18" fill="#6B4A2B"/>'
            f'<circle id="{pre}b1" cx="40" cy="-30" r="5" fill="{RED}"/><circle id="{pre}b2" cx="70" cy="-58" r="5" fill="{RED}"/><circle id="{pre}b3" cx="62" cy="-24" r="5" fill="{GOLD}"/>')
OFF = -WWID/2
U = 1.38
CX, BY = 540, 1080
AX = CX + (OFF + 55)*U; AY = BY + (-55)*U     # zoom target: centre of the A
def flame(cx, cy, s=1, fid=""):
    return f'<path {fid} d="M{cx} {cy} c 7 -8 9 -16 0 -30 c -9 14 -7 22 0 30 z" transform="translate({cx*(1-s):.1f},{cy*(1-s):.1f}) scale({s})" fill="url(#fg)"/>'
def final_logo(w_px, col=PINE, letter=None):
    ww, wid, pos = word("ADVENT", "x", letter or col)
    ww = ww.replace(' id="x', ' data-x="')
    tp = tree_parts("y", letter or col).replace(' id="y', ' data-y="')
    vb_w = wid + 40
    return (f'<svg width="{w_px}" height="{w_px*190/vb_w:.0f}" viewBox="-20 -150 {vb_w} 190"><defs><clipPath id=cl clipPathUnits="userSpaceOnUse"><rect x="-40" y="-110" width="220" height="110"/></clipPath>'
            f'<radialGradient id=fg cx=".5" cy=".75" r=".7"><stop offset="0" stop-color="#FFE7A3"/><stop offset=".5" stop-color="{GOLD}"/><stop offset="1" stop-color="{FLAME}"/></radialGradient></defs>'
            f'{ww}<g>{tp}</g></svg>')
def mark(size, col=PINE, bg=None):
    w, d = LET["A"]
    tp = tree_parts("z", col).replace(' id="z', ' data-z="')
    return (f'<svg width="{size}" height="{size}" viewBox="-15 -145 140 170"><defs><clipPath id=cl clipPathUnits="userSpaceOnUse"><rect x="-40" y="-110" width="220" height="110"/></clipPath></defs>'
            f'<path clip-path="url(#cl)" d="{d}" stroke="{col}" stroke-width="{S}" fill="none" stroke-linejoin="miter"/>{tp}</svg>')

CANDLE_LETTERS = [1, 3, 5]   # D, E, T get flames (3rd Advent Sunday)
flames = "".join(f'<g id="fl{k}" transform="translate({POS[i] + LET["ADVENT"[i]][0]/2},-122)"><path d="M0 0 c 9 -10 11 -20 0 -38 c -11 18 -9 28 0 38 z" fill="url(#fg)"/></g>' for k, i in enumerate(CANDLE_LETTERS))
Y = 1536
html = f"""<!doctype html><html><head><link rel=stylesheet href="v2.css"><style>
html,body{{width:1080px;height:1920px;overflow:hidden;margin:0}}
.x{{position:absolute}} .L{{position:absolute;inset:0;opacity:0}}
#base{{position:absolute;inset:0;background:{PAPER}}}
.lab{{position:absolute;font-family:RC;font-size:24px;letter-spacing:.08em;text-transform:uppercase}}
.big{{font-family:AN;text-transform:uppercase;line-height:1.06;letter-spacing:.005em;color:{INK}}}
.cap{{font-family:IT;font-weight:600;font-size:46px;line-height:1.2}}
.spk{{position:absolute;width:18px;height:18px;background:{GOLD};clip-path:polygon(50% 0,62% 38%,100% 50%,62% 62%,50% 100%,38% 62%,0 50%,38% 38%);opacity:0}}
</style></head><body>
<div id=base></div>
<div class=lab id=tag style="top:150px;left:72px;color:{INK};z-index:30">Logo stories · Nº05</div>
<img src="{LOGO}" id=lgtop style="position:absolute;top:138px;right:72px;width:56px;z-index:30">
<div class=L id=sw style="opacity:1">
 <div id=cam class=x style="left:0;top:0;width:1080px;height:1920px;transform-origin:{AX:.1f}px {AY:.1f}px">
  <svg class=x style="left:0;top:0;overflow:visible" width=1080 height=1920>
   <defs><clipPath id=cl clipPathUnits="userSpaceOnUse"><rect x="-40" y="-110" width="220" height="110"/></clipPath>
   <radialGradient id=fg cx=".5" cy=".75" r=".7"><stop offset="0" stop-color="#FFE7A3"/><stop offset=".5" stop-color="{GOLD}"/><stop offset="1" stop-color="{FLAME}"/></radialGradient></defs>
   <g transform="translate({CX},{BY}) scale({U})"><g transform="translate({OFF},0)">
    {WW}
    <g id=tp>{tree_parts("t")}</g>
    {flames}
    <g id=guides fill="none" stroke="{GOLD}" stroke-width="1.2" opacity="0"><path d="M-30 0 H{WWID+30} M-30 -110 H{WWID+30}" stroke-dasharray="4 5"/></g>
   </g></g>
  </svg>
 </div>
 {''.join(f'<div class=spk id=sp{i}></div>' for i in range(10))}
 <div class="x big" id=h1 style="top:240px;left:72px;font-size:124px">This A is a<br>Christmas tree.</div>
 <div class="x big" id=h2 style="top:250px;left:72px;font-size:112px">Advent.</div>
 <div class="x lab" id=h2b style="top:390px;left:76px;color:#6E6A60">a Christmas-tree stand in Budapest · fictional</div>
 <div class="x big" id=h3 style="top:250px;left:72px;font-size:112px">3rd Advent Sunday.</div>
 <div class="x lab" id=h3b style="top:390px;left:76px;color:#6E6A60">three candles lit</div>
 <div class="x cap" id=cp1 style="top:1320px;left:72px;width:936px">The name already had the logo in it.<br><span style="color:#6E6A60">Apex = star. Crossbar = garland.</span></div>
 <div class="x big" id=h4 style="top:250px;left:72px;font-size:112px">Built, not typed.</div>
 <div class="x lab" id=g1 style="top:1320px;left:76px;color:#8a7a3e">6 letters · one 24-unit stroke · no font</div>
</div>
<div class=L id=p1 style="background:{PAPER}">
 <div class="x big" id=k1 style="top:250px;left:72px;font-size:112px">The tag.</div>
 <div class=x id=tagc style="left:330px;top:620px;width:420px;height:640px;transform-origin:210px -60px">
  <svg style="position:absolute;left:0;top:-120px" width=420 height=130><path d="M210 0 C 200 60, 220 90, 210 128" stroke="{RED}" stroke-width="5" fill="none"/></svg>
  <div style="position:absolute;inset:0;background:{KRAFT};background-image:radial-gradient(rgba(0,0,0,.06) 1px,transparent 1.5px);background-size:7px 7px;clip-path:polygon(25% 0,75% 0,100% 12%,100% 100%,0 100%,0 12%);box-shadow:20px 30px 50px -20px rgba(0,0,0,.4)"></div>
  <div style="position:absolute;left:186px;top:24px;width:48px;height:48px;border-radius:50%;background:{PAPER}"></div>
  <div style="position:absolute;left:0;right:0;top:150px;display:flex;justify-content:center">{mark(260)}</div>
  <div style="position:absolute;left:0;right:0;bottom:60px;text-align:center;font-family:RC;font-size:24px;letter-spacing:.2em;color:{INK}">NORDMANN · 180 CM</div>
 </div>
</div>
<div class=L id=p2 style="background:#14231C">
 <div class="x big" id=k2 style="top:250px;left:72px;font-size:112px;color:{PAPER}">The stall.</div>
 <div class=x id=stall style="left:90px;top:700px;width:900px;height:420px;background:#5A3B22;background-image:repeating-linear-gradient(0deg,rgba(0,0,0,.18) 0 3px,transparent 3px 70px);box-shadow:0 40px 60px -30px rgba(0,0,0,.7);display:flex;align-items:center;justify-content:center">
  <div style="background:{PAPER};padding:40px 50px">{final_logo(640)}</div>
 </div>
 <div class=x id=lights style="left:60px;top:640px;width:960px;height:60px">{''.join(f'<div class=bulb style="position:absolute;left:{i*68}px;top:{18+10*((i%2))}px;width:22px;height:22px;border-radius:50%;background:#FFD98A;box-shadow:0 0 22px 8px rgba(255,200,110,.55)"></div>' for i in range(15))}</div>
</div>
<div class=L id=p3 style="background:{RED}">
 <div class="x big" id=k3 style="top:250px;left:72px;font-size:112px;color:{PAPER}">The mulled-wine cup.</div>
 <div class=x id=cup style="left:330px;top:720px;width:420px;height:560px;background:{PAPER};clip-path:polygon(0 0,100% 0,88% 100%,12% 100%);display:flex;align-items:center;justify-content:center">
  <div style="position:absolute;left:0;right:0;top:170px;height:230px;background:{PINE}"></div>
  <div style="position:relative;margin-top:-10px">{mark(220, PAPER)}</div>
 </div>
 <div class=x style="left:320px;top:700px;width:440px;height:34px;border-radius:12px;background:#e8e2d6"></div>
 {''.join(f'<div class="x st" id=st{i} style="left:{470+i*50}px;top:560px;width:16px;height:120px;border-radius:8px;background:rgba(255,255,255,.55);filter:blur(6px)"></div>' for i in range(3))}
</div>
<div class=L id=p4 style="background:{PAPER}">
 <div class="x big" id=k4 style="top:250px;left:72px;font-size:112px">Still a tree<br>at 48 px.</div>
 <div class=x id=z1 style="top:760px;left:90px;width:380px;height:380px;border-radius:50%;background:{PINE};display:flex;align-items:center;justify-content:center">{mark(270, PAPER)}</div>
 <div class=x id=z2 style="top:860px;left:560px;width:180px;height:180px;border-radius:50%;background:{PINE};display:flex;align-items:center;justify-content:center">{mark(128, PAPER)}</div>
 <div class=x id=z3 style="top:916px;left:820px;width:68px;height:68px;border-radius:50%;background:{PINE};display:flex;align-items:center;justify-content:center">{mark(52, PAPER)}</div>
</div>
<div class=L id=sf style="background:{PINE}">
 <div class=x id=fw style="top:420px;left:0;width:1080px;display:flex;justify-content:center"><div style="background:{PAPER};padding:46px 56px">{final_logo(760)}</div></div>
 <div class="x big" id=e1 style="top:1000px;left:72px;font-size:92px;color:{PAPER}">Want a logo with<br>an idea inside?</div>
 <div class="x big" id=e2 style="top:1230px;left:72px;font-size:92px;color:{GOLD}">Comment LOGO</div>
 <svg class=x style="left:0;top:0" width=1080 height=1920><path id=thr d="M-5 {Y+70} C 270 {Y+40}, 540 {Y+100}, 810 {Y+70} S 1085 {Y+70} 1085 {Y+70}" stroke="{GOLD}" stroke-width="7" fill="none" stroke-linecap="round"/></svg>
 <div class=x id=e3 style="top:1680px;left:72px;font-family:IT;font-size:30px;color:#cfd8d2">Írd kommentbe: LOGO · @azrimstudio_bp</div>
 <img src="{LOGO}" id=e4 style="position:absolute;top:1660px;right:72px;width:64px;filter:brightness(1.6)">
</div>
<script>
const $=id=>document.getElementById(id);
const E=t=>t<=0?0:t>=1?1:1-Math.pow(1-t,3);
const IO=t=>t<=0?0:t>=1?1:(t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2);
const BK=t=>{{if(t<=0)return 0;if(t>=1)return 1;const c=1.70158;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)}};
let T=0;
const vis=(id,a,b,f=.12)=>{{let o=0;if(T>=a&&T<b)o=Math.min(1,(T-a)/f,(b-T)/f);$(id).style.opacity=Math.max(0,o)}};
function rise(id,s,d=.35,dy=50){{const k=E((T-s)/d),el=$(id);el.style.opacity=k;el.style.translate=`0 ${{dy*(1-k)}}px`}}
function inout(id,a,b,d=.3,dy=50){{const k=E((T-a)/d),q=E((T-b)/.2),el=$(id);el.style.opacity=Math.max(0,k-q);el.style.translate=`0 ${{dy*(1-k)-24*q}}px`}}
function pop(id,s){{const k=BK((T-s)/.35),el=$(id);el.style.opacity=Math.min(1,Math.max(0,(T-s)/.08));el.style.scale=.5+.5*k}}
function grow(id,s,d,ox,oy){{const k=BK((T-s)/d),el=$(id);el.style.transformOrigin=`${{ox}}px ${{oy}}px`;el.style.transformBox='view-box';el.style.opacity=k>0?1:0;el.style.scale=Math.max(0,k)}}
window.setT=t=>{{T=t;
 vis('sw',-1,7.6,.12);vis('p1',7.6,9.4);vis('p2',9.4,11.2);vis('p3',11.2,13.0);vis('p4',13.0,14.9);vis('sf',14.9,99,.15);
 const dark=(t>=9.4&&t<13.0)||t>=14.9;$('tag').style.color=dark?'{PAPER}':'{INK}';$('lgtop').style.opacity=t>=14.9?0:1;
 // camera
 const z=IO((t-1.8)/1.0),punch=(t>.6&&t<1.0)?.06*Math.sin((t-.6)/.4*Math.PI):0,sc=(3.0+(1-3.0)*z)*(1+punch);
 const tx=(540-{AX:.1f})*(1-z),ty=(1000-{AY:.1f})*(1-z);$('cam').style.transform=`translate(${{tx}}px,${{ty}}px) scale(${{sc}})`;
 // A -> tree (0.55-1.5): tiers grow from apex, garlands draw, star pops, baubles, trunk
 {{const k=BK((t-.55)/.45),el=$('ttiers');el.style.transformOrigin='55px -104px';el.style.transformBox='view-box';el.style.scale=`1 ${{Math.max(0,k)}}`;el.style.opacity=k>0?1:0}}
 ['tgar','tgar2'].forEach((id,i)=>{{const p=$(id),L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L*(1-E((t-.85-i*.12)/.3))}});
 {{const k=BK((t-1.05)/.4),el=$('tstar');el.style.transformOrigin='55px -114px';el.style.transformBox='view-box';el.style.opacity=k>0?1:0;el.style.scale=Math.max(0,k);el.style.rotate=`${{(1-Math.min(1,k))*-90}}deg`}}
 ['tb1','tb2','tb3'].forEach((id,i)=>{{const k=BK((t-1.15-i*.08)/.3),el=$(id);el.style.opacity=k>0?1:0;el.style.transformBox='fill-box';el.style.transformOrigin='center';el.style.scale=Math.max(0,k)}});
 {{const k=E((t-.95)/.3),el=$('ttrunk');el.style.transformOrigin='55px 0px';el.style.transformBox='view-box';el.style.scale=`1 ${{k}}`}}
 $('w0').querySelector('path').setAttribute('stroke',t>.7?'{PINE}':'{INK}');
 // sparkles around the star
 for(let i=0;i<10;i++){{const el=$('sp'+i),st=1.1+i*.04,k=(t-st)/.8;if(k>0&&k<1&&t<1.9){{const a=i*0.63,r=120+260*k;el.style.left=(540+Math.cos(a)*r)+'px';el.style.top=(700+Math.sin(a)*r*.7)+'px';el.style.opacity=1-k}}else el.style.opacity=0}}
 // other letters fade in during pull-out
 [1,2,3,4,5].forEach((i,j)=>{{$('w'+i).style.opacity=Math.max(0,Math.min(1,(t-1.95-j*.06)/.25))}});
 // three candles light (3.6, 3.85, 4.1)
 [0,1,2].forEach(k=>{{const s=3.6+k*.25,a=BK((t-s)/.35),el=$('fl'+k);el.style.opacity=a>0?1:0;el.style.transformBox='fill-box';el.style.transformOrigin='center bottom';el.style.scale=Math.max(0,a)*(1+.07*Math.sin(t*17+k))}});
 inout('h1',.05,1.75,.3,60);inout('h2',2.6,3.35,.3,50);inout('h2b',2.75,3.35,.3,20);inout('h3',3.55,5.0,.3,50);inout('h3b',3.75,5.0,.3,20);inout('cp1',5.0,6.1,.3,20);
 inout('h4',6.1,7.5,.3,50);inout('g1',6.3,7.5,.3,20);
 $('guides').style.opacity=t>6.15&&t<7.5?Math.min(1,(t-6.15)/.25):0;
 // applications
 rise('k1',7.7);{{const k=E((t-7.6)/.6);$('tagc').style.rotate=`${{(1-k)*18*Math.cos((t-7.6)*9)+3*Math.sin(t*2)}}deg`;$('tagc').style.translate=`0 ${{(1-k)*-300}}px`}}
 rise('k2',9.5);{{const k=BK((t-9.4)/.5);$('stall').style.scale=.85+.15*k;$('stall').style.opacity=Math.min(1,(t-9.4)/.1)}}
 document.querySelectorAll('.bulb').forEach((b,i)=>b.style.opacity=(t>9.6+i*.04)?(.75+.25*Math.sin(t*6+i)):0);
 rise('k3',11.3);{{const k=BK((t-11.2)/.5);$('cup').style.translate=`0 ${{(1-k)*400}}px`}}
 for(let i=0;i<3;i++){{const el=$('st'+i),ph=((t*0.9+i*.33)%1);el.style.opacity=t>11.6?Math.sin(ph*Math.PI)*.8:0;el.style.translate=`${{Math.sin(t*3+i)*8}}px ${{-ph*80}}px`}}
 rise('k4',13.1);pop('z1',13.3);pop('z2',13.55);pop('z3',13.8);
 {{const k=BK((t-15.0)/.5);$('fw').style.opacity=Math.min(1,(t-15.0)/.15);$('fw').style.scale=.9+.1*k}}
 rise('e1',15.6,.35,40);rise('e2',16.1,.35,40);rise('e3',16.6,.3,15);rise('e4',16.6,.3,0);
 {{const p=$('thr'),L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L*(1-E((t-15.9)/1.3))}}
 if(t>16.6)$('e2').style.translate=`0 ${{4*Math.sin((t-16.6)*5)}}px`;
}};
</script></body></html>"""

async def main(only=None):
    out = W/"fr"; out.mkdir(exist_ok=True)
    (D/"_af.html").write_text(html)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto((D/"_af.html").as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(600)
        for i in (only if only is not None else range(int(FPS*SEC))):
            await pg.evaluate(f"setT({i/FPS})")
            await pg.screenshot(path=str(out/f"f{i:04d}.jpg"), type="jpeg", quality=90)
        await b.close()
if __name__ == "__main__":
    asyncio.run(main([int(round(float(x)*FPS)) for x in sys.argv[1:]] if len(sys.argv) > 1 else None))
