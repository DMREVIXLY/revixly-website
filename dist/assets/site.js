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
  widget.innerHTML = `<section hidden aria-label="Revixly chat"><header><strong>Ask Revixly</strong><button type="button" aria-label="Close chat">×</button></header><div class="chat-body"><div role="log" aria-live="polite"></div><div class="chat-options"><button>Services</button><button>Fees</button><button>Request a review</button></div><form><label>Your question<input required maxlength="500" autocomplete="off"></label><button>Ask</button></form><form hidden class="chat-lead"><label>Your email<input type="email" required maxlength="254"></label><label>What would you like help with?<textarea required maxlength="900"></textarea></label><small>By sending, you agree that Revixly can reply about this inquiry. <a href="/privacy/">Privacy notice</a></small><button>Send my inquiry</button><p role="status"></p></form></div></section><button class="chat-launch" aria-expanded="false">Ask Revixly</button>`;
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
  const quickBook = document.createElement('a');
  quickBook.href = document.querySelector('.nav-actions .primary').href;
  quickBook.className = 'chat-book';
  quickBook.textContent = 'Book my website review';
  widget.querySelector('.chat-options').append(quickBook);
  let industry = '';
  let awaiting = '';
  const history = [];
  function say(who, words) {
    const line = document.createElement('p');
    const speaker = document.createElement('strong');
    speaker.textContent = who + ' · ';
    line.append(speaker, document.createTextNode(words));
    log.append(line);
    history.push(who + ': ' + words);
    log.scrollTop = log.scrollHeight;
  }
  say('Revixly', 'Hi! What would you like help with today? You can ask me about getting found online, attracting customers, or how our fees work.');
  function answer(raw) {
    const query = raw.trim();
    if (!query) return;
    say('You', query);
    if (/property manag|rental|landlord/i.test(query)) industry = 'property management';
    if (/hvac|heating|cooling/i.test(query)) industry = 'HVAC';
    if (/remodel|design.build|renovation/i.test(query)) industry = 'remodeling';
    const yes = /^(yes|yeah|yep|sure|please|ok|okay|sounds good|go ahead)\b/i.test(query);
    const previous = awaiting;
    awaiting = '';
    lead.hidden = true;
    let reply;
    if (/book|schedule|meeting|request a review|15.minute|talk to|human|email my/i.test(query) || (yes && previous === 'review')) {
      reply = 'Add your email and the question you’d like Revixly to answer. You can review the note before sending.';
      lead.hidden = false;
      lead.querySelector('textarea').value = history.filter(line => line.startsWith('You: ')).slice(-3).map(line => line.slice(5)).join(' — ').slice(0,900);
    } else if (/price|pricing|cost|fees?|monthly|budget|how much/i.test(query)) {
      reply = 'There’s a one-time setup fee. After that, there’s no monthly service fee for the agreed digital presence work. We agree on your budget and the fee per qualified introduction upfront. Want to know what counts as qualified?';
      awaiting = 'qualify';
    } else if (/qualif|introduc|leads?/i.test(query) || (yes && previous === 'qualify')) {
      reply = industry === 'property management' ? 'We speak with the owner about location, property type, unit count, and interest in speaking with you. You agree on the criteria first.' : 'We speak with the prospect, confirm their needs and location, and check that they want to talk with your team. You agree on the criteria first.';
      reply += ' Would you like to discuss your criteria in a 15-minute review?';
      awaiting = 'review';
    } else if (/address|located|phone|contact|email/i.test(query)) {
      reply = 'You can call +1 (409) 302-2693 or email info@revixly.com. Our address is 1007 N Orange St., 4th Floor, Suite #5702, Wilmington, DE 19801.';
    } else if (/services?|marketing|what do you do|help my business/i.test(query) && !industry) {
      reply = 'We fix gaps in websites and listings, manage review requests, and publish answers to the questions customers ask. What kind of business do you run?';
      awaiting = 'industry';
    } else if (/reviews?|seo|google|listing|visibility|social|website/i.test(query)) {
      reply = /reviews?/i.test(query) ? 'We help you ask customers for honest reviews after the work is done.' : /social/i.test(query) ? 'We turn the questions your customers ask into social posts that show what your team does best.' : 'We compare your website and listings, correct conflicting details, and make your services easier to find.';
      reply += ' Would you like us to look at your website together for 15 minutes?';
      awaiting = 'review';
    } else if (previous === 'industry' || /hvac|heating|cooling|property manag|rental|landlord|remodel|renovation|design.build/i.test(query)) {
      reply = industry === 'remodeling' ? 'For remodelers, we connect project portfolios to consultations and check scope, location, budget expectations, and timing.' : industry === 'property management' ? 'For property managers, we help owners discover what your team does and personally qualify owner inquiries.' : industry === 'HVAC' ? 'For HVAC teams, we can make service areas and repair options clearer to homeowners searching nearby.' : 'Thanks. We can start by reviewing what a prospective customer sees when they look you up.';
      reply += ' Is your priority getting found online or getting qualified introductions?';
    } else if (/^(hi|hey|hello|thanks|no)\b/i.test(query)) {
      reply = 'What would you like to explore? I can help with visibility, reviews, qualified introductions, or pricing.';
    } else {
      reply = 'I don’t have a specific answer to that yet. Would you like to pass your question to our team?';
      awaiting = 'review';
    }
    say('Revixly', reply);
  }
  widget.querySelectorAll('.chat-options button').forEach(button => button.onclick = () => answer(button.textContent));
  question.onsubmit = event => { event.preventDefault(); answer(field.value); field.value = ''; };
  const submit = lead.querySelector('button');
  const receipt = lead.querySelector('[role="status"]');
  let submissionId = crypto.randomUUID();
  lead.addEventListener('input', () => {
    submissionId = crypto.randomUUID();
    receipt.textContent = '';
  });
  lead.onsubmit = async event => {
    event.preventDefault();
    if (submit.disabled) return;
    submit.disabled = true;
    receipt.textContent = 'Sending…';
    const controller = new AbortController();
    const timeout = window.setTimeout(() => controller.abort(), 15000);
    try {
      const response = await fetch('https://kcsrmcywcmyyznjfbiue.supabase.co/rest/v1/rpc/submit_website_inquiry', {
        method: 'POST',
        headers: {apikey: 'sb_publishable_PdZEXgk9XqmWk-oWL7-lrw_szGxqgP9', 'Content-Type': 'application/json'},
        signal: controller.signal,
        body: JSON.stringify({
          submission_id: submissionId,
          reply_email: lead.querySelector('input').value.trim(),
          note: lead.querySelector('textarea').value.trim(),
          page_path: location.pathname,
          campaign_name: new URL(location.href).searchParams.get('utm_campaign')?.slice(0,100) || ''
        })
      });
      if (!response.ok) throw new Error('Submission failed');
      lead.reset();
      lead.hidden = true;
      receipt.textContent = '';
      submissionId = crypto.randomUUID();
      say('Revixly', 'Your inquiry reached our team. We can reply at the email you supplied. You can also choose a meeting time above.');
      field.focus();
    } catch {
      receipt.textContent = 'Delivery could not be confirmed. Retry here or email info@revixly.com.';
    } finally {
      clearTimeout(timeout);
      submit.disabled = false;
    }
  };
})();

// Carry outreach campaign labels into Calendly for the sales team’s booking report.
(() => {
  const incoming = new URL(location.href).searchParams;
  const fields = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term'];
  for (const anchor of document.querySelectorAll('a[href]')) {
    const target = new URL(anchor.href);
    const calendar = target.hostname === 'calendly.com';
    if (!calendar && (target.origin !== location.origin || target.pathname === location.pathname)) continue;
    for (const field of fields) {
      const value = incoming.get(field);
      if (value && !target.searchParams.has(field)) target.searchParams.set(field, value.slice(0,100));
    }
    if (calendar && !target.searchParams.has('utm_content')) {
      target.searchParams.set('utm_content', location.pathname.replaceAll('/', '-') || 'home');
    }
    anchor.href = target.href;
  }
})();
