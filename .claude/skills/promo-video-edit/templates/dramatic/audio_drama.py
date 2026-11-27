"""Dramatic score + SFX for Ring Titanium. Usage: python3 audio_drama.py timeline.json voice.wav out.wav
Suspense (drone, heartbeat, tremolo strings, braams) until the price reveal, then epic taiko + string ostinato (90 BPM, D minor)."""
import json, sys, os
import numpy as np
from scipy import signal
from scipy.io import wavfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import audio as base  # house SFX library (whoosh, impact, pop, kaching, tick, stamp, shimmer, ...)
from audio import SR, t_, env_exp, noise, bp, lp, hp, norm, sweep, saw, supersaw, midi

rng = np.random.default_rng(11)

# ---------- new SFX ----------
def ping():
    out = np.zeros(int(0.35 * SR))
    for o, f in ((0, 1318.5), (0.075, 1760.0)):
        d = 0.25; s = (np.sin(2*np.pi*f*t_(d)) + 0.3*np.sin(4*np.pi*f*t_(d))) * env_exp(d, 18)
        i = int(o * SR); out[i:i+len(s)] += s
    return norm(out, 0.6)

def heartbeat():
    out = np.zeros(int(0.7 * SR))
    for o, g in ((0, 1.0), (0.22, 0.7)):
        d = 0.25; s = sweep(70, 38, d) * env_exp(d, 14) * g + lp(noise(d), 200) * env_exp(d, 30) * 0.3 * g
        i = int(o * SR); out[i:i+len(s)] += s
    return norm(out, 0.95)

def braam(d=3.0):
    t = t_(d)
    v = sum(supersaw(midi(m), d) for m in (26, 38, 45, 50)) / 4
    cut = 200 + 2600 * np.exp(-t * 2.5) * np.minimum(1, t / 0.05)
    # time-varying lowpass via block filtering
    out = np.zeros_like(v); blk = 512; zi = None
    for i in range(0, len(v), blk):
        sos = signal.butter(2, max(80, cut[i]), "low", fs=SR, output="sos")
        if zi is None: zi = signal.sosfilt_zi(sos) * 0
        out[i:i+blk], zi = signal.sosfilt(sos, v[i:i+blk], zi=zi)
    sub = np.sin(2*np.pi*36.7*t) * 0.8
    e = np.minimum(1, t / 0.03) * np.exp(-t * 1.1)
    return norm((out + sub) * e, 0.95)

def slash():
    d = 0.35; t = t_(d)
    return norm(hp(noise(d), 2500) * np.exp(-((t - 0.08) ** 2) / 0.002) + sweep(3000, 800, d) * env_exp(d, 25) * 0.3, 0.8)

def ting():
    d = 1.4; t = t_(d)
    s = sum(np.sin(2*np.pi*f*t) * np.exp(-t*k) * g for f, k, g in ((3150, 3, 1), (4720, 4, .7), (6890, 6, .5), (8420, 8, .3)))
    s[: int(0.004*SR)] += bp(noise(0.004), 3000, 9000) * 0.8
    return norm(s, 0.6)

def swoosh_rev(d=1.0):
    return whoosh_rev(d)
def whoosh_rev(d=1.0):
    x = base.riser(d)
    return norm(x, 0.7)

SFX = dict(base.SFX)
SFX.update({"ping": ping, "heartbeat": heartbeat, "braam": braam, "braam_small": lambda: braam(1.8) * 0.7,
            "slash": slash, "ting": ting, "inhale": lambda: whoosh_rev(0.9)})

# ---------- score ----------
def tremolo(notes, d, rate=11):
    t = t_(d)
    v = sum(saw(midi(n), d) for n in notes) / len(notes)
    v = lp(v, 2200)
    return v * (0.55 + 0.45 * np.sin(2*np.pi*rate*t))

def drone(d, root=26):
    t = t_(d)
    v = (saw(midi(root), d) + saw(midi(root) * 1.003, d) + 0.5 * saw(midi(root + 12), d)) / 2.5
    v = lp(v, 260)
    return v * (0.8 + 0.2 * np.sin(2*np.pi*0.25*t))

def taiko():
    d = 0.9; s = sweep(110, 42, 0.12); s = np.concatenate([s, np.sin(2*np.pi*42*t_(d-0.12))])
    e = env_exp(d, 5.5); m = min(len(s), len(e)); s = s[:m] * e[:m]
    s[: int(0.03*SR)] += lp(noise(0.03), 1500) * 0.6
    return s

def tom(f=95):
    d = 0.45; s = sweep(f*1.6, f, 0.06); s = np.concatenate([s, np.sin(2*np.pi*f*t_(d-0.06))])
    e = env_exp(d, 9); m = min(len(s), len(e)); return s[:m] * e[:m] * 0.6

def score(total, reveal, silences, end_hit):
    n = int(total * SR); out = np.zeros(n + 4 * SR)
    def put(x, at, g=1.0):
        i = int(at * SR)
        if 0 <= i < len(out): out[i:i+len(x)] += x[: len(out) - i] * g
    # suspense layers: drone + tremolo strings, chord shifts per section
    secs = [(0.0, 4.57, [50, 53, 57], 26), (6.57, 16.5, [50, 53, 57], 26), (16.5, 23.97, [46, 50, 53], 22), (23.97, reveal - 0.05, [45, 49, 52, 57], 21)]
    for a, b, ch, root in secs:
        d = b - a; dr = drone(d, root); tr = tremolo(ch, d)
        ramp = np.linspace(0.35, 1.0, len(tr)) ** 1.5
        fade = np.minimum(1, t_(d) / 0.4) * np.minimum(1, (d - t_(d)) / 0.15)
        put(dr * fade * 0.9, a); put(tr * ramp * fade * 0.5, a)
    # hook: accelerating heartbeat + clock
    hb = 0.0; per = 0.95
    while hb < 4.4:
        put(heartbeat() * 0.9, hb); hb += per; per = max(0.55, per * 0.9)
    for k in range(int(4.5 / 0.5)): put(base.tick(2600, 0.02) * 0.4, k * 0.5)
    # price tension heartbeats
    for at in (23.97, 24.9, 25.8, 26.6): put(heartbeat() * 0.9, at)
    # braams
    for at, g in ((4.62, 0.9), (5.5, 1.0), (23.05, 0.6), (reveal, 1.2), (end_hit, 1.0)):
        put(braam() * g, at)
    # epic section after reveal: 90 BPM
    beat = 60 / 90; bar = beat * 4
    prog = [[50, 53, 57], [46, 50, 53], [53, 57, 60], [48, 52, 55]]  # Dm Bb F C
    roots = [26, 22, 29, 24]
    T, Tm = taiko(), tom()
    t0 = reveal; k = 0
    while t0 + k * beat < end_hit - 0.05:
        at = t0 + k * beat; b = k // 4; pos = k % 4; ci = b % 4
        if pos in (0, 2): put(T, at, 1.0 if pos == 0 else 0.75)
        if pos == 3: put(Tm, at); put(tom(120), at + beat / 2)
        if pos == 1: put(tom(80), at + beat / 2, 0.8)
        # string ostinato 8ths
        notes = prog[ci] + [prog[ci][0] + 12]
        for h in range(2):
            m = notes[(k * 2 + h) % 4] + 12
            st = lp(saw(midi(m), beat / 2 * 0.9), 2400) * env_exp(beat / 2 * 0.9, 5)
            put(st * 0.32, at + h * beat / 2)
        if pos == 0:
            pad = sum(supersaw(midi(m), bar) for m in prog[ci]) / 3
            pad = lp(pad, 1500) * np.minimum(1, t_(bar) / 0.2) * np.minimum(1, (bar - t_(bar)) / 0.3)
            put(pad * 0.35, at); put(lp(saw(midi(roots[ci]), bar), 300) * env_exp(bar, 0.8) * 0.6, at)
        k += 1
    # end tail: final chord ring
    fin = sum(supersaw(midi(m), 3.5) for m in (38, 50, 53, 57, 62)) / 5
    put(lp(fin, 2200) * env_exp(3.5, 1.3) * 1.2, end_hit)
    out = out[:n]
    # hard silences (drama): mute music except heartbeats region handled by caller
    for a, b in silences:
        i, j = int(a * SR), int(b * SR); L = int(0.04 * SR)
        g = np.ones(n); g[i:j] = 0.0
        g[max(0, i - L):i] = np.linspace(1, 0, min(L, i))
        out *= g
    return out


# ---------- extra suspense SFX ----------
def revswell(d=1.0):
    t = t_(d); n = hp(noise(d), 1800) * (t / d) ** 3
    tone = sum(np.sin(2*np.pi*midi(m)*t) for m in (74, 75, 81)) / 3 * (t / d) ** 2.5 * 0.35
    x = n + tone; x[-int(0.01*SR):] *= np.linspace(1, 0, int(0.01*SR))
    return norm(x, 0.8)

def subdrop(d=1.2):
    t = t_(d); return norm(sweep(70, 24, d) * np.exp(-t * 2.2), 0.95)

def boom():
    d = 1.0; t = t_(d)
    b = sweep(90, 32, 0.4); b = np.concatenate([b, np.sin(2*np.pi*32*t_(d - 0.4))]) [:len(t)] * np.exp(-t * 3)
    b[: int(0.05*SR)] += lp(noise(0.05), 800) * np.linspace(1, 0, int(0.05*SR)) * 0.6
    return norm(b, 0.95)

def glitch():
    d = 0.35; x = np.zeros(int(d*SR))
    for k in range(7):
        a = rng.uniform(0, d - 0.04); L = int(rng.uniform(0.01, 0.04) * SR); i = int(a*SR)
        seg = np.round(rng.standard_normal(L) * 3) / 3 * rng.uniform(0.3, 1)
        x[i:i+L] += bp(seg, rng.uniform(300, 1500), 6000)
    return norm(x, 0.6)

def stinger():
    d = 1.6; t = t_(d)
    v = sum(saw(midi(m), d) for m in (74, 75, 80, 86)) / 4
    v = hp(lp(v, 6000), 400) * (0.6 + 0.4*np.sin(2*np.pi*13*t)) * np.minimum(1, t / 0.02) * np.exp(-t * 2.2)
    return norm(v, 0.8)

def bigriser(d=1.3):
    t = t_(d)
    n = hp(noise(d), 1200) * (t / d) ** 2.2
    s = sweep(110, 880, d) * (t / d) ** 1.8 * 0.4 + sweep(116, 932, d) * (t / d) ** 1.8 * 0.3
    return norm(n + s, 0.85)

SFX.update({"revswell": revswell, "revswell_s": lambda: revswell(0.6) * 0.8, "subdrop": subdrop, "boom": boom,
            "glitch": glitch, "stinger": stinger, "bigriser": bigriser})

# ---------- full-length suspense score ----------
def score_suspense(total, reveal, silences, end_hit):
    n = int(total * SR); out = np.zeros(n + 4 * SR)
    def put(x, at, g=1.0):
        i = int(at * SR)
        if 0 <= i < len(out): out[i:i+len(x)] += x[: len(out) - i] * g
    BPM = 100; beat = 60 / BPM; bar = beat * 4
    # intensity curve 0..1 over the film
    def inten(t):
        pts = [(0, .55), (4.5, .9), (6.57, .45), (16.5, .55), (23.97, .7), (30.0, .95), (reveal, 1.0), (47, .8), (54.9, 1.0), (end_hit, 1.0)]
        for (a, va), (b, vb) in zip(pts, pts[1:]):
            if a <= t <= b: return va + (vb - va) * (t - a) / (b - a)
        return pts[-1][1]
    # 1) drone bed whole film
    d = total; dr = drone(d, 26); put(dr * 0.8, 0)
    sub = np.sin(2*np.pi*36.7*t_(d)) * 0.35 * (0.7 + 0.3*np.sin(2*np.pi*0.2*t_(d))); put(sub, 0)
    # 2) dissonant high tremolo cluster swells (hook, pre-price, pre-CTA)
    for a, b, g in ((0.0, 4.5, .55), (23.97, 30.0, .6), (50.5, 54.9, .5)):
        dd = b - a; tr = tremolo([74, 75, 81], dd, 13); env = (t_(dd) / dd) ** 1.6
        put(hp(tr, 500) * env * g, a)
    # 3) heartbeat in hook (accelerating)
    hb = 0.0; per = 0.95
    while hb < 4.4:
        put(heartbeat() * 0.85, hb); hb += per; per = max(0.5, per * 0.88)
    # 4) bass ostinato + ticking clock from intro to end (thriller pulse)
    pat = [26, 26, 26, 27, 26, 26, 26, 29]          # D D D Eb D D D F (8ths) — semitone tension
    chords = [26, 22, 19, 21]                        # Dm Bb Gm A (A = unresolved dominant)
    T, Tm = taiko(), tom()
    k = 0; t0 = 6.57
    while t0 + k * beat / 2 < end_hit - 0.05:
        at = t0 + k * beat / 2; b = int((k // 8)); ci = b % 4; I = inten(at)
        root = chords[ci] + (pat[k % 8] - 26)
        note = lp(saw(midi(root), beat / 2 * 0.85), 380 + 900 * I) * env_exp(beat / 2 * 0.85, 6)
        put(note * (0.35 + 0.35 * I), at)
        if k % 2 == 0: put(base.tick(2400 if (k // 2) % 2 == 0 else 1800, 0.02) * (0.25 + 0.2 * I), at)
        if at >= reveal - 0.01:
            if k % 8 == 0: put(T, at, 0.9 * I)
            if k % 8 == 5: put(T, at, 0.55 * I)
            if k % 16 == 14: put(Tm, at); put(tom(120), at + beat / 4)
            if k % 8 == 0:
                st = sum(saw(midi(m), bar) for m in (chords[ci] + 24, chords[ci] + 27, chords[ci] + 31)) / 3
                st = lp(st, 1800) * (0.6 + 0.4*np.sin(2*np.pi*12*t_(bar))) * np.minimum(1, t_(bar) / 0.2) * np.minimum(1, (bar - t_(bar)) / 0.2)
                put(st * 0.3 * I, at)
        k += 1
    # 5) braams on reveals (title, mega sale, price reveal, CTA, end)
    for at, g in ((4.62, 0.9), (5.5, 1.0), (23.05, 0.55), (reveal, 1.2), (55.96, 0.7), (end_hit, 1.0)):
        put(braam() * g, at)
    fin = sum(supersaw(midi(m), 3.5) for m in (38, 50, 53, 57, 63)) / 5     # ends on a tense Dm(b9) chord
    put(lp(fin, 2000) * env_exp(3.5, 1.4) * 1.1, end_hit)
    out = out[:n]
    for a, b in silences:
        i, j = int(a * SR), int(b * SR); L = int(0.04 * SR)
        g = np.ones(n); g[i:j] = 0.0; g[max(0, i - L):i] = np.linspace(1, 0, min(L, i)); out *= g
    return out

def main():
    tlj, voice_p, out_p = sys.argv[1:4]
    tl = json.load(open(tlj)); total = tl["total"]
    sr, v = wavfile.read(voice_p); v = v.astype(np.float64) / 32768.0
    if v.ndim > 1: v = v.mean(1)
    n = int(total * SR); voice = np.zeros(n); voice[: min(n, len(v))] = v[:n]
    rms = np.sqrt(signal.sosfilt(signal.butter(1, 8, "low", fs=SR, output="sos"), voice ** 2) + 1e-12)
    active = (rms > 0.01).astype(float)
    duck = np.zeros(n); a, r = np.exp(-1 / (0.03 * SR)), np.exp(-1 / (0.35 * SR)); y = 0
    for i in range(0, n, 48):
        x = active[i]; c = (a if x > y else r) ** 48; y = c * y + (1 - c) * x; duck[i:i + 48] = y
    mus = score_suspense(total, tl["reveal"], tl.get("silences", []), tl["end_hit"])
    vr = np.sqrt(np.mean(voice[active > 0] ** 2)); mr = np.sqrt(np.mean(mus[int(1*SR):int((total-4)*SR)] ** 2))
    mus = np.tanh(mus / mr * vr * 0.95 / 0.8) * 0.8
    mus = mus * (1 - 0.5 * duck)
    sfx = np.zeros(n + SR * 4)
    for ev in tl["sfx"]:
        x = SFX[ev["name"]]() * ev.get("gain", 1.0)
        i = int(ev["t"] * SR); sfx[i:i + len(x)] += x[: len(sfx) - i]
    sfx = sfx[:n]
    sfx = sfx / (np.sqrt(np.mean(sfx[sfx != 0] ** 2)) + 1e-9) * vr * 0.5
    mix = voice + mus + sfx
    st = np.stack([mix, mix], 1); st = st / max(1.0, np.max(np.abs(st)) / 0.98)
    wavfile.write(out_p, SR, (st * 32767).astype(np.int16))
    wavfile.write(out_p.replace(".wav", "_music.wav"), SR, (np.clip(mus, -1, 1) * 32767).astype(np.int16))
    print("mixed", total)

if __name__ == "__main__":
    main()
