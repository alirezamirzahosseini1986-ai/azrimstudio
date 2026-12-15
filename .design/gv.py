"""Gift Test Nº04 — 'Nobody gifts a receipt.' Pipacs rhythm.
A fictional massage studio's gift voucher looks like a till receipt → stamp RECEIPT.
Same studio, same price: an envelope opens and a real gift card slides out ('Egy óra csend.'). 3 rules, CTA GIFT."""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).parent
W = pathlib.Path("/home/claude/work/gv"); W.mkdir(parents=True, exist_ok=True)
LOGO = pathlib.Path("/home/claude/azrimstudio/img/logo.png").as_uri()
FPS, SEC = 30, 16.0
INK, PAPER, RED, GOLD, GREEN = "#151515", "#EFEBE1", "#D7261E", "#C9A84C", "#1E7A4B"
LAV, KR = "#4E3F7A", "#D8C39E"
T1, T2, T3, T4, END = 1.5, 3.7, 3.9, 9.9, 12.6

RULES = [("1", "Name the moment."), ("2", "Hide the price."), ("3", "Pack it.")]
rules = "".join(f'<div class="x rule" id=r{k} style="top:{620+k*200}px;left:72px"><span style="color:{GOLD};margin-right:28px">{n}</span>{t}</div>' for k, (n, t) in enumerate(RULES))
rl = lambda a, b: f'<div style="display:flex;justify-content:space-between"><span>{a}</span><span>{b}</span></div>'
receipt = (f'<div style="font-family:\'DejaVu Sans Mono\',monospace;font-size:28px;line-height:1.5;color:#3a3a3a">'
           f'<div style="text-align:center;font-size:30px">LEVENDULA KFT.</div>'
           f'<div style="text-align:center">1061 Budapest</div><div style="border-top:3px dashed #999;margin:18px 0"></div>'
           f'<div style="text-align:center;font-size:34px;font-weight:bold">AJANDEKUTALVANY</div>'
           f'<div style="border-top:3px dashed #999;margin:18px 0"></div>'
           + rl("Ertek:", "10 000 Ft") + rl("Ervenyes:", "2027.06.30") + rl("Sorszam:", "000231") +
           f'<div style="border-top:3px dashed #999;margin:18px 0"></div>'
           f'<div style="height:90px;background:repeating-linear-gradient(90deg,#333 0 4px,#fff 4px 7px,#333 7px 9px,#fff 9px 14px)"></div>'
           f'<div style="text-align:center;margin-top:14px">Koszonjuk!</div></div>')

html = f"""<!doctype html><html><head><link rel=stylesheet href="v2.css"><link rel=stylesheet href="v3fonts.css"><style>
html,body{{width:1080px;height:1920px;overflow:hidden;margin:0}}
#bg{{position:absolute;inset:0;background:{PAPER}}}
.x{{position:absolute}} .lab{{font-family:RC;font-size:24px;letter-spacing:.08em;text-transform:uppercase}}
.big{{font-family:AN;text-transform:uppercase;line-height:1.06;letter-spacing:.005em;color:{INK}}}
.cap{{font-family:IT;font-weight:600;font-size:46px;line-height:1.2;color:{INK}}}
.rule{{font-family:AN;text-transform:uppercase;font-size:86px;line-height:1.1;color:{PAPER}}}
#rc{{position:absolute;left:250px;top:640px;width:580px;padding:44px 50px 60px;box-sizing:border-box;background:#fbfbf8;box-shadow:0 24px 50px rgba(0,0,0,.14);
     clip-path:polygon(0 0,100% 0,100% 97%,95% 100%,90% 97%,85% 100%,80% 97%,75% 100%,70% 97%,65% 100%,60% 97%,55% 100%,50% 97%,45% 100%,40% 97%,35% 100%,30% 97%,25% 100%,20% 97%,15% 100%,10% 97%,5% 100%,0 97%)}}
#env{{position:absolute;left:160px;top:1060px;width:760px;height:500px}}
.eb{{position:absolute;inset:0;background:#C9B189}}
.ef{{position:absolute;inset:0;background:{KR};clip-path:polygon(0 0,50% 52%,100% 0,100% 100%,0 100%)}}
#flap{{position:absolute;left:0;top:0;width:760px;height:300px;background:#CDB58E;clip-path:polygon(0 0,100% 0,50% 100%);transform-origin:50% 0}}
#card{{position:absolute;left:190px;top:1100px;width:700px;height:440px;background:{LAV};box-shadow:0 20px 40px rgba(0,0,0,.25)}}
</style></head><body>
<div id=bg></div>
<div class=lab id=tag style="top:150px;left:72px;color:{INK};z-index:30">Gift test · Nº04</div>
<img src="{LOGO}" id=lgtop style="position:absolute;top:138px;right:72px;width:56px;z-index:30">
<div id=rc>{receipt}</div>
<div id=stamp class="x big" data-qa="overlap" style="left:430px;top:1060px;font-size:110px;color:{RED};border:10px solid {RED};padding:4px 24px;rotate:-12deg;z-index:26;opacity:0">RECEIPT</div>
<div id=envw class=x style="inset:0">
 <div id=env><div class=eb></div></div>
 <div id=card data-qa="overlap">
  <div style="position:absolute;inset:22px;border:3px solid {GOLD}"></div>
  <div class=lab style="position:absolute;left:62px;top:62px;color:#d9cfee;font-size:20px">Ajándék · a gift for you</div>
  <div style="position:absolute;left:58px;top:124px;font-family:FR;font-style:italic;font-weight:500;font-size:76px;line-height:1.05;color:#F4EEDF">Egy óra<br>csend.</div>
  <div style="position:absolute;left:62px;top:300px;font-family:IT;font-size:26px;line-height:1.3;color:#d9cfee">60-minute lavender massage</div>
  <div style="position:absolute;right:56px;top:56px;width:96px;height:96px;border-radius:50%;background:{GOLD};display:flex;align-items:center;justify-content:center;font-family:FR;font-style:italic;font-weight:600;font-size:54px;color:{LAV}">L</div>
  <div class=lab style="position:absolute;right:62px;bottom:62px;color:#d9cfee;font-size:18px">Levendula · Budapest</div>
 </div>
 <div id=envf style="position:absolute;left:160px;top:1060px;width:760px;height:500px"><div class=ef></div>
  <div style="position:absolute;left:0;right:0;bottom:56px;text-align:center;font-family:FR;font-style:italic;font-size:40px;line-height:1.2;color:#6d5a3a">for you</div></div>
 <div id=flapw style="position:absolute;left:160px;top:1060px;width:760px;height:300px;perspective:1200px"><div id=flap></div></div>
</div>
<div class="x big" id=h1 style="top:220px;left:72px;font-size:120px">Nobody gifts<br>a receipt.</div>
<div class="x big" id=h2 style="top:220px;left:72px;font-size:112px">So why is your<br>voucher <span style="color:{RED}">one?</span></div>
<div class="x big" id=h3 style="top:220px;left:72px;font-size:112px">Same studio.<br>Same price.</div>
<div class="x big" id=h4 style="top:220px;left:72px;font-size:120px">Now it’s<br><span style="color:{GREEN}">a gift.</span></div>
<div id=pr class=x style="inset:0;background:{INK};opacity:0;z-index:40">
 <div class="x big" style="top:220px;left:72px;font-size:116px;color:{PAPER}">3 rules for a<br>gift voucher</div>
 {rules}
</div>
<div id=cta class=x style="inset:0;background:{INK};opacity:0;z-index:41">
 <div class="x big" id=c1 style="top:300px;left:72px;font-size:104px;color:{PAPER}">December is<br>voucher season.</div>
 <div class="x cap" id=c2 style="top:580px;left:76px;width:900px;font-weight:400;color:#d8ccb8">Send me a photo of yours. I’ll show you the one change that makes it feel like a gift. Free.</div>
 <div class="x big" id=c3 style="top:900px;left:72px;font-size:260px;color:{GOLD}">GIFT</div>
 <div class="x cap" id=c4 style="top:1220px;left:76px;font-size:32px;font-weight:400;color:#8c877c">Írd kommentbe: GIFT — küldd el az utalványod fotóját.</div>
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
function inout(id,a,b,d=.25,dy=60){{const k=E((T-a)/d),q=E((T-b)/.18),el=$(id);el.style.opacity=Math.max(0,k-q);el.style.translate=`0 ${{dy*(1-k)-24*q}}px`}}
function rise(id,s,d=.3,dy=40){{const k=E((T-s)/d),el=$(id);el.style.opacity=k;el.style.translate=`0 ${{dy*(1-k)}}px`}}
const T1={T1},T2={T2},T3={T3},T4={T4},END={END};
window.setT=t=>{{T=t;
 // receipt: prints in (0-0.6), wobbles, then crumples away at T2
 {{const pin=E(t/.5),out=IO((t-T2)/.45);const rc=$('rc');
   rc.style.clipPath=rc.style.clipPath; rc.style.opacity=t<T2+.45?1:0;
   rc.style.transform=`translateY(${{-120*(1-pin)}}px) scale(${{1-.75*out}}) rotate(${{Math.sin(t*3)*1.2*(1-out)+(-40*out)}}deg) translate(${{-700*out}}px,${{300*out}}px)`}}
 {{const k=BK((t-2.55)/.3),on=t>2.55&&t<T2;$('stamp').style.opacity=on?1:0;$('stamp').style.scale=on?(1.6-.6*k):1}}
 // envelope arrives T3, flap opens, card slides out, envelope drops
 const ein=E((t-T3)/.5), fo=IO((t-T3-.6)/.5), cs=IO((t-T3-1.2)/.7), ed=IO((t-T3-2.1)/.6), cz=BK((t-T3-2.3)/.5);
 $('envw').style.opacity=t>=T3?1:0;
 const ey=900*(1-ein)+1500*ed;
 ['env','envf','flapw'].forEach(id=>$(id).style.translate=`0 ${{ey}}px`);
 $('flap').style.transform=`rotateX(${{180*fo}}deg)`;
 $('flapw').style.zIndex=fo>.5?0:5; $('card').style.zIndex=1; $('envf').style.zIndex=2; $('env').style.zIndex=0;
 // card: inside envelope -> slides up out -> settles centre & scales
 const cy=ey + (-470*cs) + (ed*(-ey+ (300)))*(1);
 $('card').style.translate=`0 ${{t<T3?2000:(ey-470*cs)*(1-ed) + (-200)*ed}}px`;
 $('card').style.scale=1+.2*Math.max(0,cz);
 $('card').style.zIndex=ed>0?6:1;
 // headlines
 inout('h1',0,T1+.9,.25,60);inout('h2',T1+1.05,T2,.25,60);inout('h3',T3,T3+2.0,.25,60);inout('h4',T3+2.15,T4-.1,.25,60);
 if(t<.15){{$('h1').style.opacity=1;$('h1').style.translate='0 0'}}
 $('pr').style.opacity=(t>=T4&&t<END)?Math.min(1,(t-T4)/.15):0;
 [0,1,2].forEach(k=>rise('r'+k,T4+.35+k*.55,.3,50));
 $('cta').style.opacity=Math.min(1,Math.max(0,(t-END)/.2));
 rise('c1',END+.15,.3,40);rise('c2',END+.45,.3,20);
 {{const k=BK((t-END-.75)/.4),el=$('c3');el.style.opacity=Math.min(1,Math.max(0,(t-END-.75)/.08));el.style.scale=.6+.4*k}}
 rise('c4',END+1.0,.3,15);rise('c5',END+1.2,.3,10);rise('c6',END+1.2,.3,0);
 {{const p=$('thr'),L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L*(1-E((t-END-.8)/1.0))}}
}};
</script></body></html>"""

async def main(only=None):
    out = W/"fr"; out.mkdir(exist_ok=True)
    (D/"_gv.html").write_text(html)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto((D/"_gv.html").as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(600)
        for i in (only if only is not None else range(int(FPS*SEC))):
            await pg.evaluate(f"setT({i/FPS})")
            await pg.screenshot(path=str(out/f"f{i:04d}.jpg"), type="jpeg", quality=90)
        await b.close()
if __name__ == "__main__":
    asyncio.run(main([int(round(float(x)*FPS)) for x in sys.argv[1:]] if len(sys.argv) > 1 else None))
