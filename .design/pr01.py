"""Premium Rebrand Nº01 — 'Csoki' chocolate bar (fictional) gets a Kalocsa-folk-art Mikulás wrapper. Reel 22s → /home/claude/work/pr01/fr/"""
import asyncio, pathlib, sys, math
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).parent
W = pathlib.Path("/home/claude/work/pr01"); W.mkdir(parents=True, exist_ok=True)
LOGO = pathlib.Path("/home/claude/azrimstudio/img/logo.png").as_uri()
SPEED = 1.25
FPS, SEC, Y = 30, 22, 1536
NAVY, RED, PINK, BLUE, YEL, GRN, GOLD, CREAM, INK = "#141824", "#D8332F", "#E87FA3", "#3F7FC4", "#F2C230", "#3E8E57", "#C9A84C", "#F3E9DA", "#151515"

def rosette(cx, cy, r, c1, c2, n=8):
    pet = "".join(f'<ellipse cx="{cx+r*.62*math.cos(2*math.pi*k/n):.1f}" cy="{cy+r*.62*math.sin(2*math.pi*k/n):.1f}" rx="{r*.42:.1f}" ry="{r*.22:.1f}" fill="{c1}" transform="rotate({360*k/n:.1f} {cx+r*.62*math.cos(2*math.pi*k/n):.1f} {cy+r*.62*math.sin(2*math.pi*k/n):.1f})"/>' for k in range(n))
    return pet + f'<circle cx="{cx}" cy="{cy}" r="{r*.34:.1f}" fill="{c2}"/><circle cx="{cx}" cy="{cy}" r="{r*.14:.1f}" fill="{YEL}"/>'
def tulip(x, y, s, c):
    return f'<path d="M{x} {y} C {x-s*.5} {y-s*.2}, {x-s*.55} {y-s*.8}, {x-s*.35} {y-s} L {x-s*.15} {y-s*.7} L {x} {y-s*1.05} L {x+s*.15} {y-s*.7} L {x+s*.35} {y-s} C {x+s*.55} {y-s*.8}, {x+s*.5} {y-s*.2}, {x} {y} Z" fill="{c}"/>'
def leaf(x, y, s, a):
    return f'<ellipse cx="{x}" cy="{y}" rx="{s}" ry="{s*.38:.1f}" fill="{GRN}" transform="rotate({a} {x} {y})"/>'
def tile(ox, oy):
    # one 360x360 motif tile
    return (f'<path d="M{ox+60} {oy+320} C {ox+120} {oy+240}, {ox+240} {oy+260}, {ox+300} {oy+180}" stroke="{GRN}" stroke-width="7" fill="none"/>'
            + leaf(ox+110, oy+270, 34, -30) + leaf(ox+230, oy+235, 34, 20) + leaf(ox+70, oy+130, 28, 60)
            + rosette(ox+120, oy+120, 78, RED, PINK) + rosette(ox+300, oy+300, 52, BLUE, RED, 6)
            + tulip(ox+300, oy+170, 70, PINK) + tulip(ox+40, oy+330, 46, YEL)
            + f'<circle cx="{ox+220}" cy="{oy+60}" r="14" fill="{YEL}"/><circle cx="{ox+330}" cy="{oy+70}" r="9" fill="{BLUE}"/><circle cx="{ox+30}" cy="{oy+220}" r="10" fill="{PINK}"/>')
PATTERN = "".join(tile(x, y) for y in range(-60, 2200, 360) for x in range(-60, 2000, 360))

def bar(w, h, patterned, rot=0, extra=""):
    if patterned:
        face = f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="position:absolute;inset:0"><rect width="{w}" height="{h}" fill="{NAVY}"/><g transform="scale(.45)">{PATTERN}</g></svg>'
        label = f'<div style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);background:{CREAM};padding:{h*.06:.0f}px {w*.08:.0f}px;text-align:center;box-shadow:0 6px 14px rgba(0,0,0,.3)"><div style="font-family:IS;font-style:italic;font-size:{h*.2:.0f}px;line-height:1;color:{INK}">Csoki</div><div style="font-family:RC;font-size:{h*.06:.0f}px;letter-spacing:.12em;color:{RED};margin-top:6px">MIKULÁS EDITION</div></div>'
    else:
        face = f'<div style="position:absolute;inset:0;background:linear-gradient(#b9b6b0,#9c9993)"></div>'
        label = f'<div style="position:absolute;left:{w*.08:.0f}px;top:{h*.2:.0f}px;font-family:IT;font-weight:800;font-size:{h*.22:.0f}px;color:#fff;text-shadow:3px 3px 0 #c0392b">CSOKI</div><div style="position:absolute;left:{w*.08:.0f}px;top:{h*.52:.0f}px;font-family:IT;font-size:{h*.09:.0f}px;color:#fff">milk chocolate · 100 g · NEW!</div><div style="position:absolute;right:{w*.06:.0f}px;bottom:{h*.12:.0f}px;width:{h*.32:.0f}px;height:{h*.32:.0f}px;border-radius:50%;background:#e74c3c;color:#fff;font-family:AN;font-size:{h*.08:.0f}px;display:flex;align-items:center;justify-content:center">-20%</div>'
    return f'<div style="position:absolute;width:{w}px;height:{h}px;transform:rotate({rot}deg);overflow:hidden;border-radius:6px;box-shadow:0 30px 50px -18px rgba(0,0,0,.55);{extra}">{face}{label}</div>'

BOW = f"M-5 {Y} L 420 {Y} C 470 {Y}, 470 1450, 540 1500 C 470 1420, 380 1430, 400 1480 C 410 1520, 500 1520, 540 1500 C 580 1520, 670 1520, 680 1480 C 700 1430, 610 1420, 540 1500 C 610 1450, 610 {Y}, 660 {Y} L 1085 {Y} M 540 1500 L 500 1600 M 540 1500 L 585 1605"

html = f"""<!doctype html><html><head><link rel=stylesheet href="v2.css"><style>
html,body{{width:1080px;height:1920px;overflow:hidden}}
.x{{position:absolute}} .L{{position:absolute;inset:0;opacity:0}}
#base{{position:absolute;inset:0;background:var(--paper)}}
.pill{{display:inline-block;font-family:RC;font-size:24px;text-transform:uppercase;letter-spacing:.08em;border-radius:999px;padding:10px 24px}}
svg.o{{position:absolute;inset:0;z-index:6;pointer-events:none}}
</style></head><body><div id=base></div>
<div class=L id=s1>
 <div class=x style="top:240px;left:72px"><span class=pill style="border:2px solid {INK}">Premium Rebrand · Nº 01</span></div>
 <div class="x it" id=h1 style="top:330px;left:72px;font-size:96px;line-height:.98">What if a Hungarian<br>chocolate wore Kalocsa?</div>
 <div class=x id=b0 style="left:140px;top:760px">{bar(800, 420, False, -3)}</div>
 <div class="x hw" id=h2 style="top:1290px;left:120px;font-size:58px;color:{RED};transform:rotate(-3deg)">before: looks like every shelf</div>
 <div class=meta style="top:1600px;left:72px;color:#8b867b">fictional brand — concept</div>
</div>
<div class=L id=s2 style="background:{NAVY}">
 <svg width=1080 height=1920 style="position:absolute;inset:0"><g id=pat>{PATTERN}</g>
  <rect id=mask x=0 y=0 width=1080 height=1920 fill="{NAVY}"/></svg>
 <div class=x style="top:240px;left:72px;z-index:7"><span class=pill style="background:{CREAM};color:{INK}">Kalocsa, redrawn</span></div>
 <div class="x it" id=k1 style="top:1460px;left:72px;font-size:84px;line-height:1;color:{CREAM};z-index:7;background:{NAVY};padding:10px 20px 18px">Flowers from Kalocsa,<br>a town on the Danube.</div>
</div>
<div class=L id=s3>
 <div class=x style="top:240px;left:72px"><span class=pill style="background:{INK};color:{CREAM}">Wrapped</span></div>
 <div class=x id=w1 style="left:140px;top:420px">{bar(800, 420, True, -3)}</div>
 <div class=x id=w2 style="left:120px;top:960px;width:400px;height:400px;overflow:hidden;border-radius:4px;transform:rotate(4deg);box-shadow:0 30px 50px -18px rgba(0,0,0,.55)"><svg width=400 height=400><rect width=400 height=400 fill="{NAVY}"/><g transform="scale(.5)">{PATTERN}</g><rect x=180 y=0 width=40 height=400 fill="{GOLD}"/><rect x=0 y=180 width=400 height=40 fill="{GOLD}"/></svg></div>
 <div class=meta id=w2l style="top:1390px;left:200px;color:#6e6a60">gift box</div>
 <div class=x id=w3 style="left:580px;top:940px;width:400px;height:440px;overflow:hidden;transform:rotate(-3deg);box-shadow:0 30px 50px -18px rgba(0,0,0,.55)"><svg width=400 height=440><rect width=400 height=440 fill="{CREAM}"/><g transform="scale(.35)" opacity=".95">{PATTERN.replace(NAVY, CREAM)}</g></svg></div>
 <div class=meta id=w3l style="top:1410px;left:680px;color:#6e6a60">wrapping paper</div>
</div>
<div class=L id=s4 style="background:{NAVY}">
 <div class=x id=f1 style="left:140px;top:420px">{bar(800, 420, True, 0)}</div>
 <div class="x it" id=f2 style="top:960px;left:72px;font-size:88px;line-height:1;color:{CREAM}">Same chocolate.<br>Now it’s a gift.</div>
 <div class="x" id=f3 style="top:1170px;left:72px;font-size:38px;line-height:1.4;color:#cfc9bc;width:900px">Local folk art is the most premium thing a Hungarian brand already owns.</div>
 <div class="x hw" id=f4 style="top:1330px;left:80px;font-size:66px;color:{YEL};transform:rotate(-3deg)">which brand should be next? ↓</div>
 <svg class=o width=1080 height=1920><path id=bow d="{BOW}" stroke="{GOLD}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
 <div class=x id=f5 style="top:1660px;left:72px;font-size:30px;color:#9c978b">Kalocsai minták egy magyar csokin — koncepció. · @azrimstudio_bp</div>
</div>
<script>
const $=id=>document.getElementById(id);
const E=t=>t<=0?0:t>=1?1:1-Math.pow(1-t,3);
const BK=t=>{{if(t<=0)return 0;if(t>=1)return 1;const c=1.70158;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)}};
let T=0;
const vis=(id,a,b,f=.2)=>{{let o=0;if(T>=a&&T<b)o=Math.min(1,(T-a)/f,(b-T)/f);$(id).style.opacity=Math.max(0,o)}};
function rise(id,s,d=.45,dy=50){{const k=E((T-s)/d),el=$(id);el.style.opacity=k;el.style.translate=`0 ${{dy*(1-k)}}px`}}
function pop(id,s){{const k=BK((T-s)/.5),el=$(id);el.style.opacity=Math.min(1,Math.max(0,(T-s)/.15));el.style.scale=.75+.25*k}}
function draw(id,s,d){{const p=$(id),L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L*(1-E((T-s)/d))}}
window.setT=t=>{{T=t;
 vis('s1',-1,4.2,.15);rise('h1',.1,.4,40);pop('b0',.5);rise('h2',1.6,.4,20);
 vis('s2',4.2,9.4);
 {{const k=E((t-4.4)/3.4);$('mask').setAttribute('y',1920*k);$('pat').style.transform=`scale(${{1.08-.08*k}})`;$('pat').style.transformOrigin='540px 960px'}}
 rise('k1',7.2,.5,30);
 vis('s3',9.4,15.4);pop('w1',9.6);pop('w2',11.2);rise('w2l',11.6,.3,10);pop('w3',12.4);rise('w3l',12.8,.3,10);
 vis('s4',15.4,99);pop('f1',15.5);rise('f2',16.4,.45,40);rise('f3',17.0,.45,20);
 {{const k=E((t-17.8)/.7);$('f4').style.clipPath=`inset(-30px ${{100-100*k}}% -30px 0)`}}draw('bow',17.4,1.6);rise('f5',18.6,.4,20);
}}
</script></body></html>"""

async def main(only=None):
    out = W/"fr"; out.mkdir(exist_ok=True)
    (D/"_pr01.html").write_text(html)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto((D/"_pr01.html").as_uri()); await pg.wait_for_timeout(800)
        for i in (only if only is not None else range(int(FPS*SEC/SPEED))):
            await pg.evaluate(f"setT({i/FPS*SPEED})")
            await pg.screenshot(path=str(out/f"f{i:04d}.jpg"), type="jpeg", quality=92)
        await b.close()
if __name__ == "__main__":
    asyncio.run(main([int(round(float(x)*FPS/SPEED)) for x in sys.argv[1:]] if len(sys.argv) > 1 else None))
