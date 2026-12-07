(()=>{'use strict';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
/* header, progress, mobile bar */
const hdr=$('#hdr'),prog=$('.prog i'),mbar=$('#mbar');
const onScroll=()=>{const y=scrollY,h=document.documentElement.scrollHeight-innerHeight;hdr&&hdr.classList.toggle('sc',y>40);prog&&prog.style.setProperty('--sp',h>0?Math.min(1,y/h):0);mbar&&mbar.classList.toggle('show',y>innerHeight*.6);railUpd()};
/* burger */
const bg=$('.burger'),mn=$('#mnav');
bg&&bg.addEventListener('click',()=>{const o=bg.getAttribute('aria-expanded')==='true';bg.setAttribute('aria-expanded',!o);mn.hidden=o;document.body.style.overflow=o?'':'hidden';bg.setAttribute('aria-label',o?'Open menu':'Close menu')});
addEventListener('keydown',e=>{if(e.key==='Escape'){if(bg&&bg.getAttribute('aria-expanded')==='true')bg.click();$$('.has-dd.open').forEach(d=>{d.classList.remove('open');$('.dd-btn',d).setAttribute('aria-expanded','false')})}});
$$('.has-dd').forEach(d=>{const b=$('.dd-btn',d);b.addEventListener('click',e=>{e.stopPropagation();const o=d.classList.toggle('open');b.setAttribute('aria-expanded',o)})});
document.addEventListener('click',e=>{$$('.has-dd.open').forEach(d=>{if(!d.contains(e.target)){d.classList.remove('open');$('.dd-btn',d).setAttribute('aria-expanded','false')}})});
/* demo pill */
const demo=$('#demo');demo&&$('button',demo).addEventListener('click',()=>{demo.classList.add('x');try{sessionStorage.setItem('efpw-demo','x')}catch(e){}});
try{if(sessionStorage.getItem('efpw-demo'))demo.classList.add('x')}catch(e){}
/* reveals */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('[data-r]').forEach(el=>RM?el.classList.add('in'):io.observe(el));
/* wash heading word delays */
$$('.wash-h').forEach(h=>{if(!$('.w',h)){h.innerHTML=h.innerHTML.split(/(<br>|<span class="hl">|<\/span>)/).map(p=>/^</.test(p)?p:p.split(/(\s+)/).map(w=>w.trim()?`<span class="w">${w}</span>`:w).join('')).join('')}
 $$('.w',h).forEach((w,i)=>w.style.setProperty('--wd',i*140))});
$$('.phero .wash-h .hl .w').forEach(w=>w.classList.add('clean'));
/* process rail */
const rails=$$('.proc');function railUpd(){rails.forEach(p=>{const r=p.getBoundingClientRect();const v=Math.max(0,Math.min(1,(innerHeight*.75-r.top)/r.height));$('.proc-rail',p).style.setProperty('--pp',RM?1:v);$$('.ps',p).forEach((s,i,a)=>{if(RM||v>=(i+.2)/a.length)s.classList.add('lit')})})}
addEventListener('scroll',onScroll,{passive:true});addEventListener('resize',onScroll);onScroll();
/* gauges */
const gio=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;gio.unobserve(e.target);const g=e.target,val=parseFloat(g.dataset.val),max=+g.dataset.max,f=val/max;
 $('.g-fill',g).style.strokeDashoffset=100-100*f;$('.g-needle',g).style.transform=`rotate(${-90+180*f}deg)`;
 const n=$('.g-num',g),dec=g.dataset.fmt==='dec';if(RM){n.textContent=dec?val.toFixed(1):val;return}const t0=performance.now();
 const st=t=>{const p=Math.min(1,(t-t0)/1700),e=1-Math.pow(1-p,3);n.textContent=dec?(val*e).toFixed(1):Math.round(val*e);if(p<1)requestAnimationFrame(st);else n.textContent=dec?val.toFixed(1):val};requestAnimationFrame(st)}),{threshold:.4});
$$('.gauge').forEach(g=>gio.observe(g));
/* carousel */
$$('[data-car]').forEach(c=>{const tr=$('.car-track',c),sl=$$('.car-slide',c),dots=$('.car-dots',c);let i=0,per=1,timer;
 const pp=()=>innerWidth>1000?3:1;const pages=()=>Math.max(1,sl.length-pp()+1);
 const draw=()=>{per=pp();i=Math.min(i,pages()-1);tr.style.transform=`translateX(${-i*100/per}%)`;dots.innerHTML='';for(let k=0;k<pages();k++){const b=document.createElement('button');b.setAttribute('aria-label','Show review '+(k+1));if(k===i)b.setAttribute('aria-current','true');b.onclick=()=>{i=k;draw()};dots.appendChild(b)}};
 $('.car-p',c).onclick=()=>{i=(i-1+pages())%pages();draw()};$('.car-n',c).onclick=()=>{i=(i+1)%pages();draw()};
 const go=()=>{if(!RM){clearInterval(timer);timer=setInterval(()=>{i=(i+1)%pages();draw()},6500)}};
 c.addEventListener('mouseenter',()=>clearInterval(timer));c.addEventListener('mouseleave',go);c.addEventListener('focusin',()=>clearInterval(timer));c.addEventListener('focusout',go);
 let sx=null;tr.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});tr.addEventListener('touchend',e=>{if(sx==null)return;const d=e.changedTouches[0].clientX-sx;if(Math.abs(d)>40){i=(i+(d<0?1:-1)+pages())%pages();draw()}sx=null});
 addEventListener('resize',draw);draw();go()});
/* before/after sliders */
$$('[data-ba]').forEach(b=>{const f=$('.ba-frame',b),r=$('.ba-range',b);const set=v=>f.style.setProperty('--x',v+'%');r.addEventListener('input',()=>set(r.value));
 if(!RM){const bio=new IntersectionObserver(es=>{if(es[0].isIntersecting){bio.disconnect();let t0=performance.now();const w=t=>{const p=(t-t0)/1400;if(p>1||r.dataset.touched){if(!r.dataset.touched)set(50);return}set(50+Math.sin(p*Math.PI*2)*14);requestAnimationFrame(w)};requestAnimationFrame(w)}},{threshold:.6});bio.observe(b);r.addEventListener('pointerdown',()=>r.dataset.touched=1);r.addEventListener('keydown',()=>r.dataset.touched=1)}});
/* grime texture generator (shared by intro + wash-it) */
function grime(ctx,w,h,img){ctx.save();
 if(img){ctx.drawImage(img,0,0,w,h)}else{const g=ctx.createLinearGradient(0,0,w,h);g.addColorStop(0,'#4d4b3d');g.addColorStop(1,'#3a3a30');ctx.fillStyle=g;ctx.fillRect(0,0,w,h);
  for(let i=0;i<w*h/900;i++){ctx.fillStyle=`rgba(${20+Math.random()*60|0},${30+Math.random()*50|0},${10+Math.random()*30|0},${Math.random()*.25})`;const r=2+Math.random()*26;ctx.beginPath();ctx.arc(Math.random()*w,Math.random()*h,r,0,7);ctx.fill()}
  for(let i=0;i<w/14;i++){ctx.strokeStyle=`rgba(15,20,10,${.05+Math.random()*.12})`;ctx.lineWidth=1+Math.random()*4;const x=Math.random()*w;ctx.beginPath();ctx.moveTo(x,0);ctx.lineTo(x+(Math.random()-.5)*40,h);ctx.stroke()}}
 ctx.restore()}
/* intro: wand passes wash the grime off, once per session */
const intro=$('#intro');
if(intro){let seen=false;try{seen=sessionStorage.getItem('efpw-intro')}catch(e){}
 if(seen||RM){intro.remove()}else{try{sessionStorage.setItem('efpw-intro','1')}catch(e){}
  const cv=$('canvas',intro),cx=cv.getContext('2d'),dpr=Math.min(2,devicePixelRatio||1);let W=cv.width=innerWidth*dpr,H=cv.height=innerHeight*dpr;grime(cx,W,H);
  const passes=5,band=H/passes+2,T=2300,t0=performance.now();let done=false;
  const end=()=>{if(done)return;done=true;intro.classList.add('rev','done');setTimeout(()=>intro.remove(),700)};
  intro.addEventListener('click',end);addEventListener('keydown',e=>{if(e.key==='Escape')end()},{once:true});
  const fr=t=>{if(done)return;const p=Math.min(1,(t-t0)/T);cx.globalCompositeOperation='destination-out';
   for(let k=0;k<passes;k++){const s=k/passes,e=(k+1)/passes;if(p<s)break;const q=Math.min(1,(p-s)/(e-s));const ltr=k%2===0;const x=ltr?q*W*1.05:W-q*W*1.05;
    const y=k*band;cx.beginPath();if(ltr)cx.rect(0,y,x,band);else cx.rect(x,y,W-x,band);cx.fill();
    if(q<1){cx.globalCompositeOperation='source-over';const gr=cx.createRadialGradient(x,y+band/2,0,x,y+band/2,band*.7);gr.addColorStop(0,'rgba(220,240,255,.55)');gr.addColorStop(1,'rgba(220,240,255,0)');cx.fillStyle=gr;cx.fillRect(x-band,y,band*2,band);cx.globalCompositeOperation='destination-out'}}
   cx.globalCompositeOperation='source-over';if(p>.35)intro.classList.add('rev');if(p<1)requestAnimationFrame(fr);else setTimeout(end,650)};requestAnimationFrame(fr)}}
/* mist particles (hero + CTA), paused offscreen */
$$('canvas.mist').forEach(cv=>{if(RM)return;const cx=cv.getContext('2d');let W,H,P=[],run=false;const dpr=Math.min(2,devicePixelRatio||1);
 const rs=()=>{W=cv.width=cv.offsetWidth*dpr;H=cv.height=cv.offsetHeight*dpr;P=Array.from({length:Math.round(W*H/26000/dpr)},()=>({x:Math.random()*W,y:Math.random()*H,r:(.8+Math.random()*2.2)*dpr,v:(.2+Math.random()*.7)*dpr,a:.06+Math.random()*.22}))};rs();addEventListener('resize',rs);
 const fr=()=>{if(!run)return;cx.clearRect(0,0,W,H);for(const p of P){p.y-=p.v;p.x+=Math.sin(p.y/60)*.4*dpr;if(p.y<-10){p.y=H+10;p.x=Math.random()*W}cx.fillStyle=`rgba(225,240,255,${p.a})`;cx.beginPath();cx.arc(p.x,p.y,p.r,0,7);cx.fill()}requestAnimationFrame(fr)};
 new IntersectionObserver(es=>{run=es[0].isIntersecting;if(run)requestAnimationFrame(fr)}).observe(cv)});
/* wash it yourself */
const wf=$('.wi-frame');
if(wf){const cv=$('.wi-can',wf),cx=cv.getContext('2d',{willReadFrequently:true}),after=$('.wi-after',wf),cap=$('.wi-cap'),bar=$('.wi-bar i'),pct=$('.wi-pct');let before=new Image(),key=$('.wc-chip').dataset.k,W,H,cleared=false,autoT=null;
 const base=document.querySelector('link[href$="styles.css"]').href.replace(/assets\/styles\.css.*$/,'');
 const load=k=>{key=k;cleared=false;cancelAnimationFrame(autoT);wf.classList.remove('washing');before=new Image();before.onload=paint;before.src=base+`assets/img/${k}b-800.webp`;
  after.srcset='';after.src=base+`assets/img/${k}a-800.webp`;after.alt='After cleaning: '+$(`.wc-chip[data-k="${k}"]`).dataset.cap;cap.textContent=$(`.wc-chip[data-k="${k}"]`).dataset.cap};
 const paint=()=>{const r=wf.getBoundingClientRect();W=cv.width=Math.round(r.width*Math.min(2,devicePixelRatio||1));H=cv.height=Math.round(r.height*Math.min(2,devicePixelRatio||1));cx.globalCompositeOperation='source-over';
  const s=Math.max(W/before.naturalWidth,H/before.naturalHeight),dw=before.naturalWidth*s,dh=before.naturalHeight*s;cx.drawImage(before,(W-dw)/2,(H-dh)/2,dw,dh);meter(0);if(RM){cx.clearRect(0,0,W,H);meter(1)}};
 const meter=v=>{const p=Math.round(v*100);bar.style.width=p+'%';pct.textContent=p+'%'};
 const measure=()=>{const n=40,d=cx.getImageData(0,0,W,H).data;let c=0;for(let y=0;y<n;y++)for(let x=0;x<n;x++){const i=((Math.floor((y+.5)*H/n))*W+Math.floor((x+.5)*W/n))*4+3;if(d[i]<40)c++}return c/(n*n)};
 let last=null,cnt=0;const spray=(x,y)=>{cx.globalCompositeOperation='destination-out';const rad=W*.045;
  if(last){cx.lineCap='round';cx.lineWidth=rad*2;cx.strokeStyle='#000';cx.beginPath();cx.moveTo(last[0],last[1]);cx.lineTo(x,y);cx.stroke()}
  cx.beginPath();cx.arc(x,y,rad,0,7);cx.fill();last=[x,y];if(++cnt%6===0){const m=measure();meter(m);if(m>.6&&!cleared){cleared=true;autoClear()}}};
 const pt=e=>{const r=cv.getBoundingClientRect();return[(e.clientX-r.left)*W/r.width,(e.clientY-r.top)*H/r.height]};
 cv.addEventListener('pointerdown',e=>{cv.setPointerCapture(e.pointerId);wf.classList.add('washing');last=null;spray(...pt(e))});
 cv.addEventListener('pointermove',e=>{if(e.buttons||e.pointerType==='touch'&&cv.hasPointerCapture(e.pointerId))spray(...pt(e))});
 cv.addEventListener('pointerup',()=>{last=null;meter(measure())});
 const autoClear=()=>{wf.classList.add('washing');const rows=6,bh=H/rows,T=2600,t0=performance.now();cancelAnimationFrame(autoT);
  const fr=t=>{const p=Math.min(1,(t-t0)/T);cx.globalCompositeOperation='destination-out';const k=Math.min(rows-1,Math.floor(p*rows)),q=p*rows-k,ltr=k%2===0;for(let j=0;j<k;j++)cx.fillRect(0,j*bh-1,W,bh+2);
   const x=q*W;ltr?cx.fillRect(0,k*bh-1,x,bh+2):cx.fillRect(W-x,k*bh-1,x,bh+2);meter(Math.max(measure(),p));if(p<1)autoT=requestAnimationFrame(fr);else{cx.clearRect(0,0,W,H);meter(1)}};autoT=requestAnimationFrame(fr)};
 $('.wi-auto').addEventListener('click',()=>{cleared=true;autoClear()});$('.wi-reset').addEventListener('click',()=>load(key));
 $$('.wc-chip').forEach(c=>c.addEventListener('click',()=>{$$('.wc-chip').forEach(x=>x.setAttribute('aria-selected',x===c));load(c.dataset.k)}));
 let rt;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(()=>{if(before.complete)paint()},200)});load(key)}
/* tap the house */
$$('[data-hs]').forEach(w=>{const tabs=$$('.hs-tab',w);let auto=null,user=false;
 const sel=(k,focus)=>{tabs.forEach(t=>{const on=t.dataset.spot===k;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;if(on&&focus)t.focus()});
  $$('.hs-panel',w).forEach(p=>p.hidden=p.id!=='hsp-'+k);$$('.hs,.hs-pin',w).forEach(g=>g.classList.toggle('on',g.dataset.spot===k))};
 const stop=()=>{user=true;clearInterval(auto)};
 tabs.forEach((t,i)=>{t.addEventListener('click',()=>{stop();sel(t.dataset.spot)});t.addEventListener('keydown',e=>{let j=null;if(e.key==='ArrowRight'||e.key==='ArrowDown')j=(i+1)%tabs.length;if(e.key==='ArrowLeft'||e.key==='ArrowUp')j=(i-1+tabs.length)%tabs.length;if(e.key==='Home')j=0;if(e.key==='End')j=tabs.length-1;if(j!=null){e.preventDefault();stop();sel(tabs[j].dataset.spot,true)}})});
 $$('.hs,.hs-pin',w).forEach(g=>g.addEventListener('click',()=>{stop();sel(g.dataset.spot)}));
 sel(tabs[0].dataset.spot);
 if(!RM){let idx=0;new IntersectionObserver(es=>{clearInterval(auto);if(es[0].isIntersecting&&!user)auto=setInterval(()=>{idx=(idx+1)%tabs.length;sel(tabs[idx].dataset.spot)},3800)}).observe(w)}});
/* results filter */
const fch=$$('.fchip');fch.forEach(c=>c.addEventListener('click',()=>{fch.forEach(x=>x.setAttribute('aria-pressed',x===c));const f=c.dataset.f;$$('.ba-item').forEach(it=>it.hidden=!(f==='all'||it.dataset.tag===f))}));
/* lightbox */
const lb=$('#tlb');if(lb){const items=$$('.gal-i'),im=$('img',lb),fc=$('figcaption',lb);let i=0,prev=null;
 const show=k=>{i=(k+items.length)%items.length;const it=items[i],src=$('img',it);im.src=it.dataset.full;im.alt=src.alt;fc.textContent=src.alt};
 const open=k=>{prev=document.activeElement;show(k);lb.hidden=false;document.body.style.overflow='hidden';$('.tlb-x',lb).focus()};
 const close=()=>{lb.hidden=true;im.removeAttribute('src');document.body.style.overflow='';prev&&prev.focus()};
 items.forEach((it,k)=>it.addEventListener('click',()=>open(k)));$('.tlb-x',lb).onclick=close;$('.tlb-p',lb).onclick=()=>show(i-1);$('.tlb-n',lb).onclick=()=>show(i+1);
 lb.addEventListener('click',e=>{if(e.target===lb)close()});
 lb.addEventListener('keydown',e=>{if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(i-1);if(e.key==='ArrowRight')show(i+1);if(e.key==='Tab'){const f=$$('button',lb);const a=f.indexOf(document.activeElement);if(e.shiftKey&&a<=0){e.preventDefault();f[f.length-1].focus()}else if(!e.shiftKey&&a===f.length-1){e.preventDefault();f[0].focus()}}});
 let sx=null;lb.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});lb.addEventListener('touchend',e=>{if(sx==null)return;const d=e.changedTouches[0].clientX-sx;if(Math.abs(d)>50)show(i+(d<0?1:-1));sx=null})}
/* estimate form -> mailto (sends nothing itself) */
const fm=$('form.estf');if(fm){fm.addEventListener('submit',e=>{e.preventDefault();const d=new FormData(fm),out=$('.f-out',fm);
 if(!d.get('name')||!d.get('phone')){out.textContent='Please add your name and phone number.';return}
 const sv=d.getAll('svc');const body=`Hi, I'd like a free estimate.\n\nName: ${d.get('name')}\nPhone: ${d.get('phone')}\nArea: ${d.get('area')}\nStreet or neighborhood: ${d.get('where')||'-'}\nServices: ${sv.length?sv.join(', '):'Not sure yet'}\n\n${d.get('msg')||''}\n\n(I'll attach a photo or two.)`;
 fm._mail='mailto:eastfloridapressurewashing@yahoo.com?subject='+encodeURIComponent('Estimate request - '+d.get('name'))+'&body='+encodeURIComponent(body);
 out.textContent='Opening your email app… If nothing opens, call (904) 240-8705.';location.href=fm._mail})}
})();
