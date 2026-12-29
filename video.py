import subprocess, wave
import numpy as np
import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont
FF=imageio_ffmpeg.get_ffmpeg_exe()
W,H,F=720,1280,30
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
fc={}
def font(s):
    if s not in fc: fc[s]=ImageFont.truetype(B,s)
    return fc[s]
def ease(t,s,d=.45):
    x=min(max((t-s)/d,0),1); return 1-(1-x)**3
def bg(top,mid):
    yy,xx=np.mgrid[0:H,0:W]
    r=np.clip(np.hypot(xx-W/2,yy-H*.4)/760,0,1)[...,None]
    return Image.fromarray((np.array(mid)*(1-r)+np.array(top)*r).astype(np.uint8)).convert('RGBA')
def put(im,t,s,draw,dy=60):
    p=ease(t,s)
    if p<=0: return
    l=Image.new('RGBA',(W,H)); draw(ImageDraw.Draw(l))
    if p<1: l.putalpha(l.getchannel('A').point(lambda v:int(v*p)))
    im.alpha_composite(l,(0,int((1-p)*dy)))
def txt(im,t,s,y,x,size,col='white'):
    put(im,t,s,lambda d:d.text((W/2,y),x,font=font(size),fill=col,anchor='mm'))
def bubble(im,t,s,cx,cy,x,col,tc='white',size=30):
    def f(d):
        w=d.textlength(x,font=font(size))/2+24
        d.rounded_rectangle((cx-w,cy-32,cx+w,cy+32),22,fill=col)
        d.text((cx,cy),x,font=font(size),fill=tc,anchor='mm')
    put(im,t,s,f)
def robot(d,cx,cy,r):
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill='white')
    c=(30,120,235); k=r/100
    d.rounded_rectangle((cx-58*k,cy-30*k,cx+58*k,cy+48*k),30*k,outline=c,width=int(11*k))
    d.line((cx,cy-30*k,cx,cy-58*k),fill=c,width=int(10*k))
    d.ellipse((cx-11*k,cy-74*k,cx+11*k,cy-52*k),fill=c)
    for dx in (-25,25): d.ellipse((cx+(dx-10)*k,cy-4*k,cx+(dx+10)*k,cy+16*k),fill=c)
red=bg((12,3,6),(90,12,25)); blue=bg((3,6,22),(14,62,150)); yellow=bg((250,190,0),(255,222,70))
cyan=(45,180,255); ink=(14,16,28)
def s1(im,t):
    txt(im,t,0,300,'Biznesingiz',76); txt(im,t,.3,400,'bormi?',96,(255,214,40))
    for i,(x,y,m) in enumerate([(180,560,'Narxi?'),(500,600,'Bormi?'),(300,690,'Manzil?'),(530,760,'Qachon?'),(200,830,'Salom???'),(430,900,'Javob bering!')]):
        bubble(im,t,.8+i*.25,x,y,m,(45,60,90))
    txt(im,t,2.3,1070,'Mijozlar javob kutyapti',42)
def s2(im,t):
    put(im,t,0,lambda d:robot(d,360,450,int(130+8*np.sin(t*5))))
    for i,(x,y,m) in enumerate([(140,250,'Narxi?'),(580,270,'Manzil?'),(150,660,'Qachon?'),(575,650,'Bormi?')]):
        bubble(im,t,.4+i*.2,x,y,m+' ✓✓',(215,235,255),ink,26)
    txt(im,t,.8,850,'Bot javob beradi',60); txt(im,t,1.3,970,'24/7',130,cyan)
def s3(im,t):
    txt(im,t,0,140,'Telegram bot',64,cyan)
    put(im,t,.1,lambda d:(d.rounded_rectangle((90,230,630,1060),56,fill=(14,22,36),outline=(90,110,140),width=5),
        d.ellipse((125,270,193,338),fill=cyan),d.text((215,290),'Biznes bot',font=font(32),fill='white',anchor='lm'),
        d.text((215,325),'namuna',font=font(22),fill=(120,220,150),anchor='lm')))
    for i,(x,y,m,c) in enumerate([(440,420,'Narxi qancha?',(40,100,170)),(295,520,'Mana katalog',(40,48,66)),(470,620,'2 ta pitsa',(40,100,170)),(320,720,'Qabul qilindi ✓',(40,48,66)),(410,820,'Qachon keladi?',(40,100,170)),(300,920,'1 soat ichida',(30,150,85))]):
        bubble(im,t,.6+i*.55,x,y,m,c)
    txt(im,t,1,1140,'Buyurtmani o‘zi qabul qiladi',36)
def s4(im,t):
    txt(im,t,0,170,'Yana nima kerak?',48,ink)
    for i,(a,b,c) in enumerate([('Veb-sayt','xizmatlaringiz internetda',(255,90,140)),('AI agent','mijoz savoliga javob',(120,80,230)),('Avtomatlashtirish','qo‘l mehnati kamayadi',(25,150,230))]):
        def f(d,i=i,a=a,b=b,c=c):
            y=300+i*260
            d.rounded_rectangle((60,y,660,y+220),40,fill=c)
            d.text((360,y+82),a,font=font(50),fill='white',anchor='mm')
            d.text((360,y+155),b,font=font(30),fill='white',anchor='mm')
        put(im,t,.3+i*.6,f,150)
def s5(im,t):
    txt(im,t,0,220,'Biznesingizni',58); txt(im,t,.25,305,'avtomatlashtiramiz',48,cyan)
    put(im,t,.6,lambda d:robot(d,360,570,int(140+8*np.sin(t*5))))
    txt(im,t,1,850,'Direktga',92,cyan); txt(im,t,1.3,965,'«BOT» deb yozing',54,(255,214,40))
    txt(im,t,1.7,1110,'@botusta.uzb',36)
mins=[3.3,2.8,4.3,3.0,3.2]
def dur(i):
    with wave.open(f'ovoz{i}.wav') as q: return max(mins[i-1],q.getnframes()/q.getframerate()+.5)
scenes=[(f,c,dur(i)) for i,(f,c) in enumerate([(s1,red),(s2,blue),(s3,blue),(s4,yellow),(s5,blue)],1)]
total=sum(s[2] for s in scenes)
sr=44100; a=np.zeros(int(total*sr))
for k,n in enumerate(np.arange(0,total-.5,.5)):
    t=np.arange(int(.22*sr))/sr
    kick=.45*np.sin(2*np.pi*(55*t+4*(1-np.exp(-t*30))))*np.exp(-t*16)
    pl=.12*np.sin(2*np.pi*[220,277,330,277][k%4]*t)*np.exp(-t*12)
    i=int(n*sr); a[i:i+len(t)]+=kick+pl
a*=.22
pos=0
for i,sc in enumerate(scenes,1):
    raw=subprocess.run([FF,'-v','error','-i',f'ovoz{i}.wav','-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True,check=True).stdout
    v=np.frombuffer(raw,np.float32).astype(float); v*=.85/max(np.abs(v).max(),1e-6)
    st=int((pos+.2)*sr); a[st:st+len(v)]+=v[:len(a)-st]; pos+=sc[2]
w=wave.open('a.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((np.clip(a,-1,1)*32767).astype(np.int16).tobytes()); w.close()
p=subprocess.Popen([FF,'-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-i','a.wav','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-af','loudnorm=I=-14:TP=-1.5','-ar','44100','-c:a','aac','-shortest','-movflags','+faststart','video.mp4'],stdin=subprocess.PIPE)
for fn,base,d in scenes:
    for n in range(int(d*F)):
        im=base.copy(); t=n/F; fn(im,t)
        fl=1-ease(t,0,.2)
        if fl>0: im=Image.blend(im,Image.new('RGBA',(W,H),'white'),fl*.6)
        p.stdin.write(im.convert('RGB').tobytes())
p.stdin.close()
if p.wait(): raise SystemExit('ffmpeg xato')
