"""Brand Doctor Nº03 — 3 Christmas market signs (fictional stalls). Reel 23s 1080x1920 → /home/claude/work/bd03/fr/"""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).parent
W = pathlib.Path("/home/claude/work/bd03"); W.mkdir(parents=True, exist_ok=True)
LOGO = pathlib.Path("/home/claude/azrimstudio/img/logo.png").as_uri()
SPEED = 1.3
FPS, SEC, Y = 30, 23, 1536
RED, GOLD, INK, CREAM = "#D8432A", "#C9A84C", "#151515", "#F3E9DA"
WOOD = "background:linear-gradient(90deg,rgba(0,0,0,.08) 0 2px,transparent 2px 120px),repeating-linear-gradient(0deg,#7a5534 0 46px,#6d4a2d 46px 48px)"

def board(inner, extra=""):
    return f'<div class=board style="{WOOD};{extra}">{inner}</div>'

# --- befores (deliberately weak, fictional) ---
tops = ["sour cream","cheese","garlic","onion","ham","bacon","sausage","egg","Nutella","jam","sugar","cinnamon","mushroom","pickles"]
B1 = board(f'''<div style="font-family:IT;font-weight:700;font-size:44px;color:#f4e3c3;padding:30px 34px 0">LÁNGOS / LANGOS / Hungarian fried bread with toppings</div>
<div style="columns:2;padding:16px 34px;font-family:IT;font-size:25px;line-height:1.5;color:#f4e3c3">{''.join(f'<div>+ {t} ........ {300+i*50} Ft</div>' for i,t in enumerate(tops))}</div>''')
B2 = board('''<div style="padding:120px 40px;text-align:center;font-family:IS;font-style:italic;font-size:120px;color:#5a3a22;line-height:1">Forralt bor</div>
<div style="text-align:center;font-family:IT;font-size:30px;color:#5e3e26">mulled wine · punch · tea</div>''')
B3 = board('''<div style="padding:140px 40px 0;text-align:center;font-family:AN;font-size:130px;color:#f4e3c3;line-height:1">CHIMNEY CAKE</div>
<div style="text-align:center;font-family:IT;font-size:28px;color:#e8d4b0;margin-top:20px">best in town!!</div>''')
# --- afters ---
A1 = f'''<div class=board style="background:{CREAM};color:{INK}">
<div class=an style="position:absolute;top:60px;left:50px;font-size:190px;line-height:.9">LÁNGOS</div>
<div class=it style="position:absolute;top:260px;left:54px;font-size:52px">top 3:</div>
<div style="position:absolute;top:340px;left:54px;font-size:46px;line-height:1.5">sour cream &amp; cheese<br>garlic &amp; cheese<br>Nutella</div>
<div style="position:absolute;bottom:50px;left:54px;font-family:RC;font-size:30px;letter-spacing:.06em;color:{RED}">FROM 1 800 FT · ALL TOPPINGS INSIDE</div></div>'''
A2 = f'''<div class=board style="background:#7c1d1d;color:{CREAM}">
<svg style="position:absolute;top:70px;left:50%;margin-left:-70px" width=140 height=150 viewBox="0 0 100 110"><path d="M20 20 L80 20 L72 92 L28 92 Z" fill="{CREAM}"/><path d="M80 34 C 98 34, 98 62, 76 62" stroke="{CREAM}" stroke-width=7 fill="none"/><path d="M40 12 C 34 4, 46 -2, 40 -10 M58 12 C 52 4, 64 -2, 58 -10" stroke="{GOLD}" stroke-width=4 fill="none" stroke-linecap="round"/></svg>
<div class=an style="position:absolute;top:250px;left:0;right:0;text-align:center;font-size:170px;line-height:.9">FORRALT BOR</div>
<div class=it style="position:absolute;top:440px;left:0;right:0;text-align:center;font-size:56px">mulled wine</div>
<div style="position:absolute;bottom:50px;left:0;right:0;text-align:center;font-family:RC;font-size:30px;letter-spacing:.06em;color:{GOLD}">0.2 L · RED OR WHITE</div></div>'''
A3 = f'''<div class=board style="background:{INK};color:{CREAM}">
<div class=an style="position:absolute;top:80px;left:0;right:0;text-align:center;font-size:150px;line-height:.9">KÜRTŐSKALÁCS</div>
<div class=it style="position:absolute;top:240px;left:0;right:0;text-align:center;font-size:62px;color:{GOLD}">chimney cake</div>
<div style="position:absolute;top:360px;left:0;right:0;display:flex;justify-content:center;gap:34px">{''.join(f'<div style="text-align:center"><div style="width:86px;height:86px;border-radius:50%;background:{c};margin:0 auto"></div><div style="font-size:28px;margin-top:10px">{n}</div></div>' for c,n in [("#c58a3d","cinnamon"),("#e6d3a8","vanilla"),("#4a2c1a","cocoa"),("#b9b39a","walnut")])}</div>
<div style="position:absolute;bottom:50px;left:0;right:0;text-align:center;font-family:RC;font-size:28px;letter-spacing:.06em;color:{GOLD}">BAKED HERE · WARM</div></div>'''

SCENES = [  # (id, t0, t1, num, title, before, after, circle, note)
 ("a", 2.6, 9.0, "01", "The lángos board", B1, A1, (540, 700, 440, 130), "14 toppings, read from 5 m: zero"),
 ("b", 9.0, 14.6, "02", "The mulled wine sign", B2, A2, (540, 690, 430, 130), "brown on brown = invisible at night"),
 ("c", 14.6, 20.2, "03", "The chimney cake stall", B3, A3, (540, 700, 450, 120), "tourists read English, locals don't stop"),
]

def scene(sid, t0, t1, num, title, before, after, circ, note):
    cx, cy, rx, ry = circ
    return f'''<div class=L id=s{sid}>
 <div class=x style="top:240px;left:72px;z-index:7"><span class=pill style="background:{INK};color:{CREAM}">Sign {num} / 03</span></div>
 <div class="x it" style="top:320px;left:72px;font-size:84px;z-index:7">{title}</div>
 <div class=frame id=bf{sid}>{before}</div>
 <div class=frame id=af{sid} style="clip-path:inset(0 100% 0 0)">{after}</div>
 <svg class=o width=1080 height=1920><ellipse id=c{sid} cx={cx} cy={cy} rx={rx} ry={ry} fill="none" stroke="{RED}" stroke-width="9" transform="rotate(-3 {cx} {cy})"/>
  <path id=u{sid} d="M-5 {Y} L 130 {Y} C 150 {Y}, 150 1420, 170 1420 L 910 1420 C 930 1420, 930 {Y}, 950 {Y} L 1085 {Y}" stroke="{GOLD}" stroke-width="7" fill="none" stroke-linecap="round"/></svg>
 <div class="x hw" id=n{sid} style="top:1460px;left:90px;width:900px;font-size:58px;color:{RED};transform:rotate(-2deg);z-index:8">{note}</div>
 <div class="x" id=lb{sid} style="top:1620px;left:72px;z-index:8"><span class=pill id=lbt{sid} style="background:{RED};color:#fff">Before</span></div>
</div>'''

html = f"""<!doctype html><html><head><link rel=stylesheet href="v2.css"><style>
html,body{{width:1080px;height:1920px;overflow:hidden}}
.x{{position:absolute}} .L{{position:absolute;inset:0;opacity:0}}
#base{{position:absolute;inset:0;background:var(--paper)}}
.pill{{display:inline-block;font-family:RC;font-size:24px;text-transform:uppercase;letter-spacing:.08em;border-radius:999px;padding:10px 24px}}
.frame{{position:absolute;left:90px;top:500px;width:900px;height:860px;box-shadow:0 30px 60px -20px rgba(0,0,0,.5);overflow:hidden}}
.board{{position:absolute;inset:0;font-family:IT}}
svg.o{{position:absolute;inset:0;z-index:6;pointer-events:none}}
</style></head><body><div id=base></div>
<div class=L id=s1>
 <div class=x style="top:240px;left:72px"><span class=pill style="border:2px solid {INK}">Brand Doctor · Nº 03</span></div>
 <div class=frame style="left:70px;top:520px;width:430px;height:420px;transform:rotate(-4deg)">{B1}</div>
 <div class=frame style="left:560px;top:470px;width:440px;height:420px;transform:rotate(3deg)">{B2}</div>
 <div class=frame style="left:250px;top:880px;width:560px;height:440px;transform:rotate(-1deg)">{B3}</div>
 <div class="x it" id=h1 style="top:1400px;left:72px;font-size:96px;line-height:.95;z-index:8">I fixed 3 Christmas<br>market signs.</div>
</div>
{''.join(scene(*s) for s in SCENES)}
<div class=L id=s5>
 <div class=meta style="top:270px;left:72px;font-size:24px">Brand Doctor — rule Nº 03</div>
 <div class="x it" id=r1 style="top:560px;left:72px;font-size:120px;line-height:.95">A market sign gets</div>
 <div class="x an" id=r2 style="top:720px;left:72px;font-size:230px;line-height:.88">2 SECONDS.</div>
 <div class="x" id=r3 style="top:1000px;left:72px;font-size:44px;line-height:1.35;width:900px">One big word. Three choices. A price. Design for 5 metres, not 50 cm.</div>
 <svg class=o width=1080 height=1920><path id=hb d="M-5 {Y} L 380 {Y} L 420 {Y-22} L 455 {Y+12} L 495 {Y-140} L 545 {Y+110} L 585 {Y-45} L 620 {Y} L 1085 {Y}" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>
 <div class="x hw" id=r4 style="top:1170px;left:80px;font-size:72px;color:{RED};transform:rotate(-3deg)">send this to a stall owner ↗</div>
 <div class=x id=r5 style="top:1600px;left:72px;font-size:30px;color:#6E6A60">Egy vásári tábla 2 másodpercet kap. · @azrimstudio_bp</div>
 <img class="logo x" id=lg src="{LOGO}" style="top:1680px;right:72px;width:56px">
</div>
<script>
const $=id=>document.getElementById(id);
const E=t=>t<=0?0:t>=1?1:1-Math.pow(1-t,3);
let T=0;
const vis=(id,a,b,f=.18)=>{{let o=0;if(T>=a&&T<b)o=Math.min(1,(T-a)/f,(b-T)/f);$(id).style.opacity=Math.max(0,o)}};
function rise(id,s,d=.45,dy=50){{const k=E((T-s)/d),el=$(id);el.style.opacity=k;el.style.translate=`0 ${{dy*(1-k)}}px`}}
function draw(id,s,d){{const p=$(id),L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L*(1-E((T-s)/d))}}
const SC={[[s[0], s[1], s[2]] for s in SCENES]};
window.setT=t=>{{T=t;
 vis('s1',-1,2.6,.12);rise('h1',.2,.4,40);
 for(const [id,a,b] of SC){{vis('s'+id,a,b);
  draw('c'+id,a+.5,.4); {{const k=E((t-(a+.9))/.3);$('n'+id).style.opacity=t<a+3.2?k:Math.max(0,1-(t-(a+3.2))/.2)}}
  const w=E((t-(a+3.2))/.8); $('af'+id).style.clipPath=`inset(0 ${{100-100*w}}% 0 0)`;
  $('c'+id).style.opacity=t<a+3.2?1:Math.max(0,1-(t-(a+3.2))/.3);
  draw('u'+id,a+3.6,1.1);
  const after=t>a+3.6; $('lbt'+id).textContent=after?'After':'Before'; $('lbt'+id).style.background=after?'{GOLD}':'{RED}'; $('lbt'+id).style.color=after?'{INK}':'#fff';
 }}
 vis('s5',20.2,99,.2);rise('r1',20.3,.4,40);rise('r2',20.55,.4,40);rise('r3',20.9,.4,20);draw('hb',20.6,1.0);
 {{const k=E((t-21.4)/.7);$('r4').style.clipPath=`inset(-30px ${{100-100*k}}% -30px 0)`}}rise('r5',21.6,.4,20);rise('lg',21.6,.4,0);
}}
</script></body></html>"""

async def main(only=None):
    out = W/"fr"; out.mkdir(exist_ok=True)
    (D/"_bd03.html").write_text(html)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto((D/"_bd03.html").as_uri()); await pg.wait_for_timeout(800)
        for i in (only if only is not None else range(int(FPS*SEC/SPEED))):
            await pg.evaluate(f"setT({i/FPS*SPEED})")
            await pg.screenshot(path=str(out/f"f{i:04d}.jpg"), type="jpeg", quality=92)
        await b.close()
if __name__ == "__main__":
    asyncio.run(main([int(round(float(x)*FPS/SPEED)) for x in sys.argv[1:]] if len(sys.argv) > 1 else None))
