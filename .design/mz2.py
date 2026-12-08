"""Packaging Nº01 (rebuilt, energetic) — 'Level up the box'. Same candle, three packaging levels as a fast game-like
level-up: bag drops on, gets yanked away, pattern box spins in, flips into the black honeycomb box that bursts open.
Gift-o-meter fills on every beat. Vote CTA. Fictional shop Méz & Fény. Reuses 3D objects from mz.py."""
import asyncio, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import mz
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).parent
W = pathlib.Path("/home/claude/work/mz2"); W.mkdir(parents=True, exist_ok=True)
LOGO = mz.LOGO
FPS, SEC = 30, 14.6
HONEY, INK, CREAM, GOLD = mz.HONEY, mz.INK, mz.CREAM, mz.GOLD
L = [0.0, 0.8, 2.8, 5.0, 8.2, 11.2]   # level 0..3, vote, cta
BG = ["#EFEBE1", "#E3D3B8", "#1F3A33", "#E8A93B", "#EFEBE1"]
TXT = [INK, INK, CREAM, INK, INK]
HEAD = [("Same candle.", "3 levels. Watch."), ("Level 1", "bag + sticker"), ("Level 2", "pattern + ribbon"), ("Level 3", "a box that opens like a moment"), ("Which level", "would you buy?")]
heads = "".join(f'<div class="x big" id=hd{k} style="top:230px;left:72px;font-size:{128 if k in (1,2,3) else 112}px">{a}</div>'
                f'<div class="x sub" id=hs{k} style="top:{390 if k in (1,2,3) else 360}px;left:76px">{b}</div>' for k, (a, b) in enumerate(HEAD))
segs = "".join(f'<div class=seg id=sg{i}></div>' for i in range(12))
rays = "".join(f'<div class=ray style="transform:rotate({i*22.5}deg)"></div>' for i in range(16))
nums = "".join(f'<div class="x num" id=v{k} style="top:1300px;left:{[150,450,750][k]}px">{k+1}</div>' for k in range(3))

html = f"""<!doctype html><html><head><link rel=stylesheet href="v2.css"><link rel=stylesheet href="v3fonts.css"><style>
html,body{{width:1080px;height:1920px;overflow:hidden;margin:0}}
#bg{{position:absolute;inset:0;background:{BG[0]}}}
.x{{position:absolute}} .lab{{font-family:RC;font-size:26px;letter-spacing:.1em;text-transform:uppercase}}
.big{{font-family:AN;text-transform:uppercase;line-height:1.06;letter-spacing:.005em}}
.sub{{font-family:BG;font-weight:700;font-size:44px;line-height:1.2}}
.num{{width:180px;text-align:center;font-family:AN;font-size:150px;line-height:1.1;color:{INK};opacity:0}}
#meter{{position:absolute;left:76px;top:520px;display:flex;gap:8px;align-items:center}}
.seg{{width:52px;height:26px;border-radius:5px;background:rgba(0,0,0,.12)}}
#mlab{{position:absolute;left:76px;top:470px}}
.stage{{position:absolute;inset:0;perspective:1600px;perspective-origin:540px 780px;pointer-events:none}}
.obj{{position:absolute;left:540px;top:1060px;width:0;height:0;transform-style:preserve-3d}}
#burst{{position:absolute;left:540px;top:930px;width:0;height:0;opacity:0}}
.ray{{position:absolute;left:-14px;top:-700px;width:28px;height:700px;transform-origin:14px 700px;background:linear-gradient(0deg,rgba(255,250,220,.0),rgba(255,250,220,.75) 40%,rgba(255,250,220,0))}}
#shadow{{position:absolute;left:290px;width:500px;top:1180px;height:90px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.35),transparent)}}
.spk{{position:absolute;width:16px;height:16px;background:#fff7d6;clip-path:polygon(50% 0,62% 38%,100% 50%,62% 62%,50% 100%,38% 62%,0 50%,38% 38%);opacity:0}}
</style></head><body>
<div id=bg></div>
<div class="x lab" id=tag style="top:150px;left:76px">Packaging Nº01 · Méz &amp; Fény</div>
<img src="{LOGO}" id=lgtop style="position:absolute;top:136px;right:72px;width:56px">
<div id=burst data-qa=box>{rays}</div>
<div id=shadow></div>
<div class=stage><div id=world style="position:absolute;inset:0;transform-style:preserve-3d">{mz.B1}{mz.B2}{mz.B3}{mz.LID}{mz.CANDLE}</div></div>
{''.join(f'<div class=spk id=sp{i}></div>' for i in range(14))}
{heads}
<div class="x lab" id=mlab>Gift-o-meter</div>
<div id=meter>{segs}<div id=mx class=lab style="margin-left:14px;font-size:30px;opacity:0">MAX</div></div>
{nums}
<div class="x sub" id=vs style="top:1480px;left:76px;font-weight:400">Comment 1, 2 or 3.</div>
<div id=cta class=x style="inset:0;background:{INK};opacity:0">
 <div class="x big" id=c1 style="top:300px;left:72px;font-size:112px;color:{CREAM}">Packaging sells<br>before the product.</div>
 <div class="x sub" id=c2 style="top:600px;left:76px;width:900px;font-weight:400;color:#d8ccb8">Shop owner? DM BOX and I’ll sketch a level&nbsp;3 wrap for your product. Free.</div>
 <div class="x" id=c3 style="top:860px;left:72px;font-family:AN;font-size:280px;line-height:1.05;color:{HONEY}">BOX</div>
 <div class="x sub" id=c4 style="top:1210px;left:76px;font-size:32px;font-weight:400;color:#8c877c">Melyik szintet vennéd meg? Írd meg: 1, 2 vagy 3.</div>
 <svg class=x style="left:0;top:0" width=1080 height=1920><path id=thr d="M-5 1536 C 270 1506, 540 1566, 810 1536 S 1085 1536 1085 1536" stroke="{GOLD}" stroke-width="7" fill="none" stroke-linecap="round"/></svg>
 <div class="x lab" id=c5 style="top:1680px;left:76px;color:#bdb6a6">Azrim Studio · @azrimstudio_bp</div>
 <img src="{LOGO}" id=c6 style="position:absolute;top:1660px;right:72px;width:64px">
</div>
<script>
const $=id=>document.getElementById(id);
const E=t=>t<=0?0:t>=1?1:1-Math.pow(1-t,3);
const EI=t=>t<=0?0:t>=1?1:t*t*t;
const IO=t=>t<=0?0:t>=1?1:(t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2);
const BK=t=>{{if(t<=0)return 0;if(t>=1)return 1;const c=1.70158;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)}};
const BO=t=>{{if(t<=0)return 0;if(t>=1)return 1;const n=7.5625,d=2.75;if(t<1/d)return n*t*t;if(t<2/d)return n*(t-=1.5/d)*t+.75;if(t<2.5/d)return n*(t-=2.25/d)*t+.9375;return n*(t-=2.625/d)*t+.984375}};
let T=0;
const Lv={L}, BG={BG}, TX={TXT};
function win(id,a,b,d=.22,dy=60){{const k=E((T-a)/d),q=E((T-b)/.15),el=$(id);el.style.opacity=Math.max(0,k-q);el.style.translate=`0 ${{dy*(1-k)-30*q}}px`}}
function put(id,x,y,s,rx,ry,rz,o){{const el=$(id);el.style.opacity=o;el.style.transform=`translate3d(${{x}}px,${{y}}px,0) rotateX(${{rx}}deg) rotateY(${{ry}}deg) rotateZ(${{rz||0}}deg) scale3d(${{s}},${{s}},${{s}})`}}
window.setT=t=>{{T=t;
 const lev=t<Lv[1]?0:t<Lv[2]?1:t<Lv[3]?2:t<Lv[4]?3:4;
 $('bg').style.background=BG[lev];
 const tc=TX[lev];$('lgtop').style.filter=lev===3?'brightness(0)':'none';$('lgtop').style.opacity=t<Lv[5]?1:0;$('tag').style.color=tc;['mlab','mx'].forEach(i=>$(i).style.color=tc);
 // flash on each level change
 for(let k=1;k<4;k++)if(t>=Lv[k]&&t<Lv[k]+.08)$('bg').style.background='#ffffff';
 // headlines
 for(let k=0;k<5;k++){{const a=Lv[k],b=Lv[k+1]-.05;win('hd'+k,a,b,.2,70);win('hs'+k,a+.12,b,.2,30);$('hd'+k).style.color=tc;$('hs'+k).style.color=tc;}}
 if(t<.2){{$('hd0').style.opacity=1;$('hd0').style.translate='0 0';}}
 // meter
 const lvl=t<Lv[1]+.5?1:t<Lv[2]+.6?3:t<Lv[3]+1.1?7:12; const show=t<Lv[4];
 ['mlab','meter'].forEach(i=>$(i).style.opacity=show?1:0);
 for(let i=0;i<12;i++){{const on=i<lvl;const el=$('sg'+i);el.style.background=on?(lev===3?'{INK}':'{HONEY}'):(lev===2?'rgba(255,255,255,.18)':'rgba(0,0,0,.12)');el.style.scale=(on&&t-Lv[lev]<.6&&t-Lv[lev]>.3+i*.02)?1.25:1}}
 $('mx').style.opacity=(t>Lv[3]+1.1&&t<Lv[4])?(Math.floor(t*6)%2?1:.35):0;
 // --- objects ---
 const hide=['o1','o2','o3','o3lid','cdl'];
 let s=1.15, cx=0, cy=0;
 // candle alone (level 0), then under the bag
 if(t<Lv[1]+.3){{put('cdl',0,-40,1.15,0,0,0,1)}} else if(t<Lv[3]+1.2){{$('cdl').style.opacity=0}}
 // bag: drops at L1, yanked at L2
 if(t>=Lv[1]&&t<Lv[2]+.35){{const d=BO((t-Lv[1])/.55),up=EI((t-Lv[2])/.35);put('o1',0,-1100*(1-d)-1400*up,s,-14,-24+8*Math.sin(t*2),0,1)}} else $('o1').style.opacity=0;
 // box 2: spins in at L2+.15, flips out at L3
 if(t>=Lv[2]+.15&&t<Lv[3]+.35){{const k=BK((t-Lv[2]-.15)/.6),fl=IO((t-Lv[3])/.35);put('o2',0,10,s*(.4+.6*k),-18+180*fl,-28+360*(1-k)+(t-Lv[2])*12,0,fl<.5?1:0)}} else $('o2').style.opacity=0;
 // box 3: flips in at L3+.17, lid pops L3+.9, candle rises L3+1.15
 if(t>=Lv[3]+.17&&t<Lv[4]){{const fl=IO((t-Lv[3])/.35),ry=-28+(t-Lv[3])*8;const rx=-18+180*(1-fl)*(fl<.5?0:1);
   put('o3',0,20,s,(fl<.5?-18:-18-180*(1-fl)),ry,0,1);
   const lid=E((t-Lv[3]-.9)/.35),cup=E((t-Lv[3]-1.15)/.5);
   put('o3lid',lid*260*s,20-130*s-lid*120*s+lid*lid*260*s,s,-18,ry,26*lid,1);
   $('cdl').style.opacity=cup;$('cdl').style.transform=`translate3d(0px,${{20-cup*200*s}}px,0) scale(${{s}})`;
 }} else if(t>=Lv[4]){{$('o3lid').style.opacity=0}} else {{$('o3').style.opacity=0;$('o3lid').style.opacity=0}}
 $('flm').style.scale=1+.08*Math.sin(t*17);
 // burst + sparkles at level 3
 const bk=E((t-Lv[3]-1.0)/.4)*(t<Lv[4]?1:0);$('burst').style.opacity=bk*.9;$('burst').style.rotate=`${{(t-Lv[3])*18}}deg`;$('burst').style.scale=.6+.4*bk;
 for(let i=0;i<14;i++){{const el=$('sp'+i),st=Lv[3]+1.1+i*.05,k=(t-st)/.9;if(k>0&&k<1&&t<Lv[4]){{const a=i*2.4,r=180+260*k;el.style.left=(540+Math.cos(a)*r)+'px';el.style.top=(820+Math.sin(a)*r*.8)+'px';el.style.opacity=1-k;el.style.scale=1+k}}else el.style.opacity=0}}
 // vote lineup
 if(t>=Lv[4]){{const X=[-330,0,330];[['o1',0],['o2',1],['o3',2]].forEach(([id,k])=>{{const a=BK((t-Lv[4]-k*.12)/.45);put(id,X[k],60,.55*a,-18,-28+6*Math.sin(t+k),0,t<Lv[5]?Math.min(1,a*2):0)}});$('cdl').style.opacity=0}}
 for(let k=0;k<3;k++){{const el=$('v'+k),a=BK((t-Lv[4]-.5-k*.15)/.4);el.style.opacity=(t>=Lv[4]+.5+k*.15&&t<Lv[5])?1:0;el.style.scale=.5+.5*a+(t>Lv[4]+1.4?.07*Math.sin((t-k*.35)*7):0)}}
 win('vs',Lv[4]+.9,Lv[5]-.05,.25,20);
 $('shadow').style.opacity=t<Lv[5]?1:0;
 // CTA
 const E5=Lv[5];$('cta').style.opacity=Math.min(1,Math.max(0,(t-E5)/.2));
 win('c1',E5+.15,99,.3,40);win('c2',E5+.45,99,.3,20);
 {{const k=BK((t-E5-.7)/.4),el=$('c3');el.style.opacity=Math.min(1,Math.max(0,(t-E5-.7)/.08));el.style.scale=.6+.4*k}}
 win('c4',E5+1.0,99,.3,15);win('c5',E5+1.2,99,.3,10);win('c6',E5+1.2,99,.3,0);
 {{const p=$('thr'),Ln=p.getTotalLength();p.style.strokeDasharray=Ln;p.style.strokeDashoffset=Ln*(1-E((t-E5-.8)/1.0))}}
}};
</script></body></html>"""

async def main(only=None):
    out = W/"fr"; out.mkdir(exist_ok=True)
    (D/"_mz2.html").write_text(html)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto((D/"_mz2.html").as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(800)
        for i in (only if only is not None else range(int(FPS*SEC))):
            await pg.evaluate(f"setT({i/FPS})")
            await pg.screenshot(path=str(out/f"f{i:04d}.jpg"), type="jpeg", quality=93)
        await b.close()
if __name__ == "__main__":
    asyncio.run(main([int(round(float(x)*FPS)) for x in sys.argv[1:]] if len(sys.argv) > 1 else None))
