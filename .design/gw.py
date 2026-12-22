"""Christmas Day — 'Unwrap the logo.' A gift unwraps to a wordmark: csillag (star) — the dot of the i is a gold star. Fictional paper shop. 10.5 s."""
import reelbase
from reelbase import build, run, INK, PAPER, GOLD
reelbase.SEC = 10.5
BRED = "#B3261E"
STAR = '<svg viewBox="-50 -50 100 100" width=100% height=100%><path d="M0,-46 L13,-15 46,-13 20,8 29,42 0,23 -29,42 -20,8 -46,-13 -13,-15Z" fill="#C9A84C"/></svg>'
paper = f"background:{BRED} repeating-linear-gradient(45deg,rgba(255,255,255,.0) 0 34px,rgba(255,255,255,.09) 34px 40px)"
tris = {"tt": "polygon(0 0,100% 0,50% 50%)", "tr": "polygon(100% 0,100% 100%,50% 50%)", "tb": "polygon(0 100%,100% 100%,50% 50%)", "tl": "polygon(0 0,0 100%,50% 50%)"}
flaps = "".join(f'<div id={k} class=x style="inset:0;{paper};clip-path:{v}"></div>' for k, v in tris.items())
stage = f"""
<div id=box class=x data-qa="overlap" style="left:190px;top:720px;width:700px;height:700px">
 <div id=card class=x style="inset:0;background:#F7F2E6;box-shadow:inset 0 0 0 3px #e2d8c3">
  <div id=wm class=x style="left:0;right:0;top:250px;text-align:center;font-family:FR;font-weight:900;font-size:150px;line-height:1.2;color:{INK}">cs<span id=ii>ı</span>llag</div>
  <div id=st class=x style="width:78px;height:78px;opacity:0">{STAR}</div>
  <div id=sub class="x lab" style="left:0;right:0;top:500px;text-align:center;color:#7a6a55;font-size:26px;opacity:0">papírbolt · Budapest</div>
 </div>
 {flaps}
 <div id=rv class=x style="left:320px;top:0;width:60px;height:700px;background:{GOLD};transform-origin:50% 50%"></div>
 <div id=rh class=x style="left:0;top:320px;width:700px;height:60px;background:{GOLD};transform-origin:50% 50%"></div>
 <svg id=bow class=x style="left:160px;top:160px;overflow:visible" width=380 height=270 viewBox="0 0 240 170">
  <path d="M120,120 C60,20 0,40 20,100 C30,140 90,135 120,120Z" fill="{GOLD}" stroke="#a8893a" stroke-width="4"/>
  <path d="M120,120 C180,20 240,40 220,100 C210,140 150,135 120,120Z" fill="{GOLD}" stroke="#a8893a" stroke-width="4"/>
  <circle cx=120 cy=120 r=22 fill="#a8893a"/></svg>
</div>"""
heads = [("h1", "Unwrap<br>the logo.", 140), ("h2", "A paper shop<br>called csillag.", 116), ("h3", "The dot was<br><span style='color:#C9A84C'>always a star.</span>", 116)]
scene = r"""
 const P=1.1, R=1.7, U=2.5, S=3.5;
 // bow pops off, ribbons pull away
 {const k=E((T-P)/.5),b=$('bow');b.style.translate=`${260*k}px ${-520*k}px`;b.style.rotate=`${40*k}deg`;b.style.opacity=1-cl((T-P-.3)/.3)}
 {const k=IO((T-R)/.6);$('rv').style.scale=`1 ${1-k}`;$('rh').style.scale=`${1-k} 1`;$('rv').style.opacity=$('rh').style.opacity=k>=1?0:1}
 // paper flaps fly to the corners
 const dir={tt:[0,-1],tr:[1,0],tb:[0,1],tl:[-1,0]};
 Object.entries(dir).forEach(([id,[dx,dy]],i)=>{const k=IO((T-U-i*.06)/.7),el=$(id);
   const d=dy<0?260:520;el.style.translate=`${dx*d*k}px ${dy*d*k}px`;el.style.rotate=`${(i%2?1:-1)*25*k}deg`;el.style.opacity=1-cl(k*1.25)});
 // star lands on the i
 {const r=$('ii').getBoundingClientRect(),bx=$('box').getBoundingClientRect(),el=$('st'),k=BK((T-S)/.45);
  el.style.left=(r.left-bx.left+r.width/2-39)+'px';el.style.top=(r.top-bx.top+r.height*.08-34)+'px';
  el.style.opacity=cl((T-S)/.1);el.style.scale=.2+.8*k;el.style.rotate=`${(1-k)*-90}deg`}
 $('sub').style.opacity=E((T-S-.6)/.4);
 inout('h1',0,U-.1,.25,60);inout('h2',U+.05,S+.4,.25,60);inout('h3',S+.5,END-.1,.25,60);
 if(T<.15){$('h1').style.opacity=1;$('h1').style.translate='0 0'}
"""
html = build("gw", "Logo stories · Nº08", heads, stage, scene, ["", "", ""], "",
             "Boldog<br>karácsonyt!", "Which logo should I unwrap next? Comment 1 for a café, 2 for a shop.",
             "1 or 2?", "Melyik logót csomagoljam ki legközelebb? 1 = kávézó, 2 = bolt.", T4=99, END=7.3, css="#c1{line-height:1.22!important} #c2{top:630px!important}")
if __name__ == "__main__":
    run("gw", html)
