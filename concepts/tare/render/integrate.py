import sys,os,json
from PIL import Image
import numpy as np
PUB='/home/claude/tare-app/app/public/img/'
def place(src,name,target_vw):
    im=Image.open(src).convert('RGBA');a=np.array(im)[:,:,3]
    ys,xs=np.where(a>40);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
    cx,cy=(x0+x1)/2,(y0+y1)/2;w=(x1-x0)*1.18;h=(y1-y0)*1.25;ar=4/3
    if w/h<ar:w=h*ar
    else:h=w/ar
    box=(int(cx-w/2),int(cy-h/2),int(cx+w/2),int(cy+h/2))
    c=Image.new('RGBA',(int(box[2]-box[0]),int(box[3]-box[1])),(0,0,0,0));c.paste(im.crop((max(0,box[0]),max(0,box[1]),min(im.width,box[2]),min(im.height,box[3]))),(max(0,-box[0]),max(0,-box[1])))
    big=c.resize((2000,1500),Image.LANCZOS);big.save(PUB+name+'.webp',quality=88,method=5)
    big.resize((1200,900),Image.LANCZOS).save(PUB+name+'-1200.webp',quality=80,method=6)
    frac=(x1-x0)/c.width;iw=round(target_vw/frac,1);print(name,'obj frac',round(frac,3),'iw',iw);return iw
if __name__=='__main__':
    print(place(sys.argv[1],sys.argv[2],float(sys.argv[3])))
