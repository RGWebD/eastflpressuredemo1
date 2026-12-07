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
