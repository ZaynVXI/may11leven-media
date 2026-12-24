"""Textures for the No. 02 hero: the manila tag on the empty hook, and the brass number tags."""
from PIL import Image, ImageDraw, ImageFont
F='/home/claude/may11leven-media/brand/fonts/'
mono=lambda s:ImageFont.truetype(F+'PlexMono.ttf',s); monoM=lambda s:ImageFont.truetype(F+'PlexMonoMed.ttf',s)
# manila tag 600x1100 (portrait), hole at top
W,H=600,1100; im=Image.new('RGB',(W,H),(226,203,156)); d=ImageDraw.Draw(im)
ink=(52,44,36)
d.text((60,170),'MVULE COURT',font=monoM(34),fill=ink)
d.text((60,215),'LETTINGS · 6:47 PM',font=mono(28),fill=ink)
d.line((60,272,540,272),fill=ink,width=2)
y=300
for k,v in [('UNIT','B3'),('ASKED','Deposit to a'),('','new number'),('NUMBER','Not on file'),('PAID','KES 0')]:
    d.text((60,y),k,font=mono(26),fill=(110,96,80)); d.text((230,y),v,font=mono(30),fill=ink); y+=52
d.line((60,y+14,540,y+14),fill=ink,width=2)
d.text((60,y+36),'The assistant talks.',font=mono(26),fill=ink)
d.text((60,y+72),'The system decides.',font=mono(26),fill=ink)
# stamp
st=Image.new('RGBA',(520,170),(0,0,0,0)); sd=ImageDraw.Draw(st); red=(178,58,40,215)
sd.rounded_rectangle((8,8,512,162),radius=14,outline=red,width=9)
sd.text((260,88),'REFUSED',font=monoM(92),fill=red,anchor='mm')
import random; random.seed(4); px=st.load()
for _ in range(9000):
    x,y=random.randrange(520),random.randrange(170)
    if px[x,y][3]: px[x,y]=(px[x,y][0],px[x,y][1],px[x,y][2],random.choice([0,90,140]))
st=st.rotate(-8,expand=True,resample=Image.BICUBIC); im.paste(st,(30,830),st)
im.save('tag_b3.png')
# brass number tags, one per unit (dark engraving on transparent-ish grey for bump/colour)
for u in ['A1','A2','A3','A4','B1','B2','B3','B4','C1','C2','C3','C4']:
    t=Image.new('L',(512,512),255); td=ImageDraw.Draw(t)
    td.ellipse((40,40,472,472),outline=120,width=10)
    td.text((256,268),u,font=monoM(150),fill=40,anchor='mm'); t.save(f'num_{u}.png')
print('ok')
