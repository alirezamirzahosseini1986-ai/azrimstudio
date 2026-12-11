"""Street Test Nº01 — 'This sign is invisible from 10 metres.' Pipacs rhythm (claim at second 0 → visual proof → fix → payoff).
A fictional Budapest café sign is shown up close, then the camera walks back to 10 m: the thin script name melts into a smudge.
Same shop, new sign: one big word, high contrast — still readable at 10 m. Three quick rules, CTA SIGN."""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).parent
W = pathlib.Path("/home/claude/work/sg"); W.mkdir(parents=True, exist_ok=True)
LOGO = pathlib.Path("/home/claude/azrimstudio/img/logo.png").as_uri()
FPS, SEC = 30, 16.0
INK, PAPER, RED, GOLD, GREEN, WALL = "#151515", "#EFEBE1", "#D7261E", "#C9A84C", "#1E7A4B", "#E4D7C3"
T1, T2, T3, T4, T5, END = 1.4, 4.6, 5.6, 7.0, 10.0, 12.6

SIGN_BAD = (f'<div style="position:absolute;inset:0;background:#EADFCB;display:flex;flex-direction:column;align-items:center;justify-content:center">'
            f'<div style="font-family:Allura;font-size:58px;line-height:1.2;color:#B9A68A">Bella Virág Kávézó &amp; Cukrászda</div>'
            f'<div style="font-family:IS;font-style:italic;font-size:22px;line-height:1.3;color:#C2B29A">since 2019 · homemade cakes · specialty coffee · brunch</div></div>')
SIGN_GOOD = (f'<div style="position:absolute;inset:0;background:{INK};display:flex;align-items:center;justify-content:space-between;padding:0 46px">'
             f'<div style="font-family:AN;font-size:118px;line-height:1.05;color:{PAPER};letter-spacing:.04em">KÁVÉ</div>'
             f'<div style="font-family:RC;font-size:24px;line-height:1.35;color:{GOLD};text-align:right">BELLA<br>CUKRÁSZDA</div></div>')

FACADE = f'''<div id=fac style="position:absolute;left:540px;top:1010px;width:0;height:0">
 <div style="position:absolute;left:-520px;top:-560px;width:1040px;height:1160px;background:{WALL}">
  {"".join(f'<div style="position:absolute;left:{60+i*250}px;top:40px;width:170px;height:150px;background:#cfc0a8"></div>' for i in range(4))}
  <div style="position:absolute;left:40px;top:260px;width:960px;height:900px;background:#24493A"></div>
  <div id=signbox style="position:absolute;left:80px;top:300px;width:880px;height:190px;perspective:900px">
    <div id=sflip style="position:absolute;inset:0;transform-style:preserve-3d">
      <div id=sbad style="position:absolute;inset:0;backface-visibility:hidden">{SIGN_BAD}</div>
      <div id=sgood style="position:absolute;inset:0;backface-visibility:hidden;transform:rotateX(180deg)">{SIGN_GOOD}</div>
    </div>
  </div>
  <div style="position:absolute;left:80px;top:540px;width:520px;height:560px;background:#9FB8B3;opacity:.85"></div>
  <div style="position:absolute;left:660px;top:540px;width:300px;height:620px;background:#183429"></div>
  <div style="position:absolute;left:920px;top:830px;width:16px;height:16px;border-radius:50%;background:{GOLD}"></div>
 </div>
</div>'''
RULES = [("1", "One word, big."), ("2", "Strong contrast."), ("3", "No fancy script.")]
rules = "".join(f'<div class="x rule" id=r{k} style="top:{620+k*200}px;left:72px"><span style="color:{GOLD};margin-right:28px">{n}</span>{t}</div>' for k, (n, t) in enumerate(RULES))

html = f"""<!doctype html><html><head><link rel=stylesheet href="v2.css"><style>
html,body{{width:1080px;height:1920px;overflow:hidden;margin:0}}
#bg{{position:absolute;inset:0;background:{PAPER}}}
.x{{position:absolute}} .lab{{font-family:RC;font-size:24px;letter-spacing:.08em;text-transform:uppercase}}
.big{{font-family:AN;text-transform:uppercase;line-height:1.06;letter-spacing:.005em;color:{INK}}}
.cap{{font-family:IT;font-weight:600;font-size:46px;line-height:1.2;color:{INK}}}
.rule{{font-family:AN;text-transform:uppercase;font-size:86px;line-height:1.1;color:{PAPER}}}
#meter{{position:absolute;left:72px;top:500px;width:936px;height:90px}}
</style></head><body>
<div id=bg></div>
<div class=lab id=tag style="top:150px;left:72px;color:{INK};z-index:30">Street test · Nº01</div>
<img src="{LOGO}" id=lgtop style="position:absolute;top:138px;right:72px;width:56px;z-index:30">
<div id=world class=x style="inset:0">{FACADE}</div>
<div id=ring class=x style="left:290px;top:690px;width:500px;height:500px;border:10px solid {RED};border-radius:50%;opacity:0"></div>
<div class="x big" id=h1 style="top:220px;left:72px;font-size:116px">This sign is<br>invisible from 10 m.</div>
<div class="x big" id=h2 style="top:220px;left:72px;font-size:116px">What does<br>it sell?</div>
<div class="x big" id=h3 style="top:220px;left:72px;font-size:116px">Same shop.<br>New sign.</div>
<div class="x big" id=h4 style="top:220px;left:72px;font-size:116px">Still readable<br><span style="color:{GREEN}">at 10 m.</span></div>
<div id=meter><div class=lab style="color:{INK}">distance</div>
 <div style="position:absolute;left:0;right:0;top:48px;height:8px;background:rgba(0,0,0,.12)"><div id=mfill style="height:8px;width:0;background:{INK}"></div></div>
 <div id=mval class="x big" style="right:0;top:-20px;font-size:64px">1 m</div></div>
<div id=pr class=x style="inset:0;background:{INK};opacity:0">
 <div class="x big" style="top:220px;left:72px;font-size:116px;color:{PAPER}">3 rules for<br>a street sign</div>
 {rules}
</div>
<div id=cta class=x style="inset:0;background:{INK};opacity:0">
 <div class="x big" id=c1 style="top:300px;left:72px;font-size:104px;color:{PAPER}">Your sign has<br>3 seconds.</div>
 <div class="x cap" id=c2 style="top:580px;left:76px;width:900px;font-weight:400;color:#d8ccb8">Send me a photo of yours. I’ll tell you the one change that makes it readable from across the street. Free.</div>
 <div class="x big" id=c3 style="top:900px;left:72px;font-size:260px;color:{GOLD}">SIGN</div>
 <div class="x cap" id=c4 style="top:1220px;left:76px;font-size:32px;font-weight:400;color:#8c877c">Írd kommentbe: SIGN — küldd el a cégtáblád fotóját.</div>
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
const T1={T1},T2={T2},T3={T3},T4={T4},T5={T5},END={END};
window.setT=t=>{{T=t;
 // distance: 1 m (close-up on sign) -> 10 m, twice
 let d=1;
 if(t<T1)d=1; else if(t<T2)d=1+9*IO((t-T1)/1.6); else if(t<T3)d=10-9*IO((t-T2)/.6); else if(t<T4)d=1; else if(t<T5)d=1+9*IO((t-T4)/1.6); else d=10;
 // close-up shows the sign big (scale 1.0 at 1 m, ~0.16 at 10 m), centred on the sign band
 const s=1.05/Math.pow(d,0.48), sy=(1-Math.min(1,(d-1)/9))*136;
 $('fac').style.transform=`translate(0px,${{sy*s}}px) scale(${{s}})`;
 $('fac').style.filter=`blur(${{Math.max(0,(d-2.5))*0.25}}px)`;
 $('mfill').style.width=(d/10*100)+'%';$('mval').textContent=Math.round(d)+' m';
 $('meter').style.opacity=(t<END-.1&&!(t>=T5+.2&&t<END))?1:0;
 // sign flip at T3
 const f=IO((t-T3-.2)/.5);$('sflip').style.transform=`rotateX(${{180*f}}deg)`;
 // headlines
 inout('h1',0,T1+1.0,.25,60);inout('h2',T1+1.2,T3-.05,.25,60);inout('h3',T3,T4+1.2,.25,60);inout('h4',T4+1.4,T5+.15,.25,60);
 if(t<.15){{$('h1').style.opacity=1;$('h1').style.translate='0 0'}}
 // red ring + shake on the smudge
 {{const k=BK((t-T1-1.6)/.35);const on=t>T1+1.6&&t<T2;$('ring').style.opacity=on?1:0;$('ring').style.scale=on?(.6+.4*k):1;
   $('ring').style.rotate=`${{on?Math.sin(t*30)*2:0}}deg`}}
 // green check: sign stays readable
 // rules panel
 $('pr').style.opacity=(t>=T5+.2&&t<END)?Math.min(1,(t-T5-.2)/.15):0;
 [0,1,2].forEach(k=>rise('r'+k,T5+.5+k*.55,.3,50));
 // CTA
 $('cta').style.opacity=Math.min(1,Math.max(0,(t-END)/.2));
 rise('c1',END+.15,.3,40);rise('c2',END+.45,.3,20);
 {{const k=BK((t-END-.75)/.4),el=$('c3');el.style.opacity=Math.min(1,Math.max(0,(t-END-.75)/.08));el.style.scale=.6+.4*k}}
 rise('c4',END+1.0,.3,15);rise('c5',END+1.2,.3,10);rise('c6',END+1.2,.3,0);
 {{const p=$('thr'),L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L*(1-E((t-END-.8)/1.0))}}
 $('lgtop').style.opacity=t<T5+.2?1:0;$('tag').style.color=t>=T5+.2?'{PAPER}':'{INK}';
}};
</script></body></html>"""

async def main(only=None):
    out = W/"fr"; out.mkdir(exist_ok=True)
    (D/"_sg.html").write_text(html)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto((D/"_sg.html").as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(600)
        for i in (only if only is not None else range(int(FPS*SEC))):
            await pg.evaluate(f"setT({i/FPS})")
            await pg.screenshot(path=str(out/f"f{i:04d}.jpg"), type="jpeg", quality=90)
        await b.close()
if __name__ == "__main__":
    asyncio.run(main([int(round(float(x)*FPS)) for x in sys.argv[1:]] if len(sys.argv) > 1 else None))
