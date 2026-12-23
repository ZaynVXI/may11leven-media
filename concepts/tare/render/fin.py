import sys
from PIL import Image,ImageFilter
import numpy as np
def fin(src,dst,grow=60,gain=3.0):
    im=Image.open(src).convert('RGBA');a=np.array(im).astype(float)
    solid=(a[:,:,3]>235)|((a[:,:,:3].max(axis=2)>14)&(a[:,:,3]>30))   # real object: opaque, or coloured (glass, highlights)
    near=np.array(Image.fromarray((solid*255).astype('uint8')).filter(ImageFilter.GaussianBlur(grow))).astype(float)/255
    m=np.clip(near*gain,0,1);m=m*m*(3-2*m)
    shadow=(~solid)&(a[:,:,3]>0)
    a[:,:,3]=np.where(shadow,a[:,:,3]*m,a[:,:,3])
    Image.fromarray(a.astype('uint8'),'RGBA').save(dst)
    bg=Image.new('RGBA',im.size,(236,234,228,255));bg.alpha_composite(Image.open(dst));bg.convert('RGB').resize((1000,750)).save(dst.replace('.png','_prev.jpg'),quality=90)
if __name__=='__main__':fin(sys.argv[1],sys.argv[2])
