"""Shrink the head of the run row (row 1) of a sprite atlas and add rows to the body so the proportions match docs/2.4/char_design_ref.md section 5.

  python -I -X utf8 tools/art24/fix_run_head.py <src.png> <dst.png> [scale=0.9] [drop=1] [cutoff=22] [extra_rows=2]

Head = rows above (hair top + cutoff). Head is resized by `scale` (box filter, colours snapped back to the sheet palette),
body gets `extra_rows` duplicated rows (thigh/shin) so the feet stay on y=68. Register the new head height in check_head.py HROW.
"""
import numpy as np, sys
from PIL import Image
def fix(src, dst, s=0.9, drop=1, cutoff=22, extra=2):
    im=Image.open(src).convert('RGBA'); A=np.array(im)
    out=A.copy()
    pal=np.unique(A[A[:,:,3]>200][:,:3],axis=0).astype(int)
    for i in range(6):
        fx=i*108; fr=A[72:144,fx:fx+108]
        a=fr[:,:,3]>40; top=np.where(a.any(1))[0][0]
        cut=top+cutoff
        head=Image.fromarray(fr[:cut].copy())   # rows 0..cut-1
        hb=head.getbbox()
        hc=head.crop(hb)
        hw,hh=hc.size
        nw,nh=max(1,round(hw*s)),max(1,round(hh*s))
        hs=hc.resize((nw,nh),Image.BOX)
        arr=np.array(hs); m=arr[:,:,3]>=128
        # snap colours
        px=arr[:,:,:3].reshape(-1,3).astype(int)
        d=((px[:,None,:]-pal[None,:,:])**2).sum(2); arr[:,:,:3]=pal[d.argmin(1)].reshape(nh,nw,3)
        arr[:,:,3]=np.where(m,255,0)
        # position: anchor bottom of head bbox at original bottom + drop, centre x on original bbox centre of face-ish
        ox=hb[0]+(hw-nw)//2 + 0
        new=np.zeros_like(fr)
        # body: duplicate `extra` rows (at 1/3 and 2/3 of body height) and lift so feet stay on the same baseline
        body=fr[cut:69]; bh=len(body)
        dup=[18,28][:extra]
        rows=[]
        for k in range(bh):
            rows.append(body[k])
            if k in dup: rows.append(body[k])
        rows=np.array(rows)
        top_new=69-len(rows)
        new[top_new:69]=rows
        new[69:]=fr[69:]
        oy=hb[3]-nh+drop-(len(rows)-bh)
        # paste head over body (head on top)
        # clear old head rows first (already zero), then composite head
        for y in range(nh):
            for x in range(nw):
                if arr[y,x,3]:
                    yy,xx=oy+y,ox+x
                    if 0<=yy<72 and 0<=xx<108: new[yy,xx]=arr[y,x]
        out[72:144,fx:fx+108]=new
    Image.fromarray(out).save(dst)
if __name__=='__main__':
    a=sys.argv; fix(a[1],a[2],float(a[3]) if len(a)>3 else 0.9,int(a[4]) if len(a)>4 else 1,int(a[5]) if len(a)>5 else 22,int(a[6]) if len(a)>6 else 2)
