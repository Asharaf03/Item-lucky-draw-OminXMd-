import whisper, numpy as np, subprocess, re, sys
a = whisper.load_audio("work/main.wav")
out = subprocess.run(["ffmpeg","-hide_banner","-i","work/main.wav","-af","silencedetect=n=-32dB:d=0.12","-f","null","-"],capture_output=True,text=True).stderr
st=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",out)]; en=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",out)]
regs=[];p=0
for s,e in zip(st,en):
    if s-p>0.05: regs.append((p,s))
    p=e
if 70.2-p>0.05: regs.append((p,70.2))
m=whisper.load_model("turbo")
for s,e in regs:
    seg=a[int(max(0,s-0.05)*16000):int((e+0.05)*16000)]
    r=m.transcribe(seg,language="ms",fp16=False,condition_on_previous_text=False)
    print(f"{s:6.2f}-{e:6.2f} | {r['text'].strip()}",flush=True)
