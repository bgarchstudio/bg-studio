"""Yapay zeka ile buyutulmus kareler: renk/isik orijinalden, ince ayrinti AI'dan; sonra 3B yazi; sonra 2560x1440 kodlama."""
import sys,os,subprocess,cv2,numpy as np
sys.path.insert(0,sys.argv[1]); import gok
kaynak,buyuk,png,out,crf=sys.argv[2],sys.argv[3],sys.argv[4],sys.argv[5],sys.argv[6]; W,H=2560,1440
def renk_duzelt(ai,orj,s=2.5):
    return np.clip(cv2.GaussianBlur(orj,(0,0),s)+(ai-cv2.GaussianBlur(ai,(0,0),s)),0,255)
w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-an','-c:v','libx264','-preset','slow','-crf',crf,'-g','1','-keyint_min','1','-sc_threshold','0','-bf','0','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
L=gok.yazi_katmani(png,W,H); ad=sorted(os.listdir(buyuk))
for i,f in enumerate(ad):
    orj=cv2.cvtColor(cv2.imread(os.path.join(kaynak,f)),cv2.COLOR_BGR2RGB)
    orj=cv2.resize(orj,(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    ai=cv2.cvtColor(cv2.imread(os.path.join(buyuk,f)),cv2.COLOR_BGR2RGB).astype(np.float32)
    k=renk_duzelt(ai,orj).astype(np.uint8)
    w.stdin.write(gok.bindir(k,L,gok.opaklik(i)).tobytes())
w.stdin.close(); w.wait(); print('kare',len(ad))
