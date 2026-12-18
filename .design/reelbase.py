"""Shared scaffold for Azrim hook→proof→payoff reels (16 s, 1080x1920).
A piece supplies: tag, headlines (list of (id, html, size)), stage HTML, scene JS (uses T, helpers), rules, CTA texts, timings."""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).parent
LOGO = pathlib.Path("/home/claude/azrimstudio/img/logo.png").as_uri()
FPS, SEC = 30, 16.0
INK, PAPER, RED, GOLD, GREEN = "#151515", "#EFEBE1", "#D7261E", "#C9A84C", "#1E7A4B"

def build(name, tag, heads, stage, scene_js, rules, rules_title, cta_big, cta_body, cta_word, cta_hu, T4=9.9, END=12.6, css="", bg=PAPER):
    rl = "".join(f'<div class="x rule" id=r{k} style="top:{620+k*200}px;left:72px"><span style="color:{GOLD};margin-right:28px">{n+1}</span>{t}</div>' for n, t in enumerate(rules) for k in [n])
    hd = "".join(f'<div class="x big" id={i} style="top:220px;left:72px;font-size:{s}px">{h}</div>' for i, h, s in heads)
    cw = 260 if len(cta_word) <= 5 else 210
    return f"""<!doctype html><html><head><link rel=stylesheet href="v2.css"><link rel=stylesheet href="v3fonts.css"><style>
html,body{{width:1080px;height:1920px;overflow:hidden;margin:0}}
#bg{{position:absolute;inset:0;background:{bg}}}
.x{{position:absolute}} .lab{{font-family:RC;font-size:24px;letter-spacing:.08em;text-transform:uppercase}}
.big{{font-family:AN;text-transform:uppercase;line-height:1.06;letter-spacing:.005em;color:{INK}}}
.cap{{font-family:IT;font-weight:600;font-size:46px;line-height:1.2;color:{INK}}}
.rule{{font-family:AN;text-transform:uppercase;font-size:86px;line-height:1.1;color:{PAPER}}}
{css}
</style></head><body>
<div id=bg></div>
<div class=lab id=tag style="top:150px;left:72px;color:{INK};z-index:30">{tag}</div>
<img src="{LOGO}" id=lgtop style="position:absolute;top:138px;right:72px;width:56px;z-index:30">
{stage}
{hd}
<div id=pr class=x style="inset:0;background:{INK};opacity:0;z-index:40">
 <div class="x big" style="top:220px;left:72px;font-size:116px;color:{PAPER}">{rules_title}</div>
 {rl}
</div>
<div id=cta class=x style="inset:0;background:{INK};opacity:0;z-index:41">
 <div class="x big" id=c1 style="top:300px;left:72px;font-size:104px;color:{PAPER}">{cta_big}</div>
 <div class="x cap" id=c2 style="top:580px;left:76px;width:900px;font-weight:400;color:#d8ccb8">{cta_body}</div>
 <div class="x big" id=c3 style="top:900px;left:72px;font-size:{cw}px;color:{GOLD}">{cta_word}</div>
 <div class="x cap" id=c4 style="top:1220px;left:76px;font-size:32px;font-weight:400;color:#8c877c">{cta_hu}</div>
 <svg class=x style="left:0;top:0" width=1080 height=1920><path id=thr d="M-5 1536 C 270 1506, 540 1566, 810 1536 S 1085 1536 1085 1536" stroke="{GOLD}" stroke-width="7" fill="none" stroke-linecap="round"/></svg>
 <div class="x lab" id=c5 style="top:1680px;left:76px;color:#bdb6a6">Azrim Studio · @azrimstudio_bp</div>
 <img src="{LOGO}" id=c6 style="position:absolute;top:1660px;right:72px;width:64px">
</div>
<script>
const $=id=>document.getElementById(id);
const E=t=>t<=0?0:t>=1?1:1-Math.pow(1-t,3);
const IO=t=>t<=0?0:t>=1?1:(t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2);
const BK=t=>{{if(t<=0)return 0;if(t>=1)return 1;const c=1.70158;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)}};
const cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v));
let T=0;
function inout(id,a,b,d=.25,dy=60){{const k=E((T-a)/d),q=E((T-b)/.18),el=$(id);el.style.opacity=Math.max(0,k-q);el.style.translate=`0 ${{dy*(1-k)-24*q}}px`}}
function rise(id,s,d=.3,dy=40){{const k=E((T-s)/d),el=$(id);el.style.opacity=k;el.style.translate=`0 ${{dy*(1-k)}}px`}}
const T4={T4},END={END};
window.setT=t=>{{T=t;
 {scene_js}
 $('pr').style.opacity=(t>=T4&&t<END)?Math.min(1,(t-T4)/.15):0;
 [0,1,2].forEach(k=>rise('r'+k,T4+.35+k*.55,.3,50));
 $('cta').style.opacity=Math.min(1,Math.max(0,(t-END)/.2));
 rise('c1',END+.15,.3,40);rise('c2',END+.45,.3,20);
 {{const k=BK((t-END-.75)/.4),el=$('c3');el.style.opacity=Math.min(1,Math.max(0,(t-END-.75)/.08));el.style.scale=.6+.4*k}}
 rise('c4',END+1.0,.3,15);rise('c5',END+1.2,.3,10);rise('c6',END+1.2,.3,0);
 {{const p=$('thr'),L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L*(1-E((t-END-.8)/1.0))}}
}};
</script></body></html>"""

def run(name, html):
    W = pathlib.Path(f"/home/claude/work/{name}"); (W/"fr").mkdir(parents=True, exist_ok=True)
    (D/f"_{name}.html").write_text(html)
    only = [int(round(float(x)*FPS)) for x in sys.argv[1:]] if len(sys.argv) > 1 else None
    async def go():
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
            pg = await b.new_page(viewport={"width":1080,"height":1920})
            await pg.goto((D/f"_{name}.html").as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(600)
            for i in (only if only is not None else range(int(FPS*SEC))):
                await pg.evaluate(f"setT({i/FPS})")
                await pg.screenshot(path=str(W/"fr"/f"f{i:04d}.jpg"), type="jpeg", quality=90)
            await b.close()
    asyncio.run(go())
