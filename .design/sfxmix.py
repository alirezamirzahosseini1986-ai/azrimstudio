import numpy as np, subprocess, wave, sys, json
SR=44100; SFX='/home/claude/music_src/sfx'
def load(p):
    d=subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-ac','2','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
    return np.frombuffer(d,np.int16).reshape(-1,2).astype(np.float32)/32768
def mix(music, offset, dur, cues, out, music_gain=.8):
    m=load(music)[int(offset*SR):int((offset+dur)*SR)]*music_gain
    n=int(dur*SR); m=np.pad(m,((0,max(0,n-len(m))),(0,0)))[:n]
    t=np.arange(n)/SR; m*= (np.minimum(1,t/.1)*np.minimum(1,(dur-t)/1.3))[:,None]
    fx=np.zeros_like(m); cache={}
    for (tt,name,g,ml) in cues:
        s=cache.setdefault(name,load(f'{SFX}/{name}.wav'))
        s=s[:int(ml*SR)] if ml else s
        if ml: s=s*np.minimum(1,(len(s)-np.arange(len(s)))/(.05*SR))[:,None]
        s=s/ (np.abs(s).max()+1e-6)
        i=int(tt*SR); j=min(n,i+len(s))
        if i<n: fx[i:j]+=g*s[:j-i]
    o=m+fx*.55; o=o/max(1,np.abs(o).max()/.95)
    w=wave.open(out,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype(np.int16).tobytes()); w.close()
