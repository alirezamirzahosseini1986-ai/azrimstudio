"""Logo Stories — 'This e is a Christmas cake.' Fictional bakery 'bejgli': the e becomes a poppy-seed bejgli slice (spiral)."""
import math
from reelbase import build, run, INK, PAPER, RED, GOLD, GREEN
th = 3*2*math.pi + math.pi/2; k = 84/th
pts = [(k*t*math.cos(t), k*t*math.sin(t)) for t in [i*th/160 for i in range(161)]]
SP = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
def icon(sz, ring=True):
    return (f'<svg width={sz} height={sz} viewBox="-100 -100 200 200"><circle r="94" fill="#F3E3C3" stroke="#B5773A" stroke-width="9"/>'
            f'<path d="{SP}" fill="none" stroke="#3B2A20" stroke-width="15" stroke-linecap="round"/></svg>')
DOUGH = "#B5773A"
stage = f"""
<div id=wmw class=x style="left:0;top:820px;width:1080px;height:420px">
 <div id=wm style="position:absolute;left:0;right:0;top:0;text-align:center;font-family:FR;font-weight:600;font-size:250px;line-height:1.2;color:{INK};white-space:nowrap">
  <span>b</span><span id=ee style="display:inline-block">e</span><span>jgli</span></div>
 <svg id=sp data-qa="overlap" class=x style="left:0;top:0;overflow:visible;opacity:0" viewBox="-100 -100 200 200">
  <circle id=ring r="94" fill="#F3E3C3" stroke="{DOUGH}" stroke-width="9" opacity="0"/>
  <path id=spp d="{SP}" fill="none" stroke="#3B2A20" stroke-width="15" stroke-linecap="round"/></svg>
</div>
<div id=ringr class=x style="width:300px;height:300px;border:10px solid {RED};border-radius:50%;opacity:0"></div>
<div id=sub class="x lab" style="left:0;right:0;top:1250px;text-align:center;color:#7a6a55;font-size:28px;opacity:0">pékség · Budapest</div>
<div id=apps class=x style="left:72px;top:1420px;width:936px;height:330px">
 <div id=a0 class=x style="left:0;top:0;width:290px;height:290px;background:#C9A77C;display:flex;flex-direction:column;align-items:center;justify-content:center">
   <div style="display:flex;align-items:baseline;font-family:FR;font-weight:600;font-size:76px;line-height:1.2;color:{INK}">b<span style="display:inline-block;width:48px;height:48px;margin:0 4px;align-self:center;transform:translateY(-8px)">{icon(48)}</span>jgli</div></div>
 <div id=a1 class=x style="left:323px;top:0;width:290px;height:290px;display:flex;align-items:center;justify-content:center">
   <div style="width:250px;height:250px;border-radius:50%;background:{INK};display:flex;align-items:center;justify-content:center">{icon(190)}</div></div>
 <div id=a2 class=x style="left:646px;top:0;width:290px;height:290px;display:flex;flex-direction:column;align-items:center;justify-content:center">
   <div style="width:48px;height:48px;border-radius:50%;overflow:hidden;background:#F3E3C3;display:flex;align-items:center;justify-content:center">{icon(48)}</div>
   <div class=lab style="color:{INK};margin-top:24px;font-size:26px">48 px ✓</div></div>
</div>"""
heads = [("h1", "This e is a<br>Christmas cake.", 116), ("h2", "Look<br>closer.", 120),
         ("h3", "Poppy-seed<br>swirl = <span style='color:#B5773A'>the e.</span>", 112), ("h4", "One letter.<br><span style='color:#1E7A4B'>Whole brand.</span>", 116)]
scene = r"""
 // place spiral over the e
 $('wmw').style.transform='none'; const er=$('ee').getBoundingClientRect(), wr=$('wmw').getBoundingClientRect();
 const cx=er.left+er.width/2-wr.left, cy=er.top+er.height*0.6-wr.top, R=er.width*0.54;
 const sp=$('sp'); sp.style.left=(cx-R)+'px'; sp.style.top=(cy-R)+'px'; sp.setAttribute('width',2*R); sp.setAttribute('height',2*R);
 // zoom on e: 1.6-3.4 in, 6.4-7.4 out
 const zin=IO((t-1.7)/1.4), zout=IO((t-6.4)/.9), z=1+.45*zin*(1-zout);
 $('wmw').style.transformOrigin=`540px ${cy}px`; $('wmw').style.transform=`scale(${z})`;
 // red ring on e
 {const on=t>2.2&&t<3.7,k=BK((t-2.2)/.35); const r=$('ringr'); r.style.opacity=on?1:0;
  const W=300*z*.0+0; const e2=$('ee').getBoundingClientRect(); r.style.left=(e2.left+e2.width/2-150)+'px'; r.style.top=(e2.top+e2.height*.6-150)+'px'; r.style.scale=on?(.6+.6*k):1}
 // e -> spiral
 const p=$('spp'),L=p.getTotalLength(), d=E((t-3.8)/1.3);
 p.style.strokeDasharray=L; p.style.strokeDashoffset=L*(1-d);
 sp.style.opacity=t>3.75?1:0; $('ee').style.opacity=t<3.8?1:Math.max(0,1-(t-3.8)/.35);
 $('ring').setAttribute('opacity',E((t-5.0)/.4)); sp.style.rotate=`${(1-E((t-3.8)/1.6))*-90}deg`;
 $('sub').style.opacity=E((t-7.0)/.4);
 // applications
 [0,1,2].forEach(i=>{const s=7.6+i*.45,k=BK((t-s)/.4),el=$('a'+i);el.style.opacity=cl((t-s)/.1);el.style.scale=.5+.5*k});
 inout('h1',0,1.85,.25,60);inout('h2',2.0,3.7,.25,60);inout('h3',3.85,6.4,.25,60);inout('h4',6.55,T4-.1,.25,60);
 if(t<.15){$('h1').style.opacity=1;$('h1').style.translate='0 0'}
"""
html = build("bj", "Logo stories · Nº06", heads, stage, scene,
             ["Say your name out loud.", "Find the object in it.", "Test it at 48 px."], "3 steps to a logo<br>with an idea",
             "Your name already<br>has a logo in it.", "Comment LOGO and tell me your shop’s name. I’ll sketch the idea. Free.",
             "LOGO", "Írd kommentbe: LOGO — és a boltod nevét.")
if __name__ == "__main__":
    run("bj", html)
