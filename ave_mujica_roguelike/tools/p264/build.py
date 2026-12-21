"""P-030. Run with Python 3 and Pillow. All coordinates are native pixels."""
from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageChops, ImageColor

A = Path(__file__).resolve().parents[2] / 'assets'
names = 'doloris mortis timoris amoris oblivionis'.split()
ink = '#201326'
black = '#322137'
light = '#65445b'
wine = '#691331'
red = '#ae2142'
rose = '#ee5263'
gold = '#e8a453'
shine = '#ffe3a1'
skin = '#ffdfc7'
shade = '#c47a75'
hair = [
    '9e5261 e89493 ffce97 fff4cc',
    '585260 989491 cfd4c5 fffbe4',
    '29162f 4d2349 784067 b57697',
    '733567 b95493 ef8abc ffd0ed',
    '44366a 7864ad a2a2eb e0eaff']
hair = [['#'+c for c in row.split()] for row in hair]
eyes = ['#c27bff','#ffa233','#46f3db','#ff5694','#ffbe33']


def tile():
    return Image.new('RGBA',(108,72))


def outline(im):
    alpha = im.getchannel('A')
    edge = Image.new('RGBA',im.size,ink)
    # A one-pixel diamond keeps small diagonals and the gaps between fingers.
    mask = alpha.copy()
    for xy in [(0,1),(0,-1),(1,0),(-1,0)]:
        mask = ImageChops.lighter(mask, ImageChops.offset(alpha,*xy))
    edge.putalpha(mask)
    edge.alpha_composite(im)
    return edge


def tint(c,k,head):
    r,g,b = c
    y = (r*3+g*5+b*2)//10
    if head:
        if k == 0 and g>b+5 and y>134:
            return hair[k][1+(y>170)+(y>220)]
        if k == 1 and g>=r-9 and g>b-3 and y>74:
            return hair[k][(y>110)+(y>161)+(y>210)]
        if k == 2 and abs(r-g)<20 and b>=g and y<167:
            return hair[k][(y>43)+(y>72)+(y>108)]
        if k in (3,4) and b>g+6 and y>58:
            return hair[k][(y>97)+(y>153)+(y>197)]
    if r>g+17 and g>b+9 and y>108:
        return [shade,'#efaa8c',skin,'#fff4d5'][(y>148)+(y>182)+(y>226)]
    if k==2 and b>g+15 and y>95:
        return ['#82558e','#ce83cb','#fbc5fa'][(y>130)+(y>184)]
    if r>g+24 and b>g+7 and y<162:
        if k==1 and b>g+35 and r>111:
            return '#ff4880' if y>93 else '#cb1754'
        return [wine,red,rose][(y>74)+(y>112)]
    if y>160:
        return skin if y<210 else '#fff5e6'
    return [ink,black,'#50384d','#826075','#ba9297'][(y>31)+(y>54)+(y>86)+(y>122)]


def locks(im,k,x,y,wind):
    """Back hair, behind the source silhouette. x,y is crown centre."""
    if k==3:
        return
    d=ImageDraw.Draw(im)
    def pts(seq):
        return [(x+u-round(wind*max(0,v-14)/20),y+v) for u,v in seq]
    a,b,c,h=hair[k]
    length=[36,39,36,0,41][k]
    for s in ([-1,1] if k==4 else [-1]):
        def p(color,*seq):
            d.polygon(pts([(u*(-s),v) for u,v in seq]),color)
        p(a,(-7,8),(-13,12),(-14,21),(-19,29),(-19,length-3),
          (-15,length),(-17,length-5),(-12,length-8),(-13,length-2),
          (-6,length-6),(-3,19))
        p(b,(-9,9),(-12,13),(-13,22),(-18,30),(-17,length-4),
          (-15,30),(-9,26),(-11,length-5),(-6,28))
        p(c,(-11,13),(-12,22),(-17,29),(-16,31),(-10,23))
        p(h,(-12,18),(-13,23),(-15,25))
        if k==4:
            p(black,(-10,12),(-16,7),(-15,14),(-17,19),(-10,16))
            p(gold,(-15,14),(-12,13),(-14,15))


def clean(src,k,row,col):
    m=src.getchannel('A').point(lambda x:255 if x>=125 else 0)
    x0,y0,x1,y1=m.getbbox()
    crown=[x for x in range(x0,x1) if any(m.getpixel((x,y)) for y in range(y0,y0+4))]
    x=(min(crown)+max(crown))//2
    out=tile()
    if row in (0,1,2) or (row in (3,4,5,6,7) and y0<15 and k in (0,4)):
        locks(out,k,x,y0,([0,1,2,1][col] if row==0 else
              [10,12,9,11,13,10][col] if row==1 else 17 if row==2 else 2))
    for j in range(y0,y1):
        for i in range(x0,x1):
            if not m.getpixel((i,j)):
                continue
            if not any(m.getpixel((i+u,j+v)) for u,v in [(1,0),(-1,0),(0,1),(0,-1)]):
                continue
            color=tint(src.getpixel((i,j))[:3],k,j<y0+24 or (k in (1,4) and j<y0+35 and i<x-7))
            if j<y0+10 and not m.getpixel((i,j-1)) and i<=x:
                color=rose if k==1 else hair[k][3]
            out.putpixel((i,j),ImageColor.getrgb(color)+(255,))
    return out


def face(im,k):
    d=ImageDraw.Draw(im)
    for x,y in [[(52,22),(60,22)],[(55,24),(61,24)],[(53,22),(62,22)],
                [(56,22),(62,22)],[(52,22),(60,22)]][k]:
        d.line((x-2,y-2,x+1,y-2),ink)
        d.rectangle((x-1,y-1,x+1,y+1),ink)
        d.rectangle((x,y-1,x+1,y),eyes[k])
        d.point((x,y-1),'white')
        if k>=3:
            d.line((x-2,y+1,x,y+2),gold)
    if k in (1,2):
        y=26 if k==1 else 25
        d.polygon([(51,y),(58,y+1),(63,y),(61,y+4),(56,y+5)],ink)
        d.line((54,y+2,59,y+3,61,y+2),light)
    if k==1:
        d.polygon([(43,13),(45,10),(46,13),(48,14),(45,15),(44,18)],gold)
        d.point((45,13),shine)
    if k==4:
        for x in (42,65):
            d.polygon([(x,15),(x-4,10),(x-4,17),(x-2,20),(x+2,16)],black)
            d.point((x-2,15),gold)


def combat(k,src):
    sheet=Image.new('RGBA',src.size)
    counts=[]
    for r in range(8):
        count=0
        for i in range(6):
            x,y=i*108,r*72
            cell=src.crop((x,y,x+108,y+72))
            if not cell.getbbox():
                continue
            count+=1
            b=clean(cell,k,r,i)
            if r==0:
                face(b,k)
                d=ImageDraw.Draw(b)
                if k in (0,2,4):
                    d.polygon([(45,32),(51,30),(56,33),(62,31),(65,35),(59,35),(54,34),(46,36)],wine)
                    d.line((46,35,54,33,60,35),gold)
                d.rectangle((54,32,56,34),gold)
                d.point((55,33),red)
                if k==0:
                    d.line((50,47,61,41,78,33),light)
                    d.line((51,46,54,44),gold,2)
                if k==1:
                    d.polygon([(42,44),(46,44),(48,47),(54,48),(51,54),(46,56),(41,52)],'#d51c5e',ink)
                    d.line((42,46,42,51,45,54),'#ff7ba5')
                    d.line((45,52,53,45,71,35),gold,2)
                    d.line((48,47,50,49),ink,2)
                    d.line((46,43,51,46),skin,2)
                if k==3:
                    d.line((52,48,60,49),red,2)
                t=[0,-1,-2,-1][i]
                # Shift above the knees, leaving boots planted.
                torso=b.crop((0,0,108,52))
                legs=b.crop((0,52,108,69)).resize((108,17-t),0)
                b=tile()
                b.paste(torso,(0,t))
                b.paste(legs,(0,52+t))
            elif r==1:
                # Align both stride halves to the same rise, pass and extension.
                top=b.getbbox()[1]
                target=[10,9,10][i%3]
                body=b.crop((0,top,108,48)).resize((108,48-target),0)
                b.paste(body,(0,target))
                if top<target:
                    b.paste((0,0,0,0),(0,0,108,target))
                # The original last passing pose repeats frame 5. Match the
                # opposite take-off, reversing the light on the leading boot.
                if i==5 or (i==3 and k==1):
                    ref=2 if i==5 else 0
                    other=clean(src.crop((108*ref,72,108*ref+108,144)),k,1,ref)
                    for v in range(47,69):
                        for u in range(108):
                            px=other.getpixel((u,v))
                            if px[3] and u>54 and px[:3]==ImageColor.getrgb(black):
                                px=ImageColor.getrgb(light)+(255,)
                            b.putpixel((u,v),px)
            elif r==4:
                # Anticipate, follow through and return above a fixed stance.
                offset=([0,-3,3,4,0] if k==0 else [0,-2,-1,4,2,0])[i]
                if k in (3,4) and i==2:
                    offset=3
                shifted=tile()
                for v in range(69):
                    dx=round(offset*min(1,max(0,(61-v)/30)))
                    shifted.paste(b.crop((0,v,108,v+1)),(dx,v))
                b=shifted
            sheet.paste(outline(b),(x,y))
        counts.append(count)
    print(names[k],counts)
    return sheet


def pose(k,base,r,i):
    im=tile()
    d=ImageDraw.Draw(im)
    sit=r==2 or (r==0 and i>=2)
    bend=r==0 and i==1
    back=r==3 and i>=2
    x=([53,51,56,54][i] if r==3 else 50 if sit or bend else 54)
    y=55 if sit else 50 if bend else 45
    sway=[[0,4,1,0],[1,2,1,0],[0,2,3,1],[0,3,2,0]][r][i]
    bob=[[0,0,1,0],[0,1,0,0],[0,1,0,-1],[0,0,1,0]][r][i]
    X=x+sway
    Y=y-12+bob
    H=Y-27
    hem=[wine,wine,black,red,'#583054'][k]
    trim=[red,red,light,rose,'#966294'][k]
    def line(c,w,*p):
        d.line(p,c,w,joint='curve')
    def poly(c,*p):
        d.polygon(p,c)
    def dot(c,u,v,radius):
        d.ellipse((u-radius,v-radius,u+radius,v+radius),c)
    def arm(side,end,elbow):
        a=(X+side*6,Y+2)
        b,c=end
        sleeve='#c57998' if k==3 else black
        line(ink,7,a,elbow,end)
        line(sleeve,5,a,elbow,end)
        line('#f5aec3' if k==3 else light,1,(a[0]-1,a[1]),(elbow[0]-1,elbow[1]))
        dot(ink,b,c,3)
        dot(light if k==4 else shade,b,c,2)
        line('#ae84a1' if k==4 else skin,2,(b-1,c-1),(b+1,c))
        dot(gold,(elbow[0]+3*b)//4,(elbow[1]+3*c)//4,1)
    locks(im,k,X,H,2 if r==3 else sway)
    if not sit:
        poly(wine,(X-6,Y),(x-10,y+5),(x-16-sway,y+11),(x-9,y+13),(x+6,y+9),(X+7,Y+2))
        line(red,2,(X-7,Y+3),(x-10,y+6),(x-15-sway,y+11))
        line(gold,1,(x-15-sway,y+11),(x-10,y+12),(x-7,y+11))
    for side in (1,-1):
        root=(x+side*4,y+3)
        if sit:
            knee=(x+14+side*3,56+side)
            foot=(knee[0]+side*2,67)
        elif bend:
            knee=(x+8+side*4,58)
            foot=(x+4+side*6,67)
        elif r==3 and i in (1,2):
            knee=(x+side*7,56)
            foot=(x+side*10,67 if side==1 or i==2 else 64)
        else:
            knee=(x+side*5,56)
            foot=(x+side*6,67)
        u,v=foot
        line(ink,7,root,knee)
        line(shade if k in (0,2,3) else light,5,root,knee)
        line(ink,6,knee,foot)
        line(black if k!=3 else wine,4,knee,foot)
        line(light,1,(knee[0]-1,knee[1]+2),(u-1,v-2))
        line(ink,3,(u-2,v),(u+(2 if back else 4),v))
        line(red if k==1 else light,1,(u,v-1),(u+2,v-1))
        d.point((u-1,v-3),gold)
    if r==2:
        far=(X+22,Y+[6,3,7,5][i])
        near=(X+8,Y+[10,12,9,7][i])
    elif r==1:
        near=[(65,32),(62,27),(64,30),(64,43)][i]
        far=(X+8,Y+12)
    elif r==3:
        far=[(75,31),(76,32),(70,34),(65,45)][i]
        near=[(49,46),(41,44),(48,44),(43,45)][i]
    else:
        far=(x+(15 if sit else 10),y-1)
        near=(x+(7 if sit else -7),y+1)
    arm(1,far,(X+11,Y+8))
    # Bodice, collar, brooch, belt and pleated hem.
    poly(black,(X-7,Y-3),(X+7,Y-3),(x+5,y-2),(x+9,y+4),(x-9,y+4))
    poly(light,(X+4,Y),(X+6,Y+1),(x+4,y-1),(x+2,y-2))
    line(ink,2,(x-6,y-1),(x+6,y-1))
    line(gold,1,(x-6,y-2),(x+6,y-2))
    d.rectangle((x,y-3,x+3,y-1),gold)
    d.point((x+1,y-2),ink)
    if k==2:
        line(skin,2,(x-5,y-4),(x+5,y-4))
        line(black,5,(x-6,y+2),(x+6,y+2))
        line(gold,1,(x-6,y+4),(x-2,y+4))
    else:
        L=x-11
        R=x+(14 if sit else 10)
        h=58 if sit else y+(10 if k in (1,4) else 7)
        poly(ink,(x-6,y),(x+6,y),(R,h-2),(R-3,h),(x,h+1),(L,h-1))
        poly(hem,(x-5,y),(x+5,y),(R-1,h-3),(x,h-1),(L+1,h-2))
        for j in (-1,0,1):
            poly(trim,(x+4*j,y+1),(x+7*j-2,h-2),(x+7*j+1,h-2))
        line(gold,1,(L+1,h-2),(x,h),(R-1,h-2))
    poly(red if k!=3 else black,(X-9,Y+2),(X-5,Y-4),(X+6,Y-4),(X+9,Y+3),(X+2,Y+1))
    line(gold,1,(X-8,Y+2),(X,Y),(X+8,Y+3))
    dot(gold,X+1,Y,2)
    dot(red,X+1,Y,1)
    if back:
        poly(wine,(X-8,Y),(X+8,Y),(x+10,y+4),(x,y+7),(x-10,y+4))
        line(gold,1,(x-9,y+3),(x,y+6),(x+9,y+3))
    if not back:
        for j in (4,7):
            line(gold,1,(X-1,Y+j),(X+2,Y+j+1))
        # Keep only the crown, bangs, mask and jaw from the source.
        head=base.crop((35,5,71,31))
        if k in (2,3):
            head.paste((0,0,0,0),(31,17,36,26))
        im.alpha_composite(head,(X-19,H-1))
        if r==1 and i==2:
            dot(shade,X+7,H+20,1)
        if r==1 and i in (1,2) and k in (1,2):
            line(skin,2,(X+2,H+20),(X+6,H+20))
            d.point((X+5,H+20),wine)
    else:
        a,b,c,l=hair[k]
        d.ellipse((X-13,H,X+12,H+23),a)
        d.ellipse((X-12,H+1,X+11,H+20),b)
        for j in range(-2,3):
            u=X+4*j
            end=H+([31,35,29,23,24][k])-abs(j)*2
            poly(b,(u-3,H+10),(u+3,H+10),(u+3,end-4),(u-1,end),(u-3,end-6))
            line(c,2,(u,H+4+abs(j)),(u-2,H+10),(u+j,end-6+(j%3)))
            line(l,1,(u-1,H+6+abs(j)),(u+1,H+5+abs(j)))
        if k==1:
            d.ellipse((X-14,H,X+10,H+11),wine)
            d.arc((X-14,H,X+10,H+12),190,325,red,3)
        if i==2:
            poly(skin,(X+10,H+12),(X+14,H+16),(X+10,H+21))
            line(ink,2,(X+10,H+14),(X+12,H+14))
        if k==4:
            for u in (X-12,X+12):
                poly(black,(u-4,H+7),(u+4,H+14),(u+4,H+7),(u-4,H+14))
                dot(gold,u,H+11,1)
    arm(-1,near,(X-6 if r!=3 else X-10,Y+(10 if r!=1 else 8)))
    if r==1:
        u,v=near
        d.rectangle((u-2,v-3,u+3,v+2),'#63515a',ink)
        d.rectangle((u-1,v-2,u+2,v+1),'#e1c5a0')
        line(skin,2,(u-2,v+1),(u,v+2))
    if r==3 and i==2:
        # Right side passes behind the jamb. Keep the cut edge unoutlined.
        im=outline(im)
        im.paste((0,0,0,0),(X+2,0,108,72))
        return im,near
    return outline(im),near


def actors():
    meta={}
    for k,n in enumerate(names):
        sheet=combat(k,Image.open(A/(n+'.png')))
        sheet.save(A/(n+'_v2.png'))
        base=sheet.crop((0,0,108,72))
        chart=Image.new('RGBA',(648,288))
        hands=[]
        for r in range(4):
            for i in range(4):
                cel,hand=pose(k,base,r,i)
                chart.paste(cel,(i*108,r*72))
                if r==1:
                    hands.append(hand)
        chart.save(A/(n+'_pose.png'))
        meta[n]=dict(sit=4,eat=4,play=4,door=4,hand=hands)
    save_json('pose',meta)


def save_json(name,data):
    (A/(name+'.json')).write_text(json.dumps(data,indent=2)+'\n',encoding='utf8')


def props():
    atlas=Image.new('RGBA',(256,144))
    meta={}
    wood=['#4c2732','#804039','#b66440','#ea9958','#ffcf82']
    glass=['#23304a','#365073','#558cab','#8dd5dd','#dcffff']
    porcelain=['#523852','#93788e','#ddbfbc','#fff2da']
    for row,key in enumerate(['door_wood','door_glass','door_auto']):
        meta[key]=[]
        for i in range(4):
            im=Image.new('RGBA',(32,48))
            d=ImageDraw.Draw(im)
            box=d.rectangle
            line=d.line
            a,b,c,l,h=wood if row==0 else glass
            box((0,0,31,47),ink)
            box((1,1,30,46),a)
            box((2,2,29,45),c)
            box((4,5,27,45),'#171527')
            line((1,1,30,1),l)
            line((2,3,2,44),l)
            line((1,46,30,46),l)
            if row==2:
                box((1,1,30,6),glass[4])
                box((1,2,30,4),'#b62850')
                box((13,5,18,6),ink)
                line((15,5,16,5),'#4fffd1')
                for side in range(2):
                    w=[12,9,5,1][i]
                    x=4 if not side else 28-w
                    box((x,7,x+w-1,44),b)
                    if w>2:
                        box((x+1,8,x+w-2,42),c)
                        box((x+1,9,x+w-2,18),l)
                        line((x+1,17,x+w-2,20-w),h,2)
                        box((x,24,x+w-1,27),h)
                        line((x,26,x+w-1,26),red)
                        line((x,43,x+w-1,43),l)
            else:
                w=[24,19,11,3][i]
                u=3+w
                box((4,5,u,44),a)
                box((4,5,u-1,43),c)
                line((u-1,6,u-1,43),l)
                if w>=10:
                    for t,z in [(8,26),(30,41)]:
                        box((6,t,u-3,z),a)
                        box((7,t+1,u-4,z-1),l)
                        box((7,t+2,u-5,z-1),b if row==0 else c)
                        if row==0:
                            for q in range(8,u-4,4):
                                line((q,t+3,q,z-2),c)
                                line((q+1,t+4,q+1,min(t+7,z-2)),a)
                        else:
                            line((7,t+6,min(u-5,11),t+2),l,2)
                            line((8,t+8,min(u-5,14),t+2),h)
                            line((6,t+9,u-3,t+9),a)
                            line((4+w//2,t,4+w//2,z),a)
                    box((u-5,24,u-2,30),ink)
                    box((u-4,25,u-3,28),gold)
                    line((u-4,25,u-3,25),shine)
                for yy in (11,35):
                    box((3,yy,5,yy+3),ink)
                    line((3,yy,4,yy),gold)
            atlas.paste(im,(32*i,48*row))
            meta[key].append([32*i,48*row,32,48])
    for j,key in enumerate('food_bread food_soup food_coffee food_tea food_cake food_apple food_chocolate plate table'.split()):
        size=(32,32) if j<8 else (64,40)
        im=Image.new('RGBA',size)
        d=ImageDraw.Draw(im)
        ell=d.ellipse
        box=d.rectangle
        line=d.line
        poly=d.polygon
        if j in (0,1,2,3,4,7):
            y=14 if j==7 else 21
            for off,dy,col in [(0,2,ink),(1,1,porcelain[1]),(1,0,porcelain[3]),(4,0,porcelain[2]),(6,0,porcelain[3])]:
                ell((2+off,y+dy,29-off,y+dy+(10 if j==7 else 7)),col)
        if j==0:
            ell((3,9,28,24),wood[0])
            ell((4,8,27,22),wood[2])
            ell((5,8,26,20),wood[3])
            for x in (9,15,21):
                line((x+1,10,x-2,15),wood[1],3)
                line((x+2,10,x,15),wood[4],2)
            line((7,18,11,19),shine)
        if j in (1,2,3):
            x=3 if j==1 else 5
            u=28 if j==1 else 23
            if j!=1:
                ell((19,12,29,21),ink)
                ell((20,13,28,20),porcelain[3])
                ell((21,15,26,18),(0,0,0,0))
            ell((x,7,u,26),ink)
            box((x,13,u,17),ink)
            ell((x+1,8,u-1,25),porcelain[2])
            ell((x+2,9,u-4,24),porcelain[3])
            ell((x,9,u,18),ink)
            ell((x+1,10,u-1,17),porcelain[3])
            ell((x+2,11,u-2,16),[None,'#ca4b2d','#592a29','#9d8635'][j])
            if j==1:
                for xx,yy,c in [(9,13,shine),(15,14,'#61bb68'),(19,12,gold)]:
                    box((xx,yy,xx+3,yy+1),c)
            elif j==2:
                d.arc((9,11,19,15),10,255,wood[3])
            else:
                line((18,14,19,20),wood[1])
                box((17,19,20,22),'#54894f')
            for xx in (11,17):
                line((xx,8,xx-1,6,xx+1,4,xx,2),'#f7eee0',2)
        if j==4:
            poly([(5,13),(19,7),(26,12),(26,24),(5,25)],ink)
            for yy,c in [(14,porcelain[3]),(17,rose),(19,shine),(21,red),(22,wood[3])]:
                box((6,yy,25,yy+1),c)
            poly([(5,13),(19,7),(26,12),(22,14),(5,15)],'#fff1d4')
            ell((15,4,22,11),red)
            ell((16,5,20,9),rose)
            d.point((17,6),'white')
            line((19,4,23,3),'#65a449',2)
        if j==5:
            for x in (5,12):
                ell((x,9,x+14,27),wine)
                ell((x+1,10,x+13,25),red)
                ell((x+2,10,x+11,21),'#ee3d43')
            ell((9,12,12,16),'#ffbea0')
            line((16,11,18,4),wood[0],2)
            poly([(16,8),(11,8),(7,4),(13,4)],'#488253')
            line((9,5,13,6),'#a5d453')
        if j==6:
            box((6,4,24,27),ink)
            for x in (7,13,19):
                for y in (5,11,17):
                    box((x,y,x+4,y+4),wood[1])
                    line((x,y+4,x,y,x+4,y),wood[2])
            poly([(6,14),(16,19),(24,13),(24,26),(6,26)],red)
            line((6,14,16,19,24,13),porcelain[3],2)
            line((7,25,23,25),gold)
            poly([(15,19),(18,22),(15,24),(12,22)],shine)
        if j==8:
            for x in (7,48):
                box((x,15,x+8,37),ink)
                box((x+1,19,x+7,35),wood[1])
                line((x+2,24,x+2,34),wood[3],2)
                box((x+1,34,x+7,35),wood[0])
            box((4,12,59,25),ink)
            box((5,13,58,23),wood[1])
            line((8,22,55,22),wood[2])
            box((1,2,62,19),ink)
            box((2,3,61,17),wood[1])
            for y in (3,8,13):
                box((3,y,60,y+3),wood[2])
                line((3,y,60,y),wood[3])
                line((y+3,y+2,y+12,y+2),wood[1])
                line((44-y,y+1,58-y,y+1),wood[3])
            for x in (5,58):
                for y in (5,15):
                    d.point((x,y),wood[0])
            line((3,3,60,3),wood[4])
        x,y=(128+j%4*32,j//4*32) if j<8 else (128,68)
        atlas.paste(im,(x,y))
        meta[key]=[x,y,*size]
    atlas.save(A/'p264.png')
    save_json('p264',meta)


if __name__=='__main__':
    actors()
    props()

