"""Brand Doctor Nº05 — Google Business Profile (fictional café)."""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).parent
W = pathlib.Path("/home/claude/work/bd05"); W.mkdir(parents=True, exist_ok=True)
LOGO = pathlib.Path("/home/claude/azrimstudio/img/logo.png").as_uri()
SPEED = 1.3
FPS, SEC, Y = 30, 23, 1536
RED, GOLD, INK, CREAM = "#D8432A", "#C9A84C", "#151515", "#F3E9DA"
WOOD = "background:#e8eaed"
def board(inner, extra=""):
    return f'<div class=board style="{WOOD};{extra}"><div style="position:absolute;left:90px;top:60px;width:720px;height:740px;background:#fff;border-radius:18px;box-shadow:0 20px 40px -14px rgba(0,0,0,.35);overflow:hidden;font-family:IT;color:#202124">{inner}</div></div>'
HEAD = lambda photo: f"""<div style="height:250px;{photo}"></div><div style="padding:22px 30px"><div style="font-size:40px;font-weight:600">Kanál Kávézó</div>"""
STARS = lambda r,n: f'<div style="font-size:26px;color:#5f6368;margin-top:6px"><span style="color:#202124">{r}</span> <span style="color:#fbbc04">★★★★★</span> ({n}) · Café</div>'
B1 = board(HEAD("background:#dadce0;display:flex;align-items:center;justify-content:center;color:#80868b;font-size:28px") + STARS("4.6", 12) + '<div style="margin-top:26px;font-size:24px;color:#80868b">No photos yet</div><div style="margin-top:14px;height:16px;width:70%;background:#f1f3f4;border-radius:8px"></div><div style="margin-top:10px;height:16px;width:50%;background:#f1f3f4;border-radius:8px"></div></div>')
A1 = board(HEAD("background:linear-gradient(135deg,#B9502C,#7a2f18);display:grid;grid-template-columns:2fr 1fr;gap:4px") + STARS("4.6", 12) + '<div style="margin-top:20px;display:flex;gap:10px">' + "".join(f'<div style="width:150px;height:110px;border-radius:10px;background:{c}"></div>' for c in ("#c58a3d","#4b3626","#e6d3a8","#B9502C")) + '</div><div style="margin-top:16px;font-size:24px;color:#1a73e8">+ 24 photos · inside, coffee, team</div></div>')
B2 = board(HEAD("background:linear-gradient(135deg,#B9502C,#7a2f18)") + STARS("4.6", 12) + '<div style="margin-top:24px;font-size:28px;color:#d93025">Hours might differ</div><div style="font-size:26px;color:#5f6368;margin-top:8px">Mon–Sun 8:00–20:00 · updated 2 years ago</div><div style="margin-top:20px;font-size:24px;color:#5f6368">Christmas Eve? New Year’s Day? —</div></div>')
A2 = board(HEAD("background:linear-gradient(135deg,#B9502C,#7a2f18)") + STARS("4.6", 12) + '<div style="margin-top:24px;font-size:28px;color:#188038">Open · Closes 20:00</div><div style="font-size:24px;color:#202124;margin-top:14px;line-height:1.6">24 Dec: 8:00–13:00<br>25–26 Dec: closed<br>31 Dec: 8:00–15:00</div><div style="margin-top:10px;font-size:22px;color:#5f6368">holiday hours added</div></div>')
B3 = board(HEAD("background:linear-gradient(135deg,#B9502C,#7a2f18)") + STARS("4.6", 12) + '<div style="margin-top:22px;font-size:24px;line-height:1.45"><b>Anna K.</b> ★★★★★<br>Best flat white in the district!</div><div style="margin-top:16px;font-size:24px;line-height:1.45"><b>Peter M.</b> ★★☆☆☆<br>Waited 20 minutes for a croissant.</div><div style="margin-top:14px;font-size:22px;color:#80868b">No replies from the owner</div></div>')
A3 = board(HEAD("background:linear-gradient(135deg,#B9502C,#7a2f18)") + STARS("4.6", 12) + '<div style="margin-top:22px;font-size:24px;line-height:1.45"><b>Peter M.</b> ★★☆☆☆<br>Waited 20 minutes for a croissant.</div><div style="margin-top:10px;margin-left:24px;padding:14px 18px;background:#f1f3f4;border-radius:12px;font-size:22px;line-height:1.45"><b>Response from the owner</b><br>Sorry, Peter — Saturday rush. Next croissant is on us.</div></div>')
SCENES = [  # (id, t0, t1, num, title, before, after, circle, note)
 ("a", 2.6, 9.0, "01", "Photos", B1, A1, (540, 680, 380, 140), "no photos = people scroll on"),
 ("b", 9.0, 14.6, "02", "Holiday hours", B2, A2, (384, 987, 334, 190), "“hours might differ” = they go elsewhere"),
 ("c", 14.6, 20.2, "03", "Reviews", B3, A3, (468, 979, 383, 210), "a bad review with no reply"),
]

def scene(sid, t0, t1, num, title, before, after, circ, note):
    cx, cy, rx, ry = circ
    return f'''<div class=L id=s{sid}>
 <div class=x style="top:240px;left:72px;z-index:7"><span class=pill style="background:{INK};color:{CREAM}">Fix {num} / 03</span></div>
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
 <div class=x style="top:240px;left:72px"><span class=pill style="border:2px solid {INK}">Brand Doctor · Nº 05</span></div>
 <div class=frame style="left:70px;top:520px;width:432px;height:413px;transform:rotate(-4deg)"><div style="width:900px;height:860px;transform:scale(.48);transform-origin:0 0;position:relative">{B1}</div></div>
 <div class=frame style="left:560px;top:470px;width:432px;height:413px;transform:rotate(3deg)"><div style="width:900px;height:860px;transform:scale(.48);transform-origin:0 0;position:relative">{B2}</div></div>
 <div class=frame style="left:250px;top:880px;width:558px;height:533px;transform:rotate(-1deg)"><div style="width:900px;height:860px;transform:scale(.62);transform-origin:0 0;position:relative">{B3}</div></div>
 <div class="x it" id=h1 style="top:1450px;left:72px;font-size:96px;line-height:1.06;z-index:8">Your Google profile<br>before Christmas.</div>
</div>
{''.join(scene(*s) for s in SCENES)}
<div class=L id=s5>
 <div class=meta style="top:270px;left:72px;font-size:24px">Brand Doctor — rule Nº 05</div>
 <div class="x it" id=r1 style="top:560px;left:72px;font-size:110px;line-height:.95">Before your website,</div>
 <div class="x an" id=r2 style="top:720px;left:72px;font-size:180px;line-height:.88">THEY SEE THIS.</div>
 <div class="x" id=r3 style="top:1000px;left:72px;font-size:44px;line-height:1.35;width:900px">Photos, holiday hours, replies. 20 minutes this week.</div>
 <svg class=o width=1080 height=1920><path id=hb d="M-5 {Y} L 380 {Y} L 420 {Y-22} L 455 {Y+12} L 495 {Y-140} L 545 {Y+110} L 585 {Y-45} L 620 {Y} L 1085 {Y}" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>
 <div class="x hw" id=r4 style="top:1170px;left:80px;font-size:72px;color:{RED};transform:rotate(-3deg)">comment GOOGLE — I'll check yours</div>
 <div class=x id=r5 style="top:1690px;left:72px;font-size:30px;color:#6E6A60">A Google-profilod a kirakatod. · @azrimstudio_bp</div>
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
    (D/"_bd05.html").write_text(html)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto((D/"_bd05.html").as_uri()); await pg.wait_for_timeout(800)
        for i in (only if only is not None else range(int(FPS*SEC/SPEED))):
            await pg.evaluate(f"setT({i/FPS*SPEED})")
            await pg.screenshot(path=str(out/f"f{i:04d}.jpg"), type="jpeg", quality=92)
        await b.close()
if __name__ == "__main__":
    asyncio.run(main([int(round(float(x)*FPS/SPEED)) for x in sys.argv[1:]] if len(sys.argv) > 1 else None))
