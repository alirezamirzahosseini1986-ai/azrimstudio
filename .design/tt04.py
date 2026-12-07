"""TikTok-native version of carousel 04 (Christmas shop window, 5 rules) — 21 s vertical motion.
One storefront on screen; each rule visibly fixes it, live."""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).parent
W = pathlib.Path("/home/claude/work/tt04"); W.mkdir(parents=True, exist_ok=True)
LOGO = pathlib.Path("/home/claude/azrimstudio/img/logo.png").as_uri()
FPS, SEC = 30, 21.0
GOLD, RED, INK, PAPER = "#C9A84C", "#C0392B", "#151515", "#EFEBE1"
COLS = ["#c0392b", "#2e7d32", "#1565c0", "#f9a825", "#6a1b9a"]

def gift(i, x, y, s, c, r=0, ribbon=GOLD):
    return (f'<div id=g{i} class=gf style="left:{x}px;top:{y}px;width:{s}px;height:{s*.8:.0f}px;background:{c};--r:{r}deg;transform:rotate({r}deg)">'
            f'<i style="left:45%;top:0;width:10%;height:100%;background:{ribbon}"></i><i style="top:40%;left:0;height:12%;width:100%;background:{ribbon}"></i></div>')
# clutter (inside glass 880x850)
CL = []
for i in range(14):
    x = 30 + (i * 113) % 760; y = 410 + (i * 71) % 270; s = 70 + (i * 23) % 60
    CL.append(gift(i, x, y, s, COLS[i % 5], (i * 17) % 30 - 15))
HERO = gift("h", 330, 490, 220, "#8b1e1e", 0)
DOTS = "".join(f'<div class=dot id=d{k} style="left:{50+k*110}px;top:22px;background:{["#ffeb3b","#e91e63","#00e5ff"][k%3]}"></div>' for k in range(8))

STEPS = [  # (t0, number, title, line)
    (2.4, "01", "One hero,<br>not the whole shop.", "From the pavement the eye needs one thing to land on."),
    (5.6, "02", "Dark by 4 pm?<br>Light it.", "Warm spotlight on the hero, on a timer until closing."),
    (8.8, "03", "One big message<br>at eye level.", "Readable from across the street — where faces are, not feet."),
    (12.0, "04", "Empty space<br>is the luxury.", "Remove half. Then remove a bit more."),
    (15.2, "05", "Let it work<br>after closing.", "QR code + opening hours, big and clear."),
]
END = 18.4
titles = "".join(f'<div class="x big ttl" id=t{k} style="top:240px;left:72px;font-size:96px;line-height:1.1">{ti}</div>'
                 f'<div class="x lab" id=n{k} style="top:180px;left:76px;color:{GOLD}">Rule {n} / 05</div>'
                 f'<div class="x line" id=l{k} style="top:1475px;left:72px;width:936px">{ln}</div>' for k, (t0, n, ti, ln) in enumerate(STEPS))
Y = 1536
html = f"""<!doctype html><html><head><link rel=stylesheet href="v2.css"><style>
html,body{{width:1080px;height:1920px;overflow:hidden;margin:0}}
.x{{position:absolute}} .lab{{font-family:RC;font-size:26px;letter-spacing:.1em;text-transform:uppercase}}
.big{{font-family:AN;text-transform:uppercase;line-height:1.04;color:{PAPER}}}
.line{{font-family:IT;font-weight:600;font-size:42px;line-height:1.25;color:#d9d3c5}}
.gf{{position:absolute}} .gf i{{position:absolute;display:block}}
.dot{{position:absolute;width:22px;height:22px;border-radius:50%;box-shadow:0 0 14px currentColor}}
#bg{{position:absolute;inset:0;background:#2a3440}}
#facade{{position:absolute;left:60px;top:500px;width:960px;height:950px;background:#1f3a33;box-shadow:0 30px 60px -20px rgba(0,0,0,.6)}}
#sign{{position:absolute;left:40px;right:40px;top:26px;height:70px;background:#16291f;border:3px solid {GOLD};display:flex;align-items:center;justify-content:center}}
#glass{{position:absolute;left:40px;top:120px;width:880px;height:800px;background:#dfe7ea;overflow:hidden;outline:16px solid #6d4a2d}}
</style></head><body>
<div id=bg></div>
<div class="x lab" id=tag style="top:110px;left:76px;color:#9fa9b3;z-index:5">Christmas shop window · 5 fixes</div>
<img src="{LOGO}" style="position:absolute;top:92px;right:72px;width:58px;z-index:5">
<div id=facade>
 <div id=sign><svg width=300 height=40 viewBox="0 0 300 40"><path d="M10 20 H290" stroke="{GOLD}" stroke-width="2"/><circle cx=150 cy=20 r=9 fill="{GOLD}"/></svg></div>
 <div id=glass>
  <div id=night data-qa=box class=x style="inset:0;background:#1c2430;opacity:0"></div>
  <div id=spot data-qa=box class=x style="inset:0;background:radial-gradient(ellipse 46% 40% at 50% 70%,rgba(255,214,140,.85),rgba(255,214,140,.25) 55%,transparent 75%);opacity:0"></div>
  {DOTS}
  <div id=sale data-qa=edge class=x style="top:70px;left:40px;width:800px;font-family:IT;font-weight:800;font-size:44px;line-height:1.3;color:{RED};transform:rotate(-4deg)">SALE!! −20% −30% NEW ARRIVALS GIFT CARDS OPEN SUNDAY</div>
  <div id=tiny class=x style="top:750px;left:30px;width:820px;font-family:HW;font-size:24px;color:#555">merry xmas from all of us, open mon–sat 10–18, sun 10–14, gift cards available</div>
  {''.join(CL)}
  {HERO}
  <div id=msg class=x style="top:200px;left:0;right:0;text-align:center;font-family:AN;font-size:112px;line-height:1.05;color:#F6E7C8;text-shadow:0 0 30px rgba(255,214,140,.55)">GIFTS FROM<br>4 990 FT</div>
  <div id=qr class=x style="top:600px;left:700px;width:140px;height:140px;background:repeating-conic-gradient({INK} 0 25%,#fff 0 50%) 0 0/28px 28px;border:10px solid #fff"></div>
  <div id=hrs class=x style="top:610px;left:36px;font-family:RC;font-size:28px;line-height:1.45;color:#F6E7C8">ORDER ONLINE →<br>H–SZ 10–19</div>
 </div>
</div>
{titles}
<div class="x big" id=h0 style="top:200px;left:72px;font-size:118px">This window<br>sells nothing.</div>
<div class="x line" id=h0b style="top:1475px;left:72px;color:{GOLD}">5 fixes. 20 seconds. Watch.</div>
<div id=prog class=x style="top:1600px;left:72px;display:flex;gap:14px">{''.join(f'<div id=p{k} style="width:56px;height:8px;background:#4a5562"></div>' for k in range(5))}</div>
<div id=cta class=x style="inset:0;background:{INK};opacity:0">
 <div class="x big" id=c1 style="top:300px;left:72px;font-size:120px">Send me<br>your window.</div>
 <div class="x line" id=c2 style="top:620px;left:72px;width:900px">Comment WINDOW and DM me a photo. I’ll reply with the one change that makes people stop. Free.</div>
 <div class="x big" id=c3 style="top:900px;left:72px;font-size:200px;color:{GOLD}">WINDOW</div>
 <div class="x" id=c4 style="top:1180px;left:72px;font-family:IT;font-size:34px;color:#8c877c">Írd kommentbe: WINDOW — küldd el a kirakatod fotóját.</div>
 <svg class=x style="inset:0" width=1080 height=1920><path id=thr d="M-5 {Y} C 270 {Y-30}, 540 {Y+30}, 810 {Y} S 1085 {Y} 1085 {Y}" stroke="{GOLD}" stroke-width="7" fill="none" stroke-linecap="round"/></svg>
 <div class="x lab" id=c5 style="top:1680px;left:76px;color:#bdb6a6">Azrim Studio · @azrimstudio_bp</div>
 <img src="{LOGO}" id=c6 style="position:absolute;top:1660px;right:72px;width:64px">
</div>
<script>
const $=id=>document.getElementById(id);
const E=t=>t<=0?0:t>=1?1:1-Math.pow(1-t,3);
const EI=t=>t<=0?0:t>=1?1:t*t*t;
const BK=t=>{{if(t<=0)return 0;if(t>=1)return 1;const c=1.70158;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)}};
let T=0;
function win(id,a,b,d=.3,dy=40){{const k=E((T-a)/d),q=E((T-b)/.22),el=$(id);el.style.opacity=Math.max(0,k-q);el.style.translate=`0 ${{dy*(1-k)-24*q}}px`}}
function out(id,s,dx,dy,rot){{const k=EI((T-s)/.45),el=$(id);el.style.translate=`${{dx*k}}px ${{dy*k}}px`;el.style.rotate=`${{rot*k}}deg`;el.style.opacity=1-Math.max(0,(T-s-.3)/.15)}}
function fade(id,s,d=.3){{$(id).style.opacity=Math.max(0,1-(T-s)/d)}}
function pop(id,s,d=.4){{const k=BK((T-s)/d),el=$(id);el.style.opacity=Math.min(1,Math.max(0,(T-s)/.1));el.style.scale=.5+.5*k}}
const STEPS={[s[0] for s in STEPS]};
window.setT=t=>{{T=t;
 win('h0',0,2.25,.3,50);win('h0b',.5,2.25,.3,20);
 STEPS.forEach((s,k)=>{{const e=k<4?STEPS[k+1]-.12:{END}-.1;win('t'+k,s,e,.3,50);win('n'+k,s,e,.25,20);win('l'+k,s+.25,e,.3,20);
   $('p'+k).style.background=t>=s?'{GOLD}':'#4a5562'}});
 // rule 1: clutter flies out (keep g3,g8,g11 for rule 4)
 for(let i=0;i<14;i++){{ if([3,8,11].includes(i)) continue; out('g'+i, STEPS[0]+.3+i*.06, (i%2?1:-1)*(500+i*20), 900, (i%2?1:-1)*120); }}
 // rule 2: night + spotlight
 {{const k=E((t-STEPS[1]-.1)/.6);$('night').style.opacity=.92*k;$('bg').style.background=`rgb(${{42-28*k}},${{52-38*k}},${{64-44*k}})`;
   $('spot').style.opacity=t>=STEPS[1]+1.0?Math.min(1,(t-STEPS[1]-1.0)/.12):0;
   const lit=t>=STEPS[1]+1.0; $('sale').style.color=lit||k<.5?'{RED}':'#5a2a26';}}
 // rule 3: sale + tiny text go, message slams in
 out('sale',STEPS[2]+.15,-1100,0,-10);fade('tiny',STEPS[2]+.15,.25);pop('msg',STEPS[2]+.7,.45);
 if(t<STEPS[2]+.7)$('msg').style.opacity=0;
 // rule 4: remaining clutter + dots go, hero to centre
 [3,8,11].forEach((i,j)=>out('g'+i,STEPS[3]+.25+j*.12,(j%2?1:-1)*700,600,j%2?90:-90));
 for(let k=0;k<8;k++)fade('d'+k,STEPS[3]+.2+k*.04,.2);
 {{const k=E((t-STEPS[3]-.8)/.6);$('gh').style.scale=1+.12*k}}
 // rule 5: QR + hours
 pop('qr',STEPS[4]+.6);pop('hrs',STEPS[4]+.85);if(t<STEPS[4]+.6)$('qr').style.opacity=0;if(t<STEPS[4]+.85)$('hrs').style.opacity=0;
 // CTA
 $('cta').style.opacity=Math.min(1,Math.max(0,(t-{END})/.25));
 win('c1',{END}+.2,99,.35,50);win('c2',{END}+.5,99,.35,20);pop('c3',{END}+.8,.45);win('c4',{END}+1.1,99,.3,15);win('c5',{END}+1.3,99,.3,10);win('c6',{END}+1.3,99,.3,0);
 {{const p=$('thr'),L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L*(1-E((t-{END}-.9)/1.2))}}
}};
</script></body></html>"""

async def main(only=None):
    out = W/"fr"; out.mkdir(exist_ok=True)
    (D/"_tt04.html").write_text(html)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto((D/"_tt04.html").as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(600)
        for i in (only if only is not None else range(int(FPS*SEC))):
            await pg.evaluate(f"setT({i/FPS})")
            await pg.screenshot(path=str(out/f"f{i:04d}.jpg"), type="jpeg", quality=93)
        await b.close()
if __name__ == "__main__":
    asyncio.run(main([int(round(float(x)*FPS)) for x in sys.argv[1:]] if len(sys.argv) > 1 else None))
