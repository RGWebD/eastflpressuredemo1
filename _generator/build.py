import os, shutil, json, re
from core import *
import pages_home, pages_inner, pages_areas
from PIL import Image
import cairosvg, io
REPO='eastflpressuredemo1-preview' if PREVIEW else 'eastflpressuredemo1'
def build():
    PAGES.clear()
    if os.path.exists(OUT):
        for n in os.listdir(OUT):
            p=os.path.join(OUT,n); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    os.makedirs(OUT+'/assets',exist_ok=True)
    pages_home.home(); pages_inner.build_pages(); pages_areas.build_area_pages()
    for p in PAGES:
        h=render(p)
        if p['path']=='404.html':
            h=re.sub(r'(href|src)="(?!https?:|#|mailto:|tel:|sms:|data:|/)',r'\1="/'+REPO+'/',h)
            h=re.sub(r'srcset="([^"]+)"',lambda m:'srcset="'+', '.join('/'+REPO+'/'+s.strip() for s in m.group(1).split(','))+'"',h)
            h=h.replace('<link rel="canonical" href="'+BASE+'404.html">','')
        fp=os.path.join(OUT,p['path']); os.makedirs(os.path.dirname(fp),exist_ok=True); open(fp,'w').write(h)
    shutil.copytree(os.path.join(D,'assets','img'),OUT+'/assets/img'); shutil.copytree(os.path.join(D,'assets','brand'),OUT+'/assets/brand')
    for f in ('styles.css','script.js'): shutil.copy(os.path.join(D,'src',f),OUT+'/assets/'+f)
    # og image
    og=Image.open(os.path.join(D,'assets','og-base.jpg')).convert('RGBA')
    shade=Image.new('RGBA',og.size,(7,18,51,0)); 
    import numpy as np
    a=np.zeros((630,1200),np.uint8); a[:]=np.clip(np.linspace(215,40,1200),0,255).astype(np.uint8)[None,:]
    shade.putalpha(Image.fromarray(a)); og=Image.alpha_composite(og,shade)
    lg=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=open(os.path.join(D,'assets','brand','logo-stack-dark.svg')).read().encode(),output_width=470))).convert('RGBA')
    og.alpha_composite(lg,(60,(630-lg.height)//2)); og.convert('RGB').save(OUT+'/assets/og.jpg',quality=86)
    # sitemap, robots, llms
    urls=[p['path'] for p in PAGES if p['path']!='404.html']
    sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{"" if u=="index.html" else u}</loc><lastmod>{TODAY}</lastmod></url>' for u in urls)+'</urlset>\n'
    open(OUT+'/sitemap.xml','w').write(sm)
    open(OUT+'/robots.txt','w').write('User-agent: *\nDisallow: /\n' if PREVIEW else f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
    L=[f'# {NAME}','',f'> Pressure washing and soft washing company based in Jacksonville, Florida. Rated {RATING} from {RCOUNT} Google reviews.','',
       f'"{OWNER_QUOTE}"','','## Contact',f'- Phone: {PHONE}',f'- Email: {EMAIL}','- Based in: Jacksonville, FL (service-area business, no storefront)','- Scheduling: call or email for an estimate',f'- Facebook: {FB}',f'- Google Maps: {MAPS}','',
       '## Service areas','East Florida Pressure Washing is based in Jacksonville, FL and serves Jacksonville and nearby in five areas. Each area has its own page:']+[f'- [{ap["name"]}]({BASE}areas/{ap["slug"]}.html): '+', '.join(p['name'] for p in ap['places']) for ap in AREA_PAGES]+['- Jacksonville: home page, the whole metro',f'- All areas: {BASE}areas.html','','Service-area FAQ:']+[f'- Q: {q} A: {a}' for q,a in HUB_FAQS[:3]]+['','## Services']+[f'- {s}' for s in SERVICES]+['','## Pages']
    for p in PAGES:
        if p['path']=='404.html': continue
        L.append(f'- [{p["title"]}]({BASE}{"" if p["path"]=="index.html" else p["path"]}): {p["desc"]}')
    L+=['','## Service groups']
    for g in GROUPS:
        L+=[f'### {g["name"]}',g['lead']]+[f'- {a}: {b}' for a,b in g['items']]+['']
    L+=['## Selected Google reviews (5 stars, verbatim)']+[f'- {n}: "{t}"' for n,_,t,_ in REVIEWS[:8]]
    L+=['','Design preview by RGWebD (https://rgwebd.com/).']
    open(OUT+'/llms.txt','w').write('\n'.join(L)+'\n')
    open(OUT+'/.nojekyll','w').write('')
    # checks
    bad=[]
    for root,_,fs in os.walk(OUT):
        for f in fs:
            if not f.endswith('.html'): continue
            t=open(os.path.join(root,f)).read()
            vis=re.sub(r'<script.*?</script>','',t,flags=re.S)
            for pat in ('per their','from their site','their website','according to','please confirm','as published','eastfloridapressurewashing.us','(850)','850-919','licensed','insured','Nextdoor','{PHONE}','{ADDR}'):
                if pat.lower() in vis.lower(): bad.append((f,pat))
            if re.search(r'\{[A-Z_]+\}',vis): bad.append((f,'placeholder'))
            if PREVIEW and 'name="robots" content="noindex,nofollow"' not in t: bad.append((f,'preview page missing noindex'))
            if not PREVIEW and 'noindex' in t and f!='404.html': bad.append((f,'live build contains noindex'))
            if '-preview' in ''.join(re.findall(r'rel="canonical" href="[^"]+"|application/ld\+json">[^<]+|og:url" content="[^"]+"',t)) : bad.append((f,'preview URL leaked into canonical/ld'))
            if 'guarantee' in vis.lower(): bad.append((f,'guarantee'))
            ids=re.findall(r'\sid="([^"]+)"',t); d=[i for i in set(ids) if ids.count(i)>1]
            if d: bad.append((f,'dup ids '+','.join(d)))
            # local link check
            for u in re.findall(r'(?:href|src)="([^"#?]+)',t):
                if u.startswith(('http','mailto','tel','sms','data','/eastfl')): continue
                if not os.path.exists(os.path.normpath(os.path.join(root,u))): bad.append((f,'missing '+u))
    alltext=' '.join(open(os.path.join(r,f)).read() for r,_,fs in os.walk(OUT) for f in fs if f.endswith('.html'))
    for s in SERVICES:
        if s.split()[0].lower() not in alltext.lower(): bad.append(('*','service missing '+s))
    print('pages',len(PAGES)); 
    if bad: print('CHECK FAIL',bad); raise SystemExit(1)
    print('checks ok')
if __name__=='__main__': build()
