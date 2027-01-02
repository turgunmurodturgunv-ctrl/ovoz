# LoreBlockTV: 7 original block-world stories, English voice, vertical video
import os, random, subprocess
import numpy as np, scipy.io.wavfile as wf, imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont
from pocket_tts import TTSModel

S = {
'01_torch': [('torch','You left one torch burning when you quit that world.'),('house','You never came back. The torch did not go out.'),('door','Something small saw the light and moved in.'),('bed','It slept beside your bed and guarded your door.'),('chest','Every night, it put one flower in your chest.'),('chest','Today you loaded the world. The chest is full.'),('torch','It has been counting the days.'),('door','And it just heard you come home.')],
'02_base': [('house','You found an abandoned base on a quiet hill.'),('chest','The chests were sorted. The crops were ready.'),('sign','One sign said: back in five minutes.'),('bed','The bed was still warm.'),('cave','Behind the wall, a staircase went down.'),('sign','More signs. Each one said five minutes.'),('door','At the bottom was a door with your name.'),('torch','You have not built this base yet.')],
'03_knock': [('house','Three knocks, every night, at midnight.'),('door','You open the door. Nobody is there.'),('door','So you replaced the wood door with iron.'),('torch','You lit every corner around the house.'),('bed','That night you slept in peace.'),('bed','Then came three knocks.'),('cave','Not from the door.'),('house','From under your bed.')],
'04_dog': [('tree','A traveler once tamed a wolf in the snow.'),('house','He told it to sit, and left to find diamonds.'),('cave','The cave was deeper than he thought.'),('tree','Seasons passed. The wolf kept sitting.'),('chest','You found it and offered a bone.'),('tree','It looked past you, down the road.'),('cave','So you followed its eyes into the cave.'),('chest','His bag was there. Inside was one more bone.')],
'05_map': [('chest','You found a map in a sunken chest.'),('sign','It showed a red mark far to the north.'),('tree','You walked for nine days.'),('house','The mark was a tiny house, just like your first.'),('door','Same crooked door. Same missing block.'),('chest','Inside, a chest held another map.'),('sign','This one marks where you are standing.'),('cave','And something is marked right behind you.')],
'06_miner': [('cave','Deep underground, you hear someone mining.'),('cave','When you stop, the sound stops.'),('torch','You dig. It digs.'),('cave','You finally break through the last block.'),('torch','An empty tunnel, lit by old torches.'),('sign','A sign says: I heard you and got scared.'),('chest','He left his best pickaxe and ran.'),('cave','He thought you were the monster.')],
'07_delete': [('sign','You clicked delete world. Then yes.'),('house','The sky did not fall. It only stopped.'),('tree','The sheep stood still. The rivers froze.'),('bed','One villager woke up anyway.'),('torch','He lit a torch so you could find them.'),('sign','He wrote a sign and waited in the dark.'),('door','Tonight you made a new world.'),('sign','There is already a sign at spawn.')],
}
W, H = 1080, 1920
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

def scene(kind, text, seed, path):
    r = random.Random(seed)
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    for y in range(0, H, 60):
        d.rectangle((0, y, W, y+60), fill=(12+y//90, 10+y//120, 34+y//45))
    for _ in range(70):
        x, y = r.randrange(0, W, 12), r.randrange(0, 900, 12); d.rectangle((x, y, x+8, y+8), fill=(190,180,230))
    def box(x, y, w, h, c): d.rectangle((x, y, x+w, y+h), fill=c, outline=tuple(v//2 for v in c), width=5)
    for x in range(0, W, 90):
        for y in range(1380, H, 90):
            k = r.randrange(-12, 12)
            box(x, y, 90, 90, (60+k, 110+k, 80+k) if y == 1380 else (70+k, 52+k, 62+k))
    wood, dark, glow = (130,88,60), (30,22,34), (255,190,80)
    if kind == 'house':
        for i in range(6):
            for j in range(4): box(270+i*90, 1020+j*90, 90, 90, wood)
        for n in range(4): box(225+n*90, 930-n*90, 630-n*180, 90, (110,50,110))
        box(495, 1200, 90, 180, dark); box(340, 1120, 90, 90, glow); box(650, 1120, 90, 90, glow)
    elif kind == 'door':
        box(330, 780, 420, 600, (90,80,100)); box(420, 870, 240, 510, wood); box(600, 1110, 35, 35, glow); box(470, 930, 140, 100, dark)
    elif kind == 'torch':
        for s, c in ((220,(60,35,60)), (150,(120,65,50)), (80,(190,110,50))): d.rectangle((540-s, 960-s, 540+s, 960+s), fill=c)
        box(510, 1020, 60, 360, wood); box(495, 930, 90, 90, glow)
    elif kind == 'chest':
        box(315, 1080, 450, 300, wood); box(315, 1080, 450, 100, (160,112,70)); box(510, 1150, 60, 80, glow)
    elif kind == 'bed':
        box(240, 1230, 600, 100, (150,45,90)); box(240, 1170, 170, 60, (225,220,235)); box(260, 1330, 50, 50, wood); box(770, 1330, 50, 50, wood)
    elif kind == 'sign':
        box(505, 1140, 70, 240, wood); box(300, 900, 480, 260, (170,125,80))
        for j in range(3): d.rectangle((360, 960+j*60, 720-j*70, 980+j*60), fill=dark)
    elif kind == 'tree':
        box(495, 1050, 90, 330, wood)
        for x, y, w in ((315,870,450), (360,780,360), (450,690,180)): box(x, y, w, 180 if y == 870 else 90, (45,120,110))
    else:
        for i in range(12):
            for j in range(8):
                if abs(i-5.5)+abs(j-4.5) > 4: box(i*90, 660+j*90, 90, 90, (72,66,90))
                else: box(i*90, 660+j*90, 90, 90, (10,8,16))
        box(460, 990, 50, 30, glow); box(575, 990, 50, 30, glow)
    f = ImageFont.truetype(FONT, 66); lines = ['']
    for word in text.split():
        t = (lines[-1]+' '+word).strip()
        if f.getlength(t) > 900: lines.append(word)
        else: lines[-1] = t
    for n, line in enumerate(lines):
        d.text((W/2, 300+n*90), line, font=f, fill='white', anchor='ma', stroke_width=7, stroke_fill='black')
    d.text((W/2, 150), 'LoreBlockTV', font=ImageFont.truetype(FONT, 40), fill=(190,150,255), anchor='ma')
    im.save(path)

def run():
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    model = TTSModel.load_model(); voice = model.get_state_for_audio_prompt('marius'); sr = model.sample_rate
    os.makedirs('videolar_en', exist_ok=True)
    for name, parts in S.items():
        audio, clips = [], []
        for i, (kind, text) in enumerate(parts):
            a = model.generate_audio(voice, text).numpy().astype('float32')
            n = int((len(a)/sr + .45) * 30)
            a = np.concatenate([a, np.zeros(max(0, n*sr//30 - len(a)), 'float32')])[:n*sr//30]
            audio.append(a); scene(kind, text, name+kind, 'p.png')
            clip = f'c{i}.mp4'; clips.append(clip)
            subprocess.run([ff,'-v','error','-y','-i','p.png','-vf',f"scale=1188:2112,crop=1080:1920:'54*(1+n/{n})':'96*(1+n/{n})/2',format=yuv420p".replace('crop','loop=loop=-1:size=1,crop'),'-r','30','-frames:v',str(n),'-c:v','libx264','-preset','veryfast',clip], check=True)
        wf.write('s.wav', sr, np.concatenate(audio))
        open('l.txt','w').write(''.join(f"file '{c}'\n" for c in clips))
        subprocess.run([ff,'-v','error','-y','-f','concat','-i','l.txt','-i','s.wav','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','-c:a','aac','-shortest',f'videolar_en/{name}.mp4'], check=True)

if __name__ == '__main__':
    run()
