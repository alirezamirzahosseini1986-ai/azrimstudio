"""Logo Stories Nº13 — 'This l is a pen.' Fictional pen shop 'toll' (= pen / feather). The last l leans, grows a nib and writes the gold underline."""
from reelbase import build, run, INK, PAPER, RED, GOLD
def nib(sz, col=INK):
    return (f'<svg width={sz} height={sz} viewBox="-50 -50 100 100"><g transform="rotate(20)"><rect x="-9" y="-46" width="18" height="44" rx="4" fill="{col}"/>'
            f'<path d="M-14,-4 L14,-4 L0,40 Z" fill="{GOLD}"/><line x1="0" y1="6" x2="0" y2="36" stroke="{col}" stroke-width="3"/><circle cx="0" cy="6" r="4" fill="{col}"/></g></svg>')
stage = f"""
<div id=wm class=x style="left:0;right:0;top:880px;text-align:center;font-family:FR;font-weight:900;font-size:300px;line-height:1.1;color:{INK};white-space:nowrap"><span id=wi>t<span id=oo style="display:inline-block">o</span>l<span id=l2 data-qa="overlap" style="display:inline-block">l</span></span></div>
<svg id=ov class=x data-qa="overlap" style="left:0;top:0;z-index:5" width=1080 height=1920></svg>
<div id=sub class="x lab" style="left:0;right:0;top:1300px;text-align:center;color:#7a6a55;font-size:28px;opacity:0">írószerbolt · Budapest</div>
<div id=apps class=x style="left:72px;top:1420px;width:936px;height:320px">
 <div id=a0 class=x style="left:0;top:0;width:290px;height:290px;display:flex;align-items:center;justify-content:center">
  <div style="width:260px;height:150px;background:#1F3D30;display:flex;align-items:center;justify-content:center;gap:2px">
   <div style="font-family:FR;font-weight:900;font-size:66px;color:#F4EEDF">tol</div>{nib(70, '#F4EEDF')}</div></div>
 <div id=a1 class=x style="left:323px;top:0;width:290px;height:290px;display:flex;align-items:center;justify-content:center">
  <div style="width:220px;height:250px;background:#fff;box-shadow:0 10px 26px rgba(0,0,0,.16);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px">
   {nib(110)}<div style="width:140px;height:5px;background:{GOLD};border-radius:3px"></div></div></div>
 <div id=a2 class=x style="left:646px;top:0;width:290px;height:290px;display:flex;flex-direction:column;align-items:center;justify-content:center">
  <div style="width:48px;height:48px;border-radius:12px;background:{INK};display:flex;align-items:center;justify-content:center">{nib(44, '#F4EEDF')}</div><div class=lab style="color:{INK};margin-top:24px;font-size:26px">48 px ✓</div></div>
</div>"""
heads = [("h1", "This l is<br>a pen.", 150), ("h2", "A pen shop<br>called <span style='color:#B3261E'>toll</span>.", 120),
         ("h3", "It writes its<br><span style='color:#C9A84C'>own underline.</span>", 120), ("h4", "One letter.<br><span style='color:#1E7A4B'>Signed.</span>", 124)]
scene = r"""
 const A=1.9, B=3.4, W=4.2, Z=7.4;
 const o=$('oo').getBoundingClientRect(), base=o.top+o.height*0.62+o.width*0.47;   // baseline from the o
 const l=$('l2'); l.style.transform='none'; const r=l.getBoundingClientRect();
 const bx=r.left+r.width/2, frac=(base-r.top)/r.height;
 const wi=$('wi').getBoundingClientRect(), x0=wi.left+150, x1=r.right-110, y=base+70;
 let s='';
 // red ring around the l while naming the shop
 if(T>A+.3&&T<B){const k=E((T-A-.3)/.35); s+=`<rect x="${r.left-18}" y="${r.top+10}" width="${r.width+36}" height="${base-r.top}" rx="40" fill="none" stroke="#D7261E" stroke-width="9" pathLength="1" stroke-dasharray="1" stroke-dashoffset="${1-k}" opacity="${1-cl((T-B+.2)/.2)}"/>`}
 function L(a,b,k){return a+(b-a)*k}
 // pen geometry: nib tip P, letter bottom Bp = P - dir*nl
 const nl=r.width*0.62;
 const restA=18, writeA=55;
 const go=E((T-W)/.4), back=E((T-W-2.3)/.6), bk1=E((T-W-2.3)/.3), bk2=E((T-W-2.6)/.3);
 const ang = T<B ? 0 : (T<W ? restA*E((T-B)/.6) : (T<W+2.3 ? L(restA,writeA,go) : L(writeA,restA,bk2)));
 const rad=ang*Math.PI/180, dir=[-Math.sin(rad), Math.cos(rad)];
 const yW=base+180, path=t=>[x0+(x1-x0)*t, yW+10*Math.sin(t*Math.PI*2)];
 const restTip=[bx+dir[0]*nl, base+dir[1]*nl];
 let P=restTip;
 if(T>=W){ if(T<W+.4){ const d1=E((T-W)/.2), d2=E((T-W-.2)/.2); P=[L(restTip[0],path(0)[0],d2),L(restTip[1],path(0)[1],d1)]; }
   else if(T<W+2.3) P=path(IO((T-W-.4)/1.8));
   else { const pe=path(1); P=[L(pe[0],restTip[0],bk1),L(pe[1],restTip[1],bk2)] } }
 const Bp=[P[0]-dir[0]*nl, P[1]-dir[1]*nl];
 l.style.transformOrigin=`50% ${frac*100}%`; l.style.transform=`translate(${Bp[0]-bx}px,${Bp[1]-base}px) rotate(${ang}deg)`;
 if(T>=B){ const nk=BK((T-B-.2)/.4), s2=nl*nk, hw=r.width*0.36*nk;
   s+=`<g transform="translate(${Bp[0]} ${Bp[1]}) rotate(${ang})"><path d="M${-hw},-4 L${hw},-4 L0,${s2} Z" fill="#C9A84C"/><line x1="0" y1="${s2*0.25}" x2="0" y2="${s2*0.9}" stroke="#151515" stroke-width="4"/><circle cx="0" cy="${s2*0.25}" r="${s2*0.08}" fill="#151515"/></g>`; }
 // ink line, then it settles up under the word
 if(T>=W+.4){ const ww=T>W+2.2?1:IO((T-W-.4)/1.8), up=IO((T-W-2.5)/.6)*115; let d=''; for(let i=0;i<=40;i++){const t=ww*i/40, p=path(t); d+=(i?'L':'M')+p[0].toFixed(1)+','+(p[1]-up).toFixed(1)} s+=`<path d="${d}" stroke="#C9A84C" stroke-width="10" fill="none" stroke-linecap="round"/>`; }
 $('ov').innerHTML=s;
 const z=IO((T-Z)/.6); $('wm').style.translate=`0 ${-120*z}px`; $('ov').style.transform=`translateY(${-120*z}px)`;
 $('sub').style.opacity=E((T-Z-.2)/.4); $('sub').style.translate=`0 ${-60*z}px`;
 [0,1,2].forEach(i=>{const st=Z+.5+i*.45,q=BK((T-st)/.4),el=$('a'+i);el.style.opacity=cl((T-st)/.1);el.style.scale=.5+.5*q});
 inout('h1',0,A-.1,.25,60);inout('h2',A+.05,W,.25,60);inout("h3",W+.1,Z,.25,60);inout("h4",Z+.15,T4-.1,.25,60);
 if(T<.15){$('h1').style.opacity=1;$('h1').style.translate='0 0'}
"""
html = build("tl", "Logo stories · Nº13", heads, stage, scene,
             ["Find the tool in the name.", "Let it do its job.", "Keep the rest still."], "How a name<br>becomes a logo",
             "Would you<br>shop here?", "Comment 1 for yes, 2 for no. Or comment LOGO with your shop’s name and I’ll sketch the idea. Free.",
             "1 or 2?", "Írd meg: 1 vagy 2? Vagy írd kommentbe: LOGO — és a boltod nevét.", css="#h2{line-height:1.2!important}")
if __name__ == "__main__":
    run("tl", html)
