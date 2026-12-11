# Video Lucky Draw OminXMd Classic × MYMG Snooker Tournament

Video commercial menegak (9:16, 1080×1920, ±51.6 s) yang diedit dengan **HyperFrames**.
Hos: **MatDan**. Hadiah: kayu **OminXMd Classic** (RM1,899). Baju RM55, cabutan bertuah 8 Disember 2026.

## Kandungan

| Folder | Isi |
|---|---|
| `hyperframes/` | Projek HyperFrames: `index.html` (komposisi), logo, gambar, font, GSAP |
| `pipeline/` | Skrip yang menghasilkan video: `cut.py` (potongan), `build.py` + `comp.css` (komposisi), `audio.py` (beat, SFX, mix) |
| `transcript/` | Transkrip asal, senarai potongan (`edl.json`), masa perkataan selepas potong, senarai SFX |
| `storyboard/` | Storyboard yang diluluskan |

Fail video besar (klip MOV asal, `main_cut.mp4`, `person.webm`, `cue_*.mp4`) tidak disimpan dalam git.
Fail asal ada dalam folder Google Drive.

## Cara bina semula

1. Muat turun video dari Drive ke `media/`.
2. Tonemap HDR → SDR dan potong: `python3 pipeline/cut.py` (hasilkan `hyperframes/assets/main_cut.mp4`).
3. Potong MatDan dari latar: `hyperframes remove-background assets/main_cut.mp4 -o assets/person.webm --quality best`.
4. Jana komposisi: `python3 pipeline/build.py`.
5. Audio: `python3 pipeline/audio.py work/timeline.json work/voice_proc.wav work/mix_raw.wav`, kemudian `loudnorm` ke −14 LUFS.
6. Render: `cd hyperframes && hyperframes render -o render.mp4 -q delivery`, kemudian gabung audio dengan ffmpeg.

Muzik latar ialah beat asal yang dijana sendiri (`audio.py`), bukan lagu berhak cipta.

## Data peribadi yang dibuang

Poster acara (`img_63a8.jpg`) dan nombor telefon admin tidak disimpan dalam git. Nombor diganti dengan `01X-XXX XXXX` dan nama admin dengan "Admin 1/2". Untuk bina semula video penuh, letak poster asal di `hyperframes/assets/img_63a8.jpg` dan isi nombor sebenar dalam `pipeline/build.py`.
