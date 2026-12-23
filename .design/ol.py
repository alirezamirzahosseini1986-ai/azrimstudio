"""Logo Stories Nº09 — 'This word is a pair of scissors.' Fictional hair salon 'olló' (= scissors). o + ó = handles, l + l = blades, accent = the screw."""
from reelbase import build, run, INK, PAPER, RED, GOLD
import math
W = 34
def mini(sz, col=INK, bg=None):
    # static scissors icon in a 200x200 box
    return (f'<svg width={sz} height={sz} viewBox="0 0 200 200">' + (f'<rect width=200 height=200 rx=40 fill="{bg}"/>' if bg else '') +
            f'<g stroke="{col}" stroke-width="13" stroke-linecap="round" fill="none"><line x1="82" y1="140" x2="128" y2="22"/><line x1="118" y1="140" x2="72" y2="22"/>'
            f'<circle cx="66" cy="160" r="24"/><circle cx="134" cy="160" r="24"/></g><circle cx="100" cy="92" r="9" fill="{GOLD}"/></svg>')
stage = f"""
<svg id=sc class=x data-qa="overlap" style="left:0;top:0;z-index:4" width=1080 height=1920></svg>
<div id=sub class="x lab" style="left:0;right:0;top:1420px;text-align:center;color:#7a6a55;font-size:28px;opacity:0">fodrászat · Budapest</div>
<div id=apps class=x style="left:72px;top:1500px;width:936px;height:300px">
 <div id=a0 class=x style="left:0;top:0;width:290px;height:290px;display:flex;align-items:center;justify-content:center">
  <div style="width:250px;height:250px;border-radius:50%;background:{INK};display:flex;flex-direction:column;align-items:center;justify-content:center">
   {mini(96, '#F4EEDF')}<div style="font-family:BG;font-weight:800;font-size:44px;color:#F4EEDF;margin-top:4px">olló</div></div></div>
 <div id=a1 class=x style="left:323px;top:0;width:290px;height:290px;display:flex;align-items:center;justify-content:center">
  <div style="width:270px;height:160px;background:#fff;box-shadow:0 10px 26px rgba(0,0,0,.16);display:flex;align-items:center;justify-content:center;gap:14px">
   {mini(70)}<div style="font-family:BG;font-weight:800;font-size:54px;color:{INK}">olló</div></div></div>
 <div id=a2 class=x style="left:646px;top:0;width:290px;height:290px;display:flex;flex-direction:column;align-items:center;justify-content:center">
  {mini(48, '#F4EEDF', INK)}<div class=lab style="color:{INK};margin-top:24px;font-size:26px">48 px ✓</div></div>
</div>"""
heads = [("h1", "This word is a<br>pair of scissors.", 112), ("h2", "A hair salon<br>called <span style='color:#B3261E'>olló</span>.", 116),
         ("h3", "Two l’s = two blades.<br>The accent = the screw.", 92), ("h4", "One name.<br><span style='color:#1E7A4B'>Whole brand.</span>", 120)]
scene = r"""
 const A=1.8, F=3.6, H=4.9, Z=6.9, W=34;
 const k=IO((T-F)/1.1);              // 0 = word, 1 = scissors
 const L=(a,b)=>a+(b-a)*k, P=[540,1050];
 // word geometry -> scissors geometry
 const r1=[L(365,430),L(1000,1290)], r2=[L(715,650),L(1000,1290)];
 const b1=[[L(495,480),L(1080,1225)],[L(495,654),L(860,718)]];
 const b2=[[L(585,600),L(1080,1225)],[L(585,426),L(860,718)]];
 const ac0=[[725,885],[760,835]], acc=[L((ac0[0][0]+ac0[1][0])/2,P[0]),L((ac0[0][1]+ac0[1][1])/2,P[1])];
 // snip: rotate each half around the pivot after it is formed
 const sn = T>H ? Math.max(0,Math.sin((T-H)*Math.PI/0.45))*(T<H+1.8?1:0) : 0, a=9*sn*k;
 const rot=(p,deg)=>{const t=deg*Math.PI/180,dx=p[0]-P[0],dy=p[1]-P[1];return [P[0]+dx*Math.cos(t)-dy*Math.sin(t),P[1]+dx*Math.sin(t)+dy*Math.cos(t)]};
 const g1=[rot(r1,a),rot(b1[0],a),rot(b1[1],a)], g2=[rot(r2,-a),rot(b2[0],-a),rot(b2[1],-a)];
 const tw=k*0.6; // accent shrinks into the screw
 const ax=acc[0], ay=acc[1], half=[(ac0[1][0]-ac0[0][0])/2*(1-k),(ac0[1][1]-ac0[0][1])/2*(1-k)];
 const ln=(p,q,w)=>`<line x1="${p[0].toFixed(1)}" y1="${p[1].toFixed(1)}" x2="${q[0].toFixed(1)}" y2="${q[1].toFixed(1)}" stroke="#151515" stroke-width="${w}" stroke-linecap="round"/>`;
 const R=L(80,70);
 let s=`<circle cx="${g1[0][0]}" cy="${g1[0][1]}" r="${R}" fill="none" stroke="#151515" stroke-width="${W}"/>`+
       `<circle cx="${g2[0][0]}" cy="${g2[0][1]}" r="${R}" fill="none" stroke="#151515" stroke-width="${W}"/>`+
       ln(g1[1],g1[2],W)+ln(g2[1],g2[2],W);
 // the accent: a slash that slides down and becomes the gold screw
 if(k<1) s+=`<line x1="${ax-half[0]}" y1="${ay-half[1]}" x2="${ax+half[0]}" y2="${ay+half[1]}" stroke="${k>.5?'#C9A84C':'#151515'}" stroke-width="30" stroke-linecap="round"/>`;
 s+=`<circle cx="${P[0]}" cy="${P[1]}" r="${16*cl((k-.5)*2)}" fill="#C9A84C"/>`;
 // after Z: the mark moves up and shrinks to make room
 const z=IO((T-Z)/.6); $('sc').style.transformOrigin='540px 1050px'; $('sc').style.transform=`translateY(${-140*z}px) scale(${1-.25*z})`;
 $('sc').innerHTML=s;
 $('sub').style.opacity=E((T-Z-.2)/.4); $('sub').style.translate=`0 ${-170*z}px`;
 [0,1,2].forEach(i=>{const st=Z+.5+i*.45,q=BK((T-st)/.4),el=$('a'+i);el.style.opacity=cl((T-st)/.1);el.style.scale=.5+.5*q});
 inout('h1',0,A-.1,.25,60);inout('h2',A+.05,F,.25,60);inout('h3',F+.1,Z,.25,60);inout('h4',Z+.15,T4-.1,.25,60);
 if(T<.15){$('h1').style.opacity=1;$('h1').style.translate='0 0'}
"""
html = build("ol", "Logo stories · Nº09", heads, stage, scene,
             ["Read the name literally.", "Find the shapes in it.", "One detail, big job."], "How a name<br>becomes a logo",
             "Would you<br>book here?", "Comment 1 for yes, 2 for no. Or comment LOGO with your salon’s or shop’s name and I’ll sketch the idea. Free.",
             "1 or 2?", "Írd meg: 1 vagy 2? Vagy írd kommentbe: LOGO — és a szalonod nevét.", css="#h2{line-height:1.16!important}")
if __name__ == "__main__":
    run("ol", html)
