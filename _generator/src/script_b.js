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
