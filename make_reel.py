import random, subprocess
from PIL import Image, ImageDraw, ImageFont

POEMS = [
 ["साँझ पर्दा आँगनीमा तिम्रै याद आउने गर्छ,",
  "चिसो हावा बिस्तारै त्यो गीत तिम्रै गाउने गर्छ,",
  "भुल्न खोजेँ हजार पटक, सकिनँ नि आजसम्म,",
  "आँखा चिम्लूँ जब म त, तिम्रै मुहार छाउने गर्छ।"],
 ["टाढा भयौ तर पनि माया घटेको छैन,",
  "तिम्रो नाम यो मनबाट अझै हटेको छैन,",
  "समयले त धेरै कुरा बदलेर गयो होला,",
  "तिमीलाई पर्खिने त्यो बानी छुटेको छैन।"],
 ["आमा तिम्रो काखजस्तो न्यानो ठाउँ कतै छैन,",
  "बाबा तिम्रो साथजस्तो ठूलो आड कतै छैन,",
  "संसार सारा घुमेँ भने थाहा पाएँ अन्तिममा,",
  "आफ्नै घरको आँगनजस्तो प्यारो गाउँ कतै छैन।"],
]
W, H = 1080, 1920
img = Image.new("RGB", (W, H))
d = ImageDraw.Draw(img)
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(15+55*t), int(18+12*t), int(45+35*t)))
d.ellipse([760, 200, 920, 360], fill=(245, 232, 190))
F = "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf"
words = random.choice(POEMS)
y = 640
for line in words:
    f = ImageFont.truetype(F, 60)
    rows, cur = [], ""
    for w in line.split():
        test = (cur + " " + w).strip()
        if d.textlength(test, font=f) > 900:
            rows.append(cur); cur = w
        else:
            cur = test
    rows.append(cur)
    for r in rows:
        d.text((W/2, y), r, font=f, fill="white", anchor="mm"); y += 100
    y += 70
img.save("frame.png")
subprocess.run(["ffmpeg","-y","-loglevel","error","-loop","1","-i","frame.png",
 "-t","12","-r","30","-vf","fade=in:0:45,fade=out:315:45","-c:v","libx264",
 "-pix_fmt","yuv420p","reel.mp4"], check=True)
