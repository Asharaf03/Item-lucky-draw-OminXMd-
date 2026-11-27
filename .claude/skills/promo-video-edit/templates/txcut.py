import whisper, json
m=whisper.load_model("turbo")
r=m.transcribe("work/voice_raw.wav",language="ms",fp16=False,word_timestamps=True,initial_prompt="MatDan, OminXMd Classic, MYMG Snooker Tournament, Persatuan Biliard Negeri Terengganu, RM55, cabutan bertuah, 8 Disember 2026.")
ws=[{"w":w["word"].strip(),"s":round(w["start"],3),"e":round(w["end"],3)} for s in r["segments"] for w in s["words"]]
json.dump(ws,open("work/cut_words.json","w"),ensure_ascii=False,indent=0)
print(" ".join(f"{w['w']}[{w['s']:.2f}]" for w in ws))
