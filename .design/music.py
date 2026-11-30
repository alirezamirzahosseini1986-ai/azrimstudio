"""Original, royalty-free upbeat bed: drums + bass + plucked chords + pad, synthesized in numpy.
make(path, dur, bpm=118, style='pop'|'house'|'lofi', seed=1, sfx=[(t,'pop'|'whoosh'|'riser'|'hit')])"""
import numpy as np, wave
from scipy.signal import butter, lfilter
SR = 44100

def lp(x, fc, order=2):
    b, a = butter(order, min(fc, SR/2-100)/(SR/2), 'low'); return lfilter(b, a, x)
def hp(x, fc, order=2):
    b, a = butter(order, fc/(SR/2), 'high'); return lfilter(b, a, x)
def env(n, a, d, s=0.0, r=0.0):
    t = np.arange(n)/SR; e = np.exp(-np.maximum(t-a, 0)/max(d, 1e-4)); e[t < a] = t[t < a]/a if a > 0 else 1
    return e*(1-s)+s if s else e
f = lambda m: 440*2**((m-69)/12)

def kick(g=1.0):
    n = int(.42*SR); t = np.arange(n)/SR
    ph = 2*np.pi*np.cumsum(45+140*np.exp(-t*28))/SR
    return g*(np.sin(ph)*np.exp(-t*7.5) + .12*lp(np.random.randn(n), 4000)*np.exp(-t*300))
def snare(g=1.0):
    n = int(.25*SR); t = np.arange(n)/SR
    body = np.sin(2*np.pi*190*t)*np.exp(-t*25)
    nz = hp(lp(np.random.randn(n), 6000, 4), 1800, 4)*np.exp(-t*22)
    return g*(.45*body + .7*nz)
def clap(g=1.0):
    n = int(.22*SR); t = np.arange(n)/SR; nz = hp(lp(np.random.randn(n), 5000, 4), 1200, 4)
    e = sum(np.exp(-np.maximum(t-o, 0)*60)*(t >= o) for o in (0, .012, .024)) + .6*np.exp(-np.maximum(t-.03, 0)*14)*(t >= .03)
    return g*nz*e*.35
def hat(g=1.0, open_=False):
    n = int((.22 if open_ else .05)*SR); t = np.arange(n)/SR
    return g*hp(np.random.randn(n), 8000, 4)*np.exp(-t*(16 if open_ else 110))*.22
def bass(m, L, g=1.0):
    n = int(L*SR); t = np.arange(n)/SR; fr = f(m)
    x = .6*np.sin(2*np.pi*fr*t) + .4*np.sign(np.sin(2*np.pi*fr*t))*.35
    return g*lp(x, 700)*np.minimum(1, t/.005)*np.exp(-t*3.2)
def pluck(notes, L, g=1.0, bright=3200):
    n = int(L*SR); t = np.arange(n)/SR; x = np.zeros(n)
    for m in notes:
        fr = f(m); saw = 2*((t*fr) % 1)-1
        x += saw + .5*np.sin(2*np.pi*fr*2*t)
    return g*lp(x/len(notes), bright)*np.exp(-t*6)*np.minimum(1, t/.003)
def pad(notes, L, g=1.0):
    n = int(L*SR); t = np.arange(n)/SR; x = np.zeros(n)
    for m in notes:
        for d in (-.08, .08): x += np.sin(2*np.pi*f(m+d)*t + np.random.rand()*6)
    e = np.minimum(1, t/.4)*np.minimum(1, (L-t)/.4)
    return g*lp(x/len(notes), 1800)*e
def whoosh(L=.6, g=1.0):
    n = int(L*SR); x = np.random.randn(n); out = np.zeros(n)
    for i, c in enumerate(np.linspace(400, 5000, 8)):
        seg = slice(i*n//8, (i+1)*n//8); out[seg] = lp(x, c)[seg]
    return g*lp(out, 6000)*np.sin(np.pi*np.arange(n)/n)**2*.3
def riser(L=1.2, g=1.0):
    n = int(L*SR); t = np.arange(n)/SR
    return g*hp(lp(np.random.randn(n), 9000, 4), 2500, 4)*(t/L)**2*.18 + g*np.sin(2*np.pi*(300+900*(t/L)**2)*t)*(t/L)**2*.15
def hit(g=1.0):
    return kick(g*1.1)[:int(.4*SR)] + np.pad(clap(g), (0, int(.4*SR)-int(.22*SR)))
def popfx(g=1.0):
    n = int(.07*SR); t = np.arange(n)/SR
    return g*.35*(np.sin(2*np.pi*1100*t)*np.exp(-t*80))

PROGS = {
 'pop':   [[57,60,64,67],[53,57,60,64],[60,64,67,71],[55,59,62,67]],   # Am7 Fmaj7 Cmaj7 G
 'house': [[50,57,60,65],[48,55,60,64],[46,53,58,62],[48,55,60,64]],   # Dm7 C Bb C
 'lofi':  [[50,53,57,60],[55,59,62,65],[48,52,55,59],[45,48,52,55]],   # Dm7 G7 Cmaj7 Am7
}

def make(path, dur, bpm=118, style='pop', seed=1, sfx=(), drop=0.0, end_hit=True):
    np.random.seed(seed)
    n = int((dur+1.0)*SR); mix = {k: np.zeros(n) for k in ('dr', 'bs', 'ch', 'pd', 'fx')}
    def add(k, sig, at):
        i = int(at*SR); j = min(n, i+len(sig))
        if i < n and j > i: mix[k][i:j] += sig[:j-i]
    beat = 60/bpm; bar = 4*beat; prog = PROGS[style]
    nb = int(np.ceil(dur/bar))+1
    for b in range(nb):
        t0 = b*bar; ch = prog[b % 4]; full = t0 >= drop
        for q in range(4):
            tq = t0+q*beat
            if full or q in (0, 2): add('dr', kick(.95 if full else .6), tq)
            if full and q in (1, 3): add('dr', clap(.9) if style != 'lofi' else snare(.7), tq)
            for e8 in (0, .5):
                sw = .04*beat if (e8 and style == 'lofi') else 0
                add('dr', hat(.55 if e8 else .35, open_=(e8 and style == 'house' and q % 2 == 1)), tq+e8*beat+sw)
            if full and style != 'lofi': add('dr', hat(.2), tq+.25*beat); add('dr', hat(.2), tq+.75*beat)
            # bass: 8ths on root, octave pop
            root = ch[0]-12
            for e8 in (0, .5):
                add('bs', bass(root + (12 if (e8 and q == 3) else 0), beat*.48, .9 if full else .55), tq+e8*beat)
            # pluck chords on offbeats + syncopation
            if q in (0, 1, 2, 3):
                add('ch', pluck([m+12 for m in ch], beat*.9, .55 if full else .4, 3600 if full else 2200), tq+.5*beat)
            if q == 3: add('ch', pluck([ch[-1]+24], beat*.6, .25), tq+.75*beat)
        add('pd', pad(ch, bar, .35), t0)
    for (t, kind) in sfx:
        if kind == 'pop': add('fx', popfx(1), t)
        elif kind == 'whoosh': add('fx', whoosh(.55, .9), t-.3)
        elif kind == 'riser': add('fx', riser(1.2, 1), t-1.2)
        elif kind == 'hit': add('fx', hit(.9), t)
    if end_hit: add('fx', hit(.8), dur-2.2)
    # sidechain duck on pad/chords from kick positions
    duck = np.ones(n)
    for b in range(nb*4):
        if b*beat >= drop or b % 2 == 0:
            i = int(b*beat*SR); L = int(.18*SR); j = min(n, i+L)
            if i < n: duck[i:j] = np.minimum(duck[i:j], .45+.55*np.linspace(0, 1, j-i))
    out = .75*mix['dr'] + .95*mix['bs'] + 1.0*mix['ch']*duck + .7*mix['pd']*duck + .6*mix['fx']
    out = out[:int(dur*SR)]
    t = np.arange(len(out))/SR; out *= np.minimum(1, t/.05)*np.minimum(1, (dur-t)/1.0)
    out = np.tanh(out/np.max(np.abs(out))*1.15)/np.tanh(1.15)*.9
    st = np.stack([out, np.roll(out, 7)], 1)
    w = wave.open(str(path), 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
