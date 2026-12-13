import cv2, numpy as np, glob, os, sys
src, dst = sys.argv[1], sys.argv[2]
def hx(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in (4,2,0)],float)  # BGR
sombra, medio, luz = hx('#0f2733'), hx('#2e6f8e'), hx('#eef3f5')
t=np.arange(256)/255.0
lut=np.zeros((256,1,3),np.uint8)
for i,x in enumerate(t):
    c = sombra+(medio-sombra)*(x/0.5) if x<0.5 else medio+(luz-medio)*((x-0.5)/0.5)
    lut[i,0]=np.clip(c,0,255)
clahe=cv2.createCLAHE(clipLimit=2.0,tileGridSize=(4,4))
for p in sorted(glob.glob(os.path.join(src,'*.jpg'))):
    g=cv2.cvtColor(cv2.imread(p),cv2.COLOR_BGR2GRAY)
    g=clahe.apply(g)
    lo,hi=np.percentile(g,(1,99)); g=np.clip((g-lo)*255/(hi-lo),0,255).astype(np.uint8)
    # igualar brillo medio
    m=g.mean(); gamma=np.log(0.52)/np.log(max(m,1)/255)
    g=cv2.LUT(g,np.array([((i/255)**gamma)*255 for i in range(256)],np.uint8))
    out=cv2.LUT(cv2.merge([g,g,g]),lut)
    cv2.imwrite(os.path.join(dst,os.path.basename(p)),out,[cv2.IMWRITE_JPEG_QUALITY,88])
    print(os.path.basename(p), round(m))
