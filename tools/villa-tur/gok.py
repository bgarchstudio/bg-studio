import numpy as np, cv2
YAZI_RENK=np.array([244,236,226],np.float32)  # eski sahnedeki krem (.955,.925,.885)
def gok_maskesi(rgb):
    """Gokyuzu = her sutunda, yukaridan inerken ilk nesne kenarina kadar olan bolge.
    Nesne: keskin kenar (bina, agac, kemer) ya da cok koyu siluet. Bulutlar yumusak oldugu icin kenar sayilmaz."""
    h,w,_=rgb.shape
    g=cv2.cvtColor(rgb,cv2.COLOR_RGB2GRAY)
    e=cv2.Canny(cv2.GaussianBlur(g,(0,0),1.4),35,90)
    n,lab,st,_=cv2.connectedComponentsWithStats((e>0).astype(np.uint8),8)
    buyuk=st[:,cv2.CC_STAT_AREA]>=40; buyuk[0]=False
    nesne=buyuk[lab]|(g<38)
    hsv=cv2.cvtColor(rgb,cv2.COLOR_RGB2HSV); Hh,Sa,V=hsv[...,0],hsv[...,1],hsv[...,2]
    sicak=((Hh<30)|(Hh>172))&(Sa>70)&(V>45)          # ahsap, tas, yanan pencere: gokte yok
    nesne=nesne|sicak|(V>235)
    nesne=cv2.morphologyEx(nesne.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
    nesne=cv2.dilate(nesne,np.ones((7,7),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats((1-nesne).astype(np.uint8),4)
    ust=set(np.unique(lab[0:2,:]))-{0}
    keep=np.zeros(n,bool)
    for i in ust:
        if st[i,cv2.CC_STAT_AREA]>w*h*0.004: keep[i]=True
    m=keep[lab].astype(np.uint8)
    m=cv2.dilate(m,np.ones((5,5),np.uint8))&(1-cv2.dilate(nesne,np.ones((1,1),np.uint8))|cv2.erode(1-nesne,np.ones((1,1),np.uint8)))
    m=cv2.dilate(keep[lab].astype(np.uint8),np.ones((5,5),np.uint8)).astype(np.float32)
    return cv2.GaussianBlur(m,(0,0),1.1)
def yazi_katmani(png,w,h,gen=0.66,alt=0.40,kacis=(0.5,0.72),derin=0.075,adim=48):
    """3B kabartma yazi: on yuz krem, derinlik ufuktaki kacis noktasina dogru (yazi goz hizasinin ustunde, alt yuzler gorunur)."""
    from PIL import Image
    a=np.asarray(Image.open(png))[...,3].astype(np.float32)/255
    tw=int(w*gen); th=int(a.shape[0]*tw/a.shape[1])
    a=cv2.resize(a,(tw,th),interpolation=cv2.INTER_AREA)
    yuz=np.zeros((h,w),np.float32); x0=(w-tw)//2; y1=int(h*alt); y0=y1-th
    yuz[y0:y1,x0:x0+tw]=a
    vx,vy=kacis[0]*w,kacis[1]*h
    renk=np.zeros((h,w,3),np.float32); alfa=np.zeros((h,w),np.float32)
    for i in range(adim,0,-1):            # arkadan one: derinlik katmanlari
        t=i/adim; k=1-derin*t
        M=np.float32([[k,0,vx*(1-k)],[0,k,vy*(1-k)]])
        L=cv2.warpAffine(yuz,M,(w,h),flags=cv2.INTER_LINEAR)
        c=np.array([176,150,124],np.float32)*(1-t)+np.array([62,52,50],np.float32)*t   # tas tonu, derine gittikce koyulasir
        renk=renk*(1-L[...,None])+c*L[...,None]; alfa=np.maximum(alfa,L)
    # on yuz: ustten gelen aksam isigi, alt kenarda hafif koyulasma, ince kenar cizgisi
    yy=(np.arange(h,dtype=np.float32)[:,None]-y0)/max(1,th); g=np.clip(yy,0,1)[...,None]
    on=np.array([250,245,236],np.float32)*(1-g)+np.array([228,216,200],np.float32)*g
    kenar=np.clip(yuz-cv2.erode(yuz,np.ones((3,3),np.uint8)),0,1)[...,None]
    on=on*(1-kenar*0.35)
    renk=renk*(1-yuz[...,None])+on*yuz[...,None]; alfa=np.maximum(alfa,yuz)
    return renk,alfa
def ss(a,b,x):
    t=min(1,max(0,(x-a)/(b-a))); return t*t*(3-2*t)
def opaklik(i):  # acilista ve sondaki dis cephede
    return max(1-ss(34,50,i), ss(236,256,i))
def bindir(rgb,L,o):
    if o<=0.001: return rgb
    renk,alfa=L
    k=(alfa*gok_maskesi(rgb)*o)[...,None]
    return (rgb.astype(np.float32)*(1-k)+renk*k).round().clip(0,255).astype(np.uint8)
