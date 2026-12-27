"""make <run_id> <base64 script> | decide <run_id> approve|reject
Script: one line per caption, optionally "scene|caption"."""
import sys, base64, re, shutil, subprocess, csv, datetime, urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parent; OUT=ROOT/"outputs"; W,H,FPS=1080,1920,24
REL="https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
def fail(m): print(m,file=sys.stderr); sys.exit(1)
def parse(text):
    rows=[]
    for line in text.splitlines():
        if not line.strip(): continue
        sc,sep,cap=line.partition("|")
        rows.append((sc.strip(),cap.strip()) if sep else ("plain",line.strip()))
    words=sum(len(c.split()) for _,c in rows)
    if not words: fail("Script is empty.")
    if words>150: fail(f"Script has {words} words; limit is 150 for a Short.")
    return rows
def make(rid,b64):
    rows=parse(base64.b64decode(b64).decode("utf-8"))
    import numpy as np, soundfile as sf
    from kokoro_onnx import Kokoro
    from PIL import Image, ImageDraw
    import visuals as V
    for f in ("kokoro-v1.0.onnx","voices-v1.0.bin"):
        if not (ROOT/f).exists():
            urllib.request.urlretrieve(REL+f,str(ROOT/(f+".part"))); (ROOT/(f+".part")).rename(ROOT/f)
    k=Kokoro(str(ROOT/"kokoro-v1.0.onnx"),str(ROOT/"voices-v1.0.bin"))
    audio,T,t=[],[],0
    for sc,cap in rows:
        a,sr=k.create(cap,voice="am_michael",speed=1.1,lang="en-us")
        a=np.concatenate([a,np.zeros(int(sr*.12),dtype=a.dtype)]); audio.append(a)
        T.append((t,t+len(a)/sr,sc,cap)); t+=len(a)/sr
    pend=OUT/"pending"; pend.mkdir(parents=True,exist_ok=True)
    wav=pend/f"{rid}.wav"; mp4=pend/f"{rid}.mp4"; sf.write(wav,np.concatenate(audio),sr)
    ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
        "-i",str(wav),"-c:v","libx264","-preset","veryfast","-crf","22","-pix_fmt","yuv420p","-c:a","aac","-shortest",str(mp4)],stdin=subprocess.PIPE)
    i=0
    for n in range(int(t*FPS)):
        now=n/FPS
        while now>=T[i][1] and i<len(T)-1: i+=1
        a,b,sc,cap=T[i]
        im=Image.new("RGB",(W,H),(18,20,38)); d=ImageDraw.Draw(im)
        V.draw(d,sc,(now-a)/((b-a)*.8),now-a)
        lines=[""]
        for w in cap.upper().split():
            x=(lines[-1]+" "+w).strip()
            if V.F(68).getlength(x)<=900: lines[-1]=x
            else: lines.append(w)
        for j,l in enumerate(lines): V.text(d,1400+j*90,l,68,V.YEL if j==0 else V.WHITE)
        ff.stdin.write(im.tobytes())
    ff.stdin.close()
    if ff.wait(): fail("FFmpeg failed.")
    wav.unlink(); print(mp4)
def decide(rid,choice):
    if choice not in ("approve","reject"): fail("Choice must be approve or reject.")
    src=OUT/"pending"/f"{rid}.mp4"
    if not src.exists(): fail("No pending video for this run.")
    folder=OUT/("approved" if choice=="approve" else "rejected"); folder.mkdir(parents=True,exist_ok=True)
    shutil.move(str(src),folder/src.name)
    with open(OUT/"log.csv","a",newline="") as f: csv.writer(f).writerow([datetime.datetime.now().isoformat(timespec="seconds"),rid,choice])
    print(folder/src.name)
if __name__=="__main__":
    cmd,rid,arg=(sys.argv+["","",""])[1:4]
    if not re.fullmatch(r"[A-Za-z0-9_-]+",rid): fail("Bad run id.")
    {"make":make,"decide":decide}.get(cmd,lambda *_:fail("Unknown command."))(rid,arg)
