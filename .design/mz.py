"""Packaging Nº01 — 'Same candle. Three wraps.' Fictional Budapest candle & honey shop 'Méz & Fény'.
3D packaging showcase + vote CTA (comment 1, 2 or 3). Own identity: hexagon cell + flame mark, Syne/Unbounded type."""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).parent
W = pathlib.Path("/home/claude/work/mz"); W.mkdir(parents=True, exist_ok=True)
LOGO = pathlib.Path("/home/claude/azrimstudio/img/logo.png").as_uri()
FPS, SEC = 30, 19.0
HONEY, INK, CREAM, GOLD, KRAFT, BLACK = "#E8A93B", "#1B1712", "#F3EBDD", "#C9A84C", "#C59A6A", "#141414"

def mark(size, col=INK, flame=HONEY):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 100 100"><polygon points="50,4 90,27 90,73 50,96 10,73 10,27" fill="none" stroke="{col}" stroke-width="7"/>'
            f'<path d="M50 24 C 62 40, 66 52, 60 64 A 12 12 0 0 1 40 64 C 34 52, 38 40, 50 24 Z" fill="{flame}"/><rect x="47" y="66" width="6" height="14" fill="{col}"/></svg>')
def word(size, col=INK):
    return f'<div style="font-family:SY;font-weight:800;font-size:{size}px;letter-spacing:.14em;color:{col};white-space:nowrap">MÉZ &amp; FÉNY</div>'
HEX = "data:image/svg+xml," + "".join({'<':'%3C','>':'%3E','#':'%23','"':"'"}.get(c, c) for c in
      f'<svg xmlns="http://www.w3.org/2000/svg" width="60" height="104" viewBox="0 0 60 104"><g fill="none" stroke="{GOLD}" stroke-width="2"><polygon points="30,2 58,18 58,50 30,66 2,50 2,18"/><polyline points="30,66 30,102"/><polyline points="58,50 58,86"/><polyline points="2,50 2,86"/></g></svg>')
PAT = "data:image/svg+xml," + "".join({'<':'%3C','>':'%3E','#':'%23','"':"'"}.get(c, c) for c in
      f'<svg xmlns="http://www.w3.org/2000/svg" width="120" height="120" viewBox="0 0 120 120"><rect width="120" height="120" fill="{HONEY}"/>'
      f'<g transform="translate(14,14) scale(.38)"><polygon points="50,4 90,27 90,73 50,96 10,73 10,27" fill="none" stroke="{INK}" stroke-width="7"/><path d="M50 24 C 62 40, 66 52, 60 64 A 12 12 0 0 1 40 64 C 34 52, 38 40, 50 24 Z" fill="{CREAM}"/></g>'
      f'<g transform="translate(74,74) scale(.38)"><polygon points="50,4 90,27 90,73 50,96 10,73 10,27" fill="none" stroke="{INK}" stroke-width="7"/><path d="M50 24 C 62 40, 66 52, 60 64 A 12 12 0 0 1 40 64 C 34 52, 38 40, 50 24 Z" fill="{CREAM}"/></g></svg>')

def box(bid, w, h, d, front, side, top, back=None, extra=""):
    f = lambda W_, H_, tf, bg, inner="", shade=0: (f'<div style="position:absolute;left:50%;top:50%;width:{W_}px;height:{H_}px;margin:-{H_/2}px 0 0 -{W_/2}px;transform:{tf};{bg};backface-visibility:hidden">'
                                                   f'{inner}<div style="position:absolute;inset:0;background:rgba(0,0,0,{shade})"></div></div>')
    return (f'<div id={bid} class=obj>'
            + f(w, h, f"translateZ({d/2}px)", front[0], front[1], 0)
            + f(d, h, f"rotateY(90deg) translateZ({w/2}px)", side, "", .22)
            + f(w, h, f"rotateY(180deg) translateZ({d/2}px)", back or side, "", .3)
            + f(d, h, f"rotateY(-90deg) translateZ({w/2}px)", side, "", .22)
            + f(w, d, f"rotateX(90deg) translateZ({h/2}px)", top[0], top[1], -0.0)
            + extra + '</div>')

kraft = f"background:{KRAFT};background-image:radial-gradient(rgba(0,0,0,.06) 1px,transparent 1.5px);background-size:7px 7px"
# 1 kraft bag + sticker
B1 = box("o1", 300, 380, 150,
         (kraft, f'<div id=stk style="position:absolute;left:50%;top:120px;width:130px;height:130px;margin-left:-65px;border-radius:50%;background:{CREAM};display:flex;align-items:center;justify-content:center;box-shadow:0 2px 4px rgba(0,0,0,.2)">{mark(84)}</div>'),
         kraft, (kraft, ""),
         extra=f'<svg style="position:absolute;left:50%;top:50%;margin:-310px 0 0 -150px;transform:translateZ(60px)" width="300" height="130"><path d="M90 128 C 90 20, 210 20, 210 128" stroke="{INK}" stroke-width="7" fill="none"/></svg>')
# 2 pattern box + ribbon
rib_v = f'<div style="position:absolute;top:0;bottom:0;left:50%;width:34px;margin-left:-17px;background:{INK}"></div>'
rib_h = f'<div style="position:absolute;left:0;right:0;top:50%;height:34px;margin-top:-17px;background:{INK}"></div>'
pat = f"background:url(&quot;{PAT}&quot;) 0 0/120px 120px"
tag = f'<div id=tg2 style="position:absolute;left:50%;top:50%;width:150px;height:84px;margin:-42px 0 0 30px;background:{CREAM};transform:rotate(-12deg);display:flex;align-items:center;justify-content:center;box-shadow:0 3px 6px rgba(0,0,0,.25)">{word(15)}</div>'
B2 = box("o2", 340, 220, 340, (pat, rib_v), pat, (pat, rib_v + rib_h + tag))
# 3 black box with gold honeycomb + lid that lifts; candle inside
blk = f"background:{BLACK} url(&quot;{HEX}&quot;) 0 0/60px 104px"
front3 = (f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,transparent 60%,rgba(0,0,0,.4))"></div>'
          f'<div style="position:absolute;left:0;right:0;bottom:26px;display:flex;justify-content:center">{word(18, GOLD)}</div>')
B3 = box("o3", 320, 200, 320, (blk, front3), f"background:{BLACK}", (f"background:{BLACK}", ""))
LID = box("o3lid", 334, 60, 334, (f"background:{BLACK}", f'<div style="position:absolute;inset:6px;border:2px solid {GOLD}"></div>'), f"background:{BLACK}",
          (blk, f'<div style="position:absolute;left:50%;top:50%;margin:-60px 0 0 -60px">{mark(120, GOLD, GOLD)}</div>'))
CANDLE = (f'<div id=cdl class=obj style="width:0;height:0"><div style="position:absolute;left:-80px;top:-120px;width:160px;height:200px;border-radius:12px/22px;background:linear-gradient(90deg,#e9dcc0,#fff6e6 45%,#d8c7a6)"></div>'
          f'<div style="position:absolute;left:-4px;top:-150px;width:8px;height:34px;background:#333"></div>'
          f'<div id=flm style="position:absolute;left:-16px;top:-200px;width:32px;height:56px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;background:radial-gradient(circle at 50% 70%,#fff8d0,{HONEY} 55%,#d9601a);box-shadow:0 0 40px 14px rgba(232,169,59,.55)"></div></div>')

SC = [(2.0, "1", "Bag + sticker.", "Fine. Forgettable."),
      (5.6, "2", "Pattern + ribbon.", "Now it looks like a gift."),
      (9.2, "3", "A box that opens<br>like a moment.", "Black, gold honeycomb, the candle rises.")]
END_V, END = 13.4, 16.2
txt = "".join(f'<div class="x lab" id=n{k} style="top:180px;left:76px;color:{GOLD}">Wrap {n} / 3</div>'
              f'<div class="x hd" id=t{k} style="top:230px;left:72px">{t}</div>'
              f'<div class="x sub" id=s{k} style="top:1440px;left:76px;width:930px">{s}</div>' for k, (t0, n, t, s) in enumerate(SC))
nums = "".join(f'<div class="x num" id=v{k} style="top:1280px;left:{[150,450,750][k]}px">{k+1}</div>' for k in range(3))

html = f"""<!doctype html><html><head><link rel=stylesheet href="v2.css"><link rel=stylesheet href="v3fonts.css"><style>
html,body{{width:1080px;height:1920px;overflow:hidden;margin:0}}
body{{background:radial-gradient(ellipse 65% 40% at 50% 55%,#3a2f22,#16120d 75%)}}
.x{{position:absolute}} .lab{{font-family:RC;font-size:26px;letter-spacing:.1em;text-transform:uppercase}}
.hd{{font-family:UB;font-weight:700;font-size:78px;line-height:1.12;color:{CREAM}}}
.sub{{font-family:BG;font-weight:400;font-size:42px;line-height:1.25;color:#d8ccb8}}
.num{{width:180px;text-align:center;font-family:UB;font-weight:900;font-size:120px;line-height:1.1;color:{HONEY};opacity:0}}
.stage{{position:absolute;inset:0;perspective:1600px;perspective-origin:540px 760px;pointer-events:none}}
.obj{{position:absolute;left:540px;top:980px;width:0;height:0;transform-style:preserve-3d}}
#floor{{position:absolute;left:90px;right:90px;top:1150px;height:120px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.55),transparent)}}
</style></head><body>
<div class="x lab" id=tag style="top:96px;left:76px;color:#a89a84">Packaging Nº01 · Méz &amp; Fény candles</div>
<img src="{LOGO}" style="position:absolute;top:80px;right:72px;width:56px">
<div class="x hd" id=h0 style="top:200px;left:72px;font-size:96px">Same candle.<br><span style="color:{HONEY}">Three wraps.</span></div>
{txt}
<div class="x hd" id=hv style="top:200px;left:72px;font-size:84px">Which one gets<br><span style="color:{HONEY}">2 000 Ft more?</span></div>
<div id=floor></div>
<div class=stage><div id=world style="position:absolute;inset:0;transform-style:preserve-3d">{B1}{B2}{B3}{LID}{CANDLE}</div></div>
{nums}
<div class="x sub" id=hvs style="top:1450px;left:76px;width:930px">Comment 1, 2 or 3.</div>
<div id=cta class=x style="inset:0;background:{INK};opacity:0">
 <div class="x hd" id=c1 style="top:300px;left:72px;font-size:92px">Packaging sells<br>before the product.</div>
 <div class="x sub" id=c2 style="top:690px;left:76px;width:900px">Vote 1, 2 or 3 in the comments. Shop owner? DM BOX — I’ll sketch a wrap for your product. Free.</div>
 <div class="x" id=c3 style="top:930px;left:72px;font-family:UB;font-weight:900;font-size:230px;line-height:1.1;color:{HONEY}">BOX</div>
 <div class="x sub" id=c4 style="top:1240px;left:76px;font-size:32px;color:#8c877c">Melyik ér 2000 Ft-tal többet? Írd meg: 1, 2 vagy 3.</div>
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
function win(id,a,b,d=.3,dy=40){{const k=E((T-a)/d),q=E((T-b)/.2),el=$(id);el.style.opacity=Math.max(0,k-q);el.style.translate=`0 ${{dy*(1-k)-24*q}}px`}}
const S={[s[0] for s in SC]}, EV={END_V}, END={END};
const LX=[-330,0,330];
function place(id,x,y,s,ry,o){{const el=$(id);el.style.opacity=o;el.style.transform=`translate3d(${{x}}px,${{y}}px,0) rotateX(-18deg) rotateY(${{ry}}deg) scale3d(${{s}},${{s}},${{s}})`}}
window.setT=t=>{{T=t;
 win('h0',0,S[0]-.1,.3,40);
 S.forEach((s,k)=>{{const e=k<2?S[k+1]-.1:EV-.1;win('n'+k,s,e,.25,15);win('t'+k,s,e,.3,40);win('s'+k,s+.3,e,.3,20)}});
 win('hv',EV,END-.1,.3,40);win('hvs',EV+.4,END-.1,.3,20);
 // objects: lineup (0-2), focus k (S[k]..), lineup again (EV..)
 for(let k=0;k<3;k++){{
   const ids=k<2?['o'+(k+1)]:['o3','o3lid','cdl'];
   let x=LX[k],y=20,s=.55,ry=-28+6*Math.sin(t*.8+k),o=1;
   const fs=S[k], fe=k<2?S[k+1]:EV;
   if(t>=S[0]-.2&&t<EV){{ // focus phase
     if(t>=fs-.2&&t<fe){{const a=IO((t-fs+.2)/.5);x=LX[k]*(1-a)-(k===2?90*a:0);s=.55+.6*a;y=20+30*a;ry=-28+(t-fs)*14;}}
     else{{o=0}}
   }}
   if(t>=EV){{const a=IO((t-EV)/.5);/* back to lineup */ o=1;s=.55;x=LX[k];ry=-28+6*Math.sin(t*.8+k);}}
   if(t>=END)o=Math.max(0,1-(t-END)/.25);
   const ent=E((t-.15-k*.15)/.4); if(t<S[0]){{y=20+300*(1-ent);o=ent}}
   place(ids[0],x,y,s,ry,o);
   if(k===2){{ // lid and candle
     const lift=E((t-S[2]-1.2)/.6), cup=E((t-S[2]-1.6)/.7);
     const lidOpen=(t>=S[2]&&t<EV)?lift:0, cand=(t>=S[2]&&t<EV)?cup:0;
     $('o3lid').style.opacity=o;$('o3lid').style.transform=`translate3d(${{x+lidOpen*260*s}}px,${{y-130*s-lidOpen*60*s+lidOpen*lidOpen*140*s}}px,0) rotateX(-18deg) rotateY(${{ry}}deg) rotateZ(${{24*lidOpen}}deg) scale3d(${{s}},${{s}},${{s}})`;
     $('cdl').style.opacity=cand*o;$('cdl').style.transform=`translate3d(${{x}}px,${{y-cand*190*s}}px,0) scale(${{s}})`;
     $('flm').style.scale=1+.08*Math.sin(t*17);
   }}
 }}
 // micro-events: sticker slaps on, tag drops in
 {{const a=BK((t-S[0]-.7)/.35),el=$('stk');el.style.scale=(t>=S[0]&&t<S[1])?(a<=0?0:a)*1:1;el.style.rotate=(t>=S[0]&&t<S[1])?`${{-25*(1-Math.min(1,a))}}deg`:'0deg'}}
 {{const a=BK((t-S[1]-.8)/.4),el=$('tg2');if(t>=S[1]&&t<S[2]){{el.style.opacity=a>0?1:0;el.style.translate=`0 ${{-120*(1-Math.min(1,a))}}px`}}else{{el.style.opacity=1;el.style.translate='0 0'}}}}
 // floor shadow
 $('floor').style.opacity=t<END?1:0;
 // vote numbers
 for(let k=0;k<3;k++){{const el=$('v'+k),a=BK((t-EV-.3-k*.15)/.4);el.style.opacity=(t>=EV+.3+k*.15&&t<END)?1:0;el.style.scale=.5+.5*a+(t>EV+1.2?.06*Math.sin((t-k*.35)*6):0)}}
 $('cta').style.opacity=Math.min(1,Math.max(0,(t-END)/.25));
 win('c1',END+.2,99,.35,40);win('c2',END+.5,99,.35,20);
 {{const k=BK((t-END-.8)/.45),el=$('c3');el.style.opacity=Math.min(1,Math.max(0,(t-END-.8)/.1));el.style.scale=.6+.4*k}}
 win('c4',END+1.1,99,.3,15);win('c5',END+1.3,99,.3,10);win('c6',END+1.3,99,.3,0);
 {{const p=$('thr'),L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L*(1-E((t-END-.9)/1.2))}}
}};
</script></body></html>"""

async def main(only=None):
    out = W/"fr"; out.mkdir(exist_ok=True)
    (D/"_mz.html").write_text(html)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto((D/"_mz.html").as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(800)
        for i in (only if only is not None else range(int(FPS*SEC))):
            await pg.evaluate(f"setT({i/FPS})")
            await pg.screenshot(path=str(out/f"f{i:04d}.jpg"), type="jpeg", quality=93)
        await b.close()
if __name__ == "__main__":
    asyncio.run(main([int(round(float(x)*FPS)) for x in sys.argv[1:]] if len(sys.argv) > 1 else None))
