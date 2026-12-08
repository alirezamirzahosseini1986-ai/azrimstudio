"""Logo Stories Nº04 — 'Méz & Fény' (honey & light) candle shop, fictional. Same storytelling style as Nº03 Pipacs
(the best performer): one surprising claim as hook, a morph that proves it, pull-out to the full name, fast packaging cuts, CTA.
Idea: the two accents of the name ARE the brand — on FÉNY (light) the accent is a flame, on MÉZ (honey) it is a honey drop.
Custom geometric caps built from one 20-unit stroke."""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).parent
W = pathlib.Path("/home/claude/work/mf"); W.mkdir(parents=True, exist_ok=True)
LOGO = pathlib.Path("/home/claude/azrimstudio/img/logo.png").as_uri()
FPS, SEC = 30, 19.0
INK, PAPER, HONEY, FLAME, GOLD, KRAFT, RED = "#151515", "#EFEBE1", "#E3A21A", "#F26A1B", "#C9A84C", "#C59A6A", "#D7261E"
S = 20
G = 22  # letter gap
LET = {
 "M": (100, "M10 0 L10 -90 L50 -40 L90 -90 L90 0"),
 "E": (72,  "M72 -90 L10 -90 L10 -10 L72 -10 M10 -50 L62 -50"),
 "Z": (80,  "M0 -90 L66 -90 L12 -10 L80 -10"),
 "F": (66,  "M66 -90 L10 -90 L10 0 M10 -50 L56 -50"),
 "N": (86,  "M10 0 L10 -100 M8 -96 L78 -4 M76 0 L76 -100"),
 "Y": (86,  "M2 -100 L43 -52 L84 -100 M43 -56 L43 0"),
}
# accent shapes as 4 cubic segments (P0, then [c1,c2,p] x4), local to E (x 0..72)
ACC = [(30, -112), [(35, -122), (40, -132), (46, -142)], [(51, -142), (56, -142), (62, -142)], [(57, -132), (52, -122), (46, -112)], [(41, -112), (35, -112), (30, -112)]]
FLM = [(36, -110), [(50, -110), (58, -122), (56, -138)], [(54, -154), (46, -166), (42, -190)], [(32, -168), (22, -154), (22, -138)], [(22, -122), (28, -110), (36, -110)]]
DRP = [(36, -110), [(48, -110), (54, -118), (54, -128)], [(54, -140), (44, -152), (38, -172)], [(32, -152), (20, -140), (20, -128)], [(20, -118), (26, -110), (36, -110)]]
def flat(sh): return [sh[0][0], sh[0][1]] + [v for seg in sh[1:] for pt in seg for v in pt]
def dpath(a):
    s = f"M{a[0]:.1f} {a[1]:.1f}"
    for i in range(4):
        b = 2 + i*6; s += f" C{a[b]:.1f} {a[b+1]:.1f} {a[b+2]:.1f} {a[b+3]:.1f} {a[b+4]:.1f} {a[b+5]:.1f}"
    return s
def word(txt, pre, x0=0, accent=None, col=INK):
    out, x = [], x0
    for i, ch in enumerate(txt):
        w, d = LET[ch]
        out.append(f'<g id="{pre}{i}" transform="translate({x},0)"><path clip-path="url(#cl)" d="{d}" stroke="{col}" stroke-width="{S}" fill="none" stroke-linejoin="miter" stroke-miterlimit="10"/>'
                   + (f'<path id="{pre}acc" d="{dpath(flat(accent[0]))}" fill="{accent[1]}"/>' if (ch == "E" and accent) else "") + '</g>')
        x += w + G
    return "".join(out), x - G
WM, WMW = word("MEZ", "m", 0, (ACC, INK))
WF, WFW = word("FENY", "f", 0, (ACC, INK))
# layout in units: FÉNY line baseline 0, MÉZ line baseline -185, both centred on x=0
OFF_M, OFF_F = -WMW/2, -WFW/2
U = 1.95
CX, BY = 540, 1170                       # screen position of unit (0,0)
EX_F = OFF_F + LET["F"][0] + G           # x of E in FÉNY
EX_M = OFF_M + LET["M"][0] + G
EC_X, EC_Y = CX + (EX_F + 40)*U, BY + (-120)*U   # zoom target: accent of FÉNY's É

def final_logo(w_px, col=INK, accent_flame=FLAME, accent_honey=HONEY, bg=None):
    m, _ = word("MEZ", "x", OFF_M, (DRP, accent_honey), col)
    f, _ = word("FENY", "y", OFF_F, (FLM, accent_flame), col)
    m = m.replace(' id="x', ' data-x="'); f = f.replace(' id="y', ' data-y="')
    vb_w = WFW + 40; h = 185 + 200 + 20
    return (f'<svg width="{w_px}" height="{w_px*h/vb_w:.0f}" viewBox="{-vb_w/2} {-185-200} {vb_w} {h}"><defs><clipPath id=cl clipPathUnits="userSpaceOnUse"><rect x="-40" y="-100" width="200" height="100"/></clipPath></defs>'
            f'<g transform="translate(0,-185)">{m}</g>{f}</svg>')
def mark(size, col=INK, flame=FLAME):
    w, d = LET["E"]
    return (f'<svg width="{size}" height="{size}" viewBox="-14 -200 100 214"><path d="{d}" stroke="{col}" stroke-width="{S}" fill="none" stroke-linejoin="miter"/>'
            f'<path d="{dpath(flat(FLM))}" fill="{flame}"/></svg>')

Y = 1536
html = f"""<!doctype html><html><head><link rel=stylesheet href="v2.css"><style>
html,body{{width:1080px;height:1920px;overflow:hidden;margin:0}}
.x{{position:absolute}} .L{{position:absolute;inset:0;opacity:0}}
#base{{position:absolute;inset:0;background:{PAPER}}}
.lab{{position:absolute;font-family:RC;font-size:24px;letter-spacing:.08em;text-transform:uppercase}}
.big{{font-family:AN;text-transform:uppercase;line-height:1.06;letter-spacing:.005em;color:{INK}}}
.cap{{font-family:IT;font-weight:600;font-size:46px;line-height:1.2}}
.stage{{position:absolute;inset:0;perspective:1700px;perspective-origin:540px 860px}}
.obj{{position:absolute;left:540px;top:1000px;width:0;height:0;transform-style:preserve-3d}}
#glow{{position:absolute;width:520px;height:520px;margin:-260px 0 0 -260px;border-radius:50%;background:radial-gradient(closest-side,rgba(242,106,27,.35),rgba(242,106,27,0));pointer-events:none}}
</style></head><body>
<div id=base></div>
<div class=lab id=tag style="top:150px;left:72px;color:{INK};z-index:30">Logo stories · Nº04</div>
<img src="{LOGO}" id=lgtop style="position:absolute;top:138px;right:72px;width:56px;z-index:30">
<div class=L id=sw style="opacity:1">
 <div id=glow></div>
 <div id=cam class=x style="left:0;top:0;width:1080px;height:1920px;transform-origin:{EC_X:.1f}px {EC_Y:.1f}px">
  <svg class=x style="left:0;top:0;overflow:visible" width=1080 height=1920>
   <defs><clipPath id=cl clipPathUnits="userSpaceOnUse"><rect x="-40" y="-100" width="200" height="100"/></clipPath><radialGradient id=fg cx=".5" cy=".75" r=".7"><stop offset="0" stop-color="#FFE7A3"/><stop offset=".45" stop-color="{HONEY}"/><stop offset="1" stop-color="{FLAME}"/></radialGradient>
   <linearGradient id=hg x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F7C65A"/><stop offset="1" stop-color="#B9770E"/></linearGradient></defs>
   <g transform="translate({CX},{BY}) scale({U})">
    <g id=gm transform="translate({OFF_M},-185)">{WM}</g>
    <g id=gf transform="translate({OFF_F},0)">{WF}</g>
    <g id=guides fill="none" stroke="{GOLD}" stroke-width="1.2" opacity="0">
      <path d="M{OFF_F-30} 0 H{-OFF_F+30} M{OFF_F-30} -100 H{-OFF_F+30} M{OFF_M-30} -185 H{-OFF_M+30} M{OFF_M-30} -285 H{-OFF_M+30}" stroke-dasharray="4 5"/>
    </g>
   </g>
  </svg>
 </div>
 <div class="x big" id=h1 style="top:240px;left:72px;font-size:124px">This accent<br>is a flame.</div>
 <div class="x big" id=h2 style="top:250px;left:72px;font-size:112px">Fény = light</div>
 <div class="x lab" id=h2b style="top:390px;left:76px;color:#6E6A60">in Hungarian</div>
 <div class="x big" id=h3 style="top:250px;left:72px;font-size:112px">Méz = honey</div>
 <div class="x cap" id=cp1 style="top:1330px;left:72px;width:936px">A candle shop called Méz &amp; Fény.<br><span style="color:#6E6A60">Two accents. Honey and light.</span></div>
 <div class="x big" id=h4 style="top:250px;left:72px;font-size:112px">Built, not typed.</div>
 <div class="x lab" id=g1 style="top:1330px;left:76px;color:#8a7a3e">7 letters · one 20-unit stroke · no font</div>
</div>
<!-- packaging cuts -->
<div class=L id=p1 style="background:#2A211A">
 <div class="x big" id=k1 style="top:250px;left:72px;font-size:112px;color:{PAPER}">The candle.</div>
 <div class=x id=jar style="left:290px;top:640px;width:500px;height:760px">
  <div style="position:absolute;left:0;right:0;top:0;height:110px;border-radius:50%;background:#e9dcc0"></div>
  <div style="position:absolute;left:0;right:0;top:55px;bottom:55px;background:linear-gradient(90deg,#cbbd9e,#f8f0de 40%,#fffaf0 55%,#d4c5a6)"></div>
  <div style="position:absolute;left:0;right:0;bottom:0;height:110px;border-radius:50%;background:#d4c5a6"></div>
  <div style="position:absolute;left:0;right:0;top:230px;height:330px;background:{INK};display:flex;align-items:center;justify-content:center">{final_logo(330, PAPER)}</div>
  <div style="position:absolute;left:246px;top:-60px;width:8px;height:110px;background:#333"></div>
  <div id=jfl style="position:absolute;left:226px;top:-150px;width:48px;height:96px;border-radius:50% 50% 50% 50%/62% 62% 38% 38%;background:radial-gradient(circle at 50% 72%,#fff6c9,{HONEY} 55%,{FLAME});box-shadow:0 0 60px 26px rgba(242,106,27,.45)"></div>
 </div>
</div>
<div class=L id=p2 style="background:{PAPER}">
 <div class="x big" id=k2 style="top:250px;left:72px;font-size:112px">The box.</div>
 <div class=stage><div id=bxw style="position:absolute;inset:0;transform-style:preserve-3d"><div id=bx class=obj>
  {''.join(f'<div style="position:absolute;left:50%;top:50%;width:{w}px;height:{h}px;margin:-{h/2}px 0 0 -{w/2}px;transform:{tf};background:{INK};backface-visibility:hidden">{inner}<div style="position:absolute;inset:0;background:rgba(255,255,255,{sh})"></div></div>'
           for w, h, tf, inner, sh in [(440, 300, "translateZ(220px)", f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center">{final_logo(330, PAPER)}</div>', 0),
                                       (440, 300, "rotateY(90deg) translateZ(220px)", "", .06), (440, 300, "rotateY(-90deg) translateZ(220px)", "", .06),
                                       (440, 300, "rotateY(180deg) translateZ(220px)", "", .03), (440, 440, "rotateX(90deg) translateZ(150px)", f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center">{mark(230, PAPER)}</div>', .1)])}
 </div></div></div>
</div>
<div class=L id=p3 style="background:#E7E1D3">
 <div class="x big" id=k3 style="top:250px;left:72px;font-size:112px">The bag.</div>
 <div class=x id=bag style="left:300px;top:700px;width:480px;height:600px;background:{KRAFT};background-image:radial-gradient(rgba(0,0,0,.06) 1px,transparent 1.5px);background-size:7px 7px;box-shadow:30px 40px 60px -30px rgba(0,0,0,.45)">
  <svg style="position:absolute;left:0;top:-170px" width=480 height=172><path d="M150 170 C 150 20, 330 20, 330 170" stroke="{INK}" stroke-width="12" fill="none"/></svg>
  <div style="position:absolute;left:0;right:0;top:90px;display:flex;justify-content:center">{mark(250)}</div>
  <div style="position:absolute;left:0;right:0;bottom:60px;text-align:center;font-family:RC;font-size:22px;letter-spacing:.2em;color:{INK}">MÉZ &amp; FÉNY · BUDAPEST</div>
 </div>
</div>
<div class=L id=p4 style="background:{PAPER}">
 <div class="x big" id=k4 style="top:250px;left:72px;font-size:112px">Still a flame<br>at 48 px.</div>
 <div class=x id=z1 style="top:760px;left:90px;width:380px;height:380px;border-radius:50%;background:{INK};display:flex;align-items:center;justify-content:center">{mark(270, PAPER)}</div>
 <div class=x id=z2 style="top:860px;left:560px;width:180px;height:180px;border-radius:50%;background:{INK};display:flex;align-items:center;justify-content:center">{mark(128, PAPER)}</div>
 <div class=x id=z3 style="top:916px;left:820px;width:68px;height:68px;border-radius:50%;background:{INK};display:flex;align-items:center;justify-content:center">{mark(48, PAPER)}</div>
</div>
<div class=L id=sf style="background:{INK}">
 <div class=x id=fw style="top:300px;left:0;width:1080px;display:flex;justify-content:center">{final_logo(600, PAPER)}</div>
 <div class="x big" id=e1 style="top:1060px;left:72px;font-size:92px;color:{PAPER}">Want a logo with<br>an idea inside?</div>
 <div class="x big" id=e2 style="top:1290px;left:72px;font-size:92px;color:{HONEY}">Comment LOGO</div>
 <svg class=x style="left:0;top:0" width=1080 height=1920><path id=thr d="M-5 {Y+70} C 270 {Y+40}, 540 {Y+100}, 810 {Y+70} S 1085 {Y+70} 1085 {Y+70}" stroke="{GOLD}" stroke-width="7" fill="none" stroke-linecap="round"/></svg>
 <div class=x id=e3 style="top:1680px;left:72px;font-family:IT;font-size:30px;color:#bdb6a6">Írd kommentbe: LOGO · @azrimstudio_bp</div>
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
const A0={flat(ACC)},AF={flat(FLM)},AD={flat(DRP)};
const DP=a=>{{let s=`M${{a[0]}} ${{a[1]}}`;for(let i=0;i<4;i++){{const b=2+i*6;s+=` C${{a[b]}} ${{a[b+1]}} ${{a[b+2]}} ${{a[b+3]}} ${{a[b+4]}} ${{a[b+5]}}`}}return s}};
const mixA=(a,b,k)=>a.map((v,i)=>v+(b[i]-v)*k);
window.setT=t=>{{T=t;
 vis('sw',-1,7.6,.12);vis('p1',7.6,9.4);vis('p2',9.4,11.2);vis('p3',11.2,13.0);vis('p4',13.0,14.9);vis('sf',14.9,99,.15);
 const dark=t>=7.6&&t<9.4||t>=14.9;$('tag').style.color=dark?'{PAPER}':'{INK}';$('lgtop').style.opacity=(t>=14.9)?0:1;
 // camera: start zoomed on FÉNY's accent, pull out 1.7-2.7
 const z=IO((t-1.7)/1.0),punch=(t>.55&&t<.95)?.07*Math.sin((t-.55)/.4*Math.PI):0,sc=(3.0+(1-3.0)*z)*(1+punch),tx=(540-{EC_X:.1f})*(1-z),ty=(1010-{EC_Y:.1f})*(1-z);
 $('cam').style.transform=`translate(${{tx}}px,${{ty}}px) scale(${{sc}})`;
 // FÉNY accent -> flame (0.55-1.05), flicker after
 const kf=Math.min(1.08,BK((t-.55)/.5));const af=mixA(A0,AF,Math.max(0,kf));
 const fl=t>1.05?Math.sin(t*19)*1.6+Math.sin(t*7)*1.2:0; af[13]+=fl; af[12]+=fl*.6;
 $('facc').setAttribute('d',DP(af)); $('facc').setAttribute('fill',kf>.15?'url(#fg)':'{INK}');
 $('glow').style.left=($('facc').getBoundingClientRect().left+$('facc').getBoundingClientRect().width/2)+'px';
 $('glow').style.top=($('facc').getBoundingClientRect().top+$('facc').getBoundingClientRect().height/2)+'px';
 $('glow').style.opacity=Math.max(0,Math.min(1,kf))*(.85+.15*Math.sin(t*13));$('glow').style.scale=1/Math.max(1,sc/1.6);
 // other letters of FÉNY + MÉZ fade in during pull-out
 [['f0',1.85],['f2',1.95],['f3',2.05]].forEach(([id,s])=>{{$(id).style.opacity=Math.max(0,Math.min(1,(t-s)/.25))}});
 $('gm').style.opacity=Math.max(0,Math.min(1,(t-3.2)/.25));$('gm').style.translate=`0 ${{-30*(1-E((t-3.2)/.4))}}px`;
 // MÉZ accent -> honey drop (3.7-4.2) with drip
 const kd=Math.min(1.06,BK((t-3.7)/.5));const ad=mixA(A0,AD,Math.max(0,kd));
 const drip=E((t-4.2)/.35)*(1-E((t-4.6)/.4));for(let i=1;i<ad.length;i+=2)ad[i]+=drip*6;
 $('macc').setAttribute('d',DP(ad)); $('macc').setAttribute('fill',kd>.15?'url(#hg)':'{INK}');
 inout('h1',.05,1.65,.3,60);inout('h2',2.55,3.55,.3,50);inout('h2b',2.75,3.55,.3,20);inout('h3',3.6,5.2,.3,50);inout('cp1',4.5,5.95,.3,20);
 inout('h4',5.95,7.5,.3,50);inout('g1',6.2,7.5,.3,20);
 $('guides').style.opacity=t>6.05&&t<7.5?Math.min(1,(t-6.05)/.25):0;
 // packaging cuts
 rise('k1',7.7);{{const k=BK((t-7.65)/.5);$('jar').style.scale=.7+.3*k;$('jar').style.opacity=Math.min(1,(t-7.65)/.1)}};$('jfl').style.scale=1+.06*Math.sin(t*21);
 rise('k2',9.5);{{const k=E((t-9.4)/.6);$('bxw').style.transform=`translateY(${{(1-k)*500}}px)`;$('bx').style.transform=`scale3d(1.15,1.15,1.15) rotateX(-26deg) rotateY(${{-80+45*k+10*(t-9.4)}}deg)`}}
 rise('k3',11.3);{{const k=BK((t-11.2)/.5);$('bag').style.rotate=`${{-8*(1-k)}}deg`;$('bag').style.translate=`0 ${{(1-k)*400}}px`}}
 rise('k4',13.1);pop('z1',13.3);pop('z2',13.55);pop('z3',13.8);
 // final
 {{const k=BK((t-15.0)/.5);$('fw').style.opacity=Math.min(1,(t-15.0)/.15);$('fw').style.scale=.9+.1*k}}
 rise('e1',15.6,.35,40);rise('e2',16.1,.35,40);rise('e3',16.6,.3,15);rise('e4',16.6,.3,0);
 {{const p=$('thr'),L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L*(1-E((t-15.9)/1.3))}}
 if(t>16.6)$('e2').style.translate=`0 ${{4*Math.sin((t-16.6)*5)}}px`;
}};
</script></body></html>"""

async def main(only=None):
    out = W/"fr"; out.mkdir(exist_ok=True)
    (D/"_mf.html").write_text(html)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto((D/"_mf.html").as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(600)
        for i in (only if only is not None else range(int(FPS*SEC))):
            await pg.evaluate(f"setT({i/FPS})")
            await pg.screenshot(path=str(out/f"f{i:04d}.jpg"), type="jpeg", quality=93)
        await b.close()
if __name__ == "__main__":
    asyncio.run(main([int(round(float(x)*FPS)) for x in sys.argv[1:]] if len(sys.argv) > 1 else None))
