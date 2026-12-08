from core import *
from house_svg import house_svg
import math
def faq_ld(faqs): return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}
def faq_html(faqs): return '<div class="faq">'+''.join(f'<details><summary>{E(q)}<i aria-hidden="true"></i></summary><p>{E(a)}</p></details>' for q,a in faqs)+'</div>'
STEPS=[('Call or email','Call (904) 240-8705 or send the estimate form with a few details and a photo or two.'),
 ('Estimate','A look at the property and an estimate, then a date that works for you.'),
 ('Plants first','Shrubs, beds and potted plants are protected before the washing starts.'),
 ('The wash','Soft wash for roofs and siding, surface-cleaner passes for concrete and pavers, then a full rinse.'),
 ('Final look','A walk around the finished job so every surface looks the way it should.')]
def process():
    st=''.join(f'<li class="ps" data-r style="--d:{i*80}ms"><span class="ps-n">{i+1:02d}</span><h3>{E(a)}</h3><p>{E(b)}</p></li>' for i,(a,b) in enumerate(STEPS))
    return f'''<section class="sec proc-sec"><div class="wrap"><div class="sec-head" data-r><p class="eyebrow">How a job goes</p><h2>One clean pass<br>at a time.</h2></div>
<div class="proc"><div class="proc-rail" aria-hidden="true"><i></i></div><ol>{st}</ol></div></div></section>'''
def services_hub():
    tabs=''.join(f'<button class="hs-tab" role="tab" id="hst-{k}" aria-controls="hsp-{k}" aria-selected="{"true" if i==0 else "false"}" tabindex="{0 if i==0 else -1}" data-spot="{k}"><span>{i+1}</span>{E(n)}</button>' for i,(k,n,*_) in enumerate(HOUSE_SPOTS))
    gmap={g['key']:g for g in GROUPS}
    MT=[('Black streaks on the roof','house-roof-soft-wash'),('Green mildew on siding or stucco','house-roof-soft-wash'),('Dark, oily driveway','concrete-pavers'),('Black film on walks and pavers','concrete-pavers'),('Rust stains','concrete-pavers'),('Tire marks','concrete-pavers'),
        ('Gray, weathered fence','fences-decks'),('Green film on a deck or vinyl fence','fences-decks'),('Stripes on the gutters','windows-gutters-soffits'),('Dirty soffits and windows','windows-gutters-soffits'),('Grimy dumpster pad or loading dock','commercial-hoa'),('Stained entry, courtyard or monument','commercial-hoa')]
    slugname={g['slug']:g['short'] for g in GROUPS}
    match=''.join(f'<li data-r style="--d:{(i%4)*50}ms"><a href="services/{s}.html"><b>{E(t)}</b><span>{E(slugname[s])} {I["arrow"]}</span></a></li>' for i,(t,s) in enumerate(MT))
    panels=''.join(f'''<div class="hs-panel" role="tabpanel" id="hsp-{k}" aria-labelledby="hst-{k}" {"hidden" if i else ""}><div class="hs-ph">{img(ph,"",sizes="(max-width:900px) 100vw, 420px")}</div>
<div class="hs-tx"><p class="eyebrow">{E(gmap[gk]["name"])}</p><h3>{E(n)}</h3><p>{E(d)}</p><a class="btn sm" href="services/{gmap[gk]["slug"]}.html">See {E(gmap[gk]["short"])} {I["arrow"]}</a></div></div>''' for i,(k,n,gk,ph,d) in enumerate(HOUSE_SPOTS))
    groups=''
    for i,g in enumerate(GROUPS):
        its=''.join(f'<li><b>{E(a)}</b><span>{E(b)}</span></li>' for a,b in g['items'][:5])
        groups+=f'''<article class="grp" id="{g["key"]}" data-r><div class="grp-ph">{img(g["hero"],"",sizes="(max-width:900px) 100vw, 45vw")}<span class="grp-n">0{i+1}</span></div>
<div class="grp-tx"><span class="svc-ic">{I[g["icon"]]}</span><h3>{E(g["name"])}</h3><p>{E(g["lead"])}</p><ul class="ticks">{its}</ul><a class="btn" href="services/{g["slug"]}.html">Explore {E(g["short"])} {I["arrow"]}</a></div></article>'''
    body=phero('Services','Every surface.<br><span class="hl">One crew.</span>','Fourteen services in four residential groups, plus commercial and HOA upkeep, from the roof ridge to the end of the driveway. Tap the house to see which one fits.','g20',pos='50% 60%')+f'''
<section class="sec house-sec" id="tap-house"><div class="wrap"><div class="sec-head" data-r><p class="eyebrow">Tap the house</p><h2>What needs<br>a wash?</h2></div>
<div class="hs-grid" data-hs><div class="hs-stage">{house_svg(HOUSE_SPOTS)}<p class="note">Illustration, not a real home</p></div>
<div class="hs-side"><div class="hs-tabs" role="tablist" aria-label="Surfaces">{tabs}</div>{panels}</div></div></div></section>
<section class="sec match-sec"><div class="wrap"><div class="sec-head" data-r><p class="eyebrow">Match the problem</p><h2>See it? We<br>clean it.</h2></div><ul class="matches">{match}</ul></div></section>
<section class="sec"><div class="wrap"><div class="sec-head" data-r><p class="eyebrow">Service groups</p><h2>Five ways<br>to bring it back.</h2></div><div class="grps">{groups}</div></div></section>
<section class="sec com-band"><div class="wrap com-in" data-r><div><p class="eyebrow">Property managers &amp; HOAs</p><h2>Own or manage<br>a property?</h2><p>Storefronts, sidewalks, dumpster pads, loading docks, parking areas, clubhouses, pool decks and entrance monuments, on a one-time or recurring schedule.</p><div class="ctas"><a class="btn lime" href="services/commercial-hoa.html">Commercial &amp; HOA {I["arrow"]}</a>{btn_call("ghost lt")}</div></div><div class="com-ic" aria-hidden="true">{I["building"]}</div></div></section>
{process()}{cta_band()}'''
    page('services.html',f'Pressure Washing & Soft Washing Services | {NAME}','House and roof soft washing, driveway, sidewalk, paver and patio cleaning, fence and deck cleaning, windows, gutters and soffits in Jacksonville, FL.',body,[],[('Home',''),('Services','services.html')])
def group_page(gi):
    g=GROUPS[gi]; slug=g['slug']
    its=''.join(f'<div class="inc" data-r style="--d:{(i%3)*70}ms"><span class="inc-n">{i+1:02d}</span><h3>{E(a)}</h3><p>{E(b)}</p></div>' for i,(a,b) in enumerate(g['items']))
    surf=''.join(f'<li data-r style="--d:{(i%3)*60}ms"><b>{E(a)}</b><span>{E(b)}</span></li>' for i,(a,b) in enumerate(g['surfaces']))
    prob=''.join(f'<div class="prob" data-r style="--d:{(i%2)*70}ms"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for i,(a,b) in enumerate(g['problems']))
    pimg=f'<figure class="prob-ph" data-r>{img(g["prob_img"],"",sizes="(max-width:900px) 100vw, 40vw")}<figcaption>{E(g["prob_cap"])}</figcaption></figure>' if g.get('prob_img') else ''
    meth=''.join(f'<div class="meth-c {"alt" if i else ""}" data-r style="--d:{i*90}ms"><span class="meth-k">{E(k)}</span><h3>{E(w)}</h3><p>{E(t)}</p></div>' for i,(k,w,t) in enumerate(g['method']))
    steps=''.join(f'<li class="ps" data-r style="--d:{i*80}ms"><span class="ps-n">{i+1:02d}</span><h3>{E(a)}</h3><p>{E(b)}</p></li>' for i,(a,b) in enumerate(g['steps']))
    pairs=''.join(pair(k) for k in g['pairs'])
    phs=''.join(f'<figure class="gph" data-r>{img(k,"",sizes="(max-width:800px) 100vw, 33vw")}<figcaption>{E(PH[k])}</figcaption></figure>' for k in g['photos'])
    phsh=f'<div class="gphs">{phs}</div>' if phs else ''
    rvs=[i for i,r in enumerate(REVIEWS) if g['key'] in r[3]][:3]
    rvh=('<section class="sec rv-sec slim"><div class="wrap"><div class="sec-head" data-r><p class="eyebrow">From the reviews</p><h2>What customers said</h2></div><div class="rv-grid">'+''.join(review_card(i,'rv') for i in rvs)+'</div></div></section>') if rvs else ''
    sib=''.join(f'<a class="sib" href="services/{x["slug"]}.html"><span class="svc-ic">{I[x["icon"]]}</span><b>{E(x["name"])}</b>{I["arrow"]}</a>' for x in GROUPS if x is not g)
    surf_title='Property types' if g['key']=='commercial' else 'Surfaces & materials'
    body=phero(f'Service · 0{gi+1}',E(g['name']),E(g['lead']),g['hero'],pos='50% 45%')+f'''
<section class="sec"><div class="wrap"><div class="sec-head" data-r><p class="eyebrow">{E(g["tag"])}</p><h2>What’s included</h2></div><div class="incs">{its}</div></div></section>
<section class="sec surf-sec"><div class="wrap"><div class="sec-head" data-r><p class="eyebrow">{surf_title}</p><h2>{"Who it’s for" if g["key"]=="commercial" else "What we clean on"}</h2></div><ul class="surfs">{surf}</ul></div></section>
<section class="sec prob-sec"><div class="wrap"><div class="sec-head" data-r><p class="eyebrow">Problems it fixes</p><h2>What a wash<br>takes off.</h2></div><div class="prob-grid {"has-ph" if pimg else ""}">{pimg}<div class="probs">{prob}</div></div></div></section>
<section class="sec meth-sec"><div class="wrap"><div class="sec-head" data-r><p class="eyebrow">The method</p><h2>Right pressure<br>for the surface.</h2></div><div class="meths">{meth}</div></div></section>
<section class="sec ba-sec"><div class="wrap"><div class="sec-head" data-r><p class="eyebrow">Real jobs</p><h2>Before &amp; after</h2><a class="link" href="results.html">All before &amp; afters {I["arrow"]}</a></div><div class="ba-grid">{pairs}</div>
{phsh}</div></section>
<section class="sec proc-sec"><div class="wrap"><div class="sec-head" data-r><p class="eyebrow">How it goes</p><h2>Four steps,<br>start to finish.</h2></div><div class="proc"><div class="proc-rail" aria-hidden="true"><i></i></div><ol class="p4">{steps}</ol></div></div></section>
{rvh}
<section class="sec"><div class="wrap faq-wrap"><div class="sec-head" data-r><p class="eyebrow">Questions</p><h2>Good to know</h2></div>{faq_html(g["faqs"])}</div></section>
<section class="sec sib-sec"><div class="wrap"><p class="eyebrow">Other services</p><div class="sibs">{sib}</div></div></section>
{cta_band('Get a commercial or HOA estimate' if g['key']=='commercial' else f'Get a {g["short"].lower()} estimate')}'''
    ld=[{"@context":"https://schema.org","@type":"Service","name":g['name'],"serviceType":[a for a,_ in g['items']],"description":g['lead'],"provider":{"@id":BASE+"#business"},
         "areaServed":[{"@type":"City","name":a[0]+", FL"} for a in AREAS],"url":BASE+f'services/{slug}.html'},faq_ld(g['faqs'])]
    page(f'services/{slug}.html',f'{g["name"]} in Jacksonville, FL | {NAME}',f'{g["lead"]} Call (904) 240-8705 for a free estimate.'[:300],body,ld,[('Home',''),('Services','services.html'),(g['name'],f'services/{slug}.html')])
def results():
    chips=[('all','All'),('house','House & roof'),('concrete','Concrete & pavers'),('fence','Fences'),('gutters','Gutters & soffits')]
    ch=''.join(f'<button class="fchip" aria-pressed="{"true" if k=="all" else "false"}" data-f="{k}">{n}</button>' for k,n in chips)
    order=['g28','g26','g25','g09','g03','g15','g22','g30','g04','g19','g12','g10']
    pairs=''.join(f'<div class="ba-item" data-tag="{PAIR_TAG[k]}">{pair(k)}</div>' for k in order)
    gal=['g16','g21','g05','g20','g07','g17','g18','g08','g23','g29','g13','g14','g27','g24']
    gh=''.join(f'<button class="gal-i" data-full="assets/img/{k}-{"1600" if META[k]["big"] and META[k]["w"]>800 else "800"}.webp" aria-label="Open photo: {E(PH[k])}">{img(k,"",sizes="(max-width:800px) 50vw, 25vw")}</button>' for k in gal)
    body=phero('Before &amp; After','Same spot.<br><span class="hl">Different day.</span>','Real jobs from around Jacksonville, photographed before and after. Drag the handle on each photo to compare.','g02',pos='50% 60%',cta=False)+f'''
<section class="sec"><div class="wrap"><div class="fchips" role="group" aria-label="Filter before and after photos">{ch}</div><div class="ba-grid wide">{pairs}</div></div></section>
<section class="sec gal-sec"><div class="wrap"><div class="sec-head" data-r><p class="eyebrow">On the job</p><h2>More from the field</h2></div><div class="gal">{gh}</div></div></section>
<div class="tlb" id="tlb" role="dialog" aria-modal="true" aria-label="Photo viewer" hidden><button class="tlb-x" aria-label="Close">×</button><button class="tlb-p" aria-label="Previous photo">‹</button><figure><img alt=""><figcaption></figcaption></figure><button class="tlb-n" aria-label="Next photo">›</button></div>
{cta_band()}'''
    page('results.html',f'Before & After Pressure Washing Photos | {NAME}','Real before and after photos of roofs, siding, driveways, courtyards, walkways, fences and soffits cleaned by East Florida Pressure Washing in Jacksonville, FL.',body,[],[('Home',''),('Before & After','results.html')])
def reviews():
    cards=''.join(review_card(i,'rv') for i in range(len(REVIEWS)))
    body=phero(f'{RATING} on Google · {RCOUNT} reviews','Five stars,<br><span class="hl">seventy-eight times.</span>','A selection of reviews from the Google profile, word for word.','g21',pos='50% 70%',extra=f'<a class="btn ghost lt" href="{MAPS}" target="_blank" rel="noopener">Read all reviews on Google {I["arrow"]}</a>',cta=False)+f'''
<section class="sec"><div class="wrap"><div class="rv-score" data-r><b>{RATING}</b>{stars()}<span>{RCOUNT} Google reviews</span><a class="btn sm" href="{MAPS}" target="_blank" rel="noopener">Leave a review</a><a class="btn sm ghost" href="{FB}&amp;sk=reviews" target="_blank" rel="noopener">Facebook recommendations</a></div>
<div class="rv-masonry">{cards}</div><p class="note">Reviews are quoted exactly as posted. Some longer reviews are shortened on Google and appear here as Google shows them.</p></div></section>{cta_band()}'''
    ld=[{"@context":"https://schema.org","@type":"Review","itemReviewed":{"@id":BASE+"#business"},"author":{"@type":"Person","name":n},"reviewBody":t,"reviewRating":{"@type":"Rating","ratingValue":"5","bestRating":"5"},"publisher":{"@type":"Organization","name":"Google"}} for n,_,t,_ in REVIEWS]
    page('reviews.html',f'Reviews | {NAME} | 5.0 on Google','East Florida Pressure Washing is rated 5.0 from 78 Google reviews. Read what Jacksonville homeowners say about James and the work.',body,ld,[('Home',''),('Reviews','reviews.html')])
def about():
    body=phero('About','Local, hands-on,<br><span class="hl">and careful.</span>',E(OWNER_QUOTE),'g24',pos='50% 60%')+f'''
<section class="sec"><div class="wrap ab-grid"><div class="ab-ph" data-r>{img('g11','',sizes='(max-width:900px) 100vw, 50vw')}<span class="ab-tag">On the roof</span></div>
<div class="ab-tx" data-r><p class="eyebrow">Who you’re hiring</p><h2>Ask for James.</h2>
<p>East Florida Pressure Washing is a pressure washing and cleaning service company in Jacksonville, Florida.</p>
<p>Most reviews mention James by name. He’s the one who comes out for the estimate and does the washing, from roofs and siding to driveways, fences and windows.</p>
<p>The work covers Jacksonville and the towns around it: Callahan and Yulee to the north, Fleming Island to the south and Ponte Vedra Beach on the coast.</p>
<div class="ctas">{btn_call()}{btn_est("ghost")}</div></div></div></section>
<section class="sec quote-sec"><div class="wrap"><blockquote class="big-q" data-r><p>“Great young man building his business, works hard and produces great results.”</p><footer>Jon · Google review</footer></blockquote></div></section>
<section class="sec"><div class="wrap"><div class="sec-head" data-r><p class="eyebrow">What customers notice</p><h2>The little things<br>are the job.</h2></div>
<div class="why"><div class="why-c" data-r>{I["leaf"]}<h3>Plants left unharmed</h3><p>“I was also very grateful to see that my many plants were left unharmed.” <em>Ashley Ann</em></p></div>
<div class="why-c" data-r>{I["chat"]}<h3>Communication</h3><p>“He checked in the night before to confirm and called the date of to let us know when he would be arriving.” <em>Patty</em></p></div>
<div class="why-c" data-r>{I["clock"]}<h3>Shows up when he says</h3><p>“He communicated with me and showed up when he said he would.” <em>Mary</em></p></div></div></div></section>
{process()}{cta_band()}'''
    page('about.html',f'About | {NAME} | Jacksonville, FL','East Florida Pressure Washing is a local, hands-on pressure washing and soft washing company in Jacksonville, Florida. Meet James and see how a job goes.',body,[],[('Home',''),('About','about.html')])
def areas():
    # projection to 1000x700 viewBox
    lat0,lat1,lng0,lng1=30.72,29.98,-81.98,-81.28
    def P(la,ln): return (round((ln-lng0)/(lng1-lng0)*1000), round((la-lat0)/(lat1-lat0)*700))
    coast=[(30.71,-81.44),(30.62,-81.43),(30.50,-81.42),(30.40,-81.40),(30.30,-81.39),(30.20,-81.36),(30.10,-81.33),(30.00,-81.30)]
    river=[(30.40,-81.42),(30.39,-81.52),(30.36,-81.60),(30.33,-81.65),(30.30,-81.68),(30.22,-81.69),(30.15,-81.70),(30.08,-81.70),(30.00,-81.68)]
    i95=[(30.71,-81.62),(30.55,-81.62),(30.42,-81.66),(30.33,-81.66),(30.22,-81.58),(30.12,-81.50),(30.00,-81.44)]
    def pl(pts): return ' '.join(f'{x},{y}' for x,y in (P(a,b) for a,b in pts))
    cx=P(30.71,-81.44)
    ocean='M'+' L'.join(f'{x},{y}' for x,y in (P(a,b) for a,b in coast))+' L1000,700 L1000,0Z'
    pins=''.join(f'<g class="ap" style="--i:{i}" transform="translate({P(la,ln)[0]} {P(la,ln)[1]})"><circle class="ap-r" r="18"/><circle r="8"/><text x="{-14 if P(la,ln)[0]>780 else 14}" y="{34 if P(la,ln)[0]>780 else -12}" class="{"end" if P(la,ln)[0]>780 else ""}">{E(n)}</text></g>' for i,(n,la,ln,_) in enumerate(AREAS))
    jx,jy=P(30.332,-81.656)
    svg=f'''<svg class="amap" viewBox="0 0 1000 700" role="img" aria-label="Stylized map of the service area around Jacksonville">
<rect width="1000" height="700" fill="#0b1c52"/><g stroke="#1d3fd6" stroke-opacity=".35">{''.join(f'<path d="M{x} 0V700"/>' for x in range(0,1001,100))}{''.join(f'<path d="M0 {y}H1000"/>' for y in range(0,701,100))}</g>
<path d="{ocean}" fill="#123a8a"/><polyline points="{pl(coast)}" fill="none" stroke="#8ee03a" stroke-width="3"/>
<polyline class="riv" points="{pl(river)}" fill="none" stroke="#5fa8ff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" opacity=".8"/>
<polyline points="{pl(i95)}" fill="none" stroke="#f3f8ff" stroke-opacity=".35" stroke-width="3" stroke-dasharray="10 8"/>
<g class="rings" transform="translate({jx} {jy})"><circle r="120"/><circle r="240"/><circle r="360"/><path class="sweep" d="M0 0 L0 -380 A380 380 0 0 1 269 -269Z"/></g>
<text x="{P(30.12,-81.30)[0]-10}" y="{P(30.12,-81.30)[1]}" class="lbl" text-anchor="end">Atlantic Ocean</text><text x="{P(30.18,-81.72)[0]-120}" y="{P(30.18,-81.72)[1]}" class="lbl">St. Johns River</text><text x="{P(30.60,-81.64)[0]+8}" y="{P(30.60,-81.64)[1]}" class="lbl sm">I-95</text>
{pins}</svg>'''
    cards=''.join(f'<li data-r style="--d:{i*60}ms"><b>{E(n)}</b><span>{E(note)}</span></li>' for i,(n,_,_,note) in enumerate(AREAS))
    body=phero('Service area','Jacksonville<br><span class="hl">and beyond.</span>','Based in Jacksonville and serving the towns around it, north to Nassau County, south to Clay County and out to the beaches.','g17',pos='50% 40%')+f'''
<section class="sec area-sec"><div class="wrap area-grid"><div class="amap-wrap" data-r>{svg}<p class="note">Stylized map, approximate positions, not to scale</p></div>
<div><p class="eyebrow">Recent stops</p><h2>Where the trailer’s been.</h2><p>Recent jobs have gone to each of these places. Not on the list? Call anyway. If you are in or around Jacksonville, there’s a good chance you are on the route.</p><ul class="area-list">{cards}</ul><div class="ctas">{btn_call()}</div></div></div></section>{cta_band()}'''
    page('areas.html',f'Service Area | Pressure Washing in Jacksonville, Yulee, Callahan, Fleming Island & Ponte Vedra Beach','East Florida Pressure Washing serves Jacksonville, Callahan, Yulee, Fleming Island, Ponte Vedra Beach, Deerwood and nearby areas of Northeast Florida.',body,[],[('Home',''),('Service Area','areas.html')])
def contact():
    svc=''.join(f'<label class="ck"><input type="checkbox" name="svc" value="{E(s)}"><span>{E(s)}</span></label>' for s in SERVICES+['Commercial or HOA property'])
    ar=''.join(f'<option>{E(a[0])}</option>' for a in AREAS)
    faqs=[('How do I get a price?','Call (904) 240-8705 or send the estimate form. Pricing comes from an estimate, because every property is different.'),
          ('What areas do you serve?','Jacksonville and nearby, including Callahan, Yulee, Fleming Island, Ponte Vedra Beach and Deerwood.'),
          ('What do you clean?','Houses, roofs, driveways, sidewalks, pavers, patios, fences, decks, windows, gutters and soffits, plus mold, algae and rust removal.'),
          ('Will you protect my plants?','Yes. Shrub protection is part of the service.')]
    body=phero('Contact','Let’s get it<br><span class="hl">clean.</span>','Call for a free estimate, or send the form and it opens an email with everything filled in.','g16',pos='50% 70%',cta=False)+f'''
<section class="sec ct-sec"><div class="wrap ct-grid">
<div class="ct-cards" data-r><a class="ct-c big" href="tel:{TEL}">{I["phone"]}<span>Call</span><b>{PHONE}</b></a>
<a class="ct-c" href="mailto:{EMAIL}">{I["mail"]}<span>Email</span><b class="em">{EMAIL}</b></a>
<a class="ct-c" href="{FB}" target="_blank" rel="noopener">{I["fb"]}<span>Facebook</span><b>East Florida Pressure Washing</b></a>
<a class="ct-c" href="{MAPS}" target="_blank" rel="noopener">{I["pin"]}<span>Google</span><b>Reviews &amp; profile</b></a>
<div class="ct-c info">{I["pin"]}<span>Based in</span><b>Jacksonville, FL</b><small>Serving Jacksonville, Callahan, Yulee, Fleming Island, Ponte Vedra Beach and nearby. Call to schedule an estimate.</small></div></div>
<form class="estf" id="estimate" data-r novalidate><h2>Request an estimate</h2><p class="muted">This opens your email app with your details filled in. Nothing is sent until you press send.</p>
<div class="f2"><label>Name<input name="name" autocomplete="name" required></label><label>Phone<input name="phone" type="tel" autocomplete="tel" required></label></div>
<div class="f2"><label>Area<select name="area">{ar}<option>Somewhere else nearby</option></select></label><label>Street or neighborhood<input name="where" autocomplete="street-address"></label></div>
<fieldset><legend>What needs cleaning?</legend><div class="cks">{svc}</div></fieldset>
<label>Anything else?<textarea name="msg" rows="4" placeholder="Size of the house, two-story, a stain you want gone…"></textarea></label>
<p class="muted sm">Tip: attach a photo or two in the email for a quicker estimate.</p>
<button class="btn lime xl" type="submit">Open my estimate email {I["arrow"]}</button><p class="f-out" role="status"></p></form></div></section>
<section class="sec"><div class="wrap faq-wrap"><div class="sec-head" data-r><p class="eyebrow">Questions</p><h2>Quick answers</h2></div>{faq_html(faqs)}</div></section>'''
    page('contact.html',f'Contact & Free Estimate | {NAME} | (904) 240-8705','Call (904) 240-8705 or request a free pressure washing estimate from East Florida Pressure Washing in Jacksonville, FL.',body,[faq_ld(faqs)],[('Home',''),('Contact','contact.html')])
def notfound():
    body=f'''<section class="nf"><div class="nf-grime" aria-hidden="true"></div><div class="wrap nf-in"><p class="eyebrow">404</p><h1>Missed a spot.</h1><p class="lead">This page isn’t here. Let’s get you back to the clean side.</p><div class="ctas"><a class="btn lime" href="index.html">Back to home</a><a class="btn ghost lt" href="services.html">Services</a></div></div></section>'''
    page('404.html',f'Page not found | {NAME}','This page could not be found.',body,[],None,'nfp')
def build_pages():
    services_hub()
    for i in range(len(GROUPS)): group_page(i)
    results(); reviews(); about(); areas(); contact(); notfound()
