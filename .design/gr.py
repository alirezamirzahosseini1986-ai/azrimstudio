"""Grid Test Nº03 — 'Your feed looks like 9 different shops.' Pipacs rhythm.
A fictional bakery's Instagram grid: 9 posts, 9 fonts, 11 colours. Tiles flip one by one into one system
(3 colours, 2 fonts, a checker rhythm). 3 rules, CTA GRID."""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).parent
W = pathlib.Path("/home/claude/work/gr"); W.mkdir(parents=True, exist_ok=True)
LOGO = pathlib.Path("/home/claude/azrimstudio/img/logo.png").as_uri()
FPS, SEC = 30, 16.0
INK, PAPER, RED, GOLD, GREEN = "#151515", "#EFEBE1", "#D7261E", "#C9A84C", "#1E7A4B"
CR, BR, GR = "#F1E6D3", "#8B5E3C", "#24493A"
T1, T2, T3, T4, END = 1.0, 3.4, 3.7, 9.9, 12.6
FLIP0, FLIPD = 3.9, 0.42
ORDER = [4, 0, 8, 2, 6, 1, 7, 3, 5]   # centre first, then corners, then edges

BAD = [("SALE!!!<br>-20%", "UB", 46, "#39FF14", "#111", ""),
       ("Good<br>morning", "Allura", 60, "#F7A6C8", "#7a1f4a", ""),
       ("NEW", "AB", 84, "#E10600", "#FFE600", ""),
       ("Mandula", "BM", 48, "linear-gradient(135deg,#6a2cff,#ff8a00)", "#fff", ""),
       ("Happy<br>Friday!!", "HW", 50, "#00A6A6", "#fff", ""),
       ("kovász", "SY", 50, "#CCCCCC", "#1d4fd8", ""),
       ("Open<br>6:30–18", "DS", 44, "#14213D", "#FCA311", ""),
       ("Try our<br>croissant", "BG", 42, "#FFE600", "#c2185b", ""),
       ("Thank<br>you ♥", "IS", 50, "#C9B6E4", "#3b2a5a", "font-style:italic;")]
ALM = '<svg width="150" height="150" viewBox="-75 -75 150 150"><path d="M0,-68 C46,-38 46,38 0,68 C-46,38 -46,-38 0,-68Z" fill="{f}"/><path d="M0,-50 C14,-20 14,20 0,50" stroke="{s}" stroke-width="5" fill="none" stroke-linecap="round"/></svg>'
BUN = '<svg width="150" height="150" viewBox="-75 -75 150 150"><circle r="62" fill="{f}"/><path d="M-34,-30 C-20,-10 -20,10 -34,30 M0,-44 C14,-14 14,14 0,44 M34,-30 C48,-10 48,10 34,30" stroke="{s}" stroke-width="6" fill="none" stroke-linecap="round"/></svg>'
def ty(txt, bg, fg, size=56, it=False, sub=""):
    return (bg, f'<div style="font-family:FR;font-weight:600;{"font-style:italic;" if it else ""}font-size:{size}px;line-height:1.05;color:{fg}">{txt}</div>'
            + (f'<div class=lab style="font-size:15px;color:{fg};opacity:.75;margin-top:12px">{sub}</div>' if sub else ""))
GOOD = [ty("friss.", GR, CR), (CR, ALM.format(f=BR, s=CR)), ty("06:30", BR, CR),
        (GR, BUN.format(f=CR, s=GR)), ty("Mandula", CR, BR, 54, True, "pékség · Budapest"), (GR, ALM.format(f=CR, s=GR)),
        ty("kovász", BR, CR), (CR, BUN.format(f=BR, s=CR)), ty("kifli.", GR, CR)]

TS = 262
tiles = ""
for i in range(9):
    t, f, sz, bg, fg, ex = BAD[i]; gbg, gin = GOOD[i]
    x, y = (i % 3) * (TS + 4), (i // 3) * (TS + 4)
    tiles += (f'<div class=tile id=t{i} style="left:{x}px;top:{y}px"><div class=fl id=fl{i}>'
              f'<div class=face style="background:{bg}"><div style="font-family:{f};{ex}font-size:{sz}px;line-height:1.05;color:{fg};text-align:center">{t}</div></div>'
              f'<div class="face back" style="background:{gbg}">{gin}</div></div></div>')
RULES = [("1", "Three colours. Max."), ("2", "Two fonts. Max."), ("3", "Repeat a rhythm.")]
rules = "".join(f'<div class="x rule" id=r{k} style="top:{620+k*200}px;left:72px"><span style="color:{GOLD};margin-right:28px">{n}</span>{t}</div>' for k, (n, t) in enumerate(RULES))

html = f"""<!doctype html><html><head><link rel=stylesheet href="v2.css"><link rel=stylesheet href="v3fonts.css"><style>
html,body{{width:1080px;height:1920px;overflow:hidden;margin:0}}
#bg{{position:absolute;inset:0;background:{PAPER}}}
.x{{position:absolute}} .lab{{font-family:RC;font-size:24px;letter-spacing:.08em;text-transform:uppercase}}
.big{{font-family:AN;text-transform:uppercase;line-height:1.06;letter-spacing:.005em;color:{INK}}}
.cap{{font-family:IT;font-weight:600;font-size:46px;line-height:1.2;color:{INK}}}
.rule{{font-family:AN;text-transform:uppercase;font-size:86px;line-height:1.1;color:{PAPER}}}
#phone{{position:absolute;left:128px;top:620px;width:824px;height:1040px;background:#fff;border-radius:44px;box-shadow:0 30px 70px rgba(0,0,0,.16)}}
#grid{{position:absolute;left:20px;top:226px;width:794px;height:794px}}
.tile{{position:absolute;width:{TS}px;height:{TS}px;perspective:900px}}
.fl{{position:absolute;inset:0;transform-style:preserve-3d}}
.face{{position:absolute;inset:0;backface-visibility:hidden;display:flex;flex-direction:column;align-items:center;justify-content:center;overflow:hidden}}
.back{{transform:rotateY(180deg)}}
</style></head><body>
<div id=bg></div>
<div class=lab id=tag style="top:150px;left:72px;color:{INK};z-index:30">Grid test · Nº03</div>
<img src="{LOGO}" id=lgtop style="position:absolute;top:138px;right:72px;width:56px;z-index:30">
<div id=phone>
 <div id=av style="position:absolute;left:44px;top:44px;width:130px;height:130px;border-radius:50%;background:#ddd;display:flex;align-items:center;justify-content:center;font-family:FR;font-style:italic;font-weight:600;font-size:64px;color:#fff">M</div>
 <div style="position:absolute;left:210px;top:60px;font-family:IT;font-weight:700;font-size:38px;line-height:1.2;color:{INK}">mandula.pekseg</div>
 <div style="position:absolute;left:210px;top:118px;font-family:IT;font-size:28px;line-height:1.3;color:#6b6b6b">9 posts · bakery · Budapest</div>
 <div id=grid>{tiles}</div>
</div>
<div id=cnt class=x style="left:72px;top:500px;width:936px;height:90px;z-index:25">
 <div class=lab style="color:{INK}">fonts · colours</div>
 <div id=cval class="x big" style="right:0;top:-20px;font-size:64px">0 · 0</div></div>
<div class="x big" id=h1 style="top:220px;left:72px;font-size:112px">Your feed looks like<br>9 different shops.</div>
<div class="x big" id=h2 style="top:220px;left:72px;font-size:112px">Nobody follows<br><span style="color:{RED}">chaos.</span></div>
<div class="x big" id=h3 style="top:220px;left:72px;font-size:112px">Same bakery.<br>One system.</div>
<div class="x big" id=h4 style="top:220px;left:72px;font-size:112px">Now it looks<br><span style="color:{GREEN}">like a brand.</span></div>
<div id=pr class=x style="inset:0;background:{INK};opacity:0;z-index:40">
 <div class="x big" style="top:220px;left:72px;font-size:116px;color:{PAPER}">3 rules for<br>a feed that sells</div>
 {rules}
</div>
<div id=cta class=x style="inset:0;background:{INK};opacity:0;z-index:41">
 <div class="x big" id=c1 style="top:300px;left:72px;font-size:104px;color:{PAPER}">Your grid is your<br>shop window.</div>
 <div class="x cap" id=c2 style="top:580px;left:76px;width:900px;font-weight:400;color:#d8ccb8">Send me your @. I’ll show you the one change that makes your feed look like one brand. Free.</div>
 <div class="x big" id=c3 style="top:900px;left:72px;font-size:260px;color:{GOLD}">GRID</div>
 <div class="x cap" id=c4 style="top:1220px;left:76px;font-size:32px;font-weight:400;color:#8c877c">Írd kommentbe: GRID — és küldd el az Instagram-neved.</div>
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
const T1={T1},T2={T2},T3={T3},T4={T4},END={END},F0={FLIP0},FD={FLIPD},ORD={ORDER};
window.setT=t=>{{T=t;
 // chaos wobble on bad tiles before the flips
 let flipped=0;
 ORD.forEach((idx,n)=>{{const s=F0+n*FD,k=IO((t-s)/.45);if(t>=s+.22)flipped++;
   const wob=t<s?Math.sin(t*9+idx*1.7)*2.2*Math.min(1,t/.4):0;
   $('fl'+idx).style.transform=`rotateY(${{180*k}}deg) rotate(${{wob*(1-k)}}deg)`;
   $('t'+idx).style.scale=1+.06*Math.sin(Math.PI*Math.min(1,Math.max(0,(t-s)/.45)))}});
 // counter
 let f=0,c=0;
 if(t<T1){{f=0;c=0}} else if(t<F0){{const k=E((t-T1)/.9);f=Math.round(9*k);c=Math.round(11*k)}}
 else {{f=Math.round(9-7*flipped/9);c=Math.round(11-8*flipped/9)}}
 $('cval').textContent=f+' · '+c;$('cval').style.color=(t<F0&&f>=9)?'{RED}':(flipped==9?'{GREEN}':'{INK}');
 $('cnt').style.opacity=t<T4-.1?1:0;
 // avatar settles into brand colour
 $('av').style.background=flipped==9?'{GR}':'#d0d0d0';
 // phone punch-in at the end of the flips
 {{const k=BK((t-(F0+9*FD+.2))/.5);$('phone').style.scale=t>F0+9*FD+.2?1+.03*k:1}}
 inout('h1',0,2.25,.25,60);inout('h2',2.4,T2,.25,60);inout('h3',T3,F0+5*FD,.25,60);inout('h4',F0+5*FD+.15,T4-.1,.25,60);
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
    (D/"_gr.html").write_text(html)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto((D/"_gr.html").as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(600)
        for i in (only if only is not None else range(int(FPS*SEC))):
            await pg.evaluate(f"setT({i/FPS})")
            await pg.screenshot(path=str(out/f"f{i:04d}.jpg"), type="jpeg", quality=90)
        await b.close()
if __name__ == "__main__":
    asyncio.run(main([int(round(float(x)*FPS)) for x in sys.argv[1:]] if len(sys.argv) > 1 else None))
