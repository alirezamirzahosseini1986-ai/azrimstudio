"""Brand Doctor Nº04 — 3 business cards (fictional)."""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).parent
W = pathlib.Path("/home/claude/work/bd04"); W.mkdir(parents=True, exist_ok=True)
LOGO = pathlib.Path("/home/claude/azrimstudio/img/logo.png").as_uri()
SPEED = 1.3
FPS, SEC, Y = 30, 23, 1536
RED, GOLD, INK, CREAM = "#D8432A", "#C9A84C", "#151515", "#F3E9DA"
WOOD = "background:#2a2622"
def board(inner, extra=""):
    return f'<div class=board style="{WOOD};{extra}"><div style="position:absolute;left:70px;top:190px;width:760px;height:460px;box-shadow:0 30px 50px -10px rgba(0,0,0,.7);overflow:hidden">{inner}</div></div>'
B1 = board(f"""<div style="position:absolute;inset:0;background:#fffdf5"></div>
<div style="position:absolute;left:30px;top:24px;font-family:HW;font-size:58px;color:#1565c0">Kovács</div>
<div style="position:absolute;left:250px;top:30px;font-family:AN;font-size:54px;color:#c62828">VÍZ-GÁZ-FŰTÉS!!!</div>
<svg style="position:absolute;right:30px;top:120px" width=120 height=150 viewBox="0 0 100 120"><path d="M50 5 C 20 50, 10 70, 10 85 A 40 35 0 0 0 90 85 C 90 70, 80 50, 50 5 Z" fill="#29b6f6"/><circle cx=35 cy=80 r=8 fill="#fff"/></svg>
<div style="position:absolute;left:34px;top:130px;font-family:IS;font-style:italic;font-size:30px;color:#333;line-height:1.5">Duguláselhárítás, csőtörés, kazáncsere,<br>fürdőszoba felújítás, klíma, napelem...</div>
<div style="position:absolute;left:34px;bottom:30px;font-family:IT;font-size:22px;color:#444;line-height:1.5">Tel: +36 30 111 2233 · +36 20 444 5566 · +36 1 777 8899<br>kovacs.vizgaz.futes.szerviz@freemail.hu · www.kovacs-viz-gaz-futes-szerviz.hu</div>""")
A1 = board(f"""<div style="position:absolute;inset:0;background:#0f3b5f;color:#fff"></div>
<div class=an style="position:absolute;left:44px;top:40px;font-size:96px;color:#fff;line-height:.9">KOVÁCS</div>
<div class=it style="position:absolute;left:46px;top:140px;font-size:44px;color:#9fd3ff">plumber · Budapest</div>
<div style="position:absolute;left:46px;bottom:50px;font-family:AN;font-size:64px;color:#fff">+36 30 111 2233</div>
<div style="position:absolute;right:44px;bottom:44px;width:120px;height:120px;background:repeating-conic-gradient(#0f3b5f 0 25%,#fff 0 50%) 0 0/24px 24px;border:8px solid #fff"></div>""")
B2 = board(f"""<div style="position:absolute;inset:0;background:#f8c8d4"></div>
<div style="position:absolute;left:0;right:0;top:170px;text-align:center;font-family:Allura;font-size:96px;line-height:1.2;white-space:nowrap;color:#e6b980">Lina's Hair &amp; Beauty</div>
<div style="position:absolute;left:0;right:0;bottom:60px;text-align:center;font-family:Allura;font-size:34px;color:#e6b980">by appointment · @linashairandbeautystudio_budapest</div>""")
A2 = board(f"""<div style="position:absolute;inset:0;background:#151515"></div>
<div class=an style="position:absolute;left:0;right:0;top:80px;text-align:center;font-size:150px;color:#f8c8d4;line-height:.9">LINA</div>
<div class=it style="position:absolute;left:0;right:0;top:240px;text-align:center;font-size:48px;color:#fff">hair &amp; beauty</div>
<div style="position:absolute;left:0;right:0;bottom:56px;text-align:center;font-family:RC;font-size:32px;letter-spacing:.06em;color:#f8c8d4">BOOK ON INSTAGRAM · @LINA.HAIR</div>""")
B3 = board(f"""<div style="position:absolute;inset:0;background:#fff"></div>
<div style="position:absolute;left:30px;top:24px;font-family:IT;font-weight:800;font-size:40px;color:#333">KANÁL KÁVÉZÓ — MENU</div>
<div style="position:absolute;left:30px;top:90px;columns:3;font-family:IT;font-size:19px;line-height:1.45;color:#555;width:700px">{''.join(f'<div>{n} ........ {p} Ft</div>' for n,p in [("espresso",690),("lungo",750),("cappuccino",990),("latte",1090),("flat white",1190),("chai",1190),("cocoa",990),("tea",790),("croissant",790),("cookie",590),("brownie",890),("toast",1490),("soup",1890),("salad",2290),("juice",990)])}</div>""")
A3 = board(f"""<div style="position:absolute;inset:0;background:#F3E9DA"></div>
<div class=it style="position:absolute;left:44px;top:34px;font-size:64px;color:#B9502C">kanál</div>
<div style="position:absolute;left:46px;top:120px;font-family:RC;font-size:22px;letter-spacing:.08em;color:#151515">THE 10TH COFFEE IS ON US</div>
<div style="position:absolute;left:46px;top:190px;display:grid;grid-template-columns:repeat(5,110px);gap:20px">{''.join(f'<div style="width:110px;height:110px;border-radius:50%;border:4px solid #B9502C;{"background:#B9502C" if i<3 else ""}"></div>' for i in range(10))}</div>""")
SCENES = [  # (id, t0, t1, num, title, before, after, circle, note)
 ("a", 2.6, 9.0, "01", "The plumber", B1, A1, (512, 1056, 476, 74), "3 numbers, 4 fonts, 1 water drop"),
 ("b", 9.0, 14.6, "02", "The hair salon", B2, A2, (575, 895, 448, 147), "pretty — but can you read it?"),
 ("c", 14.6, 20.2, "03", "The café", B3, A3, (484, 821, 435, 172), "a menu nobody keeps"),
]

def scene(sid, t0, t1, num, title, before, after, circ, note):
    cx, cy, rx, ry = circ
    return f'''<div class=L id=s{sid}>
 <div class=x style="top:240px;left:72px;z-index:7"><span class=pill style="background:{INK};color:{CREAM}">Card {num} / 03</span></div>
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
 <div class=x style="top:240px;left:72px"><span class=pill style="border:2px solid {INK}">Brand Doctor · Nº 04</span></div>
 <div class=frame style="left:70px;top:520px;width:432px;height:413px;transform:rotate(-4deg)"><div style="width:900px;height:860px;transform:scale(.48);transform-origin:0 0;position:relative">{B1}</div></div>
 <div class=frame style="left:560px;top:470px;width:432px;height:413px;transform:rotate(3deg)"><div style="width:900px;height:860px;transform:scale(.48);transform-origin:0 0;position:relative">{B2}</div></div>
 <div class=frame style="left:250px;top:880px;width:558px;height:533px;transform:rotate(-1deg)"><div style="width:900px;height:860px;transform:scale(.62);transform-origin:0 0;position:relative">{B3}</div></div>
 <div class="x it" id=h1 style="top:1450px;left:72px;font-size:96px;line-height:1.06;z-index:8">I fixed 3<br>business cards.</div>
</div>
{''.join(scene(*s) for s in SCENES)}
<div class=L id=s5>
 <div class=meta style="top:270px;left:72px;font-size:24px">Brand Doctor — rule Nº 04</div>
 <div class="x it" id=r1 style="top:560px;left:72px;font-size:120px;line-height:.95">A business card has</div>
 <div class="x an" id=r2 style="top:720px;left:72px;font-size:230px;line-height:.88">ONE JOB.</div>
 <div class="x" id=r3 style="top:1000px;left:72px;font-size:44px;line-height:1.35;width:900px">Get you called back. One name, one number, one reason to keep it.</div>
 <svg class=o width=1080 height=1920><path id=hb d="M-5 {Y} L 380 {Y} L 420 {Y-22} L 455 {Y+12} L 495 {Y-140} L 545 {Y+110} L 585 {Y-45} L 620 {Y} L 1085 {Y}" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>
 <div class="x hw" id=r4 style="top:1170px;left:80px;font-size:72px;color:{RED};transform:rotate(-3deg)">comment CARD — I'll check yours</div>
 <div class=x id=r5 style="top:1690px;left:72px;font-size:30px;color:#6E6A60">Egy névjegykártyának egy dolga van. · @azrimstudio_bp</div>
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
  const cut=t>=a+3.3, pk=cut?E((t-(a+3.3))/.25):0; $('af'+id).style.clipPath=cut?'none':'inset(0 100% 0 0)'; $('bf'+id).style.visibility=cut?'hidden':'visible'; $('af'+id).style.transform=`scale(${{cut?1.035-0.035*pk:1}})`;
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
    (D/"_bd04.html").write_text(html)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto((D/"_bd04.html").as_uri()); await pg.wait_for_timeout(800)
        for i in (only if only is not None else range(int(FPS*SEC/SPEED))):
            await pg.evaluate(f"setT({i/FPS*SPEED})")
            await pg.screenshot(path=str(out/f"f{i:04d}.jpg"), type="jpeg", quality=92)
        await b.close()
if __name__ == "__main__":
    asyncio.run(main([int(round(float(x)*FPS/SPEED)) for x in sys.argv[1:]] if len(sys.argv) > 1 else None))
