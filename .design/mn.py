"""Menu Test Nº02 — 'Your guest has 3 seconds. Watch their eyes.' Pipacs rhythm.
A cluttered menu of a fictional bistro: an illustrated eye path wanders, timer runs, 'Lost.'
Same kitchen, new menu: the eye path goes straight to the boxed hero dish. 3 rules, CTA MENU."""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).parent
W = pathlib.Path("/home/claude/work/mn"); W.mkdir(parents=True, exist_ok=True)
LOGO = pathlib.Path("/home/claude/azrimstudio/img/logo.png").as_uri()
FPS, SEC = 30, 16.0
INK, PAPER, RED, GOLD, GREEN = "#151515", "#EFEBE1", "#D7261E", "#C9A84C", "#1E7A4B"
T1, T2, T3, T4, END = 1.2, 4.9, 6.0, 9.9, 12.6

SECS = [("Starters", ["Libamájpástétom", "Hideg gyümölcsleves", "Rántott camembert", "Tatárbifsztek", "Házi kenyér, vaj", "Padlizsánkrém"]),
        ("Soups", ["Gulyásleves", "Újházi tyúkhúsleves", "Gombaleves", "Halászlé", "Hagymaleves", "Babgulyás"]),
        ("Mains", ["Kacsamell, vörös káposzta", "Rántott szelet", "Pörkölt galuskával", "Lazacfilé", "Töltött paprika", "Rakott krumpli"]),
        ("Desserts", ["Somlói galuska", "Gesztenyepüré", "Túrós palacsinta", "Rétes", "Dobos torta", "Fagylalt"])]
PR = ["2 890", "1 990", "3 190", "4 490", "990", "2 290", "2 190", "2 590", "1 890", "3 490", "1 790", "2 390",
      "6 490", "4 290", "4 590", "5 990", "3 990", "3 590", "1 990", "1 690", "1 890", "1 590", "1 990", "1 290"]
bad = ""; k = 0
for name, items in SECS:
    bad += f'<div style="font-family:Allura;font-size:40px;line-height:1.1;color:#8a6d4a;text-align:center;margin:6px 0 2px">{name}</div>'
    for it in items:
        bad += (f'<div style="display:flex;font-family:IS;font-style:italic;font-size:22px;line-height:1.42;color:#6b5a48">'
                f'<span>{it}</span><span style="flex:1;border-bottom:2px dotted #b9a68a;margin:0 8px 9px"></span><span>{PR[k]} Ft</span></div>'); k += 1
GOOD = [("Mains", [("Kacsamell", "vörös káposzta, burgonyapüré", "6490", True), ("Pörkölt", "házi galuska", "4590", False), ("Lazacfilé", "citromos rizs", "5990", False)]),
        ("Soups", [("Gulyásleves", "", "2190", False), ("Halászlé", "", "3490", False)]),
        ("Desserts", [("Somlói galuska", "", "1990", False), ("Rétes", "", "1590", False)])]
good = ""
for name, items in GOOD:
    good += f'<div style="font-family:AN;text-transform:uppercase;font-size:50px;line-height:1.1;letter-spacing:.06em;color:{INK};margin:34px 0 14px">{name}</div>'
    for n, sub, p, hero in items:
        inner = (f'<div style="font-family:IT;font-weight:700;font-size:{50 if hero else 40}px;line-height:1.2;color:{INK}">{n} <span style="font-weight:400;color:#6d675c">{p}</span></div>'
                 + (f'<div style="font-family:IT;font-size:28px;line-height:1.3;color:#6d675c">{sub}</div>' if sub else ""))
        if hero:
            good += (f'<div id=hero style="border:5px solid {GOLD};padding:20px 24px;margin:26px 0 18px;position:relative">'
                     f'<div class=lab style="position:absolute;top:-17px;left:18px;background:#FBF8F1;padding:0 10px;color:#9a7d2c;font-size:22px">Chef’s pick</div>{inner}</div>')
        else:
            good += f'<div style="margin:0 0 20px">{inner}</div>'
RULES = [("1", "Box one hero dish."), ("2", "Kill the dot leaders."), ("3", "Fewer items, bigger.")]
rules = "".join(f'<div class="x rule" id=r{k} style="top:{620+k*200}px;left:72px"><span style="color:{GOLD};margin-right:28px">{n}</span>{t}</div>' for k, (n, t) in enumerate(RULES))

html = f"""<!doctype html><html><head><link rel=stylesheet href="v2.css"><style>
html,body{{width:1080px;height:1920px;overflow:hidden;margin:0}}
#bg{{position:absolute;inset:0;background:#D9CFBE}}
.x{{position:absolute}} .lab{{font-family:RC;font-size:24px;letter-spacing:.08em;text-transform:uppercase}}
.big{{font-family:AN;text-transform:uppercase;line-height:1.06;letter-spacing:.005em;color:{INK}}}
.cap{{font-family:IT;font-weight:600;font-size:46px;line-height:1.2;color:{INK}}}
.rule{{font-family:AN;text-transform:uppercase;font-size:86px;line-height:1.1;color:{PAPER}}}
.card{{position:absolute;left:150px;top:640px;width:780px;height:1120px;box-shadow:0 30px 60px rgba(0,0,0,.18);overflow:hidden}}
</style></head><body>
<div id=bg></div>
<div class=lab id=tag style="top:150px;left:72px;color:{INK};z-index:30">Menu test · Nº02</div>
<img src="{LOGO}" id=lgtop style="position:absolute;top:138px;right:72px;width:56px;z-index:30">
<div class=card id=mbad style="background:#F3EBDD;padding:40px 70px;box-sizing:border-box">
 <div style="font-family:Allura;font-size:64px;line-height:1.1;color:#8a6d4a;text-align:center">Kert Bisztró</div>{bad}</div>
<div class=card id=mgood style="background:#FBF8F1;padding:44px 72px;box-sizing:border-box">
 <div style="display:flex;justify-content:space-between;align-items:baseline"><div style="font-family:AN;font-size:66px;line-height:1.05;color:{INK}">KERT</div><div class=lab style="color:#6d675c">bisztró · Budapest</div></div>{good}</div>
<svg id=gz data-qa="shape" class=x style="left:0;top:0;z-index:20" width=1080 height=1920></svg>
<div class="x lab" id=gzl style="left:150px;top:1786px;color:#5c554a;z-index:20">eye path · illustration</div>
<div id=tmr class=x style="left:72px;top:500px;width:936px;height:90px;z-index:25">
 <div class=lab style="color:{INK}">time to decide</div>
 <div id=tval class="x big" style="right:0;top:-20px;font-size:64px">0.0 s</div></div>
<div class="x big" id=h1 style="top:220px;left:72px;font-size:112px">Your guest has 3 s.<br>Watch their eyes.</div>
<div class="x big" id=h2 style="top:220px;left:72px;font-size:112px"><span style="color:{RED}">Lost.</span> So they<br>play it safe.</div>
<div class="x big" id=h3 style="top:220px;left:72px;font-size:112px">Same kitchen.<br>New menu.</div>
<div class="x big" id=h4 style="top:220px;left:72px;font-size:112px">Straight to the<br><span style="color:{GREEN}">dish you sell.</span></div>
<div id=stamp data-qa="overlap" class="x big" style="left:560px;top:1120px;font-size:120px;color:{RED};border:10px solid {RED};padding:4px 26px;rotate:-10deg;z-index:26;opacity:0">LOST</div>
<div id=pr class=x style="inset:0;background:{INK};opacity:0;z-index:40">
 <div class="x big" style="top:220px;left:72px;font-size:116px;color:{PAPER}">3 rules for<br>a menu that sells</div>
 {rules}
</div>
<div id=cta class=x style="inset:0;background:{INK};opacity:0;z-index:41">
 <div class="x big" id=c1 style="top:300px;left:72px;font-size:104px;color:{PAPER}">Your menu is<br>a salesperson.</div>
 <div class="x cap" id=c2 style="top:580px;left:76px;width:900px;font-weight:400;color:#d8ccb8">Send me a photo of yours. I’ll mark the one change that helps it sell. Free.</div>
 <div class="x big" id=c3 style="top:860px;left:72px;font-size:260px;color:{GOLD}">MENU</div>
 <div class="x cap" id=c4 style="top:1180px;left:76px;font-size:32px;font-weight:400;color:#8c877c">Írd kommentbe: MENU — küldd el az étlapod fotóját.</div>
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
const T1={T1},T2={T2},T3={T3},T4={T4},END={END};
// wandering path over the busy menu (page coords)
const PB=[[540,760],[300,900],[760,1010],[420,1180],[700,1330],[260,1450],[620,1560],[380,1300],[800,820],[500,1660],[300,1080],[700,1180]];
function cr(P,u){{const n=P.length-1,s=Math.min(n-1e-6,Math.max(0,u*n)),i=Math.floor(s),f=s-i;
 const p0=P[Math.max(0,i-1)],p1=P[i],p2=P[i+1],p3=P[Math.min(n,i+2)];
 const c=(a,b,c2,d)=>.5*((2*b)+(-a+c2)*f+(2*a-5*b+4*c2-d)*f*f+(-a+3*b-3*c2+d)*f*f*f);
 return [c(p0[0],p1[0],p2[0],p3[0]),c(p0[1],p1[1],p2[1],p3[1])]}}
let HX=540,HY=1000;
function gaze(t){{
 if(t<T2) return cr(PB,Math.max(0,(t-T1)/(T2-T1)));
 const a=[830,1600],k=IO((t-T3-.3)/.7); return [a[0]+(HX-a[0])*k,a[1]+(HY-a[1])*k]}}
window.setT=t=>{{T=t;
 const r=$('hero').getBoundingClientRect(); HX=r.left+r.width*.87; HY=r.top+r.height*.5;
 // menus: busy until T2, then slide/swap to clean
 const sw=IO((t-T2)/.55);
 $('mbad').style.transform=`translateX(${{-1100*sw}}px) rotate(${{-4*sw}}deg)`;
 $('mgood').style.transform=`translateX(${{1100*(1-sw)}}px) rotate(${{4*(1-sw)}}deg)`;
 // gaze dot + trail
 let s='';const on=(t>=T1&&t<T2-.05)||(t>=T3+.3&&t<T4-.2);
 if(on){{for(let k=14;k>=0;k--){{const tt=t-k*.035;const ok=(tt>=T1&&tt<T2)||(tt>=T3+.3);if(!ok)continue;const [x,y]=gaze(tt);
   s+=`<circle cx="${{x}}" cy="${{y}}" r="${{k?18-k:24}}" fill="{RED}" opacity="${{k?(.5-k*.03):.9}}"/>`}}
   const [x,y]=gaze(t);s+=`<circle cx="${{x}}" cy="${{y}}" r="40" fill="none" stroke="{RED}" stroke-width="5"/>`}}
 $('gz').innerHTML=s;$('gzl').style.opacity=on?1:0;
 // hero box pulse when gaze lands
 {{const k=BK((t-T3-1.0)/.4);$('hero').style.background=t>T3+1?`rgba(201,168,76,${{.22*Math.min(1,k)}})`:'transparent';$('hero').style.scale=t>T3+1&&t<T3+1.4?1+.04*Math.sin(Math.PI*(t-T3-1)/.4):1}}
 // timer
 let tv=0; if(t<T1)tv=0; else if(t<T2)tv=(t-T1)*1.5; else if(t<T3+.3)tv=0; else tv=Math.min(.8,(t-T3-.3)*1.15);
 $('tval').textContent=tv.toFixed(1)+' s';$('tval').style.color=(t<T2&&tv>3)?'{RED}':(t>=T3+.3&&tv>=.8?'{GREEN}':'{INK}');
 $('tmr').style.opacity=t<T4-.1?1:0;
 // stamp
 {{const k=BK((t-3.5)/.3),on2=t>3.5&&t<T2;$('stamp').style.opacity=on2?1:0;$('stamp').style.scale=on2?(1.6-.6*k):1}}
 inout('h1',0,2.9,.25,60);inout('h2',3.05,T2+.1,.25,60);inout('h3',T2+.3,T3+1.0,.25,60);inout('h4',T3+1.15,T4-.1,.25,60);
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
    (D/"_mn.html").write_text(html)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto((D/"_mn.html").as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(600)
        for i in (only if only is not None else range(int(FPS*SEC))):
            await pg.evaluate(f"setT({i/FPS})")
            await pg.screenshot(path=str(out/f"f{i:04d}.jpg"), type="jpeg", quality=90)
        await b.close()
if __name__ == "__main__":
    asyncio.run(main([int(round(float(x)*FPS)) for x in sys.argv[1:]] if len(sys.argv) > 1 else None))
