# -*- coding: utf-8 -*-
from core import *
from areas_data import *
from pages_inner import faq_html, faq_ld
G={g['slug']:g for g in GROUPS}
BLURB={'st-johns-county':'Coastal humidity, big oaks and master-planned communities from Julington Creek to the beach.','southside-mandarin':'Live oaks, lakes, marsh and gated communities across the Southside and Mandarin.',
 'in-town-jacksonville':'Older and historic homes under big oaks, close to the St. Johns River.','clay-county':'Planned communities, lakes and big lots, with long driveways and plenty of fence line.',
 'northside-nassau-county':'Newer subdivisions, rural lots and working properties north of the river.'}
def alink(slug,frag=''): return f'areas/{slug}.html'+(('#'+frag) if frag else '')
def svc_chips(keys):
    return ''.join(f'<a class="pl-chip" href="services/{k}.html">{E(G[k]["name"])}</a>' for k in keys)
def speak(sel): return {"@type":"SpeakableSpecification","cssSelector":sel}
def where_we_work():
    cards=''.join(f'<a class="wcard" href="{alink(ap["slug"])}" data-r style="--d:{i*70}ms"><span class="wc-n">{i+1:02d}</span><h3>{E(ap["name"])}</h3><p>{E(" · ".join(p["name"] for p in ap["places"]))}</p><span class="more">See the area {I["arrow"]}</span></a>' for i,ap in enumerate(AREA_PAGES))
    return f'''<section class="sec where-sec" id="where-we-work"><div class="wrap"><div class="sec-head" data-r><p class="eyebrow">Where we work</p><h2>Pressure washing in<br><span class="hl">Jacksonville, FL</span><br>and nearby.</h2></div>
<div class="where-top" data-r><p class="ans">East Florida Pressure Washing is a Jacksonville, Florida company that cleans houses, roofs, driveways, pavers, fences, windows and gutters, from the beaches to Nassau County. Call {PHONE} or send the estimate form to set up an estimate. It is rated {RATING} from {RCOUNT} Google reviews.</p><div class="ctas">{btn_call()}{btn_est("ghost")}</div></div>
<div class="where-grid">{cards}</div>
<div class="where-faq"><h3 data-r>Jacksonville pressure washing, quick answers</h3>{faq_html(HOME_FAQS)}</div></div></section>'''
def area_page(i):
    ap=AREA_PAGES[i]; slug=ap['slug']; url=f'areas/{slug}.html'
    pls=''
    for j,pl in enumerate(ap['places']):
        pls+=f'''<article class="place" id="{pl["id"]}" data-r style="--d:{(j%2)*80}ms"><div class="pl-top"><span class="pl-n">{j+1:02d}</span><span class="pl-pin">{I["pin"]}</span><span class="pl-co">{E(COUNTY[slug])}</span></div>
<h3>{E(pl["name"])}</h3><p class="pl-ctx">{E(pl["ctx"])}</p><p class="pl-lab">What it means for your exterior</p><p>{E(pl["ext"])}</p><div class="pl-chips">{svc_chips(pl["svc"])}</div></article>'''
    fit=''.join(f'<a class="fitc" href="services/{k}.html" data-r style="--d:{n*70}ms"><span class="svc-ic">{I[G[k]["icon"]]}</span><div><h3>{E(G[k]["name"])}</h3><p>{E(t)}</p><span class="more">See the service {I["arrow"]}</span></div></a>' for n,(k,t) in enumerate(ap['fit']))
    pairs=''.join(pair(k) for k in ap['pairs'])
    near=''.join(f'<a class="sib" href="areas/{x["slug"]}.html"><span class="svc-ic">{I["pin"]}</span><span><b>{E(x["name"])}</b><small>{E(", ".join(p["name"] for p in x["places"]))}</small></span>{I["arrow"]}</a>' for x in AREA_PAGES if x is not ap)
    near+=f'<a class="sib" href="index.html"><span class="svc-ic">{I["pin"]}</span><span><b>Jacksonville</b><small>Home base, the whole metro</small></span>{I["arrow"]}</a>'
    chips=''.join(f'<a class="gl-chip" href="#{p["id"]}">{I["pin"]}{E(p["name"])}</a>' for p in ap['places'])
    extra=f'<div class="glance" aria-label="Neighborhoods covered">{chips}</div>'
    body=phero('Service area',ap['h1'],E(ap['lead']),ap['hero'],extra=extra,pos='50% 45%')+f'''
<section class="sec area-intro"><div class="wrap"><div class="sec-head" data-r><p class="eyebrow">Local context</p><h2>{E(ap["intro_h"])}</h2></div>
<div class="ai-grid"><div data-r><p class="ai-p">{E(ap["intro"])}</p></div><a class="rate-band" href="reviews.html" data-r>{stars()}<b>{RATING}</b><span>{RCOUNT} Google reviews</span><small>Read what customers say</small></a></div>
<div class="places">{pls}</div></div></section>
<section class="sec surf-sec"><div class="wrap"><div class="sec-head" data-r><p class="eyebrow">Best fits here</p><h2>Which services<br>homes here ask for.</h2><a class="link" href="services.html">All services {I["arrow"]}</a></div><div class="fits">{fit}</div></div></section>
<section class="sec ba-sec"><div class="wrap"><div class="sec-head" data-r><p class="eyebrow">Real jobs</p><h2>Before &amp; after</h2><a class="link" href="results.html">All before &amp; afters {I["arrow"]}</a></div><div class="ba-grid">{pairs}</div></div></section>
<section class="sec"><div class="wrap faq-wrap"><div class="sec-head" data-r><p class="eyebrow">Questions</p><h2>{E(ap["name"])}<br>questions</h2></div>{faq_html(ap["faqs"])}</div></section>
<section class="sec sib-sec"><div class="wrap"><p class="eyebrow">Nearby service areas</p><div class="sibs">{near}</div></div></section>
{cta_band(f'Get a {ap["short"]} estimate','Call, or send a few details and a photo. Tell us your neighborhood and what you want cleaned.')}'''
    svcnames=['House washing','Roof soft washing','Driveway and paver cleaning','Fence and deck cleaning','Window, gutter and soffit cleaning','Commercial and HOA cleaning']
    areas_served=[{"@type":"AdministrativeArea","name":COUNTY[slug]}]+[{"@type":"Place","name":n+", FL","containedInPlace":{"@type":"AdministrativeArea","name":COUNTY[slug]}} for pl in ap['places'] for n in LDNAMES[pl['id']]]
    ld=[{"@context":"https://schema.org","@type":"Service","@id":BASE+url+"#service","name":f'Pressure washing in {ap["name"]}',"serviceType":"Pressure washing and soft washing","provider":{"@id":BASE+"#business"},
         "areaServed":areas_served,"description":ap['desc'],"url":BASE+url,"hasOfferCatalog":{"@type":"OfferCatalog","name":"Exterior cleaning services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s}} for s in svcnames]}},
        {"@context":"https://schema.org","@type":"WebPage","@id":BASE+url+"#page","url":BASE+url,"name":ap['title'],"about":{"@id":BASE+url+"#service"},"isPartOf":{"@type":"WebSite","name":NAME,"url":BASE},"speakable":speak([".phero .lead"]),"mainEntity":{"@id":BASE+url+"#faq"}},
        dict(faq_ld(ap['faqs']),**{"@id":BASE+url+"#faq"})]
    page(url,ap['title'],ap['desc'],body,ld,[('Home',''),('Service Areas','areas.html'),(ap['name'],url)])
def hub():
    lat0,lat1,lng0,lng1=30.72,29.98,-81.98,-81.28
    def P(la,ln): return (round((ln-lng0)/(lng1-lng0)*1000), round((la-lat0)/(lat1-lat0)*700))
    coast=[(30.71,-81.44),(30.62,-81.43),(30.50,-81.42),(30.40,-81.40),(30.30,-81.39),(30.20,-81.36),(30.10,-81.33),(30.00,-81.30)]
    river=[(30.40,-81.42),(30.39,-81.52),(30.36,-81.60),(30.33,-81.65),(30.30,-81.68),(30.22,-81.69),(30.15,-81.70),(30.08,-81.70),(30.00,-81.68)]
    i95=[(30.71,-81.62),(30.55,-81.62),(30.42,-81.66),(30.33,-81.66),(30.22,-81.58),(30.12,-81.50),(30.00,-81.44)]
    def pl(pts): return ' '.join(f'{x},{y}' for x,y in (P(a,b) for a,b in pts))
    ocean='M'+' L'.join(f'{x},{y}' for x,y in (P(a,b) for a,b in coast))+' L1000,700 L1000,0Z'
    # (slug, label, lat, lng, label dx, dy, anchor)
    reg=[('northside-nassau-county','Northside & Nassau',30.585,-81.745,16,-14,''),('in-town-jacksonville','In-Town',30.285,-81.745,-16,34,'end'),('southside-mandarin','Southside & Mandarin',30.14,-81.58,-20,44,'end'),
         ('st-johns-county','St. Johns County',30.25,-81.43,-20,-24,'end'),('clay-county','Clay County',30.12,-81.86,16,-14,'')]
    ap_by={a['slug']:a for a in AREA_PAGES}
    pins=''
    for n,(s,lab,la,ln,dx,dy,an) in enumerate(reg):
        x,y=P(la,ln)
        pins+=f'<a href="{alink(s)}" aria-label="{E(ap_by[s]["name"])}"><g class="ap rp" style="--i:{n}" transform="translate({x} {y})"><circle class="ap-r" r="22"/><circle r="14"/><text class="num" y="5" text-anchor="middle">{n+1}</text><text x="{dx}" y="{dy}" class="{an}">{E(lab.replace("&","&amp;") if False else lab)}</text></g></a>'
    jx,jy=P(30.332,-81.656)
    svg=f'''<svg class="amap" viewBox="0 0 1000 700" role="img" aria-label="Stylized map of the five service areas around Jacksonville">
<rect width="1000" height="700" fill="#0b1c52"/><g stroke="#1d3fd6" stroke-opacity=".35">{''.join(f'<path d="M{x} 0V700"/>' for x in range(0,1001,100))}{''.join(f'<path d="M0 {y}H1000"/>' for y in range(0,701,100))}</g>
<path d="{ocean}" fill="#123a8a"/><polyline points="{pl(coast)}" fill="none" stroke="#8ee03a" stroke-width="3"/>
<polyline class="riv" points="{pl(river)}" fill="none" stroke="#5fa8ff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" opacity=".8"/>
<polyline points="{pl(i95)}" fill="none" stroke="#f3f8ff" stroke-opacity=".35" stroke-width="3" stroke-dasharray="10 8"/>
<g class="rings" transform="translate({jx} {jy})"><circle r="120"/><circle r="240"/><circle r="360"/><path class="sweep" d="M0 0 L0 -380 A380 380 0 0 1 269 -269Z"/></g>
<text x="{P(30.12,-81.30)[0]-10}" y="{P(30.12,-81.30)[1]}" class="lbl" text-anchor="end">Atlantic Ocean</text><text x="{P(30.05,-81.68)[0]+14}" y="{P(30.05,-81.68)[1]}" class="lbl">St. Johns River</text><text x="{jx+22}" y="{jy-8}" class="lbl sm">Jacksonville</text>
{pins}</svg>'''
    cards=''
    for i,ap in enumerate(AREA_PAGES):
        chips=''.join(f'<a href="{alink(ap["slug"],p["id"])}">{E(p["name"])}</a>' for p in ap['places'])
        cards+=f'''<article class="hcard" data-r style="--d:{i*70}ms"><span class="hc-n">{i+1:02d}</span><h3><a href="{alink(ap["slug"])}">{E(ap["name"])}</a></h3><p>{E(BLURB[ap["slug"]])}</p><div class="pl-chips">{chips}</div><a class="more" href="{alink(ap["slug"])}">Open the {E(ap["short"])} page {I["arrow"]}</a></article>'''
    body=phero('Service areas','Jacksonville<br><span class="hl">and nearby.</span>','East Florida Pressure Washing is based in Jacksonville and serves five areas: St. Johns County, Southside and Mandarin, in-town Jacksonville, Clay County, and the Northside and Nassau County. Call (904) 240-8705 for an estimate.','g17',pos='50% 40%')+f'''
<section class="sec area-sec"><div class="wrap area-grid"><div class="amap-wrap" data-r>{svg}<p class="note">Stylized map, approximate positions, not to scale. Tap a number to open that area.</p></div>
<div><p class="eyebrow">Jacksonville is home base</p><h2>Find your<br>neighborhood.</h2><p>Every area page covers the neighborhoods on it, what usually builds up on homes there, and which services fit. Not on the list? Call anyway. If you are in or around Jacksonville, there’s a good chance you are on the route.</p>
<ul class="area-index">{''.join(f'<li><a href="{alink(s,i)}">{E(n)}</a></li>' for n,s,i in PLACES)}</ul><div class="ctas">{btn_call()}{btn_est("ghost")}</div></div></div></section>
<section class="sec"><div class="wrap"><div class="sec-head" data-r><p class="eyebrow">Five areas</p><h2>Pick your area.</h2></div><div class="hcards">{cards}</div></div></section>
<section class="sec"><div class="wrap faq-wrap"><div class="sec-head" data-r><p class="eyebrow">Questions</p><h2>Service area<br>questions</h2></div>{faq_html(HUB_FAQS)}</div></section>
{cta_band()}'''
    ld=[{"@context":"https://schema.org","@type":"CollectionPage","@id":BASE+"areas.html#page","url":BASE+"areas.html","name":"Service areas","about":{"@id":BASE+"#business"},"speakable":speak([".phero .lead"]),
         "hasPart":[{"@type":"WebPage","name":f'Pressure washing in {a["name"]}',"url":BASE+f'areas/{a["slug"]}.html'} for a in AREA_PAGES]},faq_ld(HUB_FAQS)]
    page('areas.html','Service Areas | Pressure Washing in Jacksonville, St. Johns, Clay & Nassau County, FL','Pressure washing and soft washing in Jacksonville and nearby: St. Johns County, Southside and Mandarin, San Marco, Riverside, Clay County, Callahan and Yulee. Call (904) 240-8705.',body,ld,[('Home',''),('Service Areas','areas.html')])
def build_area_pages():
    hub()
    for i in range(len(AREA_PAGES)): area_page(i)
