"""Logo Stories Nº03 — 'Pipacs' flower shop (fictional). Rebuilt Dec 2026 with the new design team.
Idea (Momayez-style reduction): the two p's of PIPACS are already poppies — bowl = petals, counter = black seed, descender = stem.
Custom geometric lowercase built from one circle + one 22-unit stroke. Packaging (3D) + small-size tests, then CTA.
"""
import asyncio, pathlib, sys, math, urllib.parse
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).parent
W = pathlib.Path("/home/claude/work/l03b"); W.mkdir(parents=True, exist_ok=True)
LOGO = pathlib.Path("/home/claude/azrimstudio/img/logo.png").as_uri()
FPS, SEC = 30, 19.0
RED, INK, PAPER, GOLD, KRAFT = "#D7261E", "#151515", "#EFEBE1", "#C9A84C", "#C59A6A"
S = 22
U = 960 / 620          # px per glyph unit in the main word
VX, VY = -10, -150     # viewBox origin
WX, WY = 60, 740       # word svg position on screen

# ---------- glyphs (geometry in units, x-height 100, baseline 0) ----------
def ring(cx, cy, ro, ri, col):
    return (f'<path d="M{cx-ro} {cy}a{ro} {ro} 0 1 0 {2*ro} 0a{ro} {ro} 0 1 0 {-2*ro} 0Z'
            f'M{cx-ri} {cy}a{ri} {ri} 0 1 1 {2*ri} 0a{ri} {ri} 0 1 1 {-2*ri} 0Z" fill="{col}" fill-rule="evenodd"/>')
def stem_d(x, y0, y1, bend, k=0):
    xm = x + S/2; xs = xm + 36*min(1, k)
    return f"M{xs} {y0} C {xs} {y0+(y1-y0)*.35}, {xm+bend} {y0+(y1-y0)*.55}, {xm+bend*.6} {y1}"
def petals(cx, cy, k, rot=12):
    out = []
    for j in range(4):
        a = math.radians(rot + 90*j + 45); off = 10*k
        out.append((cx + off*math.cos(a), cy + off*math.sin(a), 50 - off))
    return out
def p_morph(pid, x, desc, k, letter, bg, bend=0):
    """k=0 plain letter p, k=1 poppy. ids let JS morph it."""
    col = RED if k else letter
    pts = petals(x+50, -50, k)
    g = f'<path id="{pid}st" d="{stem_d(x, -50, desc, bend*k, k)}" stroke="{letter}" stroke-width="{S}" fill="none"/>'
    g += "".join(f'<circle id="{pid}q{j}" cx="{px:.2f}" cy="{py:.2f}" r="{r:.2f}" fill="{col}"/>' for j, (px, py, r) in enumerate(pts))
    g += f'<circle id="{pid}c" cx="{x+50}" cy="-50" r="{28-5*k}" fill="{INK if k else bg}"/>'
    return f'<g id="{pid}">{g}</g>'
def i_(x, col, dot=RED): return f'<rect x="{x}" y="-100" width="{S}" height="100" fill="{col}"/><circle cx="{x+11}" cy="-128" r="14" fill="{dot}"/>'
def a_(x, col): return ring(x+50, -50, 50, 50-S, col) + f'<rect x="{x+78}" y="-100" width="{S}" height="100" fill="{col}"/>'
def c_(x, col):
    r = 50 - S/2; cx, cy = x+50, -50
    a0, a1 = math.radians(-40), math.radians(40)
    return f'<path d="M{cx+r*math.cos(a0):.2f} {cy+r*math.sin(a0):.2f} A{r} {r} 0 1 0 {cx+r*math.cos(a1):.2f} {cy+r*math.sin(a1):.2f}" stroke="{col}" stroke-width="{S}" fill="none"/>'
def s_(x, col, rx=27):
    ry = 19.5; tc, bc = (x+rx+S/2, -69.5), (x+rx+S/2, -30.5)
    pt = lambda c, ang: (c[0]+rx*math.cos(math.radians(ang)), c[1]+ry*math.sin(math.radians(ang)))
    st, en = pt(tc, -28), pt(bc, 152)
    return f'<path d="M{st[0]:.2f} {st[1]:.2f} A{rx} {ry} 0 1 0 {tc[0]:.2f} -50 A{rx} {ry} 0 1 1 {en[0]:.2f} {en[1]:.2f}" stroke="{col}" stroke-width="{S}" fill="none"/>'
XS = dict(p1=0, i=122, p2=166, a=288, c=410, s=526)
DESC1, DESC2, B1, B2 = 120, 165, -6, 10
def word(pre, letter, bg, k, wrap=True):
    g = (p_morph(pre+"p1", XS["p1"], DESC1, k, letter, bg, B1)
         + f'<g id="{pre}li">{i_(XS["i"], letter)}</g>'
         + p_morph(pre+"p2", XS["p2"], DESC2, k, letter, bg, B2)
         + f'<g id="{pre}la">{a_(XS["a"], letter)}</g><g id="{pre}lc">{c_(XS["c"], letter)}</g><g id="{pre}ls">{s_(XS["s"], letter)}</g>')
    return g
def svg_word(pre, letter, bg, k, width, extra=""):
    h = width * 330 / 620
    return f'<svg width="{width:.0f}" height="{h:.0f}" viewBox="{VX} {VY} 620 330" style="overflow:visible">{word(pre, letter, bg, k)}{extra}</svg>'
def mark_svg(size, bg, stemcol=INK, pad=0):
    """single poppy-p mark, square"""
    g = p_morph("m", 0, 110, 1, stemcol, bg, -8).replace(' id="m', ' data-m="')
    return f'<svg width="{size}" height="{size}" viewBox="-40 -125 160 260">{g}</svg>'

def tile_uri(bg, w=150, h=190):
    m1 = p_morph("t", 0, 80, 1, INK, bg, -6).replace(' id="t', ' data-t="')
    m2 = p_morph("u", 0, 80, 1, INK, bg, 8).replace(' id="u', ' data-u="')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="{bg}"/>'
           f'<g transform="translate(18,62) scale(.42)">{m1}</g><g transform="translate(92,150) scale(.42) rotate(8)">{m2}</g></svg>')
    return "data:image/svg+xml," + urllib.parse.quote(svg)

TILE = tile_uri("#F4EEE2")
TILE_K = tile_uri("#E9DDC8")
Y = 1536
THREAD = f'<path d="M-5 {Y} C 270 {Y-30}, 540 {Y+30}, 810 {Y} S 1085 {Y} 1085 {Y}" stroke="{GOLD}" stroke-width="7" fill="none" stroke-linecap="round"/>'

# camera: zoom on p1's bowl centre
P1X, P1Y = WX + (XS["p1"]+50-VX)*U, WY + (-50-VY)*U

def guides():
    g = f'<g id="gd" stroke="{GOLD}" fill="none" stroke-width="1.6">'
    g += f'<path id="g_base" d="M-20 0 L 630 0"/><path id="g_x" d="M-20 -100 L 630 -100"/>'
    for j, x in enumerate([XS["p1"], XS["p2"], XS["a"], XS["c"]]):
        g += f'<path id="g_c{j}" d="M{x} -50 a50 50 0 1 0 100 0 a50 50 0 1 0 -100 0" stroke-dasharray="4 5"/>'
    g += '</g>'
    return g

def box3d():
    Wd, H, Dp = 460, 260, 460
    face = lambda w, h, tf, extra, shade: (f'<div style="position:absolute;left:50%;top:50%;width:{w}px;height:{h}px;margin:-{h/2}px 0 0 -{w/2}px;'
        f'transform:{tf};background:url(&quot;{TILE}&quot;) 0 0/150px 190px;backface-visibility:hidden">'
        f'<div style="position:absolute;inset:0;background:rgba(0,0,0,{shade})"></div>{extra}</div>')
    rib_v = f'<div style="position:absolute;top:0;bottom:0;left:50%;width:46px;margin-left:-23px;background:{INK}"></div>'
    rib_h = f'<div style="position:absolute;left:0;right:0;top:50%;height:46px;margin-top:-23px;background:{INK}"></div>'
    seal = (f'<div style="position:absolute;left:50%;top:50%;width:150px;height:150px;margin:-75px 0 0 -75px;border-radius:50%;background:{RED};'
            f'display:flex;align-items:center;justify-content:center;box-shadow:0 6px 10px rgba(0,0,0,.25)">{mark_svg(118, RED, PAPER)}</div>')
    return (f'<div id=bx style="position:absolute;left:540px;top:1060px;width:0;height:0;transform-style:preserve-3d">'
            + face(Wd, H, f"translateZ({Dp/2}px)", rib_v, .0)
            + face(Dp, H, f"rotateY(90deg) translateZ({Wd/2}px)", rib_v, .16)
            + face(Wd, H, f"rotateY(180deg) translateZ({Dp/2}px)", "", .2)
            + face(Dp, H, f"rotateY(-90deg) translateZ({Wd/2}px)", rib_v, .16)
            + face(Wd, Dp, f"rotateX(90deg) translateZ({H/2}px)", rib_v + rib_h + seal, -.0)
            + '</div>')

def bag3d():
    Wd, H, Dp = 430, 540, 190
    kr = f"background:{KRAFT};background-image:radial-gradient(rgba(0,0,0,.05) 1px,transparent 1.4px);background-size:6px 6px"
    front = (f'<div style="position:absolute;left:50%;top:50%;width:{Wd}px;height:{H}px;margin:-{H/2}px 0 0 -{Wd/2}px;transform:translateZ({Dp/2}px);{kr}">'
             f'<div style="position:absolute;left:50%;top:70px;margin-left:-95px">{mark_svg(190, KRAFT)}</div>'
             f'<div style="position:absolute;left:55px;bottom:70px">{svg_word("bg", INK, KRAFT, 1, 320)}</div></div>')
    side = (f'<div style="position:absolute;left:50%;top:50%;width:{Dp}px;height:{H}px;margin:-{H/2}px 0 0 -{Dp/2}px;transform:rotateY(90deg) translateZ({Wd/2}px);{kr}">'
            f'<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.28),rgba(0,0,0,.12) 50%,rgba(0,0,0,.3) 50.5%,rgba(0,0,0,.18))"></div>'
            f'<div style="position:absolute;left:0;right:0;bottom:0;height:60px;background:linear-gradient(transparent,rgba(0,0,0,.15))"></div></div>')
    left = side.replace("rotateY(90deg)", "rotateY(-90deg)")
    back = front.replace(f"transform:translateZ({Dp/2}px)", f"transform:rotateY(180deg) translateZ({Dp/2}px)")
    handle = (f'<svg style="position:absolute;left:50%;top:50%;margin:-{H/2+150}px 0 0 -{Wd/2}px;transform:translateZ({Dp/2-30}px)" width="{Wd}" height="170">'
              f'<path d="M120 168 C 120 30, 310 30, 310 168" stroke="{INK}" stroke-width="10" fill="none" stroke-linecap="round"/></svg>')
    return (f'<div id=bg style="position:absolute;left:540px;top:1080px;width:0;height:0;transform-style:preserve-3d">'
            + back + left + side + front + handle + '</div>')

html = f"""<!doctype html><html><head><link rel=stylesheet href="v2.css"><style>
html,body{{width:1080px;height:1920px;overflow:hidden}}
.x{{position:absolute}} .L{{position:absolute;inset:0;opacity:0}}
#base{{position:absolute;inset:0;background:{PAPER}}}
.lab{{position:absolute;font-family:RC;font-size:24px;letter-spacing:.08em;text-transform:uppercase}}
.big{{font-family:AN;text-transform:uppercase;line-height:1.04;letter-spacing:.005em}}
.cap{{font-family:IT;font-weight:600;font-size:46px;line-height:1.2}}
.stage{{position:absolute;inset:0;perspective:1700px;perspective-origin:540px 820px}}
svg.o{{position:absolute;inset:0;pointer-events:none}}
</style></head><body>
<div id=base></div>
<div class=lab id=tag style="top:150px;left:72px;color:{INK};z-index:30">Logo stories · Nº03</div>
<img src="{LOGO}" id=lgtop style="position:absolute;top:138px;right:72px;width:56px;z-index:30">

<!-- word + camera (scenes 1-3) -->
<div class=L id=sw style="opacity:1">
 <div id=cam class=x style="left:0;top:0;width:1080px;height:1920px;transform-origin:{P1X:.1f}px {P1Y:.1f}px">
  <div class=x style="left:{WX}px;top:{WY}px">{svg_word("w", INK, PAPER, 0, 960, guides())}</div>
 </div>
 <div class="x big" id=h1 style="top:250px;left:72px;font-size:128px;color:{INK}">This letter<br>is a flower.</div>
 <div class="x big" id=h2 style="top:280px;left:72px;font-size:120px;color:{INK}">Pipacs = poppy</div>
 <div class="lab" id=h2b style="top:430px;left:76px;color:#6E6A60">in Hungarian · a flower shop in Budapest</div>
 <div class="x cap" id=cp1 style="top:1420px;left:72px;width:900px">Two p’s. Two poppies.<br><span style="color:#6E6A60">The name already had the logo in it.</span></div>
 <div class=lab id=gl1 style="top:1420px;left:72px;color:#8a7a3e">one circle · one 22-unit stroke</div>
 <div class=lab id=gl2 style="top:1470px;left:72px;color:#8a7a3e">six custom letters, no font</div>
 <div class="x big" id=h3 style="top:280px;left:72px;font-size:120px;color:{INK}">Built, not typed.</div>
</div>

<!-- packaging: box -->
<div class=L id=sb>
 <div class="x big" id=k1 style="top:280px;left:72px;font-size:120px">Gift box</div>
 <div class=lab id=k1b style="top:430px;left:76px;color:#6E6A60">the poppy becomes a pattern</div>
 <div class=stage><div id=bxw style="position:absolute;inset:0;transform-style:preserve-3d">{box3d()}</div></div>
</div>
<!-- packaging: bag -->
<div class=L id=sg style="background:#E7E1D3">
 <div class="x big" id=k2 style="top:280px;left:72px;font-size:120px">Paper bag</div>
 <div class=lab id=k2b style="top:430px;left:76px;color:#6E6A60">kraft, one colour of ink + one red</div>
 <div class=stage><div id=bgw style="position:absolute;inset:0;transform-style:preserve-3d">{bag3d()}</div></div>
</div>
<!-- small sizes -->
<div class=L id=ss>
 <div class="x big" id=k3 style="top:280px;left:72px;font-size:120px">Still a poppy<br>at 48 px.</div>
 <div class=x id=z1 style="top:780px;left:80px;width:380px;height:380px;border-radius:50%;background:{INK};display:flex;align-items:center;justify-content:center">{mark_svg(300, INK, PAPER)}</div>
 <div class=x id=z2 style="top:880px;left:560px;width:180px;height:180px;border-radius:50%;background:{INK};display:flex;align-items:center;justify-content:center">{mark_svg(140, INK, PAPER)}</div>
 <div class=x id=z3 style="top:936px;left:820px;width:68px;height:68px;border-radius:50%;background:{INK};display:flex;align-items:center;justify-content:center">{mark_svg(52, INK, PAPER)}</div>
 <div class=lab id=z1l style="top:1200px;left:200px;color:#6E6A60">380 px</div>
 <div class=lab id=z2l style="top:1100px;left:600px;color:#6E6A60">180 px</div>
 <div class=lab id=z3l style="top:1040px;left:812px;color:#6E6A60">48 px</div>
 <div class="x cap" id=z4 style="top:1290px;left:72px;width:900px">Profile picture, stamp, sticker —<br><span style="color:#6E6A60">same idea, any size.</span></div>
</div>
<!-- final -->
<div class=L id=sf style="background:{INK}">
 <div class=x id=fw style="top:420px;left:60px">{svg_word("f", PAPER, INK, 1, 960)}</div>
 <div class=lab id=fl style="top:1010px;left:76px;color:#bdb6a6">virágbolt · budapest</div>
 <div class="x big" id=f1 style="top:1150px;left:72px;font-size:92px;color:{PAPER}">Want a logo with<br>an idea inside?</div>
 <div class="x big" id=f2 style="top:1380px;left:72px;font-size:92px;color:{RED}">Comment LOGO</div>
 <svg class=o width=1080 height=1920><path id=thr d="M-5 {Y+70} C 270 {Y+40}, 540 {Y+100}, 810 {Y+70} S 1085 {Y+70} 1085 {Y+70}" stroke="{GOLD}" stroke-width="7" fill="none" stroke-linecap="round"/></svg>
 <div class=x id=f3 style="top:1680px;left:72px;font-family:IT;font-size:30px;color:#bdb6a6">Írd kommentbe: LOGO · @azrimstudio_bp</div>
 <img src="{LOGO}" id=f4 style="position:absolute;top:1660px;right:72px;width:64px;filter:brightness(1.6)">
</div>
<script>
const $=id=>document.getElementById(id);
const E=t=>t<=0?0:t>=1?1:1-Math.pow(1-t,3);
const IO=t=>t<=0?0:t>=1?1:(t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2);
const BK=t=>{{if(t<=0)return 0;if(t>=1)return 1;const c=1.70158;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)}};
let T=0;
const vis=(id,a,b,f=.15)=>{{let o=0;if(T>=a&&T<b)o=Math.min(1,(T-a)/f,(b-T)/f);$(id).style.opacity=Math.max(0,o)}};
function rise(id,s,d=.4,dy=40){{const k=E((T-s)/d),el=$(id);el.style.opacity=k;el.style.translate=`0 ${{dy*(1-k)}}px`}}
function inout(id,a,b,d=.35,dy=40){{const k=E((T-a)/d),q=E((T-b)/.25),el=$(id);el.style.opacity=Math.max(0,k-q);el.style.translate=`0 ${{dy*(1-k)-20*q}}px`}}
function pop(id,s){{const k=BK((T-s)/.4),el=$(id);el.style.opacity=Math.min(1,Math.max(0,(T-s)/.12));el.style.scale=.6+.4*k}}
function draw(id,s,d){{const p=$(id),L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L*(1-E((T-s)/d))}}
const lerp=(a,b,k)=>a+(b-a)*k;
const mixc=(a,b,k)=>{{const h=s=>[1,3,5].map(i=>parseInt(s.substr(i,2),16));const A=h(a),B=h(b);return 'rgb('+A.map((v,i)=>Math.round(lerp(v,B[i],k))).join(',')+')'}};
function morph(pid,x,desc,bend,k,letter,bg){{
  const cx=x+50,cy=-50;
  for(let j=0;j<4;j++){{const a=(12+90*j+45)*Math.PI/180,off=10*k,q=$(pid+'q'+j);
    q.setAttribute('cx',cx+off*Math.cos(a));q.setAttribute('cy',cy+off*Math.sin(a));q.setAttribute('r',50-off);q.setAttribute('fill',mixc(letter,'{RED}',Math.min(1,k*3)))}}
  const c=$(pid+'c');c.setAttribute('r',28-5*k);c.setAttribute('fill',mixc(bg,'{INK}',Math.min(1,k*3)));
  const xm=x+11,b=bend*k,xs=xm+36*Math.min(1,k),y0=-50,y1=desc;$(pid+'st').setAttribute('d',`M${{xs}} ${{y0}} C ${{xs}} ${{y0+(y1-y0)*.35}}, ${{xm+b}} ${{y0+(y1-y0)*.55}}, ${{xm+b*.6}} ${{y1}}`);
}}
window.setT=t=>{{T=t;
 // scene windows
 vis('sw',-1,8.6,.2);vis('sb',8.6,10.9);vis('sg',10.9,13.1);vis('ss',13.1,15.2);vis('sf',15.2,99,.2);
 const dark=t>=15.2;$('tag').style.color=dark?'{PAPER}':'{INK}';$('lgtop').style.opacity=dark?0:1;
 // camera: zoomed on p1, pulls out 2.6-3.8
 const z=IO((t-2.6)/1.2),sc=lerp(4.0,1,z),tx=lerp({540-P1X:.1f},0,z),ty=lerp({880-P1Y:.1f},0,z);
 $('cam').style.transform=`translate(${{tx}}px,${{ty}}px) scale(${{sc}})`;
 // bloom p1 1.2-2.1 (with overshoot), p2 4.2-5.0
 const k1=Math.min(1.06,BK((t-1.2)/.9)),k2=Math.min(1.06,BK((t-4.2)/.8));
 morph('wp1',{XS["p1"]},{DESC1},{B1},Math.max(0,k1),'{INK}','{PAPER}');morph('wp2',{XS["p2"]},{DESC2},{B2},Math.max(0,k2),'{INK}','{PAPER}');
 // other letters appear during the pull-out
 [['wli',2.9],['wla',3.05],['wlc',3.2],['wls',3.35],['wp2',2.95]].forEach(([id,s])=>{{$(id).style.opacity=Math.max(0,Math.min(1,(t-s)/.3))}});
 inout('h1',.05,2.55);inout('h2',3.6,6.05);inout('h2b',3.8,6.05,.35,20);inout('cp1',5.2,6.05,.35,20);
 // construction guides 6.1-8.5
 inout('h3',6.15,8.45);
 ['g_x','g_base','g_c0','g_c1','g_c2','g_c3'].forEach((id,i)=>{{const p=$(id),L=p.getTotalLength();p.style.strokeDasharray=id.startsWith('g_c')?'4 5':L;
   if(!id.startsWith('g_c'))p.style.strokeDashoffset=L*(1-E((t-6.3-.12*i)/.5));p.style.opacity=t<6.3?0:(t<6.5+.12*i?Math.max(0,(t-6.3-.12*i)/.2):Math.max(0,1-(t-8.2)/.3))}});
 inout('gl1',6.8,8.45,.3,20);inout('gl2',7.1,8.45,.3,20);
 // box: spin in
 rise('k1',8.7);rise('k1b',8.9,.35,20);
 {{const k=E((t-8.6)/.9);$('bxw').style.transform=`translateY(${{(1-k)*500}}px)`;$('bx').style.transform=`scale3d(1.3,1.3,1.3) rotateX(-30deg) rotateY(${{-70+40*k+6*(t-8.6)}}deg)`}}
 // bag
 rise('k2',11.0);rise('k2b',11.2,.35,20);
 {{const k=E((t-10.9)/.9);$('bgw').style.transform=`translateY(${{(1-k)*500}}px)`;$('bg').style.transform=`scale3d(1.22,1.22,1.22) rotateX(-8deg) rotateY(${{-62+30*k+5*(t-10.9)}}deg)`}}
 // sizes
 rise('k3',13.2);pop('z1',13.5);pop('z2',13.8);pop('z3',14.1);rise('z1l',13.7,.3,10);rise('z2l',14.0,.3,10);rise('z3l',14.3,.3,10);rise('z4',14.4,.35,20);
 // final
 {{const k=BK((t-15.3)/.6);$('fw').style.opacity=Math.min(1,(t-15.3)/.2);$('fw').style.scale=.9+.1*k}}
 rise('fl',15.8,.35,15);rise('f1',16.3,.4,40);rise('f2',16.8,.4,40);draw('thr',16.5,1.4);rise('f3',17.3,.35,15);rise('f4',17.3,.35,0);
 if(t>17.3)$('f2').style.translate=`0 ${{4*Math.sin((t-17.3)*5)}}px`;
}}
</script></body></html>"""

async def main(only=None):
    out = W/"fr"; out.mkdir(exist_ok=True)
    (D/"_l03b.html").write_text(html)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto((D/"_l03b.html").as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(600)
        for i in (only if only is not None else range(int(FPS*SEC))):
            await pg.evaluate(f"setT({i/FPS})")
            await pg.screenshot(path=str(out/f"f{i:04d}.jpg"), type="jpeg", quality=93)
        await b.close()
if __name__ == "__main__":
    asyncio.run(main([int(round(float(x)*FPS)) for x in sys.argv[1:]] if len(sys.argv) > 1 else None))
