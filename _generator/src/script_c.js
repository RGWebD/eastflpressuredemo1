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
