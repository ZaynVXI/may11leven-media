import onnxruntime as ort, numpy as np, cv2, sys, glob, os
s=ort.InferenceSession('/home/claude/depth/model.onnx',providers=['CPUExecutionProvider'])
for f in sorted(glob.glob('a/b*.png')):
    o=f.replace('.png','_d.npy')
    if os.path.exists(o): continue
    im=cv2.imread(f); h,w=im.shape[:2]
    x=cv2.resize(im,(518,518))[:,:,::-1].astype(np.float32)/255
    x=((x-[0.485,0.456,0.406])/[0.229,0.224,0.225]).transpose(2,0,1)[None].astype(np.float32)
    d=s.run(None,{'pixel_values':x})[0][0]; d=cv2.resize(d,(w,h)); d=(d-d.min())/(d.max()-d.min()+1e-6)
    np.save(o,d.astype(np.float32)); print(f)
