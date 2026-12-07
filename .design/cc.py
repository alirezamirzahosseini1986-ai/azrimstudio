"""Brand Doctor Nº04 (rebuilt) — 'The 1-second card test'. Quiz format: each bad card flashes for one second,
the viewer is asked one question they can't answer, then a redesigned card (each with its own design voice) answers it.
Fictional businesses."""
import asyncio, pathlib, sys, re
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).parent
W = pathlib.Path("/home/claude/work/cc"); W.mkdir(parents=True, exist_ok=True)
LOGO = pathlib.Path("/home/claude/azrimstudio/img/logo.png").as_uri()
FPS, SEC = 30, 22.0
GOLD, PAPER, INK, YEL = "#C9A84C", "#EFEBE1", "#151515", "#FFC94A"

# --- the three original (bad) cards, reused from bd04 (760x460 content) ---
src = (D/"bd04.py").read_text().split("SCENES = [")[0]
src = re.sub(r'def board\(inner, extra=""\):\n    return .*\n', "def board(inner, extra=''):\n    return inner\n", src)
ns = {"__file__": str(D/"bd04.py")}; exec(src, ns)
BAD = [ns["B1"], ns["B2"], ns["B3"]]

CW, CH = 900, 560
def bad(i, inner):
    return (f'<div class=cface style="background:#fff"><div style="position:absolute;left:0;top:0;width:760px;height:460px;transform:scale({CW/760:.4f},{CH/460:.4f});transform-origin:0 0;overflow:hidden">{inner}</div></div>')

K_MARK = f'''<svg width="150" height="150" viewBox="0 0 100 100">
<rect x="14" y="8" width="16" height="84" fill="{YEL}"/>
<path d="M30 52 L66 16" stroke="#fff" stroke-width="16" fill="none"/><rect x="58" y="4" width="26" height="12" transform="rotate(-45 71 10)" fill="#fff"/>
<path d="M30 52 L66 88" stroke="#fff" stroke-width="16" fill="none"/><rect x="58" y="84" width="26" height="12" transform="rotate(45 71 90)" fill="#fff"/>
<path d="M78 70 C 78 70, 90 84, 90 90 A 12 12 0 0 1 66 90 C 66 84, 78 70, 78 70 Z" fill="{YEL}" transform="translate(4,-8) scale(.9)"/></svg>'''
GOOD = [
 # 1 plumber — sign-painter / pictogram voice
 f'''<div class=cface style="background:#0D3B66;color:#fff">
 <div style="position:absolute;left:56px;top:56px">{K_MARK}</div>
 <div style="position:absolute;left:240px;top:66px;font-family:AB;font-size:72px;line-height:1.05;letter-spacing:.01em">KOVÁCS</div>
 <div style="position:absolute;left:244px;top:156px;font-family:BG;font-weight:400;font-size:34px;color:#b9d6f2">plumber · Budapest · 0–24</div>
 <div style="position:absolute;left:56px;bottom:70px;font-family:UB;font-weight:700;font-size:76px;line-height:1.1;color:{YEL};white-space:nowrap">+36 30 111 2233</div>
 </div>''',
 # 2 salon — fashion / Didone voice
 f'''<div class=cface style="background:#F4D3D8;color:#3B1F2B">
 <div style="position:absolute;left:0;right:0;top:52px;text-align:center;font-family:BM;font-weight:700;font-style:italic;font-size:230px;line-height:1.1">Lina</div>
 <div style="position:absolute;left:250px;right:250px;top:345px;height:2px;background:#3B1F2B"></div>
 <div style="position:absolute;left:0;right:0;top:372px;text-align:center;font-family:SY;font-weight:700;font-size:30px;letter-spacing:.32em">HAIR &amp; BEAUTY</div>
 <div style="position:absolute;left:0;right:0;bottom:44px;text-align:center;font-family:BG;font-weight:400;font-size:28px">book on Instagram · @lina.hair</div>
 </div>''',
 # 3 café loyalty — warm, crafted voice
 f'''<div class=cface style="background:#E9DCC4;color:#6B3E26">
 <div style="position:absolute;left:56px;top:40px;font-family:FR;font-weight:900;font-size:96px;line-height:1.1">kanál</div>
 <div style="position:absolute;left:60px;top:168px;font-family:FR;font-weight:400;font-style:italic;font-size:46px;line-height:1.2">Your 10th coffee is on us.</div>
 <div style="position:absolute;left:58px;top:280px;display:grid;grid-template-columns:repeat(5,120px);gap:36px 34px">{"".join(f'<div class=stp id=sp{i} style="position:relative;width:120px;height:84px;border-radius:42px;border:4px solid #6B3E26;display:flex;align-items:center;justify-content:center">' + (f'<svg id=spn{i} width=70 height=40 viewBox="0 0 70 40" style="opacity:{1 if i < 3 else 0}"><ellipse cx=16 cy=20 rx=14 ry=11 fill="#6B3E26"/><rect x=26 y=17 width=42 height=6 rx=3 fill="#6B3E26"/></svg>' if i < 9 else f'<span style="font-family:FR;font-weight:900;font-size:34px">10</span>') + '</div>' for i in range(10))}</div>
 </div>''',
]
ROUNDS = [  # t0, question, answer line (after flash), fix line
 (0.0, "Remember the<br>phone number.", "What was it?", "Three numbers, four fonts.<br>Nobody remembers.", "One number. Big enough to dial."),
 (6.4, "What’s the salon<br>called?", "Read it?", "Script at arm’s length<br>is decoration, not a name.", "A name you can say out loud."),
 (12.4, "What do you<br>get for free?", "Found it?", "It’s in there. Line 17.<br>Nobody looks.", "One promise. Ten stamps."),
]
END = 18.6
def rnd(k):
    t0, q, a, why, fix = ROUNDS[k]
    return (f'<div class="x lab" id=rl{k} style="top:150px;left:76px;color:{GOLD}">1-second card test · {k+1}/3</div>'
            f'<div class="x hd" id=q{k} style="top:200px;left:72px">{q}</div>'
            f'<div class="x hd" id=a{k} style="top:200px;left:72px;color:{YEL}">{a}</div>'
            f'<div class="x sub" id=w{k} style="top:1290px;left:76px;width:930px">{why}</div>'
            f'<div class="x sub" id=f{k} style="top:1290px;left:76px;width:930px;color:#fff">{fix}</div>'
            f'<div class=stage><div class=card3d id=cb{k}>{bad(k, BAD[k])}</div><div class=card3d id=cg{k}>{GOOD[k]}</div></div>'
            f'<div class="x" id=cnt{k} style="top:420px;left:76px;font-family:RC;font-size:30px;color:#8a93a0"></div>'
            f'<div class="x" id=qm{k} style="top:560px;left:0;width:1080px;text-align:center;font-family:BG;font-weight:800;font-size:460px;line-height:1.1;color:{YEL}">?</div>')

html = f"""<!doctype html><html><head><link rel=stylesheet href="v2.css"><link rel=stylesheet href="v3fonts.css"><style>
html,body{{width:1080px;height:1920px;overflow:hidden;margin:0}}
body{{background:radial-gradient(ellipse 70% 45% at 50% 48%,#2c333d,#14181d 75%)}}
.x{{position:absolute}} .lab{{font-family:RC;font-size:26px;letter-spacing:.1em;text-transform:uppercase}}
.hd{{font-family:BG;font-weight:800;font-size:100px;line-height:1.06;letter-spacing:-.02em;color:{PAPER}}}
.sub{{font-family:BG;font-weight:400;font-size:44px;line-height:1.25;color:#c9cfd6}}
.stage{{position:absolute;left:0;top:0;width:1080px;height:1920px;perspective:1800px;perspective-origin:540px 900px;pointer-events:none}}
.card3d{{position:absolute;left:{(1080-CW)//2}px;top:{920-CH//2}px;width:{CW}px;height:{CH}px;transform-style:preserve-3d;opacity:0}}
.cface{{position:absolute;inset:0;overflow:hidden;border-radius:10px;box-shadow:0 50px 60px -30px rgba(0,0,0,.75),0 2px 0 rgba(255,255,255,.08) inset}}
.cface:after{{content:"";position:absolute;inset:0;background:linear-gradient(115deg,rgba(255,255,255,.16),transparent 40%,transparent 70%,rgba(0,0,0,.08));pointer-events:none}}
</style></head><body>
<div class="x lab" id=tag style="top:96px;left:76px;color:#8a93a0">Brand Doctor · Nº04 · Business cards</div>
<img src="{LOGO}" style="position:absolute;top:80px;right:72px;width:56px">
{''.join(rnd(k) for k in range(3))}
<div id=cta class=x style="inset:0;background:{INK};opacity:0">
 <div class="x hd" id=c1 style="top:300px;left:72px;font-size:110px">Would your card<br>pass the test?</div>
 <div class="x sub" id=c2 style="top:590px;left:76px;width:900px">Comment CARD and send me a photo of yours. I’ll tell you the one thing to cut. Free.</div>
 <div class="x" id=c3 style="top:860px;left:72px;font-family:UB;font-weight:900;font-size:190px;line-height:1.1;color:{GOLD}">CARD</div>
 <div class="x sub" id=c4 style="top:1150px;left:76px;font-size:32px;color:#8c877c">Írd kommentbe: CARD — küldd el a névjegykártyád fotóját.</div>
 <svg class=x style="left:0;top:0" width=1080 height=1920><path id=thr d="M-5 1536 C 270 1506, 540 1566, 810 1536 S 1085 1536 1085 1536" stroke="{GOLD}" stroke-width="7" fill="none" stroke-linecap="round"/></svg>
 <div class="x lab" id=c5 style="top:1680px;left:76px;color:#bdb6a6">Azrim Studio · @azrimstudio_bp</div>
 <img src="{LOGO}" id=c6 style="position:absolute;top:1660px;right:72px;width:64px">
</div>
<script>
const $=id=>document.getElementById(id);
const E=t=>t<=0?0:t>=1?1:1-Math.pow(1-t,3);
const EI=t=>t<=0?0:t>=1?1:t*t;
const BK=t=>{{if(t<=0)return 0;if(t>=1)return 1;const c=1.70158;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)}};
let T=0;
function win(id,a,b,d=.3,dy=40){{const k=E((T-a)/d),q=E((T-b)/.2),el=$(id);el.style.opacity=Math.max(0,k-q);el.style.translate=`0 ${{dy*(1-k)-24*q}}px`}}
const R={[r[0] for r in ROUNDS]}, END={END};
window.setT=t=>{{T=t;
 R.forEach((s,k)=>{{const e=k<2?R[k+1]-.1:END-.1;
   // timeline within a round (relative): q 0–1.9 | flash 0.5–1.5 | a 1.9–2.9 | why (bad card back) 2.9–3.8 | fix 3.9–e
   win('rl'+k,s,e,.25,15); win('q'+k,s,s+1.85,.25,40); win('a'+k,s+1.95,s+3.75,.2,30); win('w'+k,s+2.95,s+3.75,.25,20); win('f'+k,s+4.05,e,.3,20);
   {{const a0=s+1.95,qk=BK((t-a0)/.35),qo=(t>=a0&&t<s+2.85)?Math.min(1,(t-a0)/.08,(s+2.85-t)/.1):0;const q=$('qm'+k);q.style.opacity=qo;q.style.scale=.5+.5*qk;q.style.rotate=`${{Math.sin((t-a0)*9)*4}}deg`}}
   // countdown during the flash
   const c=$('cnt'+k), fl=t-s-.5; c.textContent=(fl>=0&&fl<1)?'1 second…':''; c.style.opacity=(fl>=0&&fl<1)?1:0;
   // bad card: flash in (0.5–1.5), flip away, return small for 'why' (2.9–3.8), then fall away
   const cb=$('cb'+k); let o=0,ry=0,rx=16,rz=-3,sc=1,ty=0;
   if(t>=s+.5&&t<s+1.5){{const k1=E((t-s-.5)/.2);o=1;ry=-70*(1-k1);}}
   else if(t>=s+1.5&&t<s+1.75){{const k2=EI((t-s-1.5)/.25);o=1;ry=90*k2;}}
   else if(t>=s+2.9&&t<s+3.85){{const k3=E((t-s-2.9)/.25),k4=EI((t-s-3.6)/.25);o=1;ry=-60*(1-k3)+90*k4;rx=8;}}
   cb.style.opacity=o;cb.style.transform=`translateY(${{ty}}px) rotateX(${{rx}}deg) rotateY(${{ry}}deg) rotateZ(${{rz}}deg) scale(${{sc}})`;
   // good card: flips in at 3.85 and floats
   const cg=$('cg'+k); if(t>=s+3.85&&t<e+.1){{const k5=BK((t-s-3.85)/.55),fl2=Math.sin((t-s)*1.6)*2;cg.style.opacity=Math.min(1,(t-s-3.85)/.1);
     cg.style.transform=`rotateX(${{10+fl2}}deg) rotateY(${{-90*(1-k5)+4}}deg) rotateZ(2deg)`;}} else cg.style.opacity=0;
 }});
 // stamps fill in round 3
 for(let i=3;i<9;i++){{const el=document.getElementById('sp'+i);if(!el)continue;const on=t>R[2]+4.6+(i-3)*.14;document.getElementById('spn'+i).style.opacity=on?1:0;el.style.scale=on?(t<R[2]+4.6+(i-3)*.14+.12?1.12:1):1}}
 $('cta').style.opacity=Math.min(1,Math.max(0,(t-END)/.25));
 win('c1',END+.2,99,.35,40);win('c2',END+.5,99,.35,20);
 {{const k=BK((t-END-.8)/.45),el=$('c3');el.style.opacity=Math.min(1,Math.max(0,(t-END-.8)/.1));el.style.scale=.6+.4*k}}
 win('c4',END+1.1,99,.3,15);win('c5',END+1.3,99,.3,10);win('c6',END+1.3,99,.3,0);
 {{const p=$('thr'),L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L*(1-E((t-END-.9)/1.2))}}
}};
</script></body></html>"""

async def main(only=None):
    out = W/"fr"; out.mkdir(exist_ok=True)
    (D/"_cc.html").write_text(html)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto((D/"_cc.html").as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(800)
        for i in (only if only is not None else range(int(FPS*SEC))):
            await pg.evaluate(f"setT({i/FPS})")
            await pg.screenshot(path=str(out/f"f{i:04d}.jpg"), type="jpeg", quality=93)
        await b.close()
if __name__ == "__main__":
    asyncio.run(main([int(round(float(x)*FPS)) for x in sys.argv[1:]] if len(sys.argv) > 1 else None))
