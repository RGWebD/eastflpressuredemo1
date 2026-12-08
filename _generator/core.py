import os, json, re, html, datetime
from data import *
from areas_data import AREA_PAGES, LDNAMES, COUNTY, HOME_FAQS, HUB_FAQS
D=os.path.dirname(os.path.abspath(__file__))
# EFPW_PREVIEW=1 builds the unapproved preview: noindex on every page, output in site-preview/ (URLs inside still point at the real domain)
PREVIEW=os.environ.get('EFPW_PREVIEW')=='1'
OUT=os.path.join(D,'site-preview' if PREVIEW else 'site')
PLACES=[(pl['name'],ap['slug'],pl['id']) for ap in AREA_PAGES for pl in ap['places']]
META=json.load(open(os.path.join(D,'photos.json')))
E=html.escape; TODAY=datetime.date.today().isoformat()
PAGES=[]  # (path, title, desc, body, extra_ld, crumbs)
def cap(k):
    b=k[:3]; s=k[3:]
    c=PH.get(k) or PH.get(b,'')
    if s=='b': c+=', before cleaning'
    if s=='a': c+=', after cleaning'
    return c
def img(k,cls='',sizes='(max-width:800px) 100vw, 50vw',eager=False,alt=None,extra=''):
    m=META[k]; a=alt if alt is not None else cap(k)
    w8=min(800,m['w']); h8=round(m['h']*w8/m['w'])
    ss=f'assets/img/{k}-800.webp {w8}w'
    if m['big'] and m['w']>800: ss+=f', assets/img/{k}-1600.webp {min(1600,m["w"])}w'
    ld='fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img class="{cls}" src="assets/img/{k}-800.webp" srcset="{ss}" sizes="{sizes}" width="{w8}" height="{h8}" alt="{E(a)}" {ld} {extra}>'
def svgfile(n): return open(os.path.join(D,'assets','brand',n)).read()
def inline_logo(n,cls,uid):
    s=svgfile(n); s=s.replace('<svg ',f'<svg class="{cls}" role="img" aria-label="{NAME}" ',1)
    return re.sub(r'(clip-path="url\(#|id=")flc-',lambda m:m.group(1)+f'flc{uid}-',s)
I={
 'phone':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.2 15.2 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z" fill="currentColor"/></svg>',
 'mail':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18v14H3z" fill="none" stroke="currentColor" stroke-width="2"/><path d="m3 6 9 7 9-7" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
 'fb':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 8h3V4h-3a4 4 0 0 0-4 4v2H8v4h2v8h4v-8h3l1-4h-4V8z" fill="currentColor"/></svg>',
 'pin':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z" fill="currentColor"/></svg>',
 'arrow':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h13m-5-6 6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 'star':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 2 3 6.9 7.5.6-5.7 4.9 1.8 7.4L12 17.8 5.4 21.8l1.8-7.4L1.5 9.5 9 8.9z" fill="currentColor"/></svg>',
 'house':'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M5 23 24 7l19 16" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M10 21v20h28V21" fill="none" stroke="currentColor" stroke-width="3.4"/><path d="M20 41V30h8v11" fill="currentColor" opacity=".55"/><path d="M33 5c0 3-3 4-3 6.5a3 3 0 0 0 6 0C36 9 33 8 33 5z" fill="currentColor"/></svg>',
 'drive':'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M17 6 8 42M31 6l9 36" stroke="currentColor" stroke-width="3.4" stroke-linecap="round"/><path d="M15.5 14h17M13.5 24h21M11 34h26" stroke="currentColor" stroke-width="2.4" opacity=".55"/><path d="M22 6h4v36h-4z" fill="currentColor"/></svg>',
 'fence':'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M8 14l4-5 4 5v28H8zM20 14l4-5 4 5v28h-8zM32 14l4-5 4 5v28h-8z" fill="currentColor" opacity=".9"/><path d="M4 21h40M4 33h40" stroke="currentColor" stroke-width="3"/></svg>',
 'gutter':'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M4 14h40v7H4z" fill="currentColor"/><path d="M36 21v20" stroke="currentColor" stroke-width="4"/><rect x="8" y="26" width="20" height="16" rx="1.5" fill="none" stroke="currentColor" stroke-width="3"/><path d="M18 26v16M8 34h20" stroke="currentColor" stroke-width="2.4"/></svg>',
 'building':'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M8 42V14l16-8 16 8v28z" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linejoin="round"/><path d="M16 22h5m6 0h5M16 30h5m6 0h5M20 42v-7h8v7" stroke="currentColor" stroke-width="3.2" stroke-linecap="round"/></svg>',
 'leaf':'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M10 38C8 20 20 8 40 8c0 20-12 32-30 30z" fill="currentColor" opacity=".9"/><path d="M10 38 30 18" stroke="#071233" stroke-width="3" stroke-linecap="round"/></svg>',
 'clock':'<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="17" fill="none" stroke="currentColor" stroke-width="3.6"/><path d="M24 14v11l7 5" fill="none" stroke="currentColor" stroke-width="3.6" stroke-linecap="round"/></svg>',
 'chat':'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M6 10h36v22H20l-9 8v-8H6z" fill="currentColor" opacity=".9"/><path d="M14 19h20M14 25h13" stroke="#071233" stroke-width="3" stroke-linecap="round"/></svg>',
 'eye':'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M3 24s8-13 21-13 21 13 21 13-8 13-21 13S3 24 3 24z" fill="none" stroke="currentColor" stroke-width="3.4"/><circle cx="24" cy="24" r="6.5" fill="currentColor"/></svg>',
}
NAV=[('index.html','Home'),('services.html','Services'),('results.html','Before & After'),('reviews.html','Reviews'),('about.html','About'),('areas.html','Service Areas'),('contact.html','Contact')]
def stars(n=5): return '<span class="stars" aria-label="5 out of 5 stars">'+I['star']*n+'</span>'
def btn_call(cls=''): return f'<a class="btn call {cls}" href="tel:{TEL}">{I["phone"]}<span>{PHONE}</span></a>'
def btn_est(cls='',label='Free estimate'): return f'<a class="btn est {cls}" href="contact.html#estimate">{label}{I["arrow"]}</a>'
def header(cur):
    dd=''.join(f'<a href="services/{g["slug"]}.html"><span class="ddi">{I[g["icon"]]}</span><span><b>{E(g["name"])}</b><small>{E(g["tag"])}</small></span></a>' for g in GROUPS)
    adl=''.join(f'<a href="areas/{x["slug"]}.html"><span class="ddi">{I["pin"]}</span><span><b>{E(x["name"])}</b><small>{E(", ".join(pl["name"] for pl in x["places"]))}</small></span></a>' for x in AREA_PAGES)
    amacc=''.join(f'<a href="areas/{x["slug"]}.html">{E(x["name"])}</a>' for x in AREA_PAGES)
    items=''
    for h,t in NAV:
        a=' aria-current="page"' if h==cur else ''
        if h=='services.html':
            items+=f'<li class="has-dd"><a href="{h}"{a}>{t}</a><button class="dd-btn" aria-expanded="false" aria-label="Show service pages"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4"/></svg></button><div class="dd-panel">{dd}<a class="dd-all" href="services.html">All services {I["arrow"]}</a></div></li>'
        elif h=='areas.html':
            items+=f'<li class="has-dd"><a href="{h}"{a}>{t}</a><button class="dd-btn" aria-expanded="false" aria-label="Show service area pages"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4"/></svg></button><div class="dd-panel dd-areas"><a href="index.html"><span class="ddi">{I["pin"]}</span><span><b>Jacksonville</b><small>Home base, the whole metro</small></span></a>{adl}<a class="dd-all" href="areas.html">All service areas {I["arrow"]}</a></div></li>'
        elif h!='index.html': items+=f'<li><a href="{h}"{a}>{t}</a></li>'
    macc=''.join(f'<a href="services/{g["slug"]}.html">{E(g["name"])}</a>' for g in GROUPS)
    mob=''.join((f'<a href="{h}">{t}</a>' if h not in ('services.html','areas.html') else f'<a href="{h}">{t}</a><div class="m-sub">{macc if h=="services.html" else amacc}</div>') for h,t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="prog" aria-hidden="true"><i></i></div>
<header class="hdr" id="hdr"><div class="hdr-in">
<a class="brand" href="index.html" aria-label="{NAME} home">{inline_logo('logo-h-dark.svg','lg-h','hd')}</a>
<nav class="nav" aria-label="Main"><ul>{items}</ul></nav>
<div class="hdr-cta">{btn_call('sm')}<a class="btn est sm" href="contact.html#estimate">Free estimate</a></div>
<button class="burger" aria-expanded="false" aria-controls="mnav" aria-label="Open menu"><i></i><i></i><i></i></button>
</div></header>
<div class="mnav" id="mnav" hidden><nav aria-label="Mobile">{mob}</nav><div class="mnav-cta">{btn_call()}{btn_est()}</div></div>'''
def footer():
    gl=''.join(f'<li><a href="services/{g["slug"]}.html">{E(g["name"])}</a></li>' for g in GROUPS)
    pl=''.join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV)
    ar=', '.join(a[0] for a in AREAS)
    fa=''.join(f'<li><a href="areas/{x["slug"]}.html">{E(x["name"])}</a></li>' for x in AREA_PAGES)
    return f'''<footer class="foot"><div class="foot-stripe" aria-hidden="true"></div><div class="wrap foot-grid">
<div class="fcol fbrand">{inline_logo('logo-stack-dark.svg','lg-s','fs')}<p>{E(OWNER_QUOTE)}</p>
<div class="soc"><a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook">{I["fb"]}</a><a href="{MAPS}" target="_blank" rel="noopener" aria-label="Google Maps">{I["pin"]}</a></div></div>
<div class="fcol"><h2>Services</h2><ul>{gl}</ul></div>
<div class="fcol"><h2>Service areas</h2><ul><li><a href="areas.html">All areas</a></li><li><a href="index.html">Jacksonville</a></li>{fa}</ul></div>
<div class="fcol"><h2>Pages</h2><ul>{pl}</ul></div>
<div class="fcol"><h2>Contact</h2><ul class="fct"><li><a href="tel:{TEL}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li>Based in Jacksonville, FL. Serving Jacksonville, St. Johns, Clay and Nassau counties and nearby.</li><li>Call or email to schedule an estimate.</li>
<li><a href="{FB}" target="_blank" rel="noopener">Facebook</a> · <a href="{MAPS}" target="_blank" rel="noopener">Google reviews</a></li></ul></div>
</div><div class="wrap foot-base"><span>© {datetime.date.today().year} {NAME}. Jacksonville, Florida.</span><span>Design preview by <a href="https://rgwebd.com/" target="_blank" rel="noopener">RGWebD</a></span></div></footer>
<div class="mbar" id="mbar"><a href="tel:{TEL}" class="mb-call">{I["phone"]}Call</a><a href="contact.html#estimate" class="mb-est">Free estimate</a></div>
<div class="demo" id="demo" role="note"><span>Design preview by <b>RGWebD</b></span><button aria-label="Dismiss preview note">×</button></div>'''
def org_ld():
    return {"@context":"https://schema.org","@type":"HomeAndConstructionBusiness","@id":BASE+"#business","name":NAME,"url":BASE,
     "telephone":"+1-904-240-8705","email":EMAIL,"description":"Pressure washing and soft washing company in Jacksonville, Florida: house washing, roof soft washing, driveways, pavers, fences, decks, windows, gutters and soffits.",
     "slogan":OWNER_QUOTE,"image":BASE+"assets/og.jpg","logo":BASE+"assets/brand/fav-512.png",
     "address":{"@type":"PostalAddress","addressLocality":"Jacksonville","addressRegion":"FL","addressCountry":"US"},
     "areaServed":[{"@type":"City","name":"Jacksonville, FL"}]+[{"@type":"Place","name":n+", FL"} for k in LDNAMES for n in LDNAMES[k]]+[{"@type":"AdministrativeArea","name":c} for c in ("Duval County, FL","Nassau County, FL","Clay County, FL","St. Johns County, FL")],
     "sameAs":[FB,MAPS],"aggregateRating":{"@type":"AggregateRating","ratingValue":"5.0","reviewCount":RCOUNT,"bestRating":"5"},
     "knowsAbout":SERVICES,
     "hasOfferCatalog":{"@type":"OfferCatalog","name":"Exterior cleaning services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s}} for s in SERVICES]}}
def crumbs_ld(cr):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+u} for i,(n,u) in enumerate(cr)]}
def page(path,title,desc,body,ld=None,crumbs=None,cls=''):
    PAGES.append(dict(path=path,title=title,desc=desc,body=body,ld=ld or [],crumbs=crumbs,cls=cls))
def render(p):
    path=p['path']; canon=BASE+('' if path=='index.html' else path)
    lds=[org_ld()]+p['ld']
    if p['crumbs']: lds.append(crumbs_ld(p['crumbs']))
    ldh=''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in lds)
    bc=''
    if p['crumbs'] and len(p['crumbs'])>1:
        bc='<nav class="bc wrap" aria-label="Breadcrumb"><ol>'+''.join((f'<li><a href="{u or "index.html"}">{E(n)}</a></li>' if i<len(p['crumbs'])-1 else f'<li aria-current="page">{E(n)}</li>') for i,(n,u) in enumerate(p['crumbs']))+'</ol></nav>'
    cur=path if path in [h for h,_ in NAV] else ('services.html' if path.startswith('services/') else ('areas.html' if path.startswith('areas/') else ''))
    h=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(p['title'])}</title><meta name="description" content="{E(p['desc'])}"><link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{E(p['title'])}"><meta property="og:description" content="{E(p['desc'])}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{BASE}assets/og.jpg">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(p['title'])}"><meta name="twitter:description" content="{E(p['desc'])}"><meta name="twitter:image" content="{BASE}assets/og.jpg">
{'<meta name="robots" content="noindex,nofollow">' if PREVIEW else ''}<meta name="theme-color" content="#071233"><link rel="icon" href="assets/brand/favicon.ico" sizes="any"><link rel="icon" href="assets/brand/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="assets/brand/fav-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@500;700;800;900&family=Plus+Jakarta+Sans:ital,wght@0,400;0,500;0,600;0,700;0,800;1,500&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/styles.css">{ldh}</head>
<body class="{p['cls']}">{header(cur)}<main id="main">{bc}{p['body']}</main>{footer()}<script src="assets/script.js" defer></script></body></html>'''
    if '/' in path:
        h=re.sub(r'(href|src)="(?!https?:|#|mailto:|tel:|sms:|data:|\.\./|/)',r'\1="../',h)
        h=re.sub(r'srcset="([^"]+)"',lambda m:'srcset="'+', '.join('../'+s.strip() for s in m.group(1).split(','))+'"',h)
    return h
def phero(eyebrow,title,lead,k,cta=True,extra='',pos='50% 50%'):
    c=f'<div class="ctas">{btn_call()}{btn_est("ghost")}</div>' if cta else ''
    return f'''<section class="phero go"><div class="phero-bg">{img(k,"",sizes="100vw",eager=True,extra=f'style="object-position:{pos}"')}</div><div class="phero-veil" aria-hidden="true"></div>
<div class="wrap phero-in"><p class="eyebrow">{eyebrow}</p><h1 class="wash-h">{title}</h1><p class="lead">{lead}</p>{c}{extra}</div><div class="phero-stripe" aria-hidden="true"></div></section>'''
def cta_band(title='Ready for the clean?',sub='Call for a free estimate, or send a few details and a photo.'):
    return f'''<section class="cta-band"><canvas class="mist" aria-hidden="true"></canvas><div class="wrap cta-in" data-r>
<p class="eyebrow">Jacksonville &amp; nearby</p><h2>{title}</h2><p>{sub}</p><div class="ctas">{btn_call("xl lime")}{btn_est("xl ghost lt","Request an estimate")}</div></div></section>'''
def slider(k,label=None,cls=''):
    lab=label or PH[k]
    return f'''<figure class="ba {cls}" data-ba><div class="ba-frame">{img(k+'a','ba-after',sizes='(max-width:800px) 100vw, 640px')}<div class="ba-before">{img(k+'b','',sizes='(max-width:800px) 100vw, 640px')}</div>
<span class="ba-tag b">Before</span><span class="ba-tag a">After</span><div class="ba-line" aria-hidden="true"><span></span></div>
<input class="ba-range" type="range" min="0" max="100" value="50" aria-label="Drag to compare before and after: {E(lab)}"></div><figcaption>{E(lab)}</figcaption></figure>'''
def sidebyside(k,label=None):
    lab=label or PH[k]
    return f'''<figure class="sbs"><div class="sbs-row"><div>{img(k+'b','',sizes='(max-width:800px) 50vw, 320px')}<span class="ba-tag b">Before</span></div><div>{img(k+'a','',sizes='(max-width:800px) 50vw, 320px')}<span class="ba-tag a">After</span></div></div><figcaption>{E(lab)}</figcaption></figure>'''
def pair(k,label=None): return slider(k,label) if k in ALIGNED else sidebyside(k,label)
def review_card(i,cls='rv'):
    n,age,t,_=REVIEWS[i]
    return f'<blockquote class="{cls}"><div class="rv-top">{stars()}<span class="rv-src">Google review</span></div><p>“{E(t)}”</p><footer><b>{E(n)}</b><span>{E(age)}</span></footer></blockquote>'
