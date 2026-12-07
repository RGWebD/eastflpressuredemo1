"""Export curated photos to WebP (800 + 1600) and write photos.json. Run after pairs.py."""
from PIL import Image, ImageOps
import os, json
G='/workspace/lead13/img/google'; AL='/workspace/lead13/work/aligned'
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'assets','img'); os.makedirs(OUT,exist_ok=True)
SINGLES=['g02','g05','g07','g08','g11','g13','g14','g16','g17','g18','g20','g21','g23','g24','g27','g29']
PAIRS=['g03','g04','g09','g15','g19','g22','g25','g26','g28','g30','g10','g12']
CROPS={'g24':(0,0.08,1,0.86),'g11':(0,0,1,1)}
meta={}
def exp(key,im):
    im=ImageOps.exif_transpose(im).convert('RGB'); w,h=im.size
    for t in (800,1600):
        if t==1600 and w<1000: continue
        c=im if w<=t else im.resize((t,round(h*t/w)),Image.LANCZOS)
        c.save(f'{OUT}/{key}-{t}.webp','WEBP',quality=72,method=4)
    meta[key]=dict(w=w,h=h,big=w>=1000)
for k in SINGLES:
    im=Image.open(f'{G}/{k}.jpg')
    if k in CROPS:
        a,b,c,d=CROPS[k]; W,H=im.size; im=im.crop((int(a*W),int(b*H),int(c*W),int(d*H)))
    exp(k,im)
for k in PAIRS:
    exp(k+'b',Image.open(f'{AL}/{k}_b.jpg')); exp(k+'a',Image.open(f'{AL}/{k}_a.jpg'))
# OG image: hero + emblem
og=Image.open(f'{G}/g11.jpg').convert('RGB'); og=ImageOps.fit(og,(1200,630),centering=(.5,.4))
json.dump(meta,open(os.path.join(os.path.dirname(OUT),'..','photos.json'),'w'),indent=0)
og.save(os.path.join(os.path.dirname(OUT),'og-base.jpg'),quality=88)
print(len(meta),'images')
