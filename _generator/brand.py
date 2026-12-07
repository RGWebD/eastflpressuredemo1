"""East Florida Pressure Washing - logo system (rebuilt from their trailer/shirt mark: lime Florida + white type on royal blue)."""
import json, math, os, io
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import cairosvg
D=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(D,'assets','brand'); os.makedirs(OUT,exist_ok=True)
BLUE='#1d3fd6'; NAVY='#0a1a4a'; INK='#071233'; LIME='#8ee03a'; FOAM='#f3f8ff'
_fc={}
def font(w):
    if w not in _fc:
        f=TTFont(os.path.join(D,'fonts','Unbounded.ttf')); _fc[w]=instancer.instantiateVariableFont(f,{'wght':w})
    return _fc[w]
def text_path(txt,w,size,x=0,y=0,track=0,width=None):
    f=font(w); gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f['head'].unitsPerEm; s=size/upm
    hm=f['hmtx']; names=[cmap[ord(c)] for c in txt]
    nat=sum(hm[n][0] for n in names)*s+track*(len(names)-1)
    if width: track=track+(width-nat)/max(1,len(names)-1); nat=width
    pen=SVGPathPen(gs); cx=x
    for n in names:
        tp=TransformPen(pen,(s,0,0,-s,cx,y)); gs[n].draw(tp); cx+=hm[n][0]*s+track
    return pen.getCommands(), nat
def florida():
    d=json.load(open('/tmp/us-states.json'))
    g=[f for f in d['features'] if f['properties']['name']=='Florida'][0]['geometry']['coordinates'][0]
    lat0=28.5; pts=[(lo*math.cos(math.radians(lat0)),-la) for lo,la in g]
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; mnx,mny=min(xs),min(ys); W=max(xs)-mnx; H=max(ys)-mny
    return [((x-mnx)/W,(y-mny)/H) for x,y in pts], W/H
FL,FL_R=florida()
def fl_path(x,y,w):
    h=w/FL_R
    p=[(x+a*w,y+b*h) for a,b in FL]
    # smooth with quadratic midpoints
    s=f'M{(p[0][0]+p[1][0])/2:.1f},{(p[0][1]+p[1][1])/2:.1f}'
    for i in range(1,len(p)):
        a=p[i]; b=p[(i+1)%len(p)]
        s+=f'Q{a[0]:.1f},{a[1]:.1f} {(a[0]+b[0])/2:.1f},{(a[1]+b[1])/2:.1f}'
    return s+'Z', h
def emblem(fill=LIME, stripe=None, x=0, y=0, w=200, uid='e'):
    """Lime Florida silhouette with two pressure-washed 'clean stripes' cut diagonally through it."""
    d,h=fl_path(x,y,w)
    # stripes: diagonal bands cut out (knockout) via clipPath of everything except bands -> use mask-free approach: draw FL then draw bands in stripe colour clipped to FL
    cid=f'flc-{uid}'
    bands=''
    if stripe:
        # two clean 'wand passes' across the peninsula, rising left->right
        for cx,cy in ((0.80,0.50),(0.84,0.64)):
            bands+=f'<rect x="{x+cx*w-0.4*w:.1f}" y="{y+cy*h-0.018*w:.1f}" width="{0.8*w:.1f}" height="{0.036*w:.1f}" fill="{stripe}" transform="rotate(-28 {x+cx*w:.1f} {y+cy*h:.1f})"/>'
    return f'<clipPath id="{cid}"><path d="{d}"/></clipPath><path d="{d}" fill="{fill}"/><g clip-path="url(#{cid})">{bands}</g>', h
def lockup_h(dark=True, mono=None, uid='h'):
    tc=FOAM if dark else NAVY; fc=mono or LIME; st=(INK if dark else '#ffffff') if not mono else (INK if dark else '#fff')
    em,eh=emblem(fc, st, 0, 0, 150, uid)
    t1,w1=text_path('EAST FLORIDA',800,64,178,72)
    t2,w2=text_path('PRESSURE WASHING',500,27.5,180,122,width=w1-2)
    W=180+w1+6; H=max(eh,140)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -4 {W:.0f} {H+8:.0f}"><title>East Florida Pressure Washing</title>{em}<path d="{t1}" fill="{mono or tc}"/><path d="{t2}" fill="{mono or (LIME if dark else BLUE)}"/></svg>', W/(H+8)
def lockup_stack(dark=True, uid='s'):
    tc=FOAM if dark else NAVY
    em,eh=emblem(LIME, INK if dark else '#fff', 115, 0, 230, uid)
    t1,w1=text_path('EAST FLORIDA',800,52,0,0)
    W=w1; x0=0
    t1,_=text_path('EAST FLORIDA',800,52,0,eh+70)
    t2,_=text_path('PRESSURE WASHING',500,22.4,0,eh+112,width=w1)
    em,eh=emblem(LIME, INK if dark else '#fff', (W-230)/2, 0, 230, uid)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-6 -6 {W+12:.0f} {eh+130:.0f}"><title>East Florida Pressure Washing</title>{em}<path d="{t1}" fill="{tc}"/><path d="{t2}" fill="{LIME if dark else BLUE}"/></svg>'
def emblem_svg(bg=None, uid='m', pad=0.0):
    em,eh=emblem(LIME, INK if not bg else bg, 0, 0, 200, uid)
    s=max(200,eh); vb=f'{-pad*s:.0f} {-(s-eh)/2-pad*s:.0f} {s*(1+2*pad):.0f} {s*(1+2*pad):.0f}'
    b=f'<rect x="{-pad*s:.0f}" y="{-(s-eh)/2-pad*s:.0f}" width="{s*(1+2*pad):.0f}" height="{s*(1+2*pad):.0f}" rx="{s*0.24:.0f}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{b}{em}</svg>'
def fav_svg():
    # favicon: blue rounded tile, bolder FL silhouette, single clean stripe
    d,h=fl_path(14,0,172); off=(200-h)/2
    d,h=fl_path(14,off,172)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><rect width="200" height="200" rx="44" fill="{BLUE}"/><clipPath id="fc"><path d="{d}"/></clipPath><path d="{d}" fill="{LIME}" stroke="{LIME}" stroke-width="7" stroke-linejoin="round"/><g clip-path="url(#fc)"><rect x="80" y="{off+0.56*h-8:.1f}" width="160" height="16" fill="{BLUE}" transform="rotate(-28 160 {off+0.56*h:.1f})"/></g></svg>'
def build():
    files={}
    files['logo-h-dark.svg'],R=lockup_h(True,uid='hd')
    files['logo-h-light.svg'],_=lockup_h(False,uid='hl')
    files['logo-h-white.svg'],_=lockup_h(True,mono='#ffffff',uid='hw')
    files['logo-h-navy.svg'],_=lockup_h(False,mono=NAVY,uid='hn')
    files['logo-stack-dark.svg']=lockup_stack(True,'sd'); files['logo-stack-light.svg']=lockup_stack(False,'sl')
    files['emblem.svg']=emblem_svg(None,'em'); files['emblem-tile.svg']=emblem_svg(BLUE,'et',0.12)
    files['favicon.svg']=fav_svg()
    for k,v in files.items(): open(os.path.join(OUT,k),'w').write(v)
    for s in (16,32,48,180,192,512):
        cairosvg.svg2png(bytestring=files['favicon.svg'].encode(),write_to=os.path.join(OUT,f'fav-{s}.png'),output_width=s,output_height=s)
    from PIL import Image
    Image.open(os.path.join(OUT,'fav-48.png')).save(os.path.join(OUT,'favicon.ico'),sizes=[(16,16),(32,32),(48,48)])
    for k in ('logo-h-dark','logo-h-light','logo-stack-dark','emblem'):
        cairosvg.svg2png(bytestring=files[k+'.svg'].encode(),write_to=os.path.join(OUT,k+'.png'),output_width=900 if 'logo' in k else 400)
    return files
if __name__=='__main__': build(); print('ok')
