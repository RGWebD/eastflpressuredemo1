"""Split stacked before/after collages and align the after shot onto the before shot (ORB + RANSAC homography)."""
import cv2, numpy as np, os, json
SRC='/workspace/lead13/img/google'; OUT='/workspace/lead13/work/aligned'; os.makedirs(OUT,exist_ok=True)
# key: (split row fraction override or None, before_is_top)
PAIRS={'g03':(None,True),'g04':(None,True),'g06':((0.43,0.58),True),'g09':(None,True),'g10':(None,True),'g12':(None,True),
'g15':(None,True),'g19':(None,False),'g22':(None,True),'g25':(None,True),'g26':(None,True),'g28':(None,True),'g30':(None,True)}
def trim(a):
    # trim white/near-uniform border rows/cols
    g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)
    rows=np.where((g.std(1)>6)|(g.mean(1)<235))[0]; cols=np.where((g.std(0)>6)|(g.mean(0)<235))[0]
    return a[rows[0]:rows[-1]+1, cols[0]:cols[-1]+1]
res={}
for k,(sp,bt) in PAIRS.items():
    im=cv2.imread(f'{SRC}/{k}.jpg'); h,w=im.shape[:2]
    if sp: top=im[:int(h*sp[0])]; bot=im[int(h*sp[1]):]
    else: top=im[:h//2]; bot=im[h//2:]
    top=trim(top[2:-2]); bot=trim(bot[2:-2])
    b,a=(top,bot) if bt else (bot,top)
    ga=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); gb=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY)
    orb=cv2.SIFT_create(4000)
    ka,da=orb.detectAndCompute(ga,None); kb,db=orb.detectAndCompute(gb,None)
    m=cv2.BFMatcher().knnMatch(da,db,k=2)
    good=[x for x,y in m if x.distance<0.72*y.distance]
    H=None; inl=0
    if len(good)>12:
        pa=np.float32([ka[x.queryIdx].pt for x in good]); pb=np.float32([kb[x.trainIdx].pt for x in good])
        H,mask=cv2.findHomography(pa,pb,cv2.RANSAC,4.0); inl=int(mask.sum()) if mask is not None else 0
    bh,bw=b.shape[:2]
    if H is not None and inl>=25:
        wa=cv2.warpPerspective(a,H,(bw,bh)); valid=cv2.warpPerspective(np.full(a.shape[:2],255,np.uint8),H,(bw,bh))
        # largest axis-aligned rect inside valid: shrink box until fully valid
        x0,y0,x1,y1=0,0,bw,bh
        for _ in range(400):
            sub=valid[y0:y1,x0:x1]
            if sub.min()==255: break
            l=(sub[:,0]<255).mean();r=(sub[:,-1]<255).mean();t=(sub[0]<255).mean();bo=(sub[-1]<255).mean()
            mx=max(l,r,t,bo); s=max(2,int(0.004*max(bw,bh)))
            if mx==l:x0+=s
            elif mx==r:x1-=s
            elif mx==t:y0+=s
            else:y1-=s
        b2=b[y0:y1,x0:x1]; a2=wa[y0:y1,x0:x1]; ok=True
    else:
        b2=b; a2=cv2.resize(a,(bw,bh)) ; ok=False
    cv2.imwrite(f'{OUT}/{k}_b.jpg',b2,[cv2.IMWRITE_JPEG_QUALITY,93]); cv2.imwrite(f'{OUT}/{k}_a.jpg',a2,[cv2.IMWRITE_JPEG_QUALITY,93])
    res[k]=dict(aligned=ok,inliers=inl,size=b2.shape[1::-1])
    print(k,res[k])
json.dump(res,open(f'{OUT}/pairs.json','w'))
