import random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
POEMS = [
 ("काबिल छोरा", ["घर बनाउँछु भन्दाभन्दै", "आफ्नै घर छोडी आएको छु,",
  "आमा सधैँ हाँसून् भनी", "आफ्नो आँसु लुकाएको छु,",
  "बाको शिर यो दुनियाँमा", "कहिल्यै पनि नझुकोस् भनेर,",
  "कलिलै यो काँधमाथि", "जिम्मेवारी उठाएको छु।"]),
 ("आमाको फोन", ["भोकै हुँदा पनि मैले", "खाना खाएँ भनेको छु,",
  "थाकेको यो आवाजलाई", "हाँसो पछि छोपेको छु,",
  "आमा तिमी उता बसी", "धेरै चिन्ता नगर है,",
  "तिम्रै माया सम्झी सम्झी", "आफूलाई थामेको छु।"]),
 ("बाको सपना", ["बाले देखेको सपनालाई", "आँखाभरि सजाएको छु,",
  "आमा सम्झी आएको आँसु", "हाँसोभित्र लुकाएको छु,",
  "आज अलि गाह्रो होला,", "भोलि पक्कै राम्रो हुन्छ,",
  "यही भन्दै आफ्नो मनलाई", "हरेक रात बुझाएको छु।"]),
]
import datetime
title, lines = POEMS[datetime.date.today().toordinal() % len(POEMS)]
W,H=1080,1920; r=random.Random(11)
img=Image.new("RGB",(W,H)); d=ImageDraw.Draw(img)
stops=[(0,(22,32,66)),(0.38,(66,62,104)),(0.60,(188,112,112)),(0.74,(244,176,118)),(1,(250,205,140))]
for y in range(H):
    t=y/H
    for (a,c),(b,e) in zip(stops,stops[1:]):
        if a<=t<=b:
            k=(t-a)/(b-a); d.line([(0,y),(W,y)],fill=tuple(int(c[i]+(e[i]-c[i])*k) for i in range(3))); break
for _ in range(110):
    x,y=r.randrange(W),r.randrange(620); s=r.choice([1,1,2]); d.ellipse([x,y,x+s,y+s],fill=(235,230,220))
def glow(box,col,blur):
    g=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(g).ellipse(box,fill=col)
    g=g.filter(ImageFilter.GaussianBlur(blur)); img.paste(g,(0,0),g)
glow([590,1290,950,1650],(255,220,150,170),60); glow([700,1390,840,1530],(255,238,190,255),2)
def ridge(base,amp,col,rough):
    pts=[(0,base)]; x=0; y=base
    while x<W:
        x+=r.randint(70,160); y=base+r.randint(-amp,amp); m=x-r.randint(30,60)
        pts+=[(m,(pts[-1][1]+y)//2+r.randint(-rough,rough)),(x,y)]
    ImageDraw.Draw(img).polygon(pts+[(x,H),(0,H)],fill=col)
ridge(1500,120,(139,98,124),25); ridge(1610,80,(94,70,100),20)
glow([-200,1580,1280,1720],(250,200,170,90),45)
ridge(1725,55,(55,46,72),12); ridge(1840,30,(27,27,43),8)
d=ImageDraw.Draw(img)
def pine(x,y,h):
    d.line([(x,y),(x,y-h)],fill=(18,19,31),width=6)
    for i in range(7):
        yy=y-h+i*h//8; w=10+i*h//22; d.polygon([(x,yy-14),(x-w,yy+h//6),(x+w,yy+h//6)],fill=(18,19,31))
for x,h in [(55,300),(135,210),(215,140),(985,190),(1050,260)]: pine(x,1900,h)
for x,y,s in [(180,1385,22),(255,1362,16),(315,1392,13)]:
    d.line([(x-s,y-s//2),(x,y),(x+s,y-s//2)],fill=(50,35,55),width=4)
F="/usr/share/fonts/truetype/noto/NotoSerifDevanagari-Regular.ttf"
items=[(title,96,300,(255,214,140))]
for i,t in enumerate(lines): items.append((t,66,520+(i//2)*225+(i%2)*90,(255,246,230)))
sh=Image.new("RGBA",(W,H),(0,0,0,0)); s=ImageDraw.Draw(sh)
for t,z,y,c in items: s.text((W/2+3,y+4),t,font=ImageFont.truetype(F,z),fill=(0,0,0,210),anchor="mm")
sh=sh.filter(ImageFilter.GaussianBlur(5)); img.paste(sh,(0,0),sh); d=ImageDraw.Draw(img)
for t,z,y,c in items: d.text((W/2,y),t,font=ImageFont.truetype(F,z),fill=c,anchor="mm")
d.line([(430,385),(650,385)],fill=(255,214,140),width=3)
img.save("frame.png")
subprocess.run(["ffmpeg","-y","-loglevel","error","-i","frame.png","-vf",
 "scale=2160:3840,zoompan=z='1+0.00012*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=450:s=1080x1920:fps=30,fade=in:0:45,fade=out:420:30",
 "-frames:v","450","-c:v","libx264","-pix_fmt","yuv420p","reel.mp4"],check=True)
