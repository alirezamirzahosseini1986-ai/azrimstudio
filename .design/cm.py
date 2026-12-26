"""Game Nº02 — 'The 1-second colour test.' Three fictional brands flash for 1 s each; then: what colour was the first one? Lesson: own one colour."""
from reelbase import build, run, INK, PAPER, RED, GOLD
TOM = "#D7261E"
RAIN = ["#2433C2", "#E0217D", "#0F8A4A", "#F39A1C", "#7A3FD1", "#18A6C9"]
c1 = "".join(f'<span style="color:{RAIN[i % 6]}">{ch}</span>' for i, ch in enumerate("Csupa"))
cards = f"""
 <div id=k0 class=x style="left:0;top:0;width:760px;height:760px;background:#FFF7E8;display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:0">
  <div style="display:flex;gap:16px;margin-bottom:30px">{''.join(f'<i style="width:44px;height:44px;border-radius:50%;background:{c}"></i>' for c in RAIN)}</div>
  <div style="font-family:BG;font-weight:800;font-size:170px;line-height:1">{c1}</div>
  <div class=lab style="margin-top:26px;color:#555;font-size:24px">bakery · Budapest</div></div>
 <div id=k1 class=x style="left:0;top:0;width:760px;height:760px;background:{TOM};display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:0">
  <div style="font-family:FR;font-style:italic;font-weight:900;font-size:170px;line-height:1;color:#FFF7E8">Paprika</div>
  <div class=lab style="margin-top:26px;color:#FFF7E8;font-size:24px">bistro · Budapest</div></div>
 <div id=k2 class=x style="left:0;top:0;width:760px;height:760px;background:#E9E1D2;display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:0">
  <div style="font-family:IT;font-weight:300;font-size:130px;line-height:1;color:#CDBFA8;letter-spacing:6px">szemes</div>
  <div class=lab style="margin-top:26px;color:#B9AC96;font-size:24px">coffee · Budapest</div></div>"""
stage = f"""
<div id=cw class=x data-qa="overlap" style="left:160px;top:700px;width:760px;height:760px">{cards}
 <div id=qm class="x big" style="left:0;top:0;width:760px;height:760px;display:flex;align-items:center;justify-content:center;font-size:360px;color:#d8cfbf;opacity:0;border:8px dashed #d8cfbf;box-sizing:border-box">?</div>
</div>
<div id=nb class="x big" style="left:0;right:0;top:1500px;text-align:center;font-size:72px;opacity:0"></div>
<div id=trio class=x data-qa="overlap" style="left:60px;top:760px;width:960px;height:520px;opacity:0">
 <div class=x style="left:0;top:0;width:300px;height:300px;background:#FFF7E8;display:flex;align-items:center;justify-content:center"><div style="font-family:BG;font-weight:800;font-size:76px">{c1}</div></div>
 <div class=x style="left:330px;top:0;width:300px;height:300px;background:{TOM};display:flex;align-items:center;justify-content:center"><div style="font-family:FR;font-style:italic;font-weight:900;font-size:70px;color:#FFF7E8">Paprika</div></div>
 <div class=x style="left:660px;top:0;width:300px;height:300px;background:#E9E1D2;display:flex;align-items:center;justify-content:center"><div style="font-family:IT;font-weight:300;font-size:58px;color:#CDBFA8">szemes</div></div>
 <div id=l0 class="x lab" style="left:0;top:330px;width:300px;text-align:center;font-size:30px;color:#D7261E;opacity:0">6 colours =<br>no colour</div>
 <div id=l1 class="x lab" style="left:330px;top:330px;width:300px;text-align:center;font-size:30px;color:#1E7A4B;opacity:0">1 colour =<br>you remember it</div>
 <div id=l2 class="x lab" style="left:660px;top:330px;width:300px;text-align:center;font-size:30px;color:#7a6a55;opacity:0">too quiet =<br>gone</div>
</div>"""
heads = [("h1", "Remember<br>these 3 brands.", 124), ("h2", "Quick: what colour<br>was the first one?", 108),
         ("h3", "You can name<br><span style='color:#D7261E'>the red one.</span>", 120), ("h4", "Own one colour.<br>For years.", 120)]
scene = r"""
 const F0=1.3, Q=4.5, R=7.5, C=9.0;
 // three flashes, 1 s each
 [0,1,2].forEach(i=>{const st=F0+i*1.0, on=T>=st&&T<st+1.0; const el=$('k'+i); el.style.opacity=on?1:0; el.style.scale = on? (1.04-0.04*E((T-st)/.25)) : 1});
 {const el=$('nb'); const i=Math.floor((T-F0)/1.0); el.textContent=(T>=F0&&T<F0+3)?`${i+1} / 3`:''; el.style.opacity=(T>=F0&&T<F0+3)?1:0}
 // question card + countdown
 {const on=T>=Q&&T<R; $('qm').style.opacity=on?1:0; $('cd') }
 {const el=$('nb'); if(T>=Q&&T<R){const n=3-Math.floor((T-Q)/1.0); el.textContent=`${Math.max(1,n)}…`; el.style.opacity=1; el.style.color='#D7261E'} else if(T>=F0+3) {el.style.opacity=0}}
 // reveal: all three side by side with labels
 {const k=E((T-R)/.5); $('trio').style.opacity=k; $('cw').style.opacity=1-k;
  [0,1,2].forEach(i=>{const st=R+.6+i*.4; $('l'+i).style.opacity=E((T-st)/.3)})}
 inout('h1',0,Q-.1,.25,60);inout('h2',Q,R,.25,60);inout('h3',R+.05,C,.25,60);inout('h4',C+.05,T4-.1,.25,60);
 if(T<.15){$('h1').style.opacity=1;$('h1').style.translate='0 0'}
"""
html = build("cm", "Game · Nº02", heads, stage, scene,
             ["Pick one colour.", "Use it on everything.", "Keep it for years."], "A brand people<br>can name",
             "What colour<br>was it?", "Comment the colour of the first brand. Or comment COLOUR and send me your logo. I’ll tell you if people will remember it. Free.",
             "COLOUR", "Írd meg, milyen színű volt az első! Vagy kommenteld: COLOUR.")
if __name__ == "__main__":
    run("cm", html)
