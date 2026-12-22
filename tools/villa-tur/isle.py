import sys,subprocess,numpy as np
sys.path.insert(0,sys.argv[1]); import gok
src,png,out=sys.argv[2],sys.argv[3],sys.argv[4]; W,H=1920,1080
r=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-an','-c:v','libx264','-preset','slow','-crf','20','-g','1','-keyint_min','1','-sc_threshold','0','-bf','0','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
L=gok.yazi_katmani(png,W,H); i=0
while True:
    b=r.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    f=np.frombuffer(b,np.uint8).reshape(H,W,3)
    w.stdin.write(gok.bindir(f,L,gok.opaklik(i)).tobytes()); i+=1
w.stdin.close(); w.wait(); r.wait(); print('frames',i)
