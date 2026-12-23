"""Test Nº05 — 'The 5-second website test.' Fictional pasta bar 'Sugo'. Before: slider + 'Welcome to our website' + cookie wall -> 0/3. After: what, where, one button -> 3/3."""
from reelbase import build, run, INK, PAPER, RED, GOLD
GREEN = "#1E7A4B"
BOWL = f"""<svg width=300 height=200 viewBox="0 0 300 200" data-qa="shape"><ellipse cx=150 cy=120 rx=140 ry=60 fill="#fff"/><ellipse cx=150 cy=112 rx=96 ry=38 fill="#E8B04A"/>
 <g stroke="#C98A20" stroke-width="5" fill="none" stroke-linecap="round"><path d="M80,110 q20,-24 40,0 t40,0 t40,0"/><path d="M95,124 q20,-20 40,0 t40,0 t30,0"/></g>
 <circle cx=128 cy=96 r=9 fill="{RED}"/><circle cx=168 cy=104 r=8 fill="{RED}"/><ellipse cx=150 cy=86 rx=16 ry=8 fill="{GREEN}" transform="rotate(-20 150 86)"/></svg>"""
def site_before():
    lines = "".join(f'<div style="height:14px;width:{w}%;background:#d8d4cc;border-radius:7px;margin:12px 0"></div>' for w in (92, 86, 95, 70, 88, 60))
    return f"""<div style="height:64px;display:flex;align-items:center;justify-content:space-between;padding:0 24px;border-bottom:1px solid #ddd">
   <div style="font-family:BM;font-size:26px;letter-spacing:4px;color:#555">SUGO</div><div style="width:34px;height:4px;background:#333;box-shadow:0 10px 0 #333,0 -10px 0 #333"></div></div>
  <div style="height:360px;background:linear-gradient(135deg,#9a9a9a,#6f6f6f);display:flex;align-items:center;justify-content:center;flex-direction:column">
   <div style="font-family:FR;font-style:italic;font-size:44px;color:#fff;text-align:center;line-height:1.2">Welcome to<br>our website!</div>
   <div style="display:flex;gap:10px;margin-top:30px"><i style="width:12px;height:12px;border-radius:50%;background:#fff"></i><i style="width:12px;height:12px;border-radius:50%;background:#bbb"></i><i style="width:12px;height:12px;border-radius:50%;background:#bbb"></i><i style="width:12px;height:12px;border-radius:50%;background:#bbb"></i></div></div>
  <div style="padding:22px 26px"><div style="font-family:IT;font-weight:700;font-size:26px;color:#444">About us</div>{lines}</div>
  <div style="position:absolute;left:0;right:0;bottom:0;height:250px;background:#2a2a2a;padding:22px 26px;color:#ddd;font-family:IT;font-size:19px;line-height:1.4">
   We value your privacy. We and our 214 partners use cookies to…
   <div style="display:flex;gap:12px;margin-top:22px"><div style="flex:1;border:2px solid #888;padding:12px;text-align:center">Settings</div><div style="flex:1;background:#888;padding:12px;text-align:center;color:#222">Accept all</div></div></div>"""
def site_after():
    return f"""<div style="height:64px;display:flex;align-items:center;justify-content:space-between;padding:0 24px;border-bottom:1px solid #eee">
   <div style="font-family:FR;font-style:italic;font-weight:900;font-size:32px;color:{RED}">Sugo</div><div class=lab style="font-size:16px;color:#555">MENU</div></div>
  <div style="height:300px;background:#F3E3C3;display:flex;align-items:center;justify-content:center">{BOWL}</div>
  <div style="padding:26px 28px">
   <div style="font-family:AN;font-size:54px;line-height:1.05;color:{INK}">HAND-MADE PASTA<br>IN BUDAPEST VII</div>
   <div style="font-family:IT;font-size:22px;color:#555;margin-top:14px">Open daily 12–22 · 4 min from Deák tér</div>
   <div style="margin-top:28px;background:{RED};color:#fff;font-family:AN;font-size:36px;text-align:center;padding:20px">BOOK A TABLE</div>
   <div style="margin-top:14px;border:3px solid {INK};font-family:IT;font-weight:700;font-size:24px;text-align:center;padding:14px;color:{INK}">Call +36 1 000 0000</div></div>"""
Q = ["What do they sell?", "Where are they?", "How do I book?"]
rows = "".join(f'<div id=q{i} class=x style="left:0;top:{i*170}px;width:400px;height:150px"><div id=m{i} class=x style="left:0;top:0;width:96px;height:96px;border-radius:50%;background:#ddd;display:flex;align-items:center;justify-content:center;font-family:AN;font-size:60px;color:#fff"></div>'
               f'<div class=x style="left:118px;top:6px;width:280px;font-family:IT;font-weight:700;font-size:36px;line-height:1.15;color:{INK}">{q}</div></div>' for i, q in enumerate(Q))
stage = f"""
<div id=ph class=x style="left:96px;top:660px;width:500px;height:1000px;border-radius:56px;background:{INK};padding:18px">
 <div class=x style="left:18px;top:18px;right:18px;bottom:18px;border-radius:40px;overflow:hidden;background:#fff">
  <div id=sb class=x data-qa="overlap" style="inset:0">{site_before()}</div>
  <div id=sa class=x data-qa="overlap" style="inset:0;background:#fff;clip-path:inset(100% 0 0 0)">{site_after()}</div>
 </div></div>
<div id=ck class=x style="left:640px;top:720px;width:400px;height:520px">{rows}</div>
<svg id=tm class=x style="left:650px;top:1290px" width=300 height=300 viewBox="0 0 300 300">
 <circle cx=150 cy=150 r=120 fill="none" stroke="#e0d9ca" stroke-width="16"/>
 <circle id=tr cx=150 cy=150 r=120 fill="none" stroke="{INK}" stroke-width="16" stroke-dasharray="754" transform="rotate(-90 150 150)"/>
 <text id=tn x=150 y=185 text-anchor="middle" font-family="AN" font-size="110" fill="{INK}">5</text></svg>
<div id=sc class="x big" style="left:650px;width:300px;top:1610px;text-align:center;font-size:64px;opacity:0"></div>"""
heads = [("h1", "The 5-second<br>website test.", 124), ("h2", "0 of 3.<br><span style='color:#D7261E'>They’re gone.</span>", 124),
         ("h3", "Same restaurant.<br><span style='color:#1E7A4B'>3 of 3.</span>", 120), ("h4", "One sentence.<br>One photo. One button.", 100)]
scene = r"""
 const A=3.4, B=3.9, C=7.4;
 // timer runs twice: before (0.4-3.4) and after (4.4-7.0)
 const run=(t0,t1)=>cl((T-t0)/(t1-t0)), r1=run(.4,3.4), r2=run(4.5,7.0), act=T<B?r1:r2;
 $('tr').setAttribute('stroke-dashoffset',754*act); $('tn').textContent=Math.max(0,5-Math.floor(act*5));
 $('tr').setAttribute('stroke',T<B?'#D7261E':'#1E7A4B');
 // checklist marks
 [0,1,2].forEach(i=>{const m=$('m'+i), bad=.9+i*.8, good=4.9+i*.7;
   if(T<B){const q=BK((T-bad)/.3); m.style.background=T>bad?'#D7261E':'#ddd'; m.textContent=T>bad?'✕':''; m.style.scale=T>bad?(.6+.4*q):1}
   else{const q=BK((T-good)/.3); m.style.background=T>good?'#1E7A4B':'#ddd'; m.textContent=T>good?'✓':''; m.style.scale=T>good?(.6+.4*q):1}});
 {const el=$('sc'); el.textContent=T<B?'0 / 3':'3 / 3'; el.style.color=T<B?'#D7261E':'#1E7A4B';
  el.style.opacity=T<B?E((T-3.0)/.3):E((T-6.9)/.3)}
 // wipe to the new site
 {const k=IO((T-B)/.6); $('sa').style.clipPath=`inset(${100*(1-k)}% 0 0 0)`}
 inout('h1',0,A-.1,.25,60);inout('h2',A,B+.3,.2,60);inout('h3',B+.35,C,.25,60);inout('h4',C+.1,T4-.1,.25,60);
 if(T<.15){$('h1').style.opacity=1;$('h1').style.translate='0 0'}
"""
html = build("wb", "Test · Nº05", heads, stage, scene,
             ["Say what you sell.", "Say where you are.", "One button: book or call."], "Pass the<br>5-second test",
             "Would yours<br>pass?", "Comment 1 for yes, 2 for not yet. Or comment SITE and send me your link. I’ll do the 5-second test on it. Free.",
             "SITE", "Írd meg: 1 vagy 2? Vagy írd kommentbe: SITE — és küldd el a linket.")
if __name__ == "__main__":
    run("wb", html)
