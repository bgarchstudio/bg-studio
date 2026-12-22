"""Real-ESRGAN x4plus ile kareleri buyutur, 2560x1440'a indirir (karolar halinde, fp16)."""
import sys,os,time,torch,numpy as np
from PIL import Image
from spandrel import ModelLoader
model_yolu,giris,cikis=sys.argv[1],sys.argv[2],sys.argv[3]; W,H=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (2560,1440)
m=ModelLoader().load_from_file(model_yolu).model.cuda().half().eval()
K,O=512,24
def buyut(x):
    _,_,h,w=x.shape; s=4; out=torch.zeros((1,3,h*s,w*s),device='cuda',dtype=torch.float16)
    for y0 in range(0,h,K):
        for x0 in range(0,w,K):
            ya,yb=max(0,y0-O),min(h,y0+K+O); xa,xb=max(0,x0-O),min(w,x0+K+O)
            r=m(x[:,:,ya:yb,xa:xb])
            ry0=(y0-ya)*s; rx0=(x0-xa)*s; hh=min(K,h-y0)*s; ww=min(K,w-x0)*s
            out[:,:,y0*s:y0*s+hh,x0*s:x0*s+ww]=r[:,:,ry0:ry0+hh,rx0:rx0+ww]
    return out
ad=sorted(f for f in os.listdir(giris) if f.endswith('.png')); t0=time.time()
with torch.inference_mode():
    for i,f in enumerate(ad):
        o=os.path.join(cikis,f)
        if os.path.exists(o): continue
        a=np.asarray(Image.open(os.path.join(giris,f)).convert('RGB'),np.float32)/255
        x=torch.from_numpy(a).permute(2,0,1)[None].cuda().half()
        y=buyut(x).clamp(0,1)
        y=torch.nn.functional.interpolate(y.float(),size=(H,W),mode='bicubic',antialias=True,align_corners=False).clamp(0,1)
        Image.fromarray((y[0].permute(1,2,0).cpu().numpy()*255+.5).astype(np.uint8)).save(o,compress_level=1)
        if i%24==0: print(i,f'{time.time()-t0:.0f}s',flush=True)
print('bitti',len(ad),f'{time.time()-t0:.0f}s')
