HOUSE_SVG='''<svg class="hs-svg" viewBox="0 0 800 520" role="img" aria-label="Illustrated house: tap a surface to see the service">
<defs><linearGradient id="hs-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe2ff"/><stop offset="1" stop-color="#eef5ff"/></linearGradient>
<pattern id="hs-shg" width="26" height="14" patternUnits="userSpaceOnUse"><path d="M0 13.5h26M13 0v14M0 6.5h26" stroke="#0a1a4a" stroke-opacity=".18" stroke-width="1.2"/></pattern>
<pattern id="hs-sid" width="20" height="14" patternUnits="userSpaceOnUse"><path d="M0 13.5h20" stroke="#0a1a4a" stroke-opacity=".12" stroke-width="1.5"/></pattern>
<pattern id="hs-pav" width="22" height="22" patternUnits="userSpaceOnUse"><rect width="21" height="10" fill="none" stroke="#0a1a4a" stroke-opacity=".16"/><rect y="11" width="10" height="10" fill="none" stroke="#0a1a4a" stroke-opacity=".16"/><rect x="11" y="11" width="10" height="10" fill="none" stroke="#0a1a4a" stroke-opacity=".16"/></pattern></defs>
<rect width="800" height="520" fill="url(#hs-sky)"/><rect y="400" width="800" height="120" fill="#9fd36a"/>
<g class="hs" data-spot="fence"><path d="M600 330h190v90H600z" fill="#e7d3b0"/><path d="M600 330h190v90H600z" fill="none"/>{FENCE}<rect class="hs-hit" x="596" y="318" width="198" height="106"/></g>
<g class="hs" data-spot="siding"><path d="M130 220h380v190H130z" fill="#f2efe6"/><path d="M130 220h380v190H130z" fill="url(#hs-sid)"/><rect class="hs-hit" x="130" y="222" width="380" height="186"/></g>
<g class="hs" data-spot="windows"><g fill="#8fb7e8" stroke="#fff" stroke-width="5"><rect x="165" y="250" width="70" height="80"/><rect x="405" y="250" width="70" height="80"/><rect x="165" y="345" width="70" height="55"/><rect x="405" y="345" width="70" height="55"/></g><path d="M200 250v80M440 250v80M165 290h70M405 290h70" stroke="#fff" stroke-width="3"/><rect class="hs-hit" x="160" y="245" width="320" height="160" style="fill-opacity:0" /></g>
<rect x="285" y="300" width="70" height="110" fill="#1d3fd6"/><circle cx="342" cy="358" r="4" fill="#8ee03a"/>
<g class="hs" data-spot="roof"><path d="M95 218 320 70l225 148z" fill="#5c6474"/><path d="M95 218 320 70l225 148z" fill="url(#hs-shg)"/><rect x="420" y="95" width="34" height="70" fill="#7a5a48"/><path class="hs-hit" d="M95 218 320 70l225 148z"/></g>
<g class="hs" data-spot="soffit"><path d="M100 218h440l-18 14H118z" fill="#ffffff" stroke="#0a1a4a" stroke-opacity=".25"/><rect class="hs-hit" x="100" y="214" width="440" height="20"/></g>
<g class="hs" data-spot="gutters"><rect x="92" y="208" width="456" height="12" rx="3" fill="#e9edf5" stroke="#0a1a4a" stroke-opacity=".35"/><rect x="530" y="214" width="10" height="190" fill="#e9edf5" stroke="#0a1a4a" stroke-opacity=".35"/><rect class="hs-hit" x="88" y="200" width="460" height="26"/></g>
<g class="hs" data-spot="shrubs"><g fill="#3f8f3a"><circle cx="150" cy="400" r="26"/><circle cx="190" cy="406" r="20"/><circle cx="455" cy="402" r="24"/><circle cx="493" cy="406" r="18"/><circle cx="240" cy="408" r="16"/></g><rect class="hs-hit" x="120" y="370" width="400" height="44" style="fill-opacity:0"/></g>
<g class="hs" data-spot="walk"><path d="M300 410h40l30 110h-100z" fill="#c8b9a6"/><path d="M300 410h40l30 110h-100z" fill="url(#hs-pav)"/><path class="hs-hit" d="M300 410h40l30 110h-100z"/></g>
<g class="hs" data-spot="drive"><path d="M548 410h70l120 110H520z" fill="#b9bec7"/><path d="M548 410h70l120 110H520z" fill="none" stroke="#0a1a4a" stroke-opacity=".15"/><path d="M583 410l42 110" stroke="#0a1a4a" stroke-opacity=".12" stroke-width="2"/><path class="hs-hit" d="M548 410h70l120 110H520z"/></g>
<rect x="545" y="250" width="0" height="0"/>
<g class="hs-pins">{PINS}</g></svg>'''
FENCE=''.join(f'<path d="M{604+i*16} 336l6-8 6 8v82h-12z" fill="#d9c09a" stroke="#0a1a4a" stroke-opacity=".18"/>' for i in range(12))
PINPOS={'roof':(300,150),'gutters':(120,198),'soffit':(500,244),'siding':(370,240),'windows':(200,290),'drive':(640,470),'walk':(318,470),'fence':(700,350),'shrubs':(150,385)}
def house_svg(spots):
    pins=''.join(f'<g class="hs-pin" data-spot="{k}" transform="translate({PINPOS[k][0]} {PINPOS[k][1]})"><circle r="17"/><text y="6" text-anchor="middle">{i+1}</text></g>' for i,(k,*_) in enumerate(spots))
    return HOUSE_SVG.replace('{FENCE}',FENCE).replace('{PINS}',pins)
