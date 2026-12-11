import json, subprocess
FPS=30
scenes=[
 ("hook",[(12.68,14.62)]),
 ("intro",[(0.10,2.06)]),
 ("product",[(3.16,3.82),(4.72,6.32),(7.02,10.66)]),
 ("event",[(15.44,16.47),(16.64,18.12),(18.50,20.52),(22.14,24.46),(24.97,26.04),(27.02,27.55),(29.62,32.33)]),
 ("offer",[(33.26,34.34),(34.76,37.99),(38.41,39.53),(39.63,39.99),(40.22,41.73)]),
 ("prize",[(42.48,44.54),(44.95,45.60),(45.80,49.56)]),
 ("join",[(50.06,50.42),(50.57,51.50),(51.72,52.46),(53.21,54.95),(55.17,56.36)]),
 ("date",[(57.20,59.53),(59.60,60.32),(60.66,62.02),(63.28,64.14),(65.25,66.37),(66.58,67.76)]),
 ("cta",[(68.22,69.04),(69.20,69.45)]),
]
segs=[];t=0;edl=[]
for name,rs in scenes:
    s0=t
    for a,b in rs:
        fa,fb=round(a*FPS),round(b*FPS)
        segs.append((fa,fb)); d=(fb-fa)/FPS
        edl.append({"scene":name,"src_in":fa/FPS,"src_out":fb/FPS,"start":round(t,4),"dur":round(d,4)}); t+=d
    print(f"{name:8s} {s0:6.2f} -> {t:6.2f} ({t-s0:.2f}s)")
print("total",round(t,3))
fc=[]
for i,(fa,fb) in enumerate(segs):
    a,b=fa/FPS,fb/FPS
    fc.append(f"[0:v]trim=start_frame={fa}:end_frame={fb},setpts=PTS-STARTPTS[v{i}]")
    fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={b-a-0.015:.4f}:d=0.015[a{i}]")
fc.append("".join(f"[v{i}][a{i}]" for i in range(len(segs)))+f"concat=n={len(segs)}:v=1:a=1[v][a]")
open("work/cut_fc.txt","w").write(";\n".join(fc))
json.dump(edl,open("work/edl.json","w"),indent=1)
subprocess.run(["ffmpeg","-v","error","-y","-i","work/proxy.mov","-filter_complex_script","work/cut_fc.txt","-map","[v]","-map","[a]",
 "-c:v","libx264","-preset","medium","-crf","15","-g","15","-pix_fmt","yuv420p","-c:a","pcm_s16le","work/cut.mov"],check=True)
subprocess.run(["ffmpeg","-v","error","-y","-i","work/cut.mov","-map","0:a","-ac","1","-ar","48000","work/voice_raw.wav"],check=True)
subprocess.run(["ffmpeg","-v","error","-y","-i","work/cut.mov","-map","0:v","-c","copy","-movflags","+faststart","proj/assets/main_cut.mp4"],check=True)
