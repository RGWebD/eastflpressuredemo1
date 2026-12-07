# -*- coding: utf-8 -*-
"""All facts for East Florida Pressure Washing. Sources: Google Business Profile + confirmed Facebook page (see ../notes_gbp.md)."""
NAME='East Florida Pressure Washing'
BASE='https://rgwebd.github.io/eastflpressuredemo1/'
PHONE='(904) 240-8705'; TEL='+19042408705'
EMAIL='eastfloridapressurewashing@yahoo.com'
FB='https://www.facebook.com/profile.php?id=100084247641778'
MAPS='https://www.google.com/maps/place/East+Florida+Pressure+Washing/@30.34499,-81.683107,10z/data=!4m6!3m5!1s0x2e1ce07727f0bdd7:0x2def503912a75bde!8m2!3d30.34499!4d-81.683107!16s%2Fg%2F11kryl_qqk'
REVIEW_URL=MAPS
RATING='5.0'; RCOUNT=78
OWNER_QUOTE='East Florida Pressure Washing is your local cleaning service company. Here to serve those in and beyond Jacksonville!'
FB_INTRO='EAST FLORIDA PRESSURE WASHING is a pressure washing cleaning service company in Jacksonville Florida.'
# (name, lat, lng, note)
AREAS=[('Jacksonville',30.332,-81.656,'Home base'),('Callahan',30.562,-81.830,'Nassau County'),('Yulee',30.632,-81.606,'Nassau County'),
       ('Fleming Island',30.093,-81.719,'Including Pace Island'),('Ponte Vedra Beach',30.240,-81.386,'St. Johns County'),('Deerwood',30.230,-81.560,'Southside Jacksonville')]
# Services, as listed on their Google profile review topics, Facebook posts and their trailer
SERVICES=['House washing','Roof soft washing','Mold and algae removal','Shrub protection','Driveway cleaning','Sidewalk cleaning',
          'Paver cleaning','Patio cleaning','Rust removal','Fence cleaning','Deck cleaning','Window cleaning','Gutter cleaning','Soffit cleaning']
# Reviews: Google, all 5 stars (verbatim; truncated ones end with their ellipsis)
REVIEWS=[
 ('Ashley Ann','about a month ago',"James was awesome! I came home from work to a beautiful house and fence that looked brand new! I was also very grateful to see that my many plants were left unharmed. 10 out of 10 recommend.",['house','fence']),
 ('Mary','a year ago',"James soft washed my roof a few weeks ago and I highly recommend him. Not only did he do a great job, but he communicated with me and showed up when he said he would. As a bonus, he's just a nice guy. I will definitely hire him again!",['house']),
 ('Jon','3 years ago',"James is outstanding and we couldn't be happier with the services he provides. Great young man building his business, works hard and produces great results. Great attention to detail, careful with his equipment around the property and neighborhood, and top notch customer service. We'll have him back in the spring.",[]),
 ('Guardian Group','4 months ago',"We are incredibly pleased with the service we have received from James! This is the second time we have used him, and I am pleased to say that our first experience was not a fluke! He was on time, polite, and very professional! Highly recommend!",[]),
 ('Donna','a year ago',"James did an outstanding job on our entire house, fence and pavers! Not only does everything look amazing but he's a joy to have on site He's a kind attentive owner/operator that is detailed on his assessment of your needs. When …",['house','fence','concrete']),
 ('K','3 years ago',"James did an awesome job on my home. I never seen my driveway that clean ever! Very nice guy and hard worker as you can see the results attached. I highly recommend.",['concrete']),
 ('Patty','2 years ago',"James was fabulous! He stopped by, gave a nice estimate and we set a date. He checked in the night before to confirm and called the date of to let us know when he would be arriving. He did a beautiful job. Very conscious of our bushes and yard. The roof and sidewalks, driveway look amazing. Strong recommend James! Thank you!",['house','concrete']),
 ('Lauren','3 years ago',"Highly recommend East Florida Pressure Washing and James to anyone looking for pressure washing. He is punctual and professional. Goes above and beyond. My fence, driveway and patio look amazing.",['fence','concrete']),
 ('Warren','6 months ago',"James is awesome. Did 3 houses for me. All done with professionalism and high quality. Takes the time to make sure it is done correctly.",['house']),
 ('Aiteria','3 years ago',"East Florida Pressure Washing exceeded my expectations! Great attention to detail, good customer service, and amazing quality. It was definitely worth the booking :)",[]),
 ('Sam','a year ago',"James did an excellent job on my driveway, patio, and sidewalks. Couldn't have been more professional and courteous. He arrived on time and was finished in less than 2 hours. He did a fantastic job. I wouldn't recommend anyone else.",['concrete']),
 ('Greg','2 years ago',"James did a fantastic job pressure washing our metal roof, soffit and gutters. He took great care to protect our plants and everything looks so much better. He is such a nice and polite young man and takes great pride in his work.",['house','gutters']),
 ('Kevin','a year ago',"A job well done and really easy to work with! ... The house looks amazing, they were respectful of our landscaping, and they were on time and reasonably priced.",['house']),
 ('Richard','2 years ago',"James did a great job on pressure washing my roof. House is 10 years old and it's never been done before! He also sprayed the drip edges and gutters as well as my pergola...",['house','gutters']),
 ('Jay','2 years ago',"James showed up on time and worked, by himself, for about 8 straight …",['gutters']),
]
HOME_REVIEWS=[0,6,11,10,3]
# Service groups -> pages
GROUPS=[
 dict(slug='house-roof-soft-wash',name='House & Roof Soft Washing',short='House & Roof',key='house',icon='house',
  hero='g11',tag='Siding, stucco, brick, shingle and metal roofs',
  lead='House washing and roof soft washing that lifts the green and black streaks off siding, stucco, brick and shingles, with shrubs and plants protected the whole time.',
  items=[('House washing','Siding, stucco, brick and concrete-block walls washed top to bottom, including the trim, the entry and the outdoor spaces you live in.'),
         ('Roof soft washing','Shingle and metal roofs cleaned with a soft wash, the low-pressure method made for roofing, so the streaks come off without blasting the roof.'),
         ('Mold and algae removal','Green and black growth on walls, roofs and shaded corners treated and rinsed away.'),
         ('Shrub protection','Bushes, beds and potted plants are looked after before, during and after the wash.')],
  pairs=['g25','g15','g09','g10','g03','g22'], photos=['g20','g07','g17','g13'],
  faqs=[('What is a soft wash?','Soft washing cleans with a cleaning solution and low water pressure instead of a high-pressure blast. It is the usual way to clean roofs and painted or textured siding, because it removes the growth without driving water or wearing the surface.'),
        ('Do you clean metal roofs?','Yes. Metal roofs, along with soffits and gutters, are part of the work. You can see a finished metal roof on this page.'),
        ('Will my plants be okay?','Shrub protection is part of every house and roof job. Customers regularly mention their plants and landscaping being left unharmed.'),
        ('How do I get a price?','Call (904) 240-8705 or send the estimate form. Every home is different, so pricing comes from an estimate.')]),
 dict(slug='concrete-pavers',name='Driveways, Concrete & Pavers',short='Concrete & Pavers',key='concrete',icon='drive',
  hero='g02',tag='Driveways, sidewalks, pavers, patios and rust',
  lead='Driveways, sidewalks, walkways, courtyards, patios and pavers cleaned back to their real color, with even passes and no zebra stripes left behind.',
  items=[('Driveway cleaning','Oil-dark, mildewed and weathered driveways cleaned edge to edge with a surface cleaner for an even finish.'),
         ('Sidewalk and walkway cleaning','Front walks, side paths, steps and stairways freed of the black film that makes them slick.'),
         ('Paver cleaning','Brick and concrete pavers on driveways, pool decks and patios washed so the pattern and color show again.'),
         ('Patio and courtyard cleaning','Back patios, pool areas and shared courtyards brought back for the season.'),
         ('Rust removal','Rust stains on concrete and other surfaces treated as part of the cleaning.')],
  pairs=['g28','g26','g30'], photos=['g16','g21','g05'],
  faqs=[('What is a surface cleaner?','A surface cleaner is a round, spinning attachment that rides flat on the concrete. It cleans in even, overlapping passes, which avoids the streaks a wand alone can leave on a driveway.'),
        ('Can you clean pavers around a pool?','Yes. Pavers on pool decks, patios and driveways are all part of the work.'),
        ('Do you remove rust stains?','Rust removal is one of the services. Send a photo with your estimate request so it can be looked at first.'),
        ('How long does a driveway take?','It depends on the size and condition. One customer had a driveway, patio and sidewalks finished in under two hours.')]),
 dict(slug='fences-decks',name='Fences & Decks',short='Fences & Decks',key='fence',icon='fence',
  hero='g12a',tag='Wood and vinyl fences, gates and decks',
  lead='Wood and vinyl fences, gates and decks washed of the gray weathering, green film and mildew that builds up in North Florida shade.',
  items=[('Wood fence cleaning','Gray, weathered boards washed back toward the fresh wood color.'),
         ('Vinyl fence and gate cleaning','White vinyl panels and gates cleaned of green film and dirt splash.'),
         ('Deck cleaning','Deck boards, rails and steps washed so they look cared for again.')],
  pairs=['g12'], photos=['g08'],
  faqs=[('Can a gray wood fence look new again?','A lot of the gray on a wood fence is surface weathering and growth. Washing removes it, and you can see a real before and after on this page.'),
        ('Do you clean vinyl fences?','Yes. White vinyl fences and gates are among the most common jobs.'),
        ('Do you clean decks?','Yes. Deck cleaning is one of the services, along with fences.')]),
 dict(slug='windows-gutters-soffits',name='Windows, Gutters & Soffits',short='Windows & Gutters',key='gutters',icon='gutter',
  hero='g29',tag='Windows, gutter faces, soffits and drip edges',
  lead='The details that finish a clean house: window glass, the faces of the gutters, the soffits under the roofline and the drip edges.',
  items=[('Window cleaning','Exterior windows washed, including tall and second-story glass.'),
         ('Gutter cleaning','Gutter faces cleaned of the black stripes and streaks that run down the front.'),
         ('Soffit cleaning','Soffits, porch ceilings and fascia washed of cobwebs, dirt and mildew.')],
  pairs=['g04'], photos=['g23','g14','g18'],
  faqs=[('What are gutter stripes?','Gutter stripes are the dark streaks that run down the outside face of a gutter. They do not rinse off with a hose, but they can be cleaned off.'),
        ('Can you reach second-story windows?','Yes. Customers have had tall and second-story windows cleaned, including on large two-story homes.'),
        ('Can soffits be done with a house wash?','Yes. Soffits, gutters and windows are often done together with a house wash.')]),
]
# caption for each photo / pair (shown on page, alt text)
PH={
 'g02':'A driveway with one half pressure washed and the other half still dark',
 'g05':'Cleaned brick pavers in a basket-weave pattern',
 'g07':'A white metal patio roof after washing',
 'g08':'A white vinyl fence gate after cleaning',
 'g11':'An East Florida Pressure Washing technician soft washing a shingle roof from a ladder',
 'g13':'A brick wall after washing, with the landscaping intact',
 'g14':'Window sill and lower wall on a Jacksonville home',
 'g16':'A surface cleaner partway down a walkway, leaving a clean lane beside the dirty concrete',
 'g17':'Cleaning the roof of a boathouse on the river',
 'g18':'A solar panel with the dirty half beside the cleaned half',
 'g20':'A metal roof after washing',
 'g21':'A paver driveway in front of a brick home after cleaning',
 'g23':'A clean soffit and fascia under the roofline',
 'g24':'The East Florida Pressure Washing trailer and equipment',
 'g27':'A shingle roof with dark streaks, ready for a soft wash',
 'g29':'Clean gutters, soffit and trim on a two-story home',
 'g03':'A concrete-block wall','g04':'A soffit and porch light','g09':'A shingle roof','g10':'A two-story brick home by the pool',
 'g12':'A wood privacy fence','g15':'A two-story painted wall','g19':'A stone monument plaque','g22':'A tall concrete wall and planter',
 'g25':'Textured siding beside a window','g26':'A sidewalk and stairs','g28':'A paver courtyard with picnic tables','g30':'A concrete walkway along a planter',
}
PAIR_TAG={'g03':'house','g04':'gutters','g09':'house','g10':'house','g12':'fence','g15':'house','g19':'concrete','g22':'house','g25':'house','g26':'concrete','g28':'concrete','g30':'concrete'}
ALIGNED={'g03','g04','g09','g15','g19','g22','g25','g26','g28','g30'}   # same-angle pairs (drag slider); g10/g12 shown side by side
WASH_PAIRS=[('g28','Courtyard'),('g26','Walkway'),('g25','Siding'),('g09','Roof'),('g03','Wall')]
HOUSE_SPOTS=[('roof','Roof','house','g09a','Roof soft washing for shingle and metal roofs.'),
 ('gutters','Gutters','gutters','g29','Gutter faces cleaned of black stripes.'),
 ('soffit','Soffits','gutters','g23','Soffits and fascia washed under the roofline.'),
 ('siding','Siding & walls','house','g25a','House washing for siding, stucco and brick.'),
 ('windows','Windows','gutters','g14','Exterior window cleaning, tall glass included.'),
 ('drive','Driveway','concrete','g02','Driveways cleaned edge to edge.'),
 ('walk','Walkways & pavers','concrete','g21','Sidewalks, pavers and patios.'),
 ('fence','Fence','fence','g12a','Wood and vinyl fences and gates.'),
 ('shrubs','Shrubs','house','g13','Plants and beds protected on every job.')]
