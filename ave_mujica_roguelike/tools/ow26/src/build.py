from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import math,json
src=Image.open('tools/ow26/src/P-001.png')
out=Path('assets/ow26')
N=Image.Resampling.NEAREST
def blank(w=40,h=64):return Image.new('RGBA',(w,h))
def clean(i):
 a=i.getchannel('A').point(lambda x:255 if x>=130 else 0)
 i.putalpha(a)
 return i.crop(a.getbbox())
def base(k,d):
 y=[0,310,612,901,1215,1536]
 a=clean(src.crop((340*d,y[k],340*d+340,y[k+1])))
 h=[58,59,55,57,44][k]
 w=min([35,32,35,34,29][k],round(a.width*h/a.height))
 a=clean(a.resize((w,h),N))
 b=blank(32,48) if k==4 else blank()
 b.paste(a,((b.width-a.width)//2,b.height-1-a.height),a)
 return b
B=[[base(k,d) for d in range(3)] for k in range(5)]
names=['usher','wax','wing','tide','doll']
titles=['无声引座影','巡夜蜡影','振翅盲影','潮音影','静止瓷人偶']
for d in (0,1):
 for x in ([11,15] if not d else [24]):
  ImageDraw.Draw(B[0][d]).line((x,11,x,12),'#d498e3')
ImageDraw.Draw(B[4][2]).line([(17,8),(16,10),(18,12),(17,15),(19,17),(18,19),(16,20)],'#40263d')
def frame(k,d,c):
 a=B[k][d].copy()
 side=d==1
 center=[[13,21,26],[20,23,20],[19,25,19],[21,26,18]][k][d]
 chase=c>=8
 phase=[0,0,1,0,-1,0,0,0,1,0,-1,0][c]
 swing=[0,1,1,0,-1,0,-1,1,2,1,-2,-1][c]
 bob=[0,1,1,0,1,0,-1,-2,3,1,3,1][c]
 if c==7:
  dest=0 if side else 1
  if d==2:dest=1
  h=[17,15,19,16][k]
  head=B[k][dest].crop((0,0,40,h))
  if d==2:head=head.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
  other=[[13,21],[20,23],[19,25],[21,26]][k][dest]
  a.paste((0,0,0,0),(0,0,40,h))
  a.paste(head,(center-(39-other if d==2 else other),0),head)
 b=blank()
 if side:
  hip=[20,24,24,27][k]
  # Remove the original extended legs behind the tails.
  for y in range(43,63):
   cut=[16,20,19,21][k] - int((y-48)*.72)
   for x in range(40):
    if (x>=cut and x<hip+5 and y>=48 and not(k==2 and 19<=x<=22 and y<57) and not(k==3 and x<=24 and y<56)) or (x>=hip+1 and y>=49) or (y>=58 and x>=hip-12):
     a.putpixel((x,y),(0,0,0,0))
  pen=ImageDraw.Draw(b)
  stride=(8 if chase else 6)*phase if phase else (3 if c<2 or c in (6,7) else 0)
  for leg in [-1,1]:
   passing=c in (3,5,9,11)
   lift=(5 if chase else 3) if passing and leg==(1 if c in (3,9) else -1) else 0
   if chase and leg*phase<0:lift=3
   ankle=hip+leg*stride-lift+(1 if leg<0 and phase else 0)
   knee=hip+round(leg*stride*.5)+lift//2+1
   path=[(hip+leg,42),(knee,51-lift//2),(ankle,60-lift)]
   pen.line(path,'#100c1a',5,joint='curve')
   pen.line(path,'#37233f' if leg==1 else '#211729',3,joint='curve')
   pen.line((ankle-1,55-lift,ankle+1,55-lift),'#835984' if leg>0 else '#37233f')
   pen.polygon([(ankle-2,58-lift),(ankle+1,58-lift),(ankle+4,60-lift),(ankle+4,62-lift),(ankle-2,62-lift)],'#130e1d')
   pen.line((ankle-1,60-lift,ankle+2,61-lift),'#483450' if leg>0 else '#211729')
 layers=[[],[],[]]
 for y in range(64):
  for x in range(40):
   p=a.getpixel((x,y))
   if not p[3]:continue
   rel=x-center
   s=1 if rel>=0 else -1
   dy=round(bob*min(1,max(0,(54-y)/21)))
   dx=round((3 if side and chase else (1 if c==6 else 0))*max(0,48-y)/43)
   z=1
   if not side and y>=45 and abs(rel)<= (7 if k==0 else 6):
    lift= max(0,phase*s)*(4 if chase else 2)
    dy+=-round(lift*min(1,(y-45)/12))
    dx=round(phase*(y-45)/16)*(1 if chase else 0)
    z=1
   elif k==0 and ((d==2 and x<=11) or (d!=2 and x>=27)) and y>=26:
    dx+=round(swing*(y-27)/22)
    dy=bob-(3 if c in (6,7) else 0)
    z=2
   elif k==2 and (rel<-7 or (not side and rel>7)) and y>18:
    f=min(1,(abs(rel)-7)/9)
    dy+=round(f*swing*3)
    dx-=round(s*f*abs(swing))
   elif k==3 and abs(rel)>7 and y>18:
    dx+=round(swing*math.sin(y/6))
    dy+=round(swing*math.cos(y/6))
   elif k==1 and y<10:dx+=round(swing*(10-y)/6)
   elif y>42 and abs(rel)>6:dx+=round(swing*(y-42)/18)
   layers[z].append((x,y,x+dx,y+dy,p))
 canvas=blank(54,74)
 canvas.paste(b,(7,5),b)
 for layer in layers:
  mapped={}
  brush=ImageDraw.Draw(canvas)
  for i,j,x,y,p in layer:
   for key in ((i-1,j),(i,j-1)):
    if key in mapped:
     u,v=mapped[key]
     if 1<max(abs(x-u),abs(y-v))<=5:brush.line((u+7,v+5,x+7,y+5),p)
   mapped[i,j]=x,y
   canvas.putpixel((x+7,y+5),p)
 mask=canvas.getchannel('A')
 for x in range(1,53):
  for y in range(1,73):
   if mask.getpixel((x,y)) and not any(mask.getpixel((x+i,y+j)) for i in (-1,0,1) for j in (-1,0,1) if i or j):canvas.putpixel((x,y),(0,0,0,0))
 r=clean(canvas)
 if r.width>38 or r.height>62:r=r.resize((min(38,r.width),min(62,r.height)),N)
 b=blank()
 b.paste(r,((40-r.width)//2,63-r.height),r)
 return b
def atlas(k):
 if k==4:
  a=blank(96,48)
  for j,b in enumerate(B[k]):a.paste(b,(32*j,0))
 else:
  a=blank(480,192)
  for d in range(3):
   for c in range(12):a.paste(frame(k,d,c),(40*c,64*d))
 palette=Image.new('P',(1,1))
 colors='100b18 1c1126 281a34 362344 493058 603f70 805292 a574b6 cca0d6 e9cedf fff1de ccb8b7 947b88 553044 853657 ba5372 e6b373 f68a28 ffe799 302840 384666 49617b 597979 85b0b7 c4e7e3 664634 9c7456'.split()
 palette.putpalette(bytes.fromhex(''.join(colors)))
 q=a.convert('RGB').quantize(palette=palette,dither=Image.Dither.NONE).convert('RGBA')
 q.putalpha(a.getchannel('A'))
 return q
A=[atlas(k) for k in range(5)]
meta={'index_base':0,'ranges':'inclusive','sheets':{}}
sheet=Image.new('RGB',(108+480*4+96+7*12,230),'#171422')
x=12
for j,a in enumerate([Image.open('assets/uika.png').crop((0,0,108,72))]+A):
 title=(['初华 · Uika']+titles)[j]
 if j:
  k=j-1
  name='shade_'+names[k]+'.png'
  a.save(out/name)
  meta['sheets'][names[k]]=dict(file=name,name=title,frame_width=40,frame_height=64,rows=3,columns=12,baseline_y=62,row_order=['down','right','up'],left={'mirror_x':True,'row':1},actions={'idle':[0,1],'patrol':[2,5],'alert':[6,7],'approach':[8,11]}) if k<4 else dict(file=name,name=title,frame_width=32,frame_height=48,rows=1,columns=3,baseline_y=46,row_order=['states'],actions={'back':[0,0],'profile':[1,1],'cracked_front':[2,2]})
 draw=ImageDraw.Draw(sheet)
 draw.rectangle((x,26,x+a.width-1,217),'#322c41')
 if 0<j<5:
  for start,end in [(2,6),(8,12)]:draw.rectangle((x+40*start,26,x+40*end-1,217),'#393349')
 sheet.paste(a,(x,26+(64-a.height if j in (0,5) else 0)+ (8 if j==0 else 0)),a)
 x+=a.width+12
sheet=sheet.resize((sheet.width*3,sheet.height*3),N)
draw=ImageDraw.Draw(sheet)
font=ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',32)
small=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',24)
x=36
for j,title in enumerate(['初华 · Uika']+titles):
 draw.text((x,18),title,font=font,fill='#f4ddc1')
 if 0<j<5:
  for offset,label in zip([0,240,720,960],['待机','巡逻','警戒转身','逼近']):
   draw.text((x+offset+ (175 if not offset else 12),26),label,font=small,fill='#cdbfde')
 x+=([108,480,480,480,480,96][j]+12)*3
sheet.save('docs/2.6/art/P-001_sheet.png')
(out/'shade_frames.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n',encoding='utf8')

