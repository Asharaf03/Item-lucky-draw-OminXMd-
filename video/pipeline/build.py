"""Generates proj/index.html (HyperFrames composition) + work/timeline.json (SFX cues)."""
import json, math, random, html

EDL = json.load(open("work/edl.json"))
TALK = round(EDL[-1]["start"] + EDL[-1]["dur"], 3)   # 48.433
END0 = 48.25           # end card starts
TOTAL = 51.6

GOLD, RED, WHITE = "#f4c84a", "#ff3b30", "#ffffff"

# ---------------- captions: (start, end, small, big, big_at, color, brand) ----------------
CAPS = [
 (0.00, 1.97, "kayu ni untuk", "LUCKY DRAW", 1.00, GOLD, False),
 (2.00, 2.90, "yo,", "WHAT'S GOOD!", 2.20, WHITE, False),
 (2.90, 3.93, "bersama dengan aku", "MatDan", 3.50, GOLD, True),
 (3.93, 5.02, "dekat aku ni", "ADA SATU", 4.55, WHITE, False),
 (5.02, 7.60, "kayu", "OminXMd Classic", 5.06, GOLD, True),
 (7.60, 9.83, "yang berharga", "RM1,899", 7.64, RED, False),
 (9.86, 10.80, "untuk", "LUCKY DRAW", 10.10, GOLD, False),
 (10.80, 12.15, "bersempena", "DENGAN", 11.60, WHITE, False),
 (12.15, 14.30, "M.Y.M.G snooker", "TOURNAMENT", 13.90, GOLD, False),
 (14.30, 16.40, "anjuran persatuan", "BILIARD", 15.50, WHITE, False),
 (16.40, 17.80, "negeri", "TERENGGANU", 17.10, GOLD, False),
 (17.80, 20.00, "jadi M.Y.M.G ada", "MENGANJURKAN", 19.05, WHITE, False),
 (20.00, 21.00, "satu", "TOURNAMENT", 20.40, GOLD, False),
 (21.00, 22.05, "dia ada", "JUALAN BAJU", 21.35, WHITE, False),
 (22.05, 23.10, "jadi harga", "BAJU", 22.50, WHITE, False),
 (23.10, 25.10, "hanya", "RM55", 23.15, RED, False),
 (25.10, 26.70, "dan korang", "LAYAK", 25.80, WHITE, False),
 (26.70, 28.30, "untuk memenangi", "CABUTAN BERTUAH", 27.30, GOLD, False),
 (28.30, 30.45, "iaitu antara-antara", "HADIAH", 29.60, GOLD, False),
 (30.45, 33.10, "iaitu", "OminXMd Classic", 30.90, GOLD, True),
 (33.10, 34.80, "yang berharga", "RM1,899", 33.15, RED, False),
 (34.80, 36.05, "macam mana nak", "JOIN?", 35.70, GOLD, False),
 (36.05, 36.80, "", "BELI BAJU", 36.10, WHITE, False),
 (36.80, 38.50, "contact no. telefon di", "POSTER", 37.80, GOLD, False),
 (38.50, 39.80, "beli baju", "DENGAN KITA", 38.85, WHITE, False),
 (39.80, 41.45, "and then, kita buat", "CABUTAN BERTUAH", 40.55, GOLD, False),
 (41.45, 44.20, "pada", "8 DISEMBER 2026", 41.50, RED, False),
 (44.20, 45.10, "baju pun", "TAK BANYAK!", 44.60, RED, False),
 (45.10, 46.55, "jadi terus", "CONTACT ADMIN", 45.40, GOLD, False),
 (46.55, 47.35, "untuk pembelian", "BAJU", 47.00, WHITE, False),
 (47.35, 48.43, "jumpa korang", "DI SANA!", 47.85, GOLD, False),
]

# ---------------- behind-the-person words: (start, end, text, style, brand) ----------------
BEHIND = [
 (1.97, 2.95, "YO!", "fill", False),
 (2.95, 3.93, "MatDan", "outline", True),
 (5.00, 7.60, "OminXMd", "fill", True),
 (7.60, 9.83, "RM1,899", "red", False),
 (9.86, 14.30, "MYMG", "fill", False),
 (14.30, 17.80, "TERENGGANU", "outline", False),
 (17.80, 21.00, "2026", "fill", False),
 (21.00, 28.30, "RM55", "red", False),
 (28.30, 34.80, "HADIAH", "fill", False),
 (34.80, 39.80, "JOIN", "outline", False),
 (39.80, 44.20, "8 DIS", "fill", False),
 (44.20, 47.35, "TERHAD", "red", False),
 (47.35, 48.43, "JUMPA!", "fill", False),
]

def esc(s): return html.escape(s, quote=True)
def fit(text, maxw, k, cap):
    return int(min(cap, maxw / (k * max(1, len(text)))))

els, anim, sfx = [], [], []
def A(s): anim.append(s)
def S(t, name, gain=1.0): sfx.append({"t": round(t, 3), "name": name, "gain": gain})
def clip(id_, start, dur, inner="", cls="", style="", tag="div", extra=""):
    els.append(f'<{tag} id="{id_}" class="clip {cls}" data-start="{start:.3f}" data-duration="{dur:.3f}" style="{style}" {extra}>{inner}</{tag}>')


def win(id_, start, dur, src, mstart, style, label="", extra=""):
    lab = f'<span class="vtag">{label}</span>' if label else ""
    els.append(f'<div id="{id_}" class="win" style="{style}opacity:0;"><video id="{id_}v" class="clip fill" src="assets/{src}" data-start="{start:.3f}" data-duration="{dur:.3f}" data-media-start="{mstart}" muted playsinline></video>{extra}{lab}</div>')
    A(f'tl.set("#{id_}",{{opacity:1}},{start:.3f}); tl.set("#{id_}",{{opacity:0}},{start+dur:.3f});')

# ---------------- camera: main + behind + person ----------------
cam = []
cam.append(f'<video id="mainv" class="clip fill" src="assets/main_cut.mp4" data-start="1.967" data-duration="{TALK-1.967:.3f}" data-media-start="1.967" muted playsinline></video>')
for i, (s, e, t, st, brand) in enumerate(BEHIND):
    size = fit(t, 1020, 0.6, 380)
    cls = f"bh bh-{st}" + (" nocase" if brand else "")
    cam.append(f'<div id="bh{i}" class="clip {cls}" data-start="{s:.3f}" data-duration="{e-s:.3f}"><span style="font-size:{size}px">{esc(t)}</span></div>')
    A(f'tl.fromTo("#bh{i} span",{{scale:1.35,opacity:0}},{{scale:1,opacity:1,duration:0.28,ease:"power3.out"}},{s:.3f});')
    A(f'tl.fromTo("#bh{i} span",{{x:30}},{{x:-30,duration:{e-s:.3f},ease:"none"}},{s:.3f});')
cam.append(f'<video id="person" class="clip fill" src="assets/person.webm" data-start="1.967" data-duration="{TALK-1.967:.3f}" data-media-start="1.967" muted playsinline></video>')
els.append('<div id="cam">' + "".join(cam) + "</div>")

# zoom punches at every cut (alternating), cam scale reset at scene starts
scene_first = set()
seen = set()
for i, seg in enumerate(EDL):
    if seg["scene"] not in seen: seen.add(seg["scene"]); scene_first.add(i)
k = 0
for i, seg in enumerate(EDL):
    if seg["start"] < 1.9: continue
    k = 0 if i in scene_first else k + 1
    sc = [1.0, 1.1, 1.04, 1.12][k % 4]
    A(f'tl.set("#cam",{{scale:{sc}}},{seg["start"]:.3f});')
    A(f'tl.fromTo("#cam",{{scale:{sc}}},{{scale:{sc+0.025:.3f},duration:{seg["dur"]:.3f},ease:"none"}},{seg["start"]:.3f});')

# hook background (blurred, darker)
clip("hookbg", 0, 1.967, "", "fill", "", "video", 'src="assets/main_cut.mp4" data-media-start="0" muted playsinline')
els.append('<div class="vignette fill"></div>')

# ---------------- flashes at scene boundaries ----------------
SCENE_T = {}
for seg in EDL: SCENE_T.setdefault(seg["scene"], seg["start"])
FLASH_LATER = True
for name in ("intro", "product", "event", "offer", "prize", "join", "date"):
    t = SCENE_T[name]
    A(f'tl.fromTo("#flash",{{opacity:0.75}},{{opacity:0,duration:0.22,ease:"power2.out"}},{t:.3f});')
    S(t - 0.12, "whoosh", 0.9)

# ---------------- HOOK ----------------
win("hookwin", 0, 1.967, "cue_5886.mp4", "0.6", "left:300px;top:470px;width:480px;height:853px;", "", '<div class="shine"></div>')
A('tl.fromTo("#hookwin",{y:900,rotation:14,scale:0.6},{y:0,rotation:-3,scale:1,duration:0.42,ease:"expo.out"},0);')
A('tl.fromTo("#hookwin .shine",{x:-700},{x:700,duration:0.7,ease:"power2.inOut"},0.45);')
steps = ["RM0", "RM260", "RM610", "RM980", "RM1,340", "RM1,720", "RM1,899"]
spans = "".join(f'<b id="cn{i}">{s}</b>' for i, s in enumerate(steps))
clip("counter", 0, 1.967, f'<div class="ctl">MENANG KAYU</div><div class="cnum">{spans}</div>', "", "left:0;right:0;top:250px;")
A('tl.fromTo("#counter",{opacity:0,y:-40},{opacity:1,y:0,duration:0.25,ease:"power3.out"},0.05);')
for i in range(len(steps)):
    t = 0.18 + i * 0.1
    A(f'tl.set("#counter b",{{opacity:0}},{t:.3f}); tl.set("#cn{i}",{{opacity:1}},{t:.3f});')
    if i < len(steps) - 1: S(t, "tick", 0.5)
A('tl.set("#counter b",{opacity:0},0); tl.set("#cn0",{opacity:1},0);')
A('tl.fromTo("#cn6",{scale:1.4},{scale:1,duration:0.25,ease:"back.out(3)"},0.78);')
S(0.0, "impact", 1.0); S(0.02, "whoosh_big", 0.8); S(0.78, "kaching", 0.9)
clip("stamp55", 1.22, 0.747, '<small>dengan baju</small>RM55?!', "stamp", "left:590px;top:1090px;")
A('tl.fromTo("#stamp55",{scale:3,opacity:0,rotation:-25},{scale:1,opacity:1,rotation:-10,duration:0.16,ease:"power4.in"},1.22);')
A('tl.fromTo("#hookwin",{x:-10},{x:0,duration:0.25,ease:"elastic.out(1,0.3)"},1.38);')
S(1.36, "stamp", 1.0)

# ---------------- INTRO ----------------
clip("lt", 2.25, 1.68, '<div class="ltname">MatDan</div><div class="ltsub">OminXMd · Snooker Cue</div>', "", "left:60px;top:1110px;")
A('tl.fromTo("#lt",{x:-600},{x:0,duration:0.35,ease:"power3.out"},2.25);')
S(2.22, "whoosh_small", 0.8)

# ---------------- PRODUCT ----------------
win("pwin", 5.0, 2.65, "cue_5883.mp4", "0", "left:700px;top:700px;width:330px;height:587px;", "OminXMd Classic", '')
A('tl.fromTo("#pwin",{x:520,rotation:14},{x:0,rotation:4,duration:0.4,ease:"expo.out"},5.0);')
A('tl.to("#pwin",{x:520,rotation:14,duration:0.3,ease:"power2.in"},7.35);')
S(4.98, "whoosh", 0.9)
clip("pphoto", 7.6, 2.23, '<img class="fill" src="assets/img_8697.jpg" alt="">', "card", "left:690px;top:730px;width:340px;height:453px;")
A('tl.fromTo("#pphoto",{y:-700,rotation:-20},{y:0,rotation:5,duration:0.4,ease:"back.out(1.4)"},7.6);')
S(7.58, "whoosh", 0.8)
clip("ptag", 7.64, 2.19, 'RM1,899', "tag", "left:90px;top:960px;")
A('tl.fromTo("#ptag",{scale:0,rotation:20},{scale:1,rotation:-7,duration:0.3,ease:"back.out(3)"},7.64);')
S(7.62, "pop", 0.8); S(7.68, "kaching", 0.8)

# ---------------- EVENT: logos fly to centre, poster ----------------
A('tl.to("#logoL",{x:405,y:520,scale:2.6,duration:0.45,ease:"power3.out"},12.15);')
A('tl.to("#logoL",{x:0,y:0,scale:1,duration:0.4,ease:"power3.inOut"},13.55);')
A('tl.to("#logoR",{x:-415,y:510,scale:2.8,duration:0.45,ease:"power3.out"},14.75);')
A('tl.to("#logoR",{x:0,y:0,scale:1,duration:0.4,ease:"power3.inOut"},16.15);')
S(12.12, "whoosh", 0.7); S(12.5, "thud", 0.9); S(14.72, "whoosh", 0.7); S(15.1, "thud", 0.9)
S(13.9, "clack", 0.7); S(17.1, "clack", 0.7)
clip("pdim", 19.85, 1.4, "", "fill dim")
A('tl.fromTo("#pdim",{opacity:0},{opacity:1,duration:0.25},19.85);')
clip("poster", 19.85, 1.4, '<img class="fill" src="assets/img_63a8.jpg" alt="">', "card", "left:200px;top:250px;width:680px;height:1020px;")
A('tl.fromTo("#poster",{y:1700,rotation:6},{y:0,rotation:0,duration:0.38,ease:"expo.out"},19.85);')
A('tl.to("#poster",{y:-1800,duration:0.3,ease:"power2.in"},20.95);')
S(19.2, "riser", 0.7); S(19.83, "whoosh_big", 0.9); S(19.95, "impact", 0.6)

# ---------------- OFFER ----------------
clip("jersey", 21.3, 5.3, '<img id="jb" class="fill contain" src="assets/jersey_back.png" alt=""><img id="jf" class="fill contain" src="assets/jersey_front.png" alt="">', "", "left:640px;top:700px;width:400px;height:510px;perspective:1200px;")
A('tl.fromTo("#jersey",{x:600,rotation:20},{x:0,rotation:5,duration:0.42,ease:"expo.out"},21.3);')
A('tl.set("#jf",{opacity:0},0); tl.set("#jb",{opacity:1},0);')
A('tl.to("#jersey",{scaleX:0,duration:0.15,ease:"power2.in"},23.95); tl.set("#jb",{opacity:0},24.1); tl.set("#jf",{opacity:1},24.1); tl.to("#jersey",{scaleX:1,duration:0.15,ease:"power2.out"},24.1);')
A('tl.to("#jersey",{x:650,duration:0.3,ease:"power2.in"},26.35);')
S(21.28, "whoosh", 0.9); S(23.93, "whoosh_small", 0.8); S(23.15, "kaching", 0.9)
clip("price55", 23.15, 3.2, '<small>harga baju</small>RM55', "tag big", "left:70px;top:900px;")
A('tl.fromTo("#price55",{scale:0,rotation:-25},{scale:1,rotation:-6,duration:0.3,ease:"back.out(3)"},23.15);')
S(23.13, "pop", 0.8)
win("owin", 26.7, 1.6, "cue_5884.mp4", "0.4", "left:700px;top:700px;width:330px;height:587px;", "Hadiah lucky draw", '')
A('tl.fromTo("#owin",{y:1300,rotation:-10},{y:0,rotation:4,duration:0.4,ease:"expo.out"},26.7);')
S(26.68, "whoosh", 0.8); S(27.3, "confetti", 1.0)
random.seed(3)
conf = []
for i in range(46):
    c = random.choice([GOLD, "#fff3c4", RED, "#2ecc71", WHITE])
    x0 = 540 + random.uniform(-60, 60); y0 = 760
    dx = random.uniform(-560, 560); dy = random.uniform(-700, -250); fall = random.uniform(900, 1400)
    rot = random.uniform(-720, 720); w = random.randint(14, 26); h = random.randint(8, 14)
    conf.append(f'<i id="cf{i}" style="left:{x0:.0f}px;top:{y0}px;width:{w}px;height:{h}px;background:{c}"></i>')
    A(f'tl.fromTo("#cf{i}",{{x:0,y:0,rotation:0,opacity:1}},{{x:{dx:.0f},y:{dy:.0f},rotation:{rot/2:.0f},duration:0.45,ease:"power3.out"}},27.3);')
    A(f'tl.to("#cf{i}",{{y:{dy+fall:.0f},x:{dx*1.15:.0f},rotation:{rot:.0f},opacity:0,duration:1.0,ease:"power1.in"}},27.75);')
clip("confetti", 27.3, 1.5, "".join(conf), "fill confetti")

# ---------------- PRIZE ----------------
clip("hlabel", 28.45, 6.3, 'HADIAH UTAMA', "ribbon", "left:40px;top:600px;")
A('tl.fromTo("#hlabel",{x:-500},{x:0,duration:0.35,ease:"power3.out"},28.45);')
S(28.45, "shimmer", 0.8)
win("zwin", 28.6, 2.75, "cue_5887.mp4", "0", "left:40px;top:700px;width:330px;height:587px;", "OminXMd Classic", '')
A('tl.fromTo("#zwin",{x:-520,rotation:-14},{x:0,rotation:-4,duration:0.4,ease:"expo.out"},28.6);')
A('tl.to("#zwin",{x:-520,duration:0.28,ease:"power2.in"},31.1);')
S(28.58, "whoosh", 0.8)
for j, (img, t0) in enumerate([("img_8695.jpg", 31.35), ("img_8691.jpg", 32.45), ("img_8694.jpg", 33.55)]):
    d = (34.78 - t0) if j == 2 else 1.1
    clip(f"zp{j}", t0, d, f'<img class="fill" src="assets/{img}" alt="">', "card", f"left:40px;top:720px;width:340px;height:453px;")
    A(f'tl.fromTo("#zp{j}",{{scale:1.25,opacity:0,rotation:{[-8,6,-4][j]}}},{{scale:1,opacity:1,rotation:{[-4,3,-3][j]},duration:0.22,ease:"power3.out"}},{t0:.3f});')
    S(t0, "shutter", 0.8)
clip("ztag", 33.15, 1.63, 'RM1,899', "tag", "left:620px;top:1040px;")
A('tl.fromTo("#ztag",{scale:0,rotation:20},{scale:1,rotation:-7,duration:0.3,ease:"back.out(3)"},33.15);')
S(33.13, "pop", 0.8); S(33.2, "kaching", 0.6)

# ---------------- JOIN ----------------
clip("step1", 36.1, 1.5, '<b>1</b>BELI BAJU <em>RM55</em>', "pill", "left:440px;top:1010px;width:600px;")
clip("step2", 36.85, 0.75, '<b>2</b>CONTACT NO. DI POSTER', "pill", "left:440px;top:1130px;width:600px;")
A('tl.fromTo("#step1",{x:700},{x:0,duration:0.3,ease:"back.out(1.6)"},36.1);')
A('tl.fromTo("#step2",{x:700},{x:0,duration:0.3,ease:"back.out(1.6)"},36.85);')
S(36.1, "tick", 0.9); S(36.85, "tick", 0.9)
CONTACT = '<div class="ctop">Contact admin</div><div class="crow"><span>Admin 1</span>01X-XXX XXXX</div><div class="crow"><span>Admin 2</span>01X-XXX XXXX</div>'
clip("contact1", 37.6, 2.2, CONTACT, "contact", "left:150px;top:960px;")
A('tl.fromTo("#contact1",{y:400,opacity:0},{y:0,opacity:1,duration:0.35,ease:"expo.out"},37.6);')
S(37.6, "buzz", 0.9)

# ---------------- DATE ----------------
win("dwin", 40.3, 2.1, "cue_5885.mp4", "0", "left:700px;top:700px;width:330px;height:587px;", "Hadiah menunggu", '')
A('tl.fromTo("#dwin",{x:520,rotation:14},{x:0,rotation:4,duration:0.4,ease:"expo.out"},40.3);')
A('tl.to("#dwin",{x:520,duration:0.25,ease:"power2.in"},42.15);')
S(40.28, "whoosh", 0.8); S(40.4, "shimmer", 0.6)
clip("cal", 42.35, 1.95, '<div class="calhead">DISEMBER 2026</div><div class="calday">8</div><div class="calfoot">CABUTAN BERTUAH</div>', "", "left:720px;top:720px;width:300px;height:370px;perspective:900px;")
A('tl.fromTo("#cal",{rotationX:-95,opacity:0},{rotationX:0,opacity:1,duration:0.4,ease:"back.out(1.4)"},42.35);')
S(42.33, "pageflip", 1.0)
clip("terhad", 44.4, 0.95, 'BAJU TERHAD!<div class="bar"><i id="barfill"></i></div>', "stamp wide", "left:160px;top:980px;")
A('tl.fromTo("#terhad",{scale:3,opacity:0,rotation:-20},{scale:1,opacity:1,rotation:-6,duration:0.16,ease:"power4.in"},44.4);')
A('tl.fromTo("#barfill",{scaleX:0.8},{scaleX:0.12,duration:0.9,ease:"power2.in"},44.45);')
S(44.38, "stamp", 1.0)
for j in range(6): S(44.6 + j * 0.25, "clock", 0.6)
clip("contact2", 45.35, 2.0, CONTACT, "contact", "left:150px;top:960px;")
A('tl.fromTo("#contact2",{y:400,opacity:0},{y:0,opacity:1,duration:0.35,ease:"expo.out"},45.35);')
S(45.33, "pop", 0.8)

# ---------------- persistent logos ----------------
clip("logoL", 0, END0 + 0.3, '<img src="assets/logo_mymg.png" alt="M.Y.M.G Snooker">', "logo", "left:36px;top:56px;width:200px;")
clip("logoR", 0, END0 + 0.3, '<img src="assets/logo_persatuan.png" alt="Persatuan Biliard Negeri Terengganu">', "logo round", "left:868px;top:52px;width:172px;")

# ---------------- captions ----------------
for i, (s, e, sm, big, bat, col, brand) in enumerate(CAPS):
    size = fit(big, 980, 0.56, 170)
    smh = f'<div class="sm">{esc(sm)}</div>' if sm else ""
    clip(f"cap{i}", s, e - s, f'{smh}<div class="bg{" nocase" if brand else ""}" style="font-size:{size}px;color:{col}">{esc(big)}</div>', "cap", "")
    if sm: A(f'tl.fromTo("#cap{i} .sm",{{y:24,opacity:0}},{{y:0,opacity:1,duration:0.16,ease:"power3.out"}},{s:.3f});')
    A(f'tl.set("#cap{i} .bg",{{opacity:0}},{s:.3f});')
    A(f'tl.fromTo("#cap{i} .bg",{{scale:0.35,opacity:0}},{{scale:1,opacity:1,duration:0.22,ease:"back.out(2.2)"}},{bat:.3f});')

# ---------------- END CARD ----------------
END = f'''
<div class="ebg fill"></div>
<div id="eright">
  <div class="eh1">LUCKY<br>DRAW</div>
  <div class="eh2">Menang <span class="nocase">OminXMd Classic</span></div>
  <div class="eh3">bernilai <b>RM1,899</b></div>
</div>
<div id="eoffer"><div>Beli baju <b>RM55</b></div><div>Cabutan <b>8.12.2026</b></div></div>
<div id="ecta">CONTACT ADMIN SEKARANG</div>
<div id="enums"><div><span>Admin 1</span>01X-XXX XXXX</div><div><span>Admin 2</span>01X-XXX XXXX</div></div>
<div id="elogos"><img src="assets/logo_mymg.png" alt=""><img class="round" src="assets/logo_persatuan.png" alt=""></div>
'''
clip("endcard", END0, TOTAL - END0, END, "fill")
win("ewin", END0, TOTAL - END0, "cue_5886.mp4", "1.2", "left:80px;top:330px;width:330px;height:587px;")
A(f'tl.fromTo("#endcard",{{clipPath:"circle(0% at 50% 45%)"}},{{clipPath:"circle(150% at 50% 45%)",duration:0.45,ease:"power3.in"}},{END0:.3f});')
A(f'tl.fromTo("#ewin",{{x:-500,rotation:-20}},{{x:0,rotation:-4,duration:0.45,ease:"expo.out"}},{END0+0.25:.3f});')
A(f'tl.fromTo("#eright",{{x:500,opacity:0}},{{x:0,opacity:1,duration:0.45,ease:"expo.out"}},{END0+0.35:.3f});')
A(f'tl.fromTo("#eoffer",{{y:80,opacity:0}},{{y:0,opacity:1,duration:0.35,ease:"power3.out"}},{END0+0.6:.3f});')
A(f'tl.fromTo("#ecta",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:0.35,ease:"back.out(2)"}},{END0+0.85:.3f});')
for j in range(4):
    t = END0 + 1.3 + j * 0.55
    A(f'tl.to("#ecta",{{scale:1.07,duration:0.27,ease:"sine.inOut",yoyo:true,repeat:1}},{t:.3f});')
A(f'tl.fromTo("#enums",{{y:80,opacity:0}},{{y:0,opacity:1,duration:0.35,ease:"power3.out"}},{END0+1.0:.3f});')
A(f'tl.fromTo("#elogos",{{y:-200,opacity:0}},{{y:0,opacity:1,duration:0.4,ease:"power3.out"}},{END0+0.2:.3f});')
S(END0 - 0.2, "whoosh_big", 1.0); S(END0 + 0.2, "impact", 0.8); S(END0 + 0.4, "pocket", 0.8); S(END0 + 0.85, "pop", 0.7); S(50.5, "impact", 0.7); S(50.5, "shimmer", 0.6)

# ---------------- write ----------------
import re as _re
anim = [_re.sub(r'(tl\.fromTo\("[^"]+",\{[^}]*\},\{)', r'\1immediateRender:false,', a) for a in anim]
CSS = open("comp.css").read()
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
json.dump({"total": TOTAL, "sfx": sorted(sfx, key=lambda x: x["t"])}, open("work/timeline.json", "w"), indent=1)
print("written", len(els), "elements", len(anim), "anims", len(sfx), "sfx")
