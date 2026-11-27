"""Ring Titanium motion-graphic overlay as SVG (shared by storyboard preview and HyperFrames composition)."""
ICONS = {
 "hex":  '<path d="M12 2 21 7v10l-9 5-9-5V7z" /><text x="12" y="15.5" text-anchor="middle" font-size="8" font-weight="900" stroke="none" fill="currentColor">Ti</text>',
 "wrench": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z" />',
 "ruler": '<path d="M3 17 17 3l4 4L7 21z" /><path d="M7 13l2 2M10 10l2 2M13 7l2 2" />',
 "tag":  '<path d="M3 12V4a1 1 0 0 1 1-1h8l9 9-9 9z" /><circle cx="7.5" cy="7.5" r="1.6" />',
}
ROWS = [("hex", "TITANIUM", "bahan ring"), ("wrench", "SIAP PASANG", "terus di kedai"),
        ("ruler", "SEMUA SAIZ CUE", "bawa cue korang"), ("tag", "RM99", "<tspan class='strike'>RM199</tspan> harga asal")]

def svg(sfx="", cls="mg"):
    g = lambda n: f"{n}{sfx}"
    rows = []
    for i, (ic, t, sub) in enumerate(ROWS):
        y = 110 + i * 112
        rows.append(f'''
  <path class="mg-line l{i}" d="M352 {270 + (i-1.5)*26:.0f} C 400 {270 + (i-1.5)*26:.0f}, 400 {y}, 452 {y}" pathLength="1"/>
  <g class="mg-row r{i}">
    <circle class="mg-ic-bg" cx="490" cy="{y}" r="38"/>
    <g class="mg-ic" transform="translate(466 {y-24}) scale(2)" stroke-width="1.7" fill="none" stroke-linecap="round" stroke-linejoin="round">{ICONS[ic]}</g>
    <text class="mg-t{' red' if t=='RM99' else ''}" x="548" y="{y+6}">{t}</text>
    <text class="mg-s" x="550" y="{y+36}">{sub}</text>
  </g>''')
    return f'''<svg class="{cls}" viewBox="0 0 960 560" role="img" aria-label="Ring Titanium: titanium, siap pasang, semua saiz cue, RM99">
  <defs>
    <linearGradient id="{g('ti')}" x1="0" x2="1"><stop offset="0" stop-color="#6e7682"/><stop offset=".25" stop-color="#e9edf2"/><stop offset=".5" stop-color="#9aa3ae"/><stop offset=".72" stop-color="#f6f8fa"/><stop offset="1" stop-color="#5d6570"/></linearGradient>
    <linearGradient id="{g('hole')}" x1="0" x2="1"><stop offset="0" stop-color="#2a2f37"/><stop offset=".5" stop-color="#8d96a1"/><stop offset="1" stop-color="#1c2027"/></linearGradient>
    <linearGradient id="{g('panel')}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d1838" stop-opacity=".92"/><stop offset="1" stop-color="#0d0b16" stop-opacity=".92"/></linearGradient>
    <clipPath id="{g('band')}"><path d="M110 200 A120 40 0 0 0 350 200 L350 340 A120 40 0 0 1 110 340 Z"/></clipPath>
  </defs>
  <rect class="mg-panel" x="4" y="4" width="952" height="552" rx="36" fill="url(#{g('panel')})"/>
  <g class="mg-tile"><rect x="40" y="36" width="96" height="104" rx="12"/><text class="n" x="52" y="62">22</text><text class="sym" x="88" y="112" text-anchor="middle">Ti</text><text class="nm" x="88" y="130" text-anchor="middle">Titanium</text></g>
  <g class="mg-ring">
    <path d="M110 200 L110 340 A120 40 0 0 0 350 340 L350 200 Z" fill="url(#{g('ti')})"/>
    <ellipse cx="230" cy="200" rx="120" ry="40" fill="url(#{g('ti')})"/>
    <ellipse cx="230" cy="200" rx="90" ry="29" fill="url(#{g('hole')})"/>
    <g clip-path="url(#{g('band')})"><rect class="mg-shine" x="150" y="150" width="46" height="260" fill="#fff" opacity=".75" transform="skewX(-18)"/></g>
    <ellipse cx="230" cy="200" rx="120" ry="40" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="2"/>
  </g>
  <g class="mg-spark"><path class="sp s1" d="M392 120 l6 16 16 6 -16 6 -6 16 -6 -16 -16 -6 16 -6z"/><path class="sp s2" d="M80 420 l5 12 12 5 -12 5 -5 12 -5 -12 -12 -5 12 -5z"/><path class="sp s3" d="M330 440 l4 10 10 4 -10 4 -4 10 -4 -10 -10 -4 10 -4z"/></g>
  <text class="mg-title" x="230" y="455" text-anchor="middle">RING TITANIUM</text>
  {''.join(rows)}
</svg>'''

CSS = '''
.mg-panel{stroke:#cfd6de;stroke-opacity:.55;stroke-width:3}
.mg-tile rect{fill:#f2c230}.mg-tile text{fill:#0d0b16;font-family:InterV,sans-serif}
.mg-tile .n{font-size:16px;font-weight:800}.mg-tile .sym{font-family:Anton,sans-serif;font-size:48px}.mg-tile .nm{font-size:12px;font-weight:800}
.mg-title{font-family:Anton,sans-serif;font-size:46px;fill:#f2c230;letter-spacing:.04em}
.mg-line{fill:none;stroke:#cfd6de;stroke-width:3;stroke-dasharray:1;stroke-dashoffset:0}
.mg-ic-bg{fill:#f2c230}.mg-ic{color:#0d0b16;stroke:#0d0b16}
.mg-t{font-family:Anton,sans-serif;font-size:50px;fill:#fff;letter-spacing:.02em}.mg-t.red{fill:#ff3131}
.mg-s{font-family:InterV,sans-serif;font-size:24px;font-weight:700;fill:#a6a2bf}.mg-s .strike{text-decoration:line-through;fill:#cfd6de}
.sp{fill:#fff}
'''

# storyboard preview animation (CSS keyframes, 7 s loop)
PREVIEW_CSS = CSS + '''
@media (prefers-reduced-motion:no-preference){
.mg-anim .mg-panel{animation:mgPanel 7s infinite;transform-origin:480px 280px;transform-box:view-box}
.mg-anim .mg-ring{animation:mgRing 7s infinite;transform-box:view-box}
.mg-anim .mg-tile,.mg-anim .mg-title{animation:mgFade 7s infinite}
.mg-anim .mg-shine{animation:mgShine 1.6s infinite}
.mg-anim .sp{animation:mgSpark 1.4s infinite;transform-box:fill-box;transform-origin:center}
.mg-anim .s2{animation-delay:.5s}.mg-anim .s3{animation-delay:.9s}
.mg-anim .mg-line{animation:mgLine 7s infinite}
.mg-anim .mg-row{animation:mgRow 7s infinite;transform-box:view-box}
.mg-anim .l1,.mg-anim .r1{animation-delay:.45s}.mg-anim .l2,.mg-anim .r2{animation-delay:.9s}.mg-anim .l3,.mg-anim .r3{animation-delay:1.35s}
}
@keyframes mgPanel{0%{opacity:0;transform:scale(.85)}6%{opacity:1;transform:scale(1)}90%{opacity:1}97%,100%{opacity:0}}
@keyframes mgRing{0%,4%{opacity:0;transform:translateY(-120px)}12%{opacity:1;transform:translateY(0)}20%{transform:translateY(-8px)}28%{transform:translateY(0)}90%{opacity:1}97%,100%{opacity:0}}
@keyframes mgFade{0%,10%{opacity:0}16%,90%{opacity:1}97%,100%{opacity:0}}
@keyframes mgShine{0%{transform:skewX(-18deg) translateX(-200px)}60%,100%{transform:skewX(-18deg) translateX(320px)}}
@keyframes mgSpark{0%,100%{opacity:.1;transform:scale(.4)}50%{opacity:1;transform:scale(1.1)}}
@keyframes mgLine{0%,16%{stroke-dashoffset:1}22%,90%{stroke-dashoffset:0}97%,100%{stroke-dashoffset:1}}
@keyframes mgRow{0%,20%{opacity:0;transform:translateX(40px)}26%,90%{opacity:1;transform:translateX(0)}97%,100%{opacity:0}}
'''
