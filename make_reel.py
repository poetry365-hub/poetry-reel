import random, subprocess
from PIL import Image, ImageDraw, ImageFont

POEMS = [
 ("काबिल छोरा", [
  "घर बनाउँछु भन्दाभन्दै आफ्नै घर छोडी आएको छु,",
  "आमा सधैँ हाँसून् भनी आफ्नो आँसु लुकाएको छु,",
  "बाको शिर यो दुनियाँमा कहिल्यै पनि नझुकोस् भनेर,",
  "कलिलै यो काँधमाथि जिम्मेवारी उठाएको छु।"]),
 ("आमाको फोन", [
  "भोकै हुँदा पनि मैले खाना खाएँ भनेको छु,",
  "थाकेको यो आवाजलाई हाँसो पछि छोपेको छु,",
  "आमा तिमी उता बसी धेरै चिन्ता नगर है,",
  "तिम्रै माया सम्झी सम्झी आफूलाई थामेको छु।"]),
 ("बाको सपना", [
  "आफ्ना रहर पोको पारी घरमै छोडी हिँडेको छु,",
  "बाले देख्या सपनालाई आँखाभरि बोकेको छु,",
  "आज अलि गाह्रो होला, भोलि पक्कै राम्रो होला,",
  "यही एउटा आशा गर्दै हरेक रात काटेको छु।"]),
]
W, H = 1080, 1920
F = "/usr/share/fonts/truetype/noto/NotoSerifDevanagari-Regular.ttf"
title, lines = random.choice(POEMS)
img = Image.new("RGB", (W, H), (190, 152, 112))
grain = Image.effect_noise((W, H), 40).convert("RGB")
img = Image.blend(img, grain, 0.12)
d = ImageDraw.Draw(img)
# star and home
for dx, dy in [(70, 0), (0, 70), (35, 35), (35, -35)]:
    d.line([(930-dx, 150-dy), (930+dx, 150+dy)], fill=(255, 244, 220), width=3)
d.polygon([(0, 1860), (150, 1740), (270, 1830), (360, 1775), (520, 1880), (0, 1880)], fill=(72, 82, 92))
d.rectangle([130, 1790, 230, 1860], fill=(228, 205, 170))
d.polygon([(115, 1795), (180, 1735), (245, 1795)], fill=(128, 55, 40))

def text(y, s, size, color):
    d.text((W/2, y), s, font=ImageFont.truetype(F, size), fill=color,
           anchor="mm", stroke_width=1, stroke_fill=color)

text(330, title, 88, (105, 30, 22))
f = ImageFont.truetype(F, 50)
y = 620
for line in lines:
    rows, cur = [], ""
    for w in line.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > 920:
            rows.append(cur); cur = w
        else:
            cur = t
    for r in rows + [cur]:
        text(y, r, 50, (45, 24, 14)); y += 100
    y += 70
img.save("frame.png")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", "frame.png",
 "-t", "15", "-r", "30", "-vf", "fade=in:0:45", "-c:v", "libx264",
 "-pix_fmt", "yuv420p", "reel.mp4"], check=True)
