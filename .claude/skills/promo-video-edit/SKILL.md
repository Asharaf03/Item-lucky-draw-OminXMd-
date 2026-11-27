---
name: promo-video-edit
description: Edit a talking-head promo/commercial video with HyperFrames in MatDan's approved house style — storyboard first, then a 9:16 cut with words behind the speaker, small/big alternating captions, gold-framed cue-clip overlays, corner logos, an original beat and SFX. Use whenever the user shares footage (Drive folder, MOV/MP4 files) and asks to edit, cut, add captions, motion graphics, sound effects, a hook, or "edit macam video lucky draw OminXMd".
---

# Promo video edit — house style

The approved reference is the lucky-draw OminXMd Classic × MYMG Snooker video (Nov 2026).
Its full source is in `video/` of this repo and in `templates/` beside this file. Reuse it; don't start from scratch.

## Work order (the user expects this every time)

1. **Gather**: list the Drive folder, download everything (the folder is shared "anyone with link":
   `https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t`).
   The main talking clip is the long one; short 2–4 s clips are B-roll; images are overlays.
   **Use only the overlay clips the story needs**: drop near-duplicates (pick the best of similar shots),
   clips that only show the host again, and duplicate uploads. List kept vs dropped clips in the storyboard.
2. **Transcribe** (Malay): `openai-whisper` model `turbo`, `language="ms"`, word timestamps.
   Then split on silences (`silencedetect=n=-32dB:d=0.12`) and transcribe each region (`templates/regions.py`)
   to find fillers and retakes precisely. Fix names in the transcript before anything else.
3. **Storyboard first — always.** Publish an HTML storyboard artifact (phone-frame mock per scene, VO line,
   overlay, behind-text word, SFX chips, full transcript table with cuts struck through, and the open questions).
   Wait for approval. Apply every correction the user gives to the storyboard *and* the transcript.
4. **Edit** only after "setuju / teruskan".

## Names (spell exactly)

- Host: **MatDan** (Whisper hears "Madan").
- Cue brand: **OminXMd Classic** — he says "model klasik", the captions say "Classic". Never uppercase the brand
  (`nocase` class), even inside uppercase caption styles.
- Event: **M.Y.M.G** Snooker; Persatuan **Biliard** Negeri Terengganu (Whisper writes "Biliet").

## The style

**Format**: 9:16, 1080×1920, 30 fps, ~45–60 s. Commercial structure:
Hook (≤2 s) → salam + name lower-third → product → event/context → offer → prize → how to join → date + urgency → end card (~3 s).

**Cut**: remove "Okey", "Alright", "Terima kasih", retakes, stumbles and pauses. Hard jump cuts, hidden by
alternating zoom punches on every cut (scale 1.0 / 1.10 / 1.04 / 1.12, slow +2.5% push within each segment).
The hook re-uses the most quotable line (e.g. "Kayu ni untuk lucky draw") moved to the start.

**Colour**: iPhone footage is HLG HDR — tonemap with
`zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p`.

**Palette**: snooker felt + brass. Gold `#f4c84a`, red `#ff3b30` (prices, urgency), felt `#0d2a1f`, ink `#101410`.
**Fonts** (local woff2 in assets): Anton for display, Inter 800–900 for small text.

**Words behind the speaker**: one keyword per beat (YO!, brand, price, event, HADIAH, JOIN, date, TERHAD, JUMPA!),
Anton, sized to fit width (`size = min(380, 1020 / (0.6 × chars))`), in the band y≈250–810 so the head covers its lower part.
Three looks rotate: gold fill, red fill (money/urgency), white outline. Pops in from 135% scale, drifts 60 px sideways.
Made with `hyperframes remove-background` (u2net human seg) → `person.webm` layered above the words.

**Captions (small ↔ big)**: at y≈1335. Small line = Inter 900 uppercase on a dark pill; big line = Anton with 12 px dark
stroke, colour per meaning (gold default, red for RM/price/date/urgency, white neutral). Small appears on the chunk start,
big pops (back.out) on the keyword's spoken time.

**Overlays**:
- Persistent corner logos (organiser top-left, association badge top-right) are **optional — ask in the storyboard**.
  The lucky-draw video had them; the Ring Titanium video was asked to have none (logo only on the end card).
  When used: white background cut out / circle-masked, each flies to centre (scale ~2.7) and back when named.
- Cue B-roll clips as **video windows**: 330×587, 7 px gold border, 30 px radius, gold label chip, slide in with a 4° tilt.
  Put them at y≈700–1290 on the side away from the face, never over the behind-text band or captions.
- Photos as white-bordered cards; prices as red tags; "RM55?!" / "BAJU TERHAD!" as red stamps with a shake;
  step pills ① ②; contact card with names + numbers; calendar flip for the draw date; confetti on "cabutan bertuah";
  poster slides up full-screen briefly on "tournament".
- Hook: speaker blurred + darkened behind, B-roll window flies in, price counts up RM0→final in 7 steps, stamp lands.
- End card: felt radial gradient, both logos, cue window, "LUCKY DRAW", offer lines, pulsing red CTA pill, numbers.
- White flash (0.22 s) + whoosh at every scene change.

**Sound**: original beat only (no copyrighted music) — `templates/audio.py`: 120 BPM, A minor (Am F C G), house kick,
clap on 2/4, offbeat hats + bass, chord stabs, pluck arp, lowpassed hook that opens at the first cut, final chord hit near the end.
Ducked under voice (~62%). Synthesized SFX mapped to visuals: impact/whoosh (hook), tick (counter), ka-ching (prices),
stamp, thud (logos), snooker-ball clack, shutter (photos), page flip (calendar), clock ticks (urgency), buzz (phone),
confetti, shimmer, pocket (end). Voice: highpass 80, light denoise, +2.5 dB at 3.5 kHz, 3:1 compression.
Master: **−14 LUFS, −1.2 dBTP**.

## Dramatic variant ("dramatic", "suspen", "orang tertunggu-tunggu") — templates/dramatic/

Approved structure from the Ring Titanium promo (Immortal Cue Station, host Acap Trump, Nov 2026):
- **Hook**: speaker blurred/dark, customer DM bubbles pile up with accelerating pings + a DM counter (1→99+), heartbeat and clock.
  Use the speaker's own line about people asking ("bos, bila nak buat promosi?") moved to the start.
- **Title**: 2 s black card, "PENANTIAN BERAKHIR" typed letter by letter, then braam + "MEGA SALE / <PRODUCT>" slam over B-roll.
- **Price climax** reordered: old price first (silver tag, red slash), two hard silences with heartbeats and a push-in,
  then the new price explodes (flash, rotating gold rays, sparks, shake), and the music switches to epic.
- **Motion graphic** (`mg_svg.py`): product spec card with metallic product art, element tile, icons + connector lines
  drawn in sequence. Only state facts the speaker said.
- **Palette**: night violet `#0d0b16`, titanium silver gradient text, gold `#f2c230`, red `#ff3131`.
- **Score** (`audio_drama.py`): drone + tremolo strings + heartbeats until the reveal, braams on reveals, hard silences,
  then (user preference) **suspense all the way**: `score_suspense` — drone + 100 BPM bass ostinato with semitone tension + ticking clock from the intro to the end, sparse taiko after the reveal, ending on a tense chord; music ~10 dB under the voice. Extra SFX: glitch, subdrop, boom on every behind-word, revswell before every reveal, stinger, bigriser through the pre-reveal silence. Heartbeats inside silences go on the SFX track.
- Keep every overlay off the face: for a seated host, use the wall above the head and the torso band just above captions.

## Pipeline (templates/)

1. `cut.py` — scene list of (src_in, src_out) → frame-snapped concat, 12–15 ms audio fades → `main_cut.mp4` + `voice_raw.wav` + `edl.json`.
2. `txcut.py` — word timestamps on the cut audio (put the names in `initial_prompt`).
3. `hyperframes remove-background assets/main_cut.mp4 -o assets/person.webm --quality best` (~16 min for 48 s on 4 CPU).
4. `build.py` + `comp.css` — edit the CAPS, BEHIND and overlay sections for the new script; it writes `index.html` and the SFX `timeline.json`.
5. `audio.py timeline.json voice_proc.wav mix_raw.wav`, then `loudnorm=I=-14:TP=-1.2:LRA=11`.
6. `hyperframes snapshot . --at ...` to check layout (face not covered, words readable), then
   `hyperframes render -o render_silent.mp4 -q delivery -w 4`, mux audio, re-encode `-crf 19` (≈60 MB per minute).

## Gotchas learned

- Network: allow `drive.usercontent.google.com`, `drive.google.com`, `openaipublic.azureedge.net` (Whisper models),
  `fonts.googleapis.com`, `fonts.gstatic.com`. Hugging Face downloads are blocked — use openai-whisper, not faster-whisper.
- remove-background needs `npm install onnxruntime-node@1.21.1 --onnxruntime-node-install-cuda=skip --prefix ~/.cache/hyperframes/optional/onnxruntime-node@1.21.1`.
- Lint rules that matter: a timed `<video>` must not sit inside a timed wrapper (windows are untimed divs shown/hidden with `tl.set`),
  every `<video>` needs an `id`, no fonts without `@font-face`, load GSAP and fonts locally.
- Add `immediateRender:false` to every `fromTo` (seek-safe rendering); `.win` needs `position:absolute`.
- Level music by RMS relative to the voice, not by peak (a transient at 0 s made the beat inaudible once).
- `hyperframes telemetry disable` before starting.
