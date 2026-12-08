from core import *
import pages_areas, pages_inner
def gauge(val,max_,label,sub,fmt):
    return f'''<div class="gauge" data-val="{val}" data-max="{max_}" data-fmt="{fmt}"><svg viewBox="0 0 200 130" aria-hidden="true">
<path class="g-track" d="M20 110 A80 80 0 0 1 180 110" pathLength="100"/><path class="g-fill" d="M20 110 A80 80 0 0 1 180 110" pathLength="100"/>
{''.join(f'<line class="g-tick" x1="{100+70*__import__("math").cos(__import__("math").pi*(1-i/10)):.1f}" y1="{110-70*__import__("math").sin(__import__("math").pi*(1-i/10)):.1f}" x2="{100+80*__import__("math").cos(__import__("math").pi*(1-i/10)):.1f}" y2="{110-80*__import__("math").sin(__import__("math").pi*(1-i/10)):.1f}"/>' for i in range(11))}
<g class="g-needle"><path d="M100 110 L97 108 L100 42 L103 108Z"/><circle cx="100" cy="110" r="9"/></g></svg>
<div class="g-read"><b class="g-num">{val if fmt!='dec' else val}</b><span class="sr">{label}: {val}</span></div><p class="g-lab">{label}</p><p class="g-sub">{sub}</p></div>'''
def home():
    chips=''.join(f'<button class="wc-chip" role="tab" aria-selected="{"true" if i==0 else "false"}" data-k="{k}" data-cap="{E(PH[k])}">{lab}</button>' for i,(k,lab) in enumerate(WASH_PAIRS))
    k0=WASH_PAIRS[0][0]
    cards=''
    for i,g in enumerate([x for x in GROUPS if x['key']!='commercial']):
        cards+=f'''<a class="svc-card" href="services/{g["slug"]}.html" data-r style="--d:{i*90}ms"><div class="svc-ph">{img(g.get("card",g["hero"]) if g["key"]!="house" else "g10a","",sizes="(max-width:800px) 100vw, 25vw")}</div>
<div class="svc-tx"><span class="svc-ic">{I[g["icon"]]}</span><span class="svc-n">0{i+1}</span><h3>{E(g["name"])}</h3><p>{E(g["tag"])}</p><span class="more">See the work {I["arrow"]}</span></div></a>'''
    rv=''.join(f'<div class="car-slide">{review_card(i)}</div>' for i in HOME_REVIEWS)
    mq=''.join(f'<span>{E(s)}</span><i aria-hidden="true"></i>' for s in SERVICES)
    body=f'''<div class="intro" id="intro" aria-hidden="true"><canvas></canvas><div class="intro-logo">{inline_logo('logo-stack-dark.svg','lg-i','in')}</div><span class="intro-skip">Click to skip</span></div>
<section class="hero"><div class="hero-bg">{img('g11','',sizes='100vw',eager=True)}</div><div class="hero-veil" aria-hidden="true"></div><div class="hero-edge" aria-hidden="true"></div><canvas class="mist hero-mist" aria-hidden="true"></canvas>
<div class="wrap hero-in"><a class="trust" href="reviews.html">{stars()}<b>{RATING}</b><span>{RCOUNT} Google reviews</span></a>
<h1 class="wash-h"><span class="w">Bring</span> <span class="w">back</span> <span class="w">the</span> <span class="w clean">clean.</span></h1>
<p class="lead">House washing, roof soft washing, driveways, pavers, fences, windows and gutters. Your local cleaning service company, here to serve those in and beyond Jacksonville.</p>
<div class="ctas">{btn_call("xl lime")}{btn_est("xl ghost lt")}</div>
<a class="hero-note" href="#where-we-work">{I["pin"]}Pressure washing in Jacksonville, FL · St. Johns · Clay · Nassau</a></div>
<div class="hero-stripe" aria-hidden="true"></div></section>
<div class="mq-wrap" aria-label="Services"><div class="mq"><div class="mq-t">{mq}{mq}</div></div></div>
<section class="sec washit" id="wash-it"><div class="wrap wi-grid">
<div class="wi-copy" data-r><p class="eyebrow">Try it yourself</p><h2>Wash it.<br><span class="hl">Watch it come back.</span></h2>
<p>These are real jobs, photographed before and after. Drag across the photo to wash off the grime, the way the wand does on site.</p>
<div class="wc-chips" role="tablist" aria-label="Choose a job">{chips}</div>
<div class="wi-meter"><span>Clean</span><div class="wi-bar"><i></i></div><b class="wi-pct">0%</b></div>
<div class="wi-btns"><button class="btn sm lime wi-auto">Wash it for me</button><button class="btn sm ghost wi-reset">Put the grime back</button></div></div>
<figure class="wi-stage" data-r><div class="wi-frame">{img(k0+'a','wi-after',sizes='(max-width:900px) 100vw, 720px',alt='After cleaning: '+PH[k0])}<canvas class="wi-can" aria-label="Drag to wash the before photo and reveal the after photo"></canvas>
<span class="ba-tag b wi-tb">Before</span><span class="ba-tag a wi-ta">After</span><span class="wi-hint">Drag to wash</span></div><figcaption class="wi-cap">{E(PH[k0])}</figcaption></figure>
</div></section>
<section class="sec svc-sec"><div class="wrap"><div class="sec-head" data-r><p class="eyebrow">What we clean</p><h2>Top to bottom,<br>roof to driveway.</h2><a class="link" href="services.html">All services {I["arrow"]}</a></div>
<div class="svc-grid">{cards}</div>
<a class="com-card" href="services/commercial-hoa.html" data-r><div class="com-ph">{img('g30a','',sizes='(max-width:800px) 100vw, 40vw')}</div><div class="com-tx"><span class="svc-ic">{I["building"]}</span><p class="eyebrow">For businesses &amp; communities</p><h3>Commercial &amp; HOA</h3><p>Storefronts, sidewalks, dumpster pads, parking areas, pool decks and entrance monuments, one time or on a schedule.</p><span class="more">See commercial &amp; HOA {I["arrow"]}</span></div></a></div></section>
<section class="sec gauges-sec"><div class="wrap"><div class="sec-head" data-r><p class="eyebrow">By the numbers</p><h2>Pressure-tested<br>by the neighbors.</h2></div>
<div class="gauges" data-r>{gauge('5.0',5,'Google rating','Rated on their Google profile','dec')}{gauge(RCOUNT,100,'Google reviews','From homeowners around Jacksonville','int')}{gauge(len(PLACES)+1,20,'Towns & neighborhoods','Across four counties','int')}{gauge(len(SERVICES),20,'Surfaces & services','Roofs, walls, concrete, wood and glass','int')}</div>
<div class="why">
<div class="why-c" data-r>{I["leaf"]}<h3>Plants protected</h3><p>Shrub protection is part of the job. Beds, bushes and potted plants are looked after while the house and roof get washed.</p></div>
<div class="why-c" data-r style="--d:90ms">{I["clock"]}<h3>On time, with a heads-up</h3><p>Customers mention the confirmation the night before and the call on the day of, plus an arrival when promised.</p></div>
<div class="why-c" data-r style="--d:180ms">{I["eye"]}<h3>Detail-minded</h3><p>Even passes on concrete and care around the property. In one customer’s words, he “takes the time to make sure it is done correctly.”</p></div></div></div></section>
<section class="sec rv-sec"><div class="wrap"><div class="sec-head" data-r><p class="eyebrow">{RATING} on Google · {RCOUNT} reviews</p><h2>Neighbors say<br>it best.</h2><a class="link" href="reviews.html">Read more reviews {I["arrow"]}</a></div>
<div class="car" data-car><div class="car-track">{rv}</div><div class="car-nav"><button class="car-p" aria-label="Previous review">‹</button><div class="car-dots"></div><button class="car-n" aria-label="Next review">›</button></div></div></div></section>
{pages_areas.where_we_work()}
<section class="sec teasers"><div class="wrap tz-grid">
<a class="tz" href="results.html" data-r><div class="tz-ph">{img('g16','',sizes='(max-width:800px) 100vw, 33vw')}</div><div><p class="eyebrow">Before &amp; After</p><h3>See the difference, side by side</h3><span class="more">Open the gallery {I["arrow"]}</span></div></a>
<a class="tz" href="services.html#tap-house" data-r style="--d:90ms"><div class="tz-ph">{img('g21','',sizes='(max-width:800px) 100vw, 33vw')}</div><div><p class="eyebrow">Tap the house</p><h3>Find the right service for each surface</h3><span class="more">Explore services {I["arrow"]}</span></div></a>
<a class="tz" href="areas.html" data-r style="--d:180ms"><div class="tz-ph">{img('g24','',sizes='(max-width:800px) 100vw, 33vw',extra='style="object-position:50% 70%"')}</div><div><p class="eyebrow">Service area</p><h3>Jacksonville and beyond</h3><span class="more">See the route {I["arrow"]}</span></div></a>
</div></section>
{cta_band()}'''
    faq={"@context":"https://schema.org","@type":"WebSite","name":NAME,"url":BASE}
    wp={"@context":"https://schema.org","@type":"WebPage","@id":BASE+"#page","url":BASE,"name":"Pressure Washing in Jacksonville, FL","about":{"@id":BASE+"#business"},"isPartOf":{"@type":"WebSite","name":NAME,"url":BASE},"speakable":pages_areas.speak([".where-top .ans"])}
    page('index.html','Pressure Washing in Jacksonville, FL | East Florida Pressure Washing','Jacksonville pressure washing: house washing, roof soft washing, driveway, paver, fence, window and gutter cleaning. Rated 5.0 from 78 Google reviews. Call (904) 240-8705.',body,[faq,wp,pages_inner.faq_ld(pages_areas.HOME_FAQS)],None,'home')
