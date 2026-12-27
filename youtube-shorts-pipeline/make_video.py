import numpy as np, soundfile as sf, subprocess, math
from kokoro_onnx import Kokoro
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,24
FONT="Poppins-Bold.ttf"  # download from Google Fonts, place beside this script
S=[("throat","Your throat is closing."),("clock","You have minutes."),
("alarm","This is anaphylaxis:"),("alarm","your immune system hitting the panic button way too hard."),
("throat","Airways squeeze shut."),("bp_down","Blood pressure crashes."),
("pen","Then... click."),("pen","An EpiPen drives epinephrine into your outer thigh."),
("three","Hold it for three seconds."),("open","Your airways open."),("bp_up","Your blood pressure climbs."),
("warn","But you are not safe yet."),("warn","It can wear off, and the reaction can come roaring back."),
("call","So call emergency services."),("call","Immediately.")]
k=Kokoro("kokoro-v1.0.onnx","voices-v1.0.bin"); audio=[]; T=[]; t=0
for sc,txt in S:
    a,sr=k.create(txt,voice="am_michael",speed=1.1,lang="en-us")
    a=np.concatenate([a,np.zeros(int(sr*.12),dtype=a.dtype)])
    audio.append(a); d=len(a)/sr; T.append((t,t+d,sc,txt)); t+=d
sf.write("voice.wav",np.concatenate(audio),sr)
F=lambda s:ImageFont.truetype(FONT,s)
RED,WHITE,TEAL,YEL=(235,64,70),(245,245,245),(45,200,180),(255,214,60)
def text(d,y,s,size,col=WHITE): d.text((540,y),s,font=F(size),fill=col,anchor="mm",stroke_width=6,stroke_fill=(0,0,0))
def airway(d,gap):
    for side in (-1,1):
        pts=[(540+side*(gap+170*(abs(y-850)/400)**2),y) for y in range(450,1251,20)]
        d.line(pts,fill=(255,120,130),width=60,joint="curve")
def draw(d,sc,p,lt):
    e=1-(1-min(p,1))**3; pulse=1+.06*math.sin(lt*12)
    if sc=="throat": airway(d,180-145*e); text(d,330,"AIRWAY",70)
    elif sc=="open": airway(d,35+145*e); text(d,330,"AIRWAY OPENS",70,TEAL)
    elif sc=="clock":
        d.ellipse((240,550,840,1150),outline=WHITE,width=30); a=lt*7-math.pi/2
        d.line((540,850,540+240*math.cos(a),850+240*math.sin(a)),fill=RED,width=28); text(d,330,"MINUTES",100,RED)
    elif sc=="alarm":
        r=260*pulse
        for i in range(3):
            q=r+60+((lt*300+i*110)%330); d.ellipse((540-q,850-q,540+q,850+q),outline=(130,40,55),width=10)
        d.ellipse((540-r,850-r,540+r,850+r),fill=RED); text(d,850,"PANIC",110)
    elif sc in("bp_down","bp_up"):
        up=sc=="bp_up"; c=TEAL if up else RED; level=.2+.7*(e if up else 1-e)
        d.rounded_rectangle((420,450,660,1200),60,outline=WHITE,width=18)
        d.rounded_rectangle((450,1170-level*690,630,1170),35,fill=c); text(d,330,"BLOOD PRESSURE",70,c)
    elif sc=="pen":
        d.rounded_rectangle((650,500,1010,1300),150,fill=(196,142,112))
        x=80+330*e
        d.rounded_rectangle((x,810,x+210,900),40,fill=(150,110,230)); d.rectangle((x+210,835,x+250,875),fill=WHITE)
        if p>.6: text(d,650,"CLICK!",110,YEL)
        text(d,330,"OUTER THIGH",80)
    elif sc=="three":
        n=min(3,1+int(p*3)); d.arc((240,550,840,1150),-90,-90+360*min(p,1),fill=YEL,width=45); text(d,850,str(n),300,YEL); text(d,330,"HOLD",100)
    elif sc=="warn":
        s=pulse; d.polygon([(540,850-330*s),(540-340*s,850+260*s),(540+340*s,850+260*s)],fill=YEL)
        d.rounded_rectangle((510,700,570,930),25,fill=(20,20,20)); d.ellipse((505,965,575,1035),fill=(20,20,20))
    elif sc=="call":
        r=300*pulse; d.ellipse((540-r,850-r,540+r,850+r),fill=RED); text(d,800,"CALL",130); text(d,940,"NOW",130)
        text(d,330,"911 · 999 · 112",80)
def wrap(s,font,mw=900):
    out=[""]
    for w in s.split():
        t=(out[-1]+" "+w).strip()
        if font.getlength(t)<=mw: out[-1]=t
        else: out.append(w)
    return out
ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i","voice.wav",
 "-c:v","libx264","-preset","veryfast","-crf","22","-pix_fmt","yuv420p","-c:a","aac","-shortest","anaphylaxis_short.mp4"],stdin=subprocess.PIPE)
i=0
for n in range(int(t*FPS)):
    now=n/FPS
    while now>=T[i][1] and i<len(T)-1: i+=1
    a,b,sc,txt=T[i]
    im=Image.new("RGB",(W,H),(18,20,38)); d=ImageDraw.Draw(im)
    draw(d,sc,(now-a)/((b-a)*.8),now-a)
    for j,l in enumerate(wrap(txt.upper(),F(68))): text(d,1400+j*90,l,68,YEL if j==0 else WHITE)
    text(d,180,"ANAPHYLAXIS",54,(170,175,200))
    ff.stdin.write(im.tobytes())
ff.stdin.close(); ff.wait()
