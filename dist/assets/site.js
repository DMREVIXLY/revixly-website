(() => {
  'use strict';
  document.documentElement.classList.add('js');
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  const header = document.querySelector('.site-header');
  const toggle = document.querySelector('.mobile-toggle');
  const menu = document.getElementById('mobile-nav');
  const serviceMenu = document.querySelector('.service-menu');
  const closeMenu = () => { if (!toggle || !menu) return; toggle.setAttribute('aria-expanded','false'); toggle.setAttribute('aria-label','Open navigation'); menu.hidden=true; document.body.classList.remove('menu-open'); };
  toggle?.addEventListener('click', () => { const open=toggle.getAttribute('aria-expanded')==='true'; toggle.setAttribute('aria-expanded',String(!open)); toggle.setAttribute('aria-label',open?'Open navigation':'Close navigation'); menu.hidden=open; document.body.classList.toggle('menu-open',!open); });
  menu?.querySelectorAll('a').forEach(a=>a.addEventListener('click',closeMenu));
  document.addEventListener('keydown', e=>{if(e.key==='Escape'){closeMenu();if(serviceMenu)serviceMenu.open=false;}});
  document.addEventListener('click', e=>{if(serviceMenu && !serviceMenu.contains(e.target))serviceMenu.open=false;});
  window.addEventListener('resize',()=>{if(innerWidth>950)closeMenu();},{passive:true});
  const revealEls=document.querySelectorAll('.intro-grid,.section-head,.service-row,.workflow-grid>div,.workspace-copy,.faq-grid,.closing-inner,.deliverable-grid>article,.related-grid>a,.about-intro,.contact-options>a');
  if ('IntersectionObserver' in window && !reduced.matches) {
    const observer=new IntersectionObserver(entries=>entries.forEach(entry=>{if(entry.isIntersecting){entry.target.classList.add('visible');observer.unobserve(entry.target);}}),{threshold:.1,rootMargin:'0px 0px 35px 0px'});
    revealEls.forEach(el=>{el.classList.add('reveal');observer.observe(el);});
  }
  const story=document.querySelector('.story-section');
  const stepButtons=[...document.querySelectorAll('.story-step')];
  const panels=[...document.querySelectorAll('.story-panel')];
  let activeStep=0, scrollTick=false;
  function showStep(n){activeStep=n;stepButtons.forEach((el,i)=>{el.classList.toggle('active',i===n);el.setAttribute('aria-pressed',String(i===n));});panels.forEach((el,i)=>{el.classList.toggle('active',i===n);el.setAttribute('aria-hidden',String(i!==n));});document.querySelectorAll('.step-dots i').forEach((el,i)=>el.classList.toggle('active',i===n));}
  stepButtons.forEach((button,i)=>button.addEventListener('click',()=>showStep(i)));
  if(story)showStep(0);
  function onScroll(){header?.classList.toggle('scrolled',window.scrollY>20);if(story && innerWidth>950 && !reduced.matches){const bounds=story.getBoundingClientRect();const available=bounds.height-innerHeight+80;const p=Math.min(1,Math.max(0,(80-bounds.top)/Math.max(1,available)));const next=Math.min(2,Math.floor(p*3));if(bounds.top<90&&bounds.bottom>innerHeight-30&&next!==activeStep)showStep(next);}scrollTick=false;}
  window.addEventListener('scroll',()=>{if(!scrollTick){requestAnimationFrame(onScroll);scrollTick=true;}},{passive:true});onScroll();
  const tabs=[...document.querySelectorAll('[data-tab]')];
  function selectTab(button,focus=false){tabs.forEach(t=>{const active=t===button;t.setAttribute('aria-selected',String(active));t.tabIndex=active?0:-1;const p=document.getElementById(t.getAttribute('aria-controls'));if(p)p.hidden=!active;});if(focus)button.focus();}
  tabs.forEach((button,i)=>{button.addEventListener('click',()=>selectTab(button));button.addEventListener('keydown',e=>{let next;if(e.key==='ArrowRight'||e.key==='ArrowDown')next=(i+1)%tabs.length;if(e.key==='ArrowLeft'||e.key==='ArrowUp')next=(i+tabs.length-1)%tabs.length;if(e.key==='Home')next=0;if(e.key==='End')next=tabs.length-1;if(next!==undefined){e.preventDefault();selectTab(tabs[next],true);}});});
  const approve=document.getElementById('approve-post'), edit=document.getElementById('edit-post'), reset=document.getElementById('reset-demo'), editPanel=document.getElementById('edit-panel'), status=document.getElementById('approval-status'), count=document.getElementById('pending-count'), feedback=document.querySelector('.demo-feedback'), note=document.getElementById('edit-note');
  function message(text){if(feedback)feedback.textContent=text;}
  approve?.addEventListener('click',()=>{status.textContent='Approved in this demonstration';count.textContent='0 posts';approve.disabled=true;approve.textContent='Sample post approved';editPanel.hidden=true;edit.setAttribute('aria-expanded','false');reset.hidden=false;message('Demo approval saved for this page session. No content was published.');});
  edit?.addEventListener('click',()=>{const open=edit.getAttribute('aria-expanded')==='true';edit.setAttribute('aria-expanded',String(!open));editPanel.hidden=open;if(!open)note.focus();});
  document.getElementById('save-edit')?.addEventListener('click',()=>{if(!note.value.trim()){message('Add a short note describing the change you’d like.');note.focus();return;}status.textContent='Changes requested in this demonstration';count.textContent='1 post';approve.disabled=false;approve.innerHTML='Approve sample post <span aria-hidden="true">✓</span>';editPanel.hidden=true;edit.setAttribute('aria-expanded','false');reset.hidden=false;message('Your demo feedback is recorded for this page session. Nothing was sent to Revixly.');});
  reset?.addEventListener('click',()=>{status.textContent='Awaiting your review';count.textContent='1 post';approve.disabled=false;approve.innerHTML='Approve sample post <span aria-hidden="true">✓</span>';note.value='';editPanel.hidden=true;edit.setAttribute('aria-expanded','false');reset.hidden=true;message('The demonstration has been reset.');});
})();
