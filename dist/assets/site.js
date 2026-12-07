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


(() => {
  const widget = document.createElement('div');
  widget.className = 'rev-chat';
  widget.innerHTML = `<section hidden aria-label="Revixly chat"><header><strong>Ask Revixly</strong><button type="button" aria-label="Close chat">×</button></header><div class="chat-body"><p>Ask about services, fees, or qualified introductions.</p><div role="log" aria-live="polite"></div><div class="chat-options"><button>Services</button><button>Fees</button><button>Request a review</button></div><form><label>Your question<input required maxlength="500" autocomplete="off"></label><button>Ask</button></form><form hidden class="chat-lead"><label>Your email<input type="email" required maxlength="254"></label><label>What would you like help with?<textarea required maxlength="900"></textarea></label><button>Open email draft</button><small>Send the draft in your email app to reach info@revixly.com.</small></form></div></section><button class="chat-launch" aria-expanded="false">Ask Revixly</button>`;
  document.body.append(widget);
  const panel = widget.querySelector('section'), launch = widget.querySelector('.chat-launch');
  const [question, lead] = widget.querySelectorAll('form');
  const field = question.querySelector('input'), log = widget.querySelector('[role="log"]');
  function toggle(open) {
    panel.hidden = !open;
    launch.setAttribute('aria-expanded', String(open));
    (open ? field : launch).focus();
  }
  launch.onclick = () => toggle(panel.hidden);
  widget.querySelector('header button').onclick = () => toggle(false);
  widget.onkeydown = event => { if (event.key === 'Escape') toggle(false); };
  function answer(query) {
    const topics = [
      [/price|pricing|cost|fees?|monthly|budget/i, 'There is a one-time setup fee. After setup, there is no monthly service fee for the agreed digital presence work. We agree on a budget and fee per qualified introduction before starting.'],
      [/qualif|introduction|leads?/i, 'We agree on fit with you, then personally check the prospect’s needs, location, and interest before making an introduction.'],
      [/property|landlord|rental/i, 'For property managers, we help rental owners find your expertise and qualify introductions by location, property type, unit count, and interest.'],
      [/service|marketing|seo|reviews|social|listing/i, 'We improve websites and listings, manage review requests, and turn customer questions into FAQs, articles, and social posts.'],
      [/address|located|phone|contact/i, 'Reach us at +1 (409) 302-2693 or info@revixly.com. Our address is 1007 N Orange St., 4th Floor, Suite #5702, Wilmington, DE 19801.']
    ];
    const review = /request|book|demo|meeting|15.minute/i.test(query);
    const match = topics.find(([pattern]) => pattern.test(query));
    const response = document.createElement('p');
    response.textContent = review ? 'Tell us about your business to request a 15-minute review.' : match ? match[1] : 'Our team can help with that question. Send it to us below.';
    log.replaceChildren(response);
    lead.hidden = !review && !!match;
    if (!lead.hidden && !review) lead.querySelector('textarea').value = query;
    if (review && !lead.querySelector('textarea').value) lead.querySelector('textarea').value = 'I would like a 15-minute website review.';
  }
  widget.querySelectorAll('.chat-options button').forEach(button => button.onclick = () => answer(button.textContent));
  question.onsubmit = event => { event.preventDefault(); answer(field.value); field.value = ''; };
  lead.onsubmit = event => {
    event.preventDefault();
    const body = lead.querySelector('textarea').value + '\n\nReply to: ' + lead.querySelector('input').value;
    window.location.href = 'mailto:info@revixly.com?subject=Revixly%20website%20inquiry&body=' + encodeURIComponent(body);
  };
})();
