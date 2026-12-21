"""Christmas Eve greeting — one gold thread draws a tree, a star pops, 'Boldog karácsonyt!'. 10 s, no sell."""
import reelbase
from reelbase import build, run, INK, PAPER, GOLD
reelbase.SEC = 10.0
PINE = "#1F3D30"
TREE = "M-40,1560 C 200,1580 380,1520 540,1520 L 330,1500 L 560,1300 L 380,1310 L 560,1120 L 420,1125 L 540,960 L 660,1125 L 520,1120 L 700,1310 L 520,1300 L 750,1500 L 540,1520 C 700,1520 880,1580 1120,1560"
stage = f"""
<svg id=sv class=x style="left:0;top:0;z-index:5" width=1080 height=1920>
 <path id=tr d="{TREE}" stroke="{GOLD}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
 <g id=star transform="translate(540 930)" opacity="0"><path d="M0,-44 L12,-14 44,-12 18,8 28,40 0,22 -28,40 -18,8 -44,-12 -12,-14Z" fill="{GOLD}"/></g>
 <g id=dots></g>
</svg>
<div id=t1 class=x style="left:0;right:0;top:300px;text-align:center;font-family:FR;font-style:italic;font-weight:500;font-size:118px;line-height:1.1;color:#F4EEDF;opacity:0">Boldog<br>karácsonyt!</div>
<div id=t2 class="x lab" style="left:0;right:0;top:590px;text-align:center;color:#d9cfb8;font-size:28px;opacity:0">Merry Christmas · Kellemes ünnepeket</div>
<div id=t3 class=x style="left:0;right:0;top:1660px;text-align:center;opacity:0"><img src="{reelbase.LOGO}" style="width:70px"><div class=lab style="color:#d9cfb8;margin-top:14px">Azrim Studio · Budapest</div></div>"""
scene = r"""
 $('tag').style.opacity=0; $('lgtop').style.opacity=0;
 const p=$('tr'),L=p.getTotalLength(),d=IO(t/4.0); p.style.strokeDasharray=L; p.style.strokeDashoffset=L*(1-d);
 {const k=BK((t-4.0)/.45),g=$('star');g.setAttribute('opacity',cl((t-4.0)/.1));g.setAttribute('transform',`translate(540 930) scale(${(.3+.7*k).toFixed(3)}) rotate(${(1-k)*-40})`)}
 // twinkling lights along the tree
 let s=''; const N=14; for(let i=0;i<N;i++){const u=.18+.62*i/(N-1); if(d<u)continue; const pt=p.getPointAtLength(L*u);
   const tw=.55+.45*Math.sin(t*6+i*1.7); s+=`<circle cx="${pt.x.toFixed(1)}" cy="${pt.y.toFixed(1)}" r="${(7*tw).toFixed(1)}" fill="${i%2?'#F4EEDF':'#E8A93B'}" opacity="${(0.4+0.6*tw).toFixed(2)}"/>`}
 $('dots').innerHTML=s;
 {const k=E((t-4.6)/.6),el=$('t1');el.style.opacity=k;el.style.translate=`0 ${40*(1-k)}px`}
 {const k=E((t-5.3)/.5),el=$('t2');el.style.opacity=k}
 {const k=E((t-6.0)/.6),el=$('t3');el.style.opacity=k}
"""
html = build("xm", "", [], stage, scene, ["", "", ""], "", "", "", "", "", T4=99, END=99, bg=PINE)
if __name__ == "__main__":
    run("xm", html)
