"""Original beat + synthesized SFX + mix with voice. Usage: python3 audio.py <timeline.json> <voice.wav> <out.wav>"""
import json, sys
import numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
rng = np.random.default_rng(7)

def t_(d): return np.arange(int(d * SR)) / SR
def env_exp(d, k): return np.exp(-t_(d) * k)
def noise(d): return rng.standard_normal(int(d * SR))
def bp(x, lo, hi, order=2): return signal.sosfilt(signal.butter(order, [lo, hi], "band", fs=SR, output="sos"), x)
def lp(x, f, order=2): return signal.sosfilt(signal.butter(order, f, "low", fs=SR, output="sos"), x)
def hp(x, f, order=2): return signal.sosfilt(signal.butter(order, f, "high", fs=SR, output="sos"), x)
def norm(x, peak=0.9):
    m = np.max(np.abs(x)) or 1
    return x / m * peak
def sweep(f0, f1, d, curve="exp"):
    t = t_(d)
    f = f0 * (f1 / f0) ** (t / d) if curve == "exp" else f0 + (f1 - f0) * t / d
    return np.sin(2 * np.pi * np.cumsum(f) / SR)

# ---------------- SFX ----------------
def whoosh(d=0.5, bright=1.0):
    n = noise(d); t = t_(d)
    out = np.zeros_like(n)
    bands = [(150, 600, 0.35), (500, 1800, 0.5), (1500, 5000 * bright, 0.62)]
    for lo, hi, peak in bands:
        e = np.exp(-((t / d - peak) ** 2) / 0.03)
        out += bp(n, lo, hi) * e
    return norm(out, 0.8)

def riser(d=1.2):
    t = t_(d); n = hp(noise(d), 1500) * (t / d) ** 2
    s = sweep(180, 1400, d) * (t / d) ** 1.5 * 0.3
    return norm(n * 0.6 + s, 0.7)

def impact(d=1.4):
    t = t_(d)
    body = sweep(140, 38, 0.25)
    body = np.concatenate([body, np.sin(2 * np.pi * 38 * t_(d - 0.25) + 0)]); e = env_exp(d, 3.2); m = min(len(body), len(e)); body = body[:m] * e[:m]
    crack = lp(noise(0.18), 3500) * env_exp(0.18, 25)
    out = body.copy(); out[: len(crack)] += crack * 0.7
    tail = (lp(noise(d), 900) * env_exp(d, 4) * 0.25)[:len(out)]
    return norm(out + tail[:len(out)], 0.95)

def pop(d=0.12, f0=1100, f1=320):
    return norm(sweep(f0, f1, d) * env_exp(d, 35), 0.7)

def bell(freqs, d=0.9, k=5.5):
    t = t_(d); out = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * k * (1 + i * 0.4)) / (1 + i * 0.5) for i, f in enumerate(freqs))
    return out

def kaching():
    chk = bp(noise(0.09), 2500, 9000) * env_exp(0.09, 40)
    b1 = bell([2093, 3322, 4440, 5920], 0.9, 4)
    b2 = bell([2637, 4186, 5274], 0.9, 4)
    out = np.zeros(int(1.1 * SR)); out[: len(chk)] += chk * 0.8
    o1 = int(0.05 * SR); out[o1:o1 + len(b1)] += b1 * 0.5
    o2 = int(0.12 * SR); out[o2:o2 + len(b2)] += b2 * 0.45
    return norm(out, 0.75)

def tick(f=1800, d=0.03): return norm(np.sin(2 * np.pi * f * t_(d)) * env_exp(d, 160) + bp(noise(d), 2000, 7000) * env_exp(d, 300) * 0.4, 0.6)

def thud():
    d = 0.45
    s = sweep(110, 48, d) * env_exp(d, 9)
    n = lp(noise(d), 600) * env_exp(d, 25) * 0.6
    return norm(s + n, 0.9)

def clack():
    d = 0.12; t = t_(d)
    s = (np.sin(2 * np.pi * 2650 * t) + 0.6 * np.sin(2 * np.pi * 4100 * t) + 0.3 * np.sin(2 * np.pi * 6300 * t)) * env_exp(d, 70)
    n = bp(noise(d), 1500, 8000) * env_exp(d, 400)
    return norm(s + n * 0.8, 0.8)

def pocket():
    out = np.zeros(int(0.9 * SR))
    c = clack(); out[: len(c)] += c
    roll = lp(noise(0.5), 400) * np.hanning(int(0.5 * SR)) * 0.25
    o = int(0.15 * SR); out[o:o + len(roll)] += roll
    th = thud() * 0.5; o = int(0.55 * SR); out[o:o + len(th)] += th[: len(out) - o]
    return norm(out, 0.8)

def shimmer(d=1.0, n_=26):
    out = np.zeros(int(d * SR))
    for _ in range(n_):
        f = rng.uniform(2500, 7500); st = rng.uniform(0, d * 0.6); dd = 0.35
        s = np.sin(2 * np.pi * f * t_(dd)) * env_exp(dd, 12)
        o = int(st * SR); out[o:o + len(s)] += s[: len(out) - o]
    out *= np.hanning(len(out)) ** 0.3
    return norm(out, 0.5)

def shutter():
    out = np.zeros(int(0.2 * SR))
    for o in (0.0, 0.075):
        c = bp(noise(0.02), 1200, 8000) * env_exp(0.02, 200)
        i = int(o * SR); out[i:i + len(c)] += c
    return norm(out, 0.6)

def pageflip():
    d = 0.3; t = t_(d)
    return norm(bp(noise(d), 1800, 7000) * np.sin(np.pi * t / d) ** 2 * (1 + 0.5 * np.sin(2 * np.pi * 30 * t)), 0.6)

def stamp():
    out = np.zeros(int(0.6 * SR))
    th = thud(); out[: len(th)] += th
    c = bp(noise(0.05), 800, 5000) * env_exp(0.05, 80); out[: len(c)] += c * 0.7
    return norm(out, 0.95)

def buzz():
    out = np.zeros(int(0.8 * SR))
    for o in (0.0, 0.35):
        d = 0.25; t = t_(d)
        s = np.sign(np.sin(2 * np.pi * 160 * t)) * 0.4 * (0.6 + 0.4 * np.sin(2 * np.pi * 25 * t)) * np.hanning(len(t)) ** 0.2
        s = lp(s, 1200); i = int(o * SR); out[i:i + len(s)] += s
    return norm(out, 0.5)

def confetti():
    out = np.zeros(int(1.0 * SR))
    p = pop(0.1, 600, 120); out[: len(p)] += p
    b = lp(noise(0.08), 3000) * env_exp(0.08, 40); out[: len(b)] += b * 0.8
    s = shimmer(0.9, 18); o = int(0.05 * SR); out[o:o + len(s)] += s[: len(out) - o] * 0.8
    return norm(out, 0.7)

SFX = {
    "whoosh": lambda: whoosh(0.45), "whoosh_big": lambda: whoosh(0.7, 1.2), "whoosh_small": lambda: whoosh(0.3) * 0.6,
    "riser": lambda: riser(1.2), "impact": impact, "pop": pop, "kaching": kaching, "tick": tick, "thud": thud,
    "clack": clack, "pocket": pocket, "shimmer": shimmer, "shutter": shutter, "pageflip": pageflip,
    "stamp": stamp, "buzz": buzz, "confetti": confetti, "clock": lambda: tick(2600, 0.02) * 0.6,
}

# ---------------- MUSIC (120 BPM, A minor: Am F C G) ----------------
BPM = 120; BEAT = 60 / BPM; BAR = BEAT * 4
def midi(n): return 440 * 2 ** ((n - 69) / 12)
CHORDS = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]  # Am F C G
ROOTS = [45, 41, 48, 43]

def kick():
    d = 0.35; s = sweep(150, 45, 0.08); s = np.concatenate([s, np.sin(2 * np.pi * 45 * t_(d - 0.08))])
    e = env_exp(d, 9); m = min(len(s), len(e))
    return s[:m] * e[:m]
def clap():
    d = 0.25; out = np.zeros(int(d * SR))
    for o in (0, 0.01, 0.022):
        n = bp(noise(d), 900, 3500) * env_exp(d, 22); i = int(o * SR); out[i:] += n[: len(out) - i]
    return out * 0.6
def hat(d=0.04, k=120): return hp(noise(d), 7000) * env_exp(d, k) * 0.35
def saw(f, d):
    t = t_(d); return sum(np.sin(2 * np.pi * f * h * t) / h * (-1) ** (h + 1) for h in range(1, 12)) * 0.6
def supersaw(f, d):
    return sum(saw(f * 2 ** (c / 1200), d) for c in (-12, -4, 4, 12)) / 4

def music(total):
    n = int(total * SR); mix = {k: np.zeros(n + SR * 2) for k in ("kick", "clap", "hat", "bass", "stab", "pluck", "pad")}
    K, C = kick(), clap()
    def put(track, x, at):
        i = int(at * SR)
        if i < 0 or i >= n: return
        mix[track][i:i + len(x)] += x[: len(mix[track]) - i]
    nb = int(total / BEAT) + 1
    for b in range(nb):
        at = b * BEAT; bar = int(at // BAR); ci = bar % 4
        hook = at < 1.95; outro = at >= 50.5
        if not outro:
            if not hook or b % 1 == 0: put("kick", K, at)
            if b % 2 == 1 and not hook: put("clap", C, at)
            put("hat", hat(0.12, 30) * 0.8, at + BEAT / 2)
            for s16 in range(4): put("hat", hat() * (0.5 if s16 % 2 else 0.3), at + s16 * BEAT / 4)
            # house bass on offbeats
            f = midi(ROOTS[ci]); put("bass", lp(saw(f, BEAT * 0.45), 600) * env_exp(BEAT * 0.45, 4), at + BEAT / 2)
            # chord stab on offbeat of beats 2 and 4 ("and")
            if b % 2 == 1:
                st = sum(supersaw(midi(m + 12), 0.22) for m in CHORDS[ci]) / 3
                put("stab", lp(st, 3200) * env_exp(0.22, 12), at + BEAT / 2)
            # pluck arp 16ths (sections only after intro)
            if not hook:
                notes = CHORDS[ci] + [CHORDS[ci][0] + 12]
                for s16 in range(4):
                    m = notes[(b * 4 + s16) % 4] + 24
                    pl = np.sin(2 * np.pi * midi(m) * t_(0.15)) * env_exp(0.15, 25) + 0.3 * np.sin(4 * np.pi * midi(m) * t_(0.15)) * env_exp(0.15, 40)
                    put("pluck", pl * 0.18, at + s16 * BEAT / 4)
        if b % 4 == 0:
            pd = sum(supersaw(midi(m), BAR) for m in CHORDS[ci]) / 3
            pd = lp(pd, 1400) * np.minimum(1, t_(BAR) / 0.3) * np.minimum(1, (BAR - t_(BAR)) / 0.4)
            put("pad", pd * 0.35, at)
    # outro: final big chord hit at 48.45 with long decay
    fin = sum(supersaw(midi(m), 3.0) for m in [45, 57, 60, 64, 69]) / 5
    fin = lp(fin, 2500) * env_exp(3.0, 2.2)
    put("pad", fin * 2.2, 50.5); put("kick", K * 1.3, 50.5); put("clap", C, 50.5)
    # sidechain pump on bass/pad/stab from kick
    pump = np.ones(n + SR * 2)
    for b in range(nb):
        i = int(b * BEAT * SR); L = int(0.22 * SR)
        pump[i:i + L] = np.minimum(pump[i:i + L], 0.35 + 0.65 * (np.arange(L) / L) ** 1.5)
    lv = {"kick": 0.9, "clap": 0.55, "hat": 0.35, "bass": 0.55, "stab": 0.35, "pluck": 0.5, "pad": 0.3}
    out = np.zeros(n + SR * 2)
    for k, x in mix.items():
        g = pump if k in ("bass", "pad", "stab") else 1
        out += x * g * lv[k]
    out = out[:n]
    # hook filter: lowpass the first 1.95s, open at drop
    cut = int(1.95 * SR); out[:cut] = lp(out[:cut], 900) * 1.2
    return out

def main():
    tlj, voice_p, out_p = sys.argv[1:4]
    tl = json.load(open(tlj)); total = tl["total"]
    sr, v = wavfile.read(voice_p); assert sr == SR
    v = v.astype(np.float64) / 32768.0
    if v.ndim > 1: v = v.mean(1)
    n = int(total * SR); voice = np.zeros(n); voice[: min(n, len(v))] = v[:n]
    # duck envelope from voice
    rms = np.sqrt(signal.sosfilt(signal.butter(1, 8, "low", fs=SR, output="sos"), voice ** 2) + 1e-12)
    active = (rms > 0.01).astype(float)
    # attack 30ms / release 350ms smoothing
    duck = np.zeros(n); a, r = np.exp(-1 / (0.03 * SR)), np.exp(-1 / (0.35 * SR)); y = 0
    for i in range(0, n, 48):  # coarse loop for speed
        x = active[i]; c = a if x > y else r; c = c ** 48; y = c * y + (1 - c) * x; duck[i:i + 48] = y
    mus = music(total)
    mus[:int(0.01*SR)] *= np.linspace(0, 1, int(0.01*SR))
    vr = np.sqrt(np.mean(voice[active > 0] ** 2)); mr = np.sqrt(np.mean(mus[int(2*SR):int(47*SR)] ** 2))
    mus = np.tanh(mus / mr * vr * 0.75 / 0.8) * 0.8          # beat ~5 dB under voice before ducking
    mus = mus * (1 - 0.62 * duck)
    sfx = np.zeros(n + SR * 3)
    for ev in tl["sfx"]:
        x = SFX[ev["name"]]() * ev.get("gain", 1.0)
        i = int(ev["t"] * SR); sfx[i:i + len(x)] += x[: len(sfx) - i]
    sfx = sfx[:n]
    sfx = sfx / (np.sqrt(np.mean(sfx[sfx != 0] ** 2)) + 1e-9) * vr * 0.5
    mixL = voice * 1.0 + mus + sfx
    st = np.stack([mixL, mixL], 1)
    st = st / max(1.0, np.max(np.abs(st)) / 0.98)
    wavfile.write(out_p, SR, (st * 32767).astype(np.int16))
    wavfile.write(out_p.replace(".wav", "_music.wav"), SR, (np.clip(mus,-1,1) * 32767).astype(np.int16))
    print("mixed", total, "s")

if __name__ == "__main__":
    main()
