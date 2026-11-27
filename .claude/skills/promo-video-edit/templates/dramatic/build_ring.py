"""Ring Titanium (Immortal Cue Station) — HyperFrames composition + SFX timeline. Dramatic variant of the house style."""
import json, html, random, re
from mg_svg import svg as mg_svg, CSS as MG_CSS

EDL = json.load(open("work/edl.json"))
TALK = round(EDL[-1]["start"] + EDL[-1]["dur"], 3)   # 58.133
END0 = 58.0
TOTAL = 61.6
REVEAL = 31.30
GOLD, RED, WHITE, TI = "#f2c230", "#ff3131", "#ffffff", "#dfe4ea"

CAPS = [  # start, end, small, big, big_at, color, brand, top
 (0.00, 2.00, "ramai juga yang", "DM KITA", 0.84, WHITE, False, False),
 (2.00, 3.37, "cakap bila nak buat", "PROMOSI?", 2.72, GOLD, False, False),
 (3.37, 4.57, "bos, bila nak buat", "PROMOSI?!", 3.98, RED, False, False),
 (6.57, 7.40, "yo guys,", "ASSALAMUALAIKUM", 7.02, WHITE, False, False),
 (7.40, 8.65, "bersama aku", "Acap Trump", 7.98, GOLD, True, False),
 (8.65, 9.77, "from", "Immortal Cue Station", 8.70, GOLD, True, False),
 (9.77, 12.55, "untuk kebelakangan ni", "RAMAI", 11.46, WHITE, False, False),
 (12.55, 14.30, "yang bertanya", "KEPADA KAMI", 13.20, WHITE, False, False),
 (14.30, 16.05, "mengenai promosi", "RING TITANIUM", 15.04, GOLD, False, False),
 (16.05, 16.50, "", "BETUL TAK?", 16.10, WHITE, False, False),
 (16.50, 17.70, "dan pada hari ni", "27", 17.38, RED, False, False),
 (17.70, 20.05, "sampai", "29", 18.96, RED, False, False),
 (20.05, 21.50, "maknanya", "3 HARI", 20.58, GOLD, False, False),
 (21.50, 22.95, "", "Immortal Cue Station", 21.60, GOLD, True, False),
 (22.95, 23.97, "mengadakan", "MEGA SALE", 23.08, GOLD, False, False),
 (23.97, 25.30, "ring titanium ini", "SEBELUM NI", 24.88, WHITE, False, False),
 (25.30, 27.23, "harga asalnya", "RM199", 26.02, TI, False, False),
 (27.77, 28.90, "untuk", "RING TITANIUM", 28.00, GOLD, False, False),
 (28.90, 30.07, "siap", "PEMASANGAN", 29.34, WHITE, False, False),
 (30.80, 33.77, "serendah", "RM99 SAHAJA", 31.30, RED, False, False),
 (33.77, 36.70, "bagi", "PEMAIN SNOOKER", 34.04, GOLD, False, True),
 (36.70, 38.40, "tentang", "KEISTIMEWAAN", 37.20, WHITE, False, True),
 (38.40, 41.17, "korang jangan lepaskan", "PELUANG", 39.30, GOLD, False, True),
 (41.17, 43.05, "ring titanium ini menjadi", "RM99", 42.48, RED, False, False),
 (43.05, 45.35, "tak kisah", "SAIZ APA CUE", 43.94, WHITE, False, False),
 (45.35, 47.17, "korang boleh datang", "BAWA KE KEDAI", 46.18, GOLD, False, False),
 (47.17, 48.30, "korang nak dapatkan", "KAT MANA?", 47.86, WHITE, False, False),
 (48.30, 50.50, "dekat", "SEMUA CAWANGAN", 48.56, GOLD, False, False),
 (50.50, 52.60, "apa yang korang minta,", "KITA TUNAIKAN", 52.18, WHITE, False, False),
 (52.60, 54.10, "pada", "27 · 28 · 29", 52.90, RED, False, False),
 (54.10, 54.97, "", "KALI INILAH!", 54.14, RED, False, False),
 (54.97, 55.90, "macam mana nak", "DAPATKAN?", 55.60, WHITE, False, False),
 (55.90, 58.13, "serbu Immortal Cue Station", "SEKARANG!", 57.54, RED, False, False),
]
BEHIND = [  # start, end, text, style
 (6.57, 9.77, "YO GUYS", "outline"),
 (9.77, 16.50, "TITANIUM", "ti"),
 (16.50, 23.97, "3 HARI", "fill"),
 (47.17, 50.50, "CAWANGAN", "outline"),
 (50.50, 54.97, "3 HARI", "red"),
 (54.97, 58.13, "SERBU!", "red"),
]

def esc(s): return html.escape(s, quote=True)
def fit(text, maxw, k, cap): return int(min(cap, maxw / (k * max(1, len(text)))))
els, anim, sfx = [], [], []
def A(s): anim.append(s)
def S(t, name, gain=1.0): sfx.append({"t": round(t, 3), "name": name, "gain": gain})
def clip(id_, start, dur, inner="", cls="", style="", tag="div", extra=""):
    els.append(f'<{tag} id="{id_}" class="clip {cls}" data-start="{start:.3f}" data-duration="{dur:.3f}" style="{style}" {extra}>{inner}</{tag}>')
def win(id_, start, dur, src, mstart, style, label="", extra=""):
    lab = f'<span class="vtag">{label}</span>' if label else ""
    els.append(f'<div id="{id_}" class="win" style="{style}opacity:0;"><video id="{id_}v" class="clip fill" src="assets/{src}" data-start="{start:.3f}" data-duration="{dur:.3f}" data-media-start="{mstart}" muted playsinline></video>{extra}{lab}</div>')
    A(f'tl.set("#{id_}",{{opacity:1}},{start:.3f}); tl.set("#{id_}",{{opacity:0}},{start+dur:.3f});')

# ---------- camera ----------
cam = [f'<video id="mainv" class="clip fill" src="assets/main_cut.mp4" data-start="6.567" data-duration="{TALK-6.567:.3f}" data-media-start="6.567" muted playsinline></video>']
for i, (s, e, t, st) in enumerate(BEHIND):
    size = fit(t, 1020, 0.6, 360)
    cam.append(f'<div id="bh{i}" class="clip bh bh-{st}" data-start="{s:.3f}" data-duration="{e-s:.3f}"><span style="font-size:{size}px">{esc(t)}</span></div>')
    A(f'tl.fromTo("#bh{i} span",{{scale:1.35,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"power3.out"}},{s:.3f});')
    A(f'tl.fromTo("#bh{i} span",{{x:30}},{{x:-30,duration:{e-s:.3f},ease:"none"}},{s:.3f});')
cam.append(f'<video id="person" class="clip fill" src="assets/person.webm" data-start="6.567" data-duration="{TALK-6.567:.3f}" data-media-start="6.567" muted playsinline></video>')
els.append('<div id="cam">' + "".join(cam) + "</div>")
seen, k = set(), 0
for seg in EDL:
    if seg["start"] < 6.5: continue
    if seg["scene"] not in seen: seen.add(seg["scene"]); k = 0
    else: k += 1
    sc = [1.0, 1.1, 1.04, 1.12][k % 4]
    if seg["scene"] == "price" and seg["mute"]: sc = 1.18   # tension push-in on silences
    A(f'tl.set("#cam",{{scale:{sc}}},{seg["start"]:.3f});')
    A(f'tl.fromTo("#cam",{{scale:{sc}}},{{scale:{sc+0.03:.3f},duration:{seg["dur"]:.3f},ease:"none"}},{seg["start"]:.3f});')

# ---------- HOOK: blurred Acap + DM bubbles ----------
clip("hookbg", 0, 4.567, "", "fill", "", "video", 'src="assets/main_cut.mp4" data-media-start="0" muted playsinline')
els.append('<div class="vignette fill"></div>')
MSGS = ["Bos, bila nak buat promosi?", "Bang, bila nak buat promosi?", "Bila nak promo ring titanium?", "Bos bila nak buat promosi?",
        "Ring titanium bila promo bang?", "Bila nak buat promosi?!", "Bos… bila??", "Promosi bila bos??"]
random.seed(5)
bubbles = []
for i, m in enumerate(MSGS):
    t0 = 0.25 + i * 0.5 - (0.04 * i * i)
    x = 70 + random.randint(0, 260); y = 260 + i * 118 + random.randint(-15, 15); rot = random.uniform(-4, 4)
    bubbles.append(f'<div id="dm{i}" class="dm" style="left:{x}px;top:{y}px;transform:rotate({rot:.1f}deg)"><i></i><div><b>pelanggan</b><span>{esc(m)}</span></div></div>')
    A(f'tl.fromTo("#dm{i}",{{scale:0.3,opacity:0,y:40}},{{scale:1,opacity:1,y:0,duration:0.22,ease:"back.out(2.2)"}},{t0:.3f});')
    S(t0, "ping", 0.9)
clip("dms", 0, 4.567, "".join(bubbles), "fill")
clip("dmbadge", 0.2, 4.367, '<span>DM</span><b id="dmn">' + "".join(f'<i id="dmn{j}">{c}</i>' for j, c in enumerate(["1", "3", "8", "24", "57", "99+"])) + '</b>', "", "left:760px;top:130px;")
for j in range(6):
    t = 0.25 + j * 0.62
    A(f'tl.set("#dmn i",{{opacity:0}},{t:.3f}); tl.set("#dmn{j}",{{opacity:1}},{t:.3f});')
A('tl.set("#dmn i",{opacity:0},0); tl.set("#dmn0",{opacity:1},0);')
A('tl.fromTo("#dms",{x:-8},{x:8,duration:0.05,repeat:7,yoyo:true,ease:"none"},4.15);')

# ---------- TITLE: Penantian berakhir ----------
clip("titlebg", 4.567, 2.0, "", "fill black")
win("tclip", 5.45, 1.117, "clip_9096.mp4", "0.8", "left:0;top:0;width:1080px;height:1920px;border:none;border-radius:0;", "", '<div class="fill tdim"></div>')
letters = "PENANTIAN BERAKHIR"
clip("tpen", 4.62, 0.86, "".join(f'<span id="tl{j}">{esc(c) if c != " " else "&nbsp;"}</span>' for j, c in enumerate(letters)), "tpen", "")
for j in range(len(letters)):
    A(f'tl.fromTo("#tl{j}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.12,ease:"power2.out"}},{4.64 + j*0.03:.3f});')
clip("tmega", 5.5, 1.067, '<div class="t1">MEGA SALE</div><div class="t2">RING TITANIUM</div><div class="tshine"></div>', "tmega", "")
A('tl.fromTo("#tmega",{scale:2.4,opacity:0},{scale:1,opacity:1,duration:0.18,ease:"power4.in"},5.5);')
A('tl.fromTo("#tmega .tshine",{x:-900},{x:900,duration:0.7,ease:"power2.inOut"},5.75);')
A('tl.fromTo("#tmega",{x:-12},{x:0,duration:0.3,ease:"elastic.out(1,0.3)"},5.68);')
S(4.57, "impact", 0.5); S(4.62, "inhale", 0.4); S(5.48, "ting", 0.9)

# (no corner logos in this video — user request)

# ---------- INTRO ----------
clip("lt", 7.85, 1.9, '<div class="ltname">Acap Trump</div><div class="ltsub">Immortal Cue Station</div>', "", "left:60px;top:1110px;")
A('tl.fromTo("#lt",{x:-600},{x:0,duration:0.35,ease:"power3.out"},7.85);')
S(7.82, "whoosh_small", 0.8)

# ---------- CONTEXT ----------
win("cwin", 14.2, 2.3, "clip_9094.mp4", "0.6", "left:700px;top:700px;width:330px;height:587px;", "Ring titanium")
A('tl.fromTo("#cwin",{x:520,rotation:14},{x:0,rotation:4,duration:0.4,ease:"expo.out"},14.2);')
S(14.18, "whoosh", 0.8); S(14.4, "ting", 0.6)

# ---------- DATE ----------
cal = "".join(f'<div id="cd{d}" class="calc"><div class="ch">NOV</div><div class="cn">{d}</div></div>' for d in (27, 28, 29))
clip("cals", 17.30, 4.2, cal, "", "left:150px;top:1095px;width:780px;")
for d, t in ((27, 17.38), (28, 18.15), (29, 18.96)):
    A(f'tl.fromTo("#cd{d}",{{rotationX:-95,opacity:0}},{{rotationX:0,opacity:1,duration:0.35,ease:"back.out(1.5)"}},{t:.3f});')
    S(t, "pageflip", 0.9)
A('tl.fromTo("#cals",{scale:1},{scale:1.06,duration:0.25,yoyo:true,repeat:1,ease:"sine.inOut"},20.58);')
S(20.58, "thud", 0.8)
clip("megastamp", 23.08, 0.89, "MEGA SALE", "stamp gold", "left:250px;top:1150px;")
A('tl.fromTo("#megastamp",{scale:3,opacity:0,rotation:-20},{scale:1,opacity:1,rotation:-6,duration:0.16,ease:"power4.in"},23.08);')
S(23.06, "stamp", 1.0)

# ---------- PRICE (climax) ----------
clip("old", 26.0, 4.07, '<small>harga asal</small><span>RM199</span><i id="slashl"></i>', "tag ti", "left:280px;top:330px;")
A('tl.fromTo("#old",{scale:0,rotation:15},{scale:1,rotation:-4,duration:0.3,ease:"back.out(2.4)"},26.0);')
A('tl.fromTo("#slashl",{scaleX:0},{scaleX:1,duration:0.18,ease:"power4.out"},27.40);')
S(26.0, "ting", 0.8); S(27.38, "slash", 1.0)
clip("dark", 27.23, 3.6, "", "fill darkov")
A('tl.fromTo("#dark",{opacity:0},{opacity:0.55,duration:0.25},27.23); tl.to("#dark",{opacity:0.15,duration:0.2},27.77); tl.to("#dark",{opacity:0.7,duration:0.25},30.07); tl.to("#dark",{opacity:0,duration:0.1},31.25);')
win("pwin", 28.9, 1.17, "clip_9082.mp4", "0.2", "left:700px;top:700px;width:330px;height:587px;", "Siap pemasangan")
A('tl.fromTo("#pwin",{x:520,rotation:14},{x:0,rotation:4,duration:0.35,ease:"expo.out"},28.9);')
S(28.88, "whoosh", 0.8)
# reveal
rays = "".join(f'<i style="transform:rotate({k*15}deg)"></i>' for k in range(24))
clip("rays", REVEAL, 2.47, f'<div id="rayr">{rays}</div>', "rays", "")
A(f'tl.fromTo("#rays",{{opacity:0,scale:0.4}},{{opacity:1,scale:1,duration:0.3,ease:"power3.out"}},{REVEAL:.3f}); tl.fromTo("#rayr",{{rotation:0}},{{rotation:40,duration:2.47,ease:"none"}},{REVEAL:.3f}); tl.to("#rays",{{opacity:0,duration:0.4}},{REVEAL+2.05:.3f});')
clip("new99", REVEAL, 2.47, '<small>serendah</small><span>RM99</span><em>SIAP PASANG</em>', "big99", "")
A(f'tl.fromTo("#new99",{{scale:3.2,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{REVEAL:.3f});')
A(f'tl.fromTo("#new99",{{x:-14,y:6}},{{x:0,y:0,duration:0.45,ease:"elastic.out(1,0.25)"}},{REVEAL+0.2:.3f});')
A(f'tl.fromTo("#new99",{{scale:1}},{{scale:1.06,duration:1.9,ease:"sine.inOut"}},{REVEAL+0.4:.3f});')
A(f'tl.fromTo("#flash",{{opacity:1}},{{opacity:0,duration:0.35,ease:"power2.out"}},{REVEAL:.3f});')
random.seed(9); sp = []
for i in range(40):
    ang = random.uniform(0, 6.283); dist = random.uniform(250, 620); c = random.choice([GOLD, "#fff7cf", WHITE, TI])
    import math
    dx, dy = math.cos(ang) * dist, math.sin(ang) * dist * 0.8
    sp.append(f'<i id="sp{i}" style="background:{c};width:{random.randint(8,16)}px;height:{random.randint(8,16)}px"></i>')
    A(f'tl.fromTo("#sp{i}",{{x:0,y:0,opacity:1,scale:1}},{{x:{dx:.0f},y:{dy:.0f},opacity:0,scale:0.3,duration:{random.uniform(0.7,1.2):.2f},ease:"power3.out"}},{REVEAL:.3f});')
clip("sparks", REVEAL, 1.3, "".join(sp), "sparks", "")
S(27.30, "heartbeat", 1.0); S(30.12, "heartbeat", 1.0); S(30.55, "heartbeat", 0.8); S(REVEAL - 0.02, "impact", 1.0); S(REVEAL, "kaching", 0.9); S(REVEAL + 0.05, "shimmer", 0.8)

# ---------- BENEFIT: motion graphic ----------
MG = mg_svg("r", "mg")
clip("mgw", 33.9, 7.1, MG, "", "left:40px;top:1060px;width:1000px;")
mg = "#mgw"
A(f'tl.fromTo("{mg} .mg-panel",{{scale:0.85,opacity:0,transformOrigin:"50% 50%"}},{{scale:1,opacity:1,duration:0.35,ease:"back.out(1.6)"}},33.9);')
A(f'tl.fromTo("{mg} .mg-ring",{{y:-140,opacity:0}},{{y:0,opacity:1,duration:0.45,ease:"bounce.out"}},34.1);')
A(f'tl.fromTo("{mg} .mg-tile",{{scale:0,opacity:0,transformOrigin:"50% 50%"}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2)"}},34.45);')
A(f'tl.fromTo("{mg} .mg-title",{{y:30,opacity:0}},{{y:0,opacity:1,duration:0.3,ease:"power3.out"}},34.6);')
A(f'tl.fromTo("{mg} .mg-shine",{{x:-220}},{{x:340,duration:1.4,ease:"power2.inOut",repeat:4,repeatDelay:0.15}},34.6);')
A(f'tl.fromTo("{mg} .sp",{{scale:0.3,opacity:0.1,transformOrigin:"50% 50%"}},{{scale:1.1,opacity:1,duration:0.6,repeat:9,yoyo:true,ease:"sine.inOut",stagger:0.25}},34.5);')
for i, t in enumerate((35.2, 35.9, 36.6, 37.3)):
    A(f'tl.fromTo("{mg} .l{i}",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:0.3,ease:"power2.out"}},{t:.3f});')
    A(f'tl.fromTo("{mg} .r{i}",{{x:40,opacity:0}},{{x:0,opacity:1,duration:0.3,ease:"back.out(1.8)"}},{t+0.2:.3f});')
    S(t + 0.2, "tick", 0.9)
A(f'tl.to("#mgw",{{y:700,opacity:0,duration:0.3,ease:"power2.in"}},40.7);')
S(33.9, "whoosh", 0.8); S(34.15, "ting", 0.8); S(34.4, "thud", 0.5); S(37.6, "shimmer", 0.6)

# ---------- SIZE ----------
clip("tag99s", 42.48, 4.69, '<small>kini</small>RM99', "tag gold", "left:50px;top:360px;")
A('tl.fromTo("#tag99s",{scale:0,rotation:20},{scale:1,rotation:-6,duration:0.3,ease:"back.out(3)"},42.48);')
S(42.46, "pop", 0.8); S(42.5, "kaching", 0.6)
clip("chk1", 43.94, 3.23, '<b>✓</b>SEMUA SAIZ CUE', "pill", "left:470px;top:360px;width:570px;")
clip("chk2", 44.90, 2.27, '<b>✓</b>SIAP PASANG', "pill", "left:470px;top:490px;width:570px;")
A('tl.fromTo("#chk1",{x:700},{x:0,duration:0.3,ease:"back.out(1.6)"},43.94); tl.fromTo("#chk2",{x:700},{x:0,duration:0.3,ease:"back.out(1.6)"},44.90);')
S(43.94, "tick", 0.9); S(44.9, "tick", 0.9)

# ---------- WHERE ----------
win("wwin", 48.4, 2.1, "clip_9080.mp4", "0", "left:40px;top:700px;width:330px;height:587px;", "Stok banyak")
A('tl.fromTo("#wwin",{x:-520,rotation:-14},{x:0,rotation:-4,duration:0.4,ease:"expo.out"},48.4);')
clip("pin", 48.56, 1.94, '<svg class="pinic" viewBox="0 0 24 24"><path d="M12 22s7-7.1 7-12.5A7 7 0 0 0 5 9.5C5 14.9 12 22 12 22z"/><circle cx="12" cy="9.5" r="2.6" fill="#0d0b16"/></svg><div><b>SEMUA CAWANGAN</b><span>Immortal Cue Station</span></div>', "pincard", "left:400px;top:1150px;")
A('tl.fromTo("#pin",{y:300,opacity:0},{y:0,opacity:1,duration:0.35,ease:"expo.out"},48.56);')
S(48.4, "whoosh", 0.8); S(48.6, "pop", 0.7)
clip("hari3", 54.1, 0.87, '3 HARI SAHAJA!', "stamp small", "left:230px;top:1170px;")
A('tl.fromTo("#hari3",{scale:3,opacity:0,rotation:-20},{scale:1,opacity:1,rotation:-6,duration:0.16,ease:"power4.in"},54.1);')
S(54.08, "stamp", 1.0)
for j in range(8): S(50.6 + j * 0.45, "clock", 0.6)

# ---------- CTA ----------
S(55.94, "braam_small", 0.7)

# ---------- captions ----------
for i, (s, e, sm, big, bat, col, brand, top) in enumerate(CAPS):
    size = fit(big, 980, 0.56, 165)
    smh = f'<div class="sm">{esc(sm)}</div>' if sm else ""
    style = "top:300px;" if top else ""
    clip(f"cap{i}", s, e - s, f'{smh}<div class="bg{" nocase" if brand else ""}" style="font-size:{size}px;color:{col}">{esc(big)}</div>', "cap", style)
    if sm: A(f'tl.fromTo("#cap{i} .sm",{{y:24,opacity:0}},{{y:0,opacity:1,duration:0.16,ease:"power3.out"}},{s:.3f});')
    A(f'tl.set("#cap{i} .bg",{{opacity:0}},{s:.3f});')
    A(f'tl.fromTo("#cap{i} .bg",{{scale:0.35,opacity:0}},{{scale:1,opacity:1,duration:0.22,ease:"back.out(2.2)"}},{bat:.3f});')

# ---------- scene flashes ----------
SCENE_T = {}
for seg in EDL: SCENE_T.setdefault(seg["scene"], seg["start"])
for name in ("intro", "context", "date", "benefit", "size", "where", "cta"):
    t = SCENE_T[name]
    A(f'tl.fromTo("#flash",{{opacity:0.6}},{{opacity:0,duration:0.22,ease:"power2.out"}},{t:.3f});')
    S(t - 0.12, "whoosh", 0.8)

# ---------- END CARD ----------
END = '''
<div class="ebg fill"></div>
<div id="elogo"><img src="assets/logo_immortal.png" alt=""></div>
<div id="eright"><div class="eh1">MEGA<br>SALE</div><div class="eh2">RING TITANIUM</div></div>
<div id="eprice"><s>RM199</s><b>RM99</b></div>
<div id="echips"><span>SIAP PEMASANGAN</span><span>SEMUA SAIZ CUE</span></div>
<div id="edate">27 – 29 NOVEMBER 2026 · <b>3 HARI SAHAJA</b></div>
<div id="ecta">SERBU SEKARANG</div>
<div id="ewhere">Semua cawangan Immortal Cue Station</div>
'''
clip("endcard", END0, TOTAL - END0, END, "fill")
win("ewin", END0, TOTAL - END0, "clip_9096.mp4", "0.3", "left:70px;top:330px;width:330px;height:587px;")
A(f'tl.fromTo("#endcard",{{clipPath:"circle(0% at 50% 45%)"}},{{clipPath:"circle(150% at 50% 45%)",duration:0.45,ease:"power3.in"}},{END0:.3f});')
A(f'tl.fromTo("#ewin",{{x:-500,rotation:-20}},{{x:0,rotation:-4,duration:0.45,ease:"expo.out"}},{END0+0.3:.3f});')
A(f'tl.fromTo("#elogo",{{scale:0,rotation:-120}},{{scale:1,rotation:0,duration:0.5,ease:"back.out(1.6)"}},{END0+0.2:.3f});')
A(f'tl.fromTo("#eright",{{x:500,opacity:0}},{{x:0,opacity:1,duration:0.45,ease:"expo.out"}},{END0+0.35:.3f});')
A(f'tl.fromTo("#eprice",{{scale:2.5,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{END0+0.7:.3f});')
A(f'tl.fromTo("#echips",{{y:60,opacity:0}},{{y:0,opacity:1,duration:0.3,ease:"power3.out"}},{END0+0.95:.3f});')
A(f'tl.fromTo("#edate",{{y:60,opacity:0}},{{y:0,opacity:1,duration:0.3,ease:"power3.out"}},{END0+1.1:.3f});')
A(f'tl.fromTo("#ecta",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:0.35,ease:"back.out(2)"}},{END0+1.3:.3f});')
A(f'tl.fromTo("#ewhere",{{opacity:0}},{{opacity:1,duration:0.3}},{END0+1.5:.3f});')
for j in range(3): A(f'tl.to("#ecta",{{scale:1.07,duration:0.27,ease:"sine.inOut",yoyo:true,repeat:1}},{END0+1.8+j*0.55:.3f});')
S(END0 - 0.15, "whoosh_big", 0.9); S(END0 + 0.7, "impact", 0.7); S(END0 + 0.72, "ting", 0.8); S(END0 + 1.3, "pop", 0.7)


# ---------- extra suspense SFX ----------
S(0.0, "glitch", 0.8); S(0.02, "subdrop", 0.6); S(2.0, "glitch", 0.6)
S(3.55, "revswell", 0.9); S(4.55, "subdrop", 0.9); S(4.6, "stinger", 0.7)
for (bs, be, bt, bst) in BEHIND: S(bs, "boom", 0.55)
S(16.0, "revswell_s", 0.7)
S(25.0, "revswell", 0.8); S(26.02, "stinger", 0.9)
S(29.95, "bigriser", 1.0)
S(33.85, "glitch", 0.6)
S(41.9, "revswell_s", 0.6)
for j in range(10): S(50.6 + j * 0.36 - j * j * 0.008, "clock", 0.7)
S(53.6, "revswell", 0.8)
S(54.95, "revswell_s", 0.8); S(55.96, "subdrop", 0.8)
S(END0 - 1.0, "revswell", 0.8)

anim = [re.sub(r'(tl\.fromTo\("[^"]+",\{[^}]*\},\{)', r'\1immediateRender:false,', a) for a in anim]
CSS = open("ring.css").read() + MG_CSS
doc = f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="assets/gsap.min.js"></script>
<style>
{CSS}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{chr(10).join(els)}
<div id="flash" class="clip fill" data-start="0" data-duration="{TOTAL}"></div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(anim)}
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body>
</html>
'''
open("proj/index.html", "w").write(doc)
json.dump({"total": TOTAL, "reveal": REVEAL, "end_hit": END0 + 0.7, "silences": [[27.23, 27.77], [30.07, 30.80]],
           "sfx": sorted(sfx, key=lambda x: x["t"])}, open("work/timeline.json", "w"), indent=1)
print("written", len(els), "elements", len(anim), "anims", len(sfx), "sfx")
