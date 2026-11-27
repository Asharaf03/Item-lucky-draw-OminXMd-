import json, subprocess
FPS=30
# (src_in, src_out, mute)
scenes=[
 ("hook",[(46.12,49.50,0),(49.80,51.00,0)]),
 ("title",[(51.00,53.00,1)]),
 ("intro",[(0.14,3.33,0)]),
 ("context",[(3.60,10.34,0)]),
 ("date",[(11.02,15.96,0),(17.74,18.84,0),(19.68,21.09,0)]),
 ("price",[(41.92,45.20,0),(45.20,45.75,1),(21.42,22.56,0),(22.90,24.05,0),(24.20,24.95,1),(25.07,28.02,0)]),
 ("benefit",[(28.50,33.21,0),(37.93,40.64,0)]),
 ("size",[(55.96,60.90,0),(61.13,62.21,0)]),
 ("where",[(70.79,74.17,0),(75.06,78.88,0),(79.20,79.82,0)]),
 ("cta",[(80.48,81.53,0),(81.92,84.02,0)]),
]
segs=[];t=0;edl=[]
for name,rs in scenes:
    s0=t
    for a,b,mute in rs:
        fa,fb=round(a*FPS),round(b*FPS); d=(fb-fa)/FPS
        segs.append((fa,fb,mute)); edl.append({"scene":name,"src_in":fa/FPS,"src_out":fb/FPS,"start":round(t,4),"dur":round(d,4),"mute":mute}); t+=d
    print(f"{name:8s} {s0:6.2f} -> {t:6.2f} ({t-s0:.2f}s)")
print("total",round(t,3))
fc=[]
for i,(fa,fb,mute) in enumerate(segs):
    a,b=fa/FPS,fb/FPS
    fc.append(f"[0:v]trim=start_frame={fa}:end_frame={fb},setpts=PTS-STARTPTS[v{i}]")
    vol=",volume=0" if mute else ""
    fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS{vol},afade=t=in:d=0.012,afade=t=out:st={b-a-0.015:.4f}:d=0.015[a{i}]")
fc.append("".join(f"[v{i}][a{i}]" for i in range(len(segs)))+f"concat=n={len(segs)}:v=1:a=1[v][a]")
open("work/cut_fc.txt","w").write(";\n".join(fc))
json.dump(edl,open("work/edl.json","w"),indent=1)
subprocess.run(["ffmpeg","-v","error","-y","-i","work/proxy.mov","-filter_complex_script","work/cut_fc.txt","-map","[v]","-map","[a]","-c:v","libx264","-preset","medium","-crf","15","-g","15","-pix_fmt","yuv420p","-c:a","pcm_s16le","work/cut.mov"],check=True)
subprocess.run(["ffmpeg","-v","error","-y","-i","work/cut.mov","-map","0:a","-ac","1","-ar","48000","work/voice_raw.wav"],check=True)
subprocess.run(["ffmpeg","-v","error","-y","-i","work/cut.mov","-map","0:v","-c","copy","-movflags","+faststart","proj/assets/main_cut.mp4"],check=True)
