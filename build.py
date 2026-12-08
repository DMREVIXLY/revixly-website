from pathlib import Path
from html import escape
from urllib.parse import quote
import json, shutil
ROOT=Path(__file__).parent; DIST=ROOT/'dist'; A=DIST/'assets'; A.mkdir(parents=True,exist_ok=True)
# Brand assets are committed in dist/assets.
BOOK='https://calendly.com/revixly-info/revixly-website-review'; APP='https://app.revixly.com/'
ICONS={
 'arrow':'<path d="M5 12h14M13 6l6 6-6 6"/>',
 'spark':'<path d="m12 3 2.5 6.5L21 12l-6.5 2.5L12 21l-2.5-6.5L3 12l6.5-2.5Z"/>',
 'social':'<rect x="4" y="4" width="16" height="16" rx="5"/><circle cx="12" cy="12" r="3.5"/><path d="M17.5 6.5h.01"/>',
 'reviews':'<path d="m12 3 2.8 5.8 6.4.9-4.6 4.5 1.1 6.3L12 17.5l-5.7 3 1.1-6.3-4.6-4.5 6.4-.9Z"/>',
 'search':'<circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 5 5M8 10.5h5M10.5 8v5"/>',
 'chat':'<path d="M20 11a8 8 0 0 1-8 8H4l1.5-4A8 8 0 1 1 20 11Z"/><path d="M8 10h8M8 13h5"/>',
 'sms':'<rect x="6" y="2.5" width="12" height="19" rx="3"/><path d="M10 18h4M9 7h6M9 10h4"/>',
 'check':'<path d="m5 12 4 4L19 6"/>',
 'grid':'<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
 'clock':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'mail':'<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 6 8 7 8-7"/>',
 'globe':'<circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18"/>',
 'play':'<path d="m9 5 10 7-10 7Z"/>',
 'menu':'<path d="M4 7h16M4 12h16M4 17h16"/>',
 'chevron':'<path d="m6 9 6 6 6-6"/>',
}
def icon(name,cls=''):
 return f'<svg class="icon {cls}" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'
def link(text,href,kind='primary'):
 return f'<a class="button {kind}" href="{href}">{text}{icon("arrow")}</a>'
def logo():return '<a class="brand" href="/" aria-label="Revixly home"><span class="brand-crop"><img src="/assets/brand.png" alt="Revixly" width="1024" height="384" style="height:auto"></span></a>'
SERVICES=[
 dict(slug='social',title='Social Media Management for Service Businesses',name='Social media',tag='A presence worth following.',desc='Stay active, relevant, and recognizable with social content managed for you.',icon='social',num='01',heading='Social media management<br>for <em>service businesses.</em>',intro='Turn good intentions into a consistent social presence. We help plan, create, and manage content, while you stay close to what goes out.',eyebrow='SOCIAL MEDIA, MANAGED',benefit='Keep showing up. Keep your time.',detail='A busy week should not mean another quiet week on your social profiles. Build a publishing rhythm that reflects your business and gives people a reason to remember you.',deliver=[('A plan with a purpose','A content direction shaped around your services, audience, and priorities.'),('Content that sounds like you','Captions and creative built around your business, with your feedback in the process.'),('A clear approval workflow','Review upcoming content and request changes before approved posts are scheduled.'),('A useful view of progress','See the work being done and discuss what to improve next.')],steps=[('Align','We learn your business, voice, and goals.'),('Create & review','We prepare content for your feedback and approval.'),('Publish & refine','Approved content is scheduled and the next cycle improves on what we learn.')],faq=[('Which social channels can you help with?','We discuss your current Instagram, Facebook, LinkedIn, and other business profiles, then confirm the supported channels and scope in your proposal.'),('Do I get to approve the content?','An approval process is part of the proposed workflow. We agree on reviewers, timing, and how revisions are handled before work starts.'),('Do I need to provide photos?','Real photos and short videos of your work make content more specific. We will agree on what you can supply and what creative support is included.'),('How many posts are included?','Content volume, channels, and reporting are tailored to your agreed plan. Your proposal will state the deliverables clearly.')]),
 dict(slug='reviews',title='Review & Business Listing Management',name='Reviews & listings',tag='Make trust easier to earn.',desc='Build a clearer reputation and more consistent business information.',icon='reviews',num='02',heading='Review and listing<br><em>management.</em>',intro='Help customers find accurate information, share genuine feedback, and understand what makes your business worth choosing.',eyebrow='REVIEWS & LISTINGS',benefit='Confidence starts before the first call.',detail='People check the details. Your hours, services, location, and customer feedback should tell a consistent story wherever they find you.',deliver=[('A reputation baseline','Understand the profiles, business details, and feedback that deserve attention.'),('A review request process','Create a practical way to invite honest feedback after customer interactions.'),('Accurate business information','Prioritize corrections to the listings and directories included in your plan.'),('Thoughtful review responses','Agree on a response process and tone for both praise and concerns.')],steps=[('Review','We assess your current profiles and information.'),('Organize','We agree on listing corrections and feedback workflows.'),('Maintain','We review activity and keep improving the process.')],faq=[('Can you guarantee five-star reviews?','No. Reviews should reflect genuine customer experiences. The goal is a consistent process for honest feedback, not a guaranteed rating.'),('Which directories are included?','We confirm the relevant profiles, supported directories, and access requirements in your proposal.'),('Can you remove negative reviews?','We do not promise removal. We can help assess feedback and discuss response or reporting options where platform rules permit.'),('Can this cover more than one location?','Yes, we can discuss a location-by-location scope, with clear responsibilities and reporting for each.')]),
 dict(slug='seo-geo',title='Local SEO Services for Service Businesses',name='SEO & AI visibility',tag='Be there when people look.',desc='Strengthen how your business appears in search and AI-assisted discovery.',icon='search',num='03',heading='Local SEO for<br><em>service businesses.</em>',intro='Give search engines, AI systems, and prospective customers a clearer understanding of your business with useful content and better website foundations.',eyebrow='SEO + GENERATIVE ENGINE OPTIMIZATION',benefit='Make your expertise easier to discover.',detail='Start with the questions your customers actually ask. Build useful pages, accurate information, and content that makes your services easier to understand.',deliver=[('Search and content priorities','Identify the service, location, and customer questions your website should address.'),('Stronger website foundations','Review page structure, clarity, metadata, and technical issues within your scope.'),('Useful content','Develop service content, FAQs, and articles around relevant customer needs.'),('Progress you can discuss','Review agreed search and content measures, with priorities for the next cycle.')],steps=[('Understand','We assess your site and the searches that matter.'),('Improve','We prioritize the highest-value content and site work.'),('Learn','We review progress and adapt the next set of improvements.')],faq=[('What does GEO mean?','Generative Engine Optimization is work intended to make business information clearer and more useful for AI-assisted discovery. It complements traditional search optimization.'),('Can you guarantee a ranking or an AI mention?','No. Search rankings and AI answers are controlled by third-party systems and can change. We focus on useful content, accurate information, and sound website practices.'),('How soon will I see results?','Timing depends on your starting point, competition, and the agreed work. We establish a baseline and review progress rather than promise a fixed ranking date.'),('Will you need website access?','Some changes require access or help from your website administrator. We confirm that before work begins.')]),
 dict(slug='ai-chatbot',title='AI Website Chatbots for Service Businesses',name='AI website chatbot',tag='Give every inquiry a next step.',desc='Help visitors get answers and share what they need, even after hours.',icon='chat',num='04',heading='AI website chatbots for<br><em>service businesses.</em>',intro='Explore a website assistant shaped around your services, frequently asked questions, and lead handoff process.',eyebrow='AI WEBSITE CHATBOT',benefit='Keep the conversation moving.',detail='A visitor may need one answer before taking the next step. Plan an assistant that helps with common questions and makes it clear when a person should take over.',deliver=[('Your business knowledge','Build a clear source of approved services, FAQs, and helpful information.'),('A practical lead flow','Agree on what information to collect and where inquiries should go.'),('A human handoff','Define how questions outside the assistant’s scope reach your team.'),('A website fit check','Confirm compatibility, setup requirements, and supported integrations.')],steps=[('Map the questions','We identify the answers and handoffs visitors need.'),('Configure & review','We shape the assistant and review representative conversations.'),('Launch with a process','We agree on monitoring and updates before going live.')],faq=[('Will it know everything about my business?','No. It needs accurate, approved information and clear limits. Business details should be reviewed and updated as your services change.'),('Can it book appointments?','Scheduling depends on your calendar system and supported integrations. We confirm the exact booking or handoff behavior before committing to it.'),('Can I see it before installation?','Use the interactive workspace preview for an illustrative flow, then book a walkthrough to discuss a configuration for your business.'),('Is it a replacement for my team?','It can support routine questions and inquiry capture. Complex, sensitive, or unusual requests should have a clear route to a person.')]),
 dict(slug='mass-texting',title='Customer Text Messaging for Service Businesses',name='Customer messaging',tag='Reconnect at the right moment.',desc='Plan useful reminders, follow-ups, and campaigns for opted-in customers.',icon='sms',num='05',heading='Customer text messaging for<br><em>service businesses.</em>',intro='Bring more structure to customer reminders, follow-ups, and reactivation campaigns with a messaging approach built around your business.',eyebrow='SMS & CUSTOMER MESSAGING',benefit='Make the next conversation count.',detail='A timely reminder or relevant message can give customers a reason to return. Start with a clear audience, a useful message, and a plan for handling replies.',deliver=[('Purposeful campaigns','Define the audience and goal for reminders, follow-ups, or reactivation.'),('Clear, useful messages','Prepare concise copy with a straightforward next step.'),('Audience and reply planning','Confirm contact permissions, exclusions, and who handles incoming responses.'),('Campaign visibility','Agree on which delivery, response, and outcome measures can be tracked.')],steps=[('Plan','We establish your campaign goal and audience.'),('Prepare','We review messages, permissions, and the response workflow.'),('Send & learn','Agreed campaigns run through supported tools and results inform the next one.')],faq=[('Is this for cold texting purchased lists?','Our proposed messaging workflows focus on customers who have agreed to receive the relevant messages. Audience eligibility and platform requirements must be confirmed before sending.'),('Can customers reply?','Reply handling depends on the selected platform and configuration. We agree on ownership and routing during setup.'),('Are message fees included?','Campaign scope, platform charges, and any usage-based fees are explained in the proposal.'),('Can you connect to my current tools?','Bring the tools you use to the consultation. We will confirm supported connections before proposing an implementation.')])]

def header():
 items=''.join(f'<a href="/platform/{s["slug"]}/"><span class="menu-icon">{icon(s["icon"])}</span><span>{s["name"]}<small>{s["tag"]}</small></span>{icon("arrow")}</a>' for s in SERVICES)
 return f'''<a class="skip" href="#main">Skip to content</a><header class="site-header"><div class="nav-wrap">{logo()}<nav class="desktop-nav" aria-label="Main navigation"><details class="service-menu"><summary>Services {icon('chevron')}</summary><div class="mega-menu">{items}</div></details><a href="/#how-it-works">How it works</a><a href="/#industries">Industries</a><a href="/about/">Our approach</a></nav><div class="nav-actions"><a class="login-link" href="{APP}">Client login</a>{link('Book my website review',BOOK,'primary small')}<button class="mobile-toggle" aria-label="Open navigation" aria-controls="mobile-nav" aria-expanded="false">{icon('menu')}</button></div></div><nav id="mobile-nav" class="mobile-nav" aria-label="Mobile navigation" hidden>{review_link()}{''.join(f'<a href="/platform/{s["slug"]}/">{s["name"]}</a>' for s in SERVICES)}<a href="/#industries">Industries</a><a href="/about/">Our approach</a><a href="{APP}">Client login</a></nav></header>'''

STREET = '1007 N Orange St.'
SUITE = '4th Floor, Suite #5702'
CITY_LINE = 'Wilmington, Delaware 19801'
PHONE = '+1 (409) 302-2693'
TEL = '+14093022693'
EMAIL = 'info@revixly.com'
MAP_QUERY = quote(f'{STREET}, {SUITE}, {CITY_LINE}, United States', safe='')
MAP_URL = f'https://www.google.com/maps/search/?api=1&amp;query={MAP_QUERY}'

def contact_details():
    return f'''<address class="company-contact">
    <span>{STREET}<br>{SUITE}<br>{CITY_LINE}<br>United States</span>
    <a href="tel:{TEL}">{PHONE}</a>
    <a href="mailto:{EMAIL}">{EMAIL}</a>
    <a class="text-link" href="{MAP_URL}">Open in Google Maps</a>
    </address>'''

def footer():
 return f'''<footer><div class="container footer-main"><div class="footer-brand">{logo()}<p>Hands-on marketing and qualified introductions for service businesses.</p>{contact_details()}</div><div><span class="footer-label">EXPLORE</span>{''.join(f'<a href="/platform/{s["slug"]}/">{s["name"]}</a>' for s in SERVICES)}</div><div><span class="footer-label">REVIXLY</span><a href="/about/">Our approach</a><a href="/platform/dashboard/">Workspace preview</a><a href="/contact/">Contact</a><a href="{APP}">Client login</a></div><div class="footer-note"><span class="footer-label">YOUR FIRST CONVERSATION</span><p>See what a potential customer finds when they look you up.</p>{link('Book my website review',BOOK,'text-button')}</div></div><div class="container footer-bottom"><span>© 2026 Revixly, LLC</span><div><a href="/privacy/">Privacy</a><a href="/terms/">Website terms</a><a href="#top">Back to top ↑</a></div></div></footer>'''

def cta():
    return f'''<section class="closing section"><div class="container closing-inner"><h2>What would we fix on <em>your website?</em></h2><div class="closing-bottom"><p>Bring your website and the kind of work you want to win. Leave with one issue, one recommended fix, and a way to measure it.</p>{review_link()}</div></div></section>'''

def faq(items):return '<div class="faq-list">'+''.join(f'<details><summary>{escape(q)}<span>+</span></summary><p>{escape(a)}</p></details>' for q,a in items)+'</div>'

def doc(title,description,body,path='/',extra=''):
 return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#f5fafc"><title>{escape(title)}</title><meta name="description" content="{escape(description)}"><link rel="canonical" href="https://www.revixly.com{path}"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(description)}"><meta property="og:type" content="website"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="preload" href="/assets/manrope.ttf" as="font" type="font/ttf" crossorigin><link rel="stylesheet" href="/assets/site.css">{extra}<script src="/assets/site.js" defer></script></head><body id="top">{header()}<main id="main">{body}</main>{footer()}</body></html>'''

def write(path,text):
 p=DIST/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text)

PROPERTY = '/property-management/'
REMODEL = '/remodeling/'
REVIEW = '/book-demo/'

def review_link():
    return link('Book my website review', BOOK)

def opportunity_model():
    return '''<section class="offer-model section" id="fees"><div class="container model-layout">
    <div><span class="eyebrow">HOW FEES WORK</span><h2>One setup fee.<br>Then pay per qualified introduction.</h2></div>
    <div><p>We start with one priority service and market. The setup covers the initial fixes and campaign work we agree on. After setup, we manage the agreed digital presence work without a monthly service fee.</p>
    <p>Before we begin, we agree on your budget, which introductions are billable, and how to handle duplicates or inquiries outside your criteria. Your team handles the sales conversation.</p></div>
    </div></section>'''

def outcome_section(title, detail, stages):
    return f'''<section class="section outcome-section"><div class="container model-layout">
    <div><h2>{escape(title)}</h2><p>{escape(detail)}</p></div>
    <ol class="outcome-stages">{''.join(f'<li>{escape(stage)}</li>' for stage in stages)}</ol>
    </div></section>'''

def industry_links():
    return '''<nav class="market-links" aria-label="Explore your industry" id="industries">
    <a href="/hvac/">HVAC</a><a href="/property-management/">Property management</a>
    <a href="/remodeling/">Remodeling</a></nav>'''

def review_offer():
    return f'''<section class="review-close"><div class="container review-close-inner"><div>
    <h2>What would we fix on <em>your website?</em></h2>
    <p>Bring your website and the kind of work you want to win. We’ll show you one issue, the change we’d make, and how to measure it.</p>
    </div>{review_link()}</div></section>'''

def hvac_sample():
    return '''<section class="proof-section" id="redesign"><div class="container study-grid">
    <div class="study-caption"><span class="eyebrow">SAMPLE WEBSITE REVIEW · HVAC</span>
    <h2>One missing detail can stop an estimate request.</h2>
    <p><strong>What the homeowner sees</strong><br>“Heat pump installation.” They still have to call to learn whether you serve their town.</p>
    <p><strong>What we’d change</strong><br>Put the service area beside the estimate button, where the homeowner is making that decision.</p>
    <p><strong>What we’d measure</strong><br>How many visitors request an in-area estimate and how many estimates become booked jobs.</p></div>
    <figure class="review-figure"><img src="/assets/hvac-example.webp" width="900" height="640" alt="Technician working on an outdoor HVAC unit" loading="lazy">
    <figcaption><span class="eyebrow">ILLUSTRATIVE PAGE REWRITE</span><h3>Heat pump installation in Austin and Round Rock</h3><p>Tell us about your current system and the best time to discuss a replacement.</p>
    <span class="sample-action">Request a replacement estimate</span></figcaption></figure></div></section>'''

home = f'''<section class="conversion-hero"><div class="container conversion-grid"><div>
<span class="eyebrow">WEBSITE DESIGN &amp; LOCAL MARKETING</span>
<h1>Turn a customer’s search into <em>a conversation.</em></h1>
<p class="lede">Revixly improves what customers find when they look you up. We fix your website and listings, then qualify prospects against the work you want to win.</p>
{review_link()}{industry_links()}</div>
<aside class="review-note"><span class="eyebrow">YOUR WEBSITE REVIEW</span>
<h2>See your business the way your next customer does.</h2>
<p>Bring one service you want to sell. In 15 minutes, we’ll look at the path from Google to your website to the first inquiry.</p>
<p class="takeaway">Leave with one fix you can use and a way to tell whether it worked.</p></aside>
</div></section>{hvac_sample()}
<section class="engagement" id="how-it-works"><div class="container engagement-grid">
<div><span class="eyebrow">WORKING WITH REVIXLY</span><h2>From the first fix to the first introduction.</h2>
<p>Deepanshu Misra founded Revixly to help service businesses turn their expertise into reasons for customers to call. Our team handles the agreed changes and checks each prospect’s needs, location, and interest before an introduction.</p>
<details class="real-example"><summary>A change we made on our own site</summary><p>Our homepage booking link used to say “Find your next chapter.” We changed it to “Book my website review” and linked directly to a 15-minute calendar. We can now compare how many outreach recipients book and attend.</p></details><a class="text-link" href="/about/">Meet Revixly</a></div>
<div class="fee-note" id="fees"><h3>How fees work</h3><p>One setup fee covers the initial work. Then pay for introductions that meet your agreed criteria. There’s no monthly service fee for the agreed digital presence work.</p>
<p><strong>For example</strong>, if you only install in two counties, we agree on those boundaries before outreach. An inquiry outside them falls outside that qualification rule.</p>
<details id="services"><summary>Explore individual services</summary><div class="offer-services">{''.join(f'<a href="/platform/{item["slug"]}/">{escape(item["name"])} {icon("arrow")}</a>' for item in SERVICES)}</div></details></div>
</div></section>{review_offer()}'''

def market_page(label, heading, intro, question, observation, change, measure, fit, stages):
    return f'''<section class="offer-hero market-hero"><div class="container offer-grid"><div>
    <span class="eyebrow">{label}</span><h1>{heading}</h1><p class="lede">{intro}</p>
    <div class="hero-actions">{review_link()}</div>
    <p class="review-promise">Bring your site. Leave with one fix and a way to measure it.</p></div>
    <aside class="field-note"><span class="eyebrow">A CUSTOMER’S QUESTION</span><h2>{question}</h2>
    <p>{fit}</p></aside></div></section>
    <section class="market-study"><div class="container"><span class="eyebrow">ILLUSTRATIVE REVIEW</span><h2>What we’d look for on your site</h2>
    <dl class="sample-notes"><div><dt>What the customer sees</dt><dd>{observation}</dd></div>
    <div><dt>What we’d change</dt><dd>{change}</dd></div><div><dt>What we’d measure</dt><dd>{measure}</dd></div></dl></div></section>
    {outcome_section('What your team can track', 'We check fit before the introduction. Your team shares the outcome so we can see what became business.', stages)}
    {opportunity_model()}{review_offer()}'''

market_pages = [
    ('hvac', 'HVAC Marketing & Qualified Customer Introductions | Revixly',
     'Website reviews and local marketing for HVAC contractors who want more in-area estimates.',
     'FOR HVAC CONTRACTORS', 'Can homeowners tell you’re the right crew <em>before they call?</em>',
     'Show us one job you want more of. We’ll review how a homeowner finds that service, checks your coverage, and requests an estimate.',
     '“Can you replace my heat pump in Round Rock?”',
     'A replacement page explains the equipment but sends the homeowner elsewhere to check coverage.',
     'Show the towns you serve and put the estimate request alongside the equipment you install.',
     'Track in-area estimate requests, appointments held, and jobs booked.',
     'Before handing over an inquiry, we confirm service location, equipment or job type, timing, and interest in an estimate.',
     ['Qualified homeowner', 'Estimate held', 'Quote sent', 'Job booked']),
    ('property-management', 'Property Management Marketing & Owner Introductions | Revixly',
     'See how rental owners find your firm, and how Revixly qualifies owner consultations.',
     'FOR PROPERTY MANAGERS', 'Help rental owners see <em>why they should call you.</em>',
     'Walk through your website as an owner choosing a manager. We’ll identify one change that makes it easier to start a management conversation.',
     '“Who handles repairs when I live out of state?”',
     'An owner finds the tenant maintenance portal before they find an explanation of your management service.',
     'Explain who coordinates a repair and place an owner consultation link beside that answer.',
     'Track owner consultations, proposals, and the units signed.',
     'We confirm the rental location, property type, unit count, management need, and interest in speaking with you.',
     ['Qualified owner', 'Consultation held', 'Proposal sent', 'Units signed']),
    ('remodeling', 'Marketing for Remodelers & Design-Build Firms | Revixly',
     'Website and portfolio reviews for remodelers seeking qualified project consultations.',
     'FOR REMODELERS &amp; DESIGN-BUILD FIRMS', 'Turn a project someone admires into <em>a consultation.</em>',
     'Bring a project you want to repeat. We’ll follow the path from portfolio photo to inquiry and show you one improvement.',
     '“Could you do something like this in my kitchen?”',
     'A homeowner likes a finished kitchen but has to leave the gallery to explain which project caught their eye.',
     'Offer a “Discuss a similar project” link beside the photos and carry the project name into the inquiry.',
     'Track consultations that fit your scope and how many proposals turn into signed projects.',
     'We check project scope, location, budget expectations, timing, and interest in a consultation.',
     ['Qualified project', 'Consultation held', 'Proposal sent', 'Project signed'])
]
for slug, title, description, *details in market_pages:
    write(f'{slug}/index.html', doc(title, description, market_page(*details), f'/{slug}/'))

control = (ROOT / 'templates/hvac-control.html').read_text().replace('{BOOKING_URL}', BOOK)
write('hvac/overview/index.html', doc('HVAC marketing overview | Revixly',
    'Compare how Revixly works with HVAC contractors.', control, '/hvac/',
    extra='<meta name="robots" content="noindex,follow">'))
site_identity = {
    "@context": "https://schema.org",
    "@graph": [
        {"@type": "WebSite", "@id": "https://www.revixly.com/#website",
         "url": "https://www.revixly.com/", "name": "Revixly",
         "publisher": {"@id": "https://www.revixly.com/#organization"}},
        {"@type": "Organization", "@id": "https://www.revixly.com/#organization",
         "name": "Revixly", "legalName": "Revixly, LLC", "url": "https://www.revixly.com/",
         "email": EMAIL, "telephone": TEL,
         "address": {"@type": "PostalAddress", "streetAddress": f"{STREET}, {SUITE}",
                     "addressLocality": "Wilmington", "addressRegion": "DE",
                     "postalCode": "19801", "addressCountry": "US"}}
    ]
}
home_metadata = '<meta property="og:site_name" content="Revixly">' + f'<script type="application/ld+json">{json.dumps(site_identity)}</script>'
write('index.html',doc('Revixly | Websites, Marketing & Qualified Introductions','Revixly manages your website, listings, reviews, and content and personally qualifies introductions. One-time setup, then pay per qualified opportunity.',home,extra=home_metadata))

for s in SERVICES:
 other=[x for x in SERVICES if x!=s][:2]
 body=f'''<section class="service-hero section"><div class="container service-hero-grid"><div><a class="breadcrumb" href="/#services">Services / {s['name']}</a><span class="eyebrow">{s['eyebrow']}</span><h1>{s['heading']}</h1><p class="lede">{s['intro']}</p><div class="hero-actions">{review_link()}<a class="quiet-link" href="#included">Explore the service ↓</a></div></div><div class="service-feature"><span class="feature-icon">{icon(s['icon'])}</span><span class="eyebrow">{s['name'].upper()}</span><h2>{s['tag']}</h2><div class="service-feature-lines">{''.join(f'<span>{icon("check")}{escape(title)}</span>' for title,desc in s['deliver'][:3])}</div><span class="micro">Scope and supported tools agreed before work begins.</span></div></div></section><section class="section service-intro"><div class="container intro-grid"><span class="eyebrow">THE OPPORTUNITY</span><div><h2>{s['benefit']}</h2><p>{s['detail']}</p></div></div></section><section class="section deliverables" id="included"><div class="container"><span class="eyebrow">A PRACTICAL SCOPE</span><h2>Here’s where we can help.</h2><div class="deliverable-grid">{''.join(f'<article><span class="step-number">0{i+1}</span><h3>{title}</h3><p>{description}</p></article>' for i,(title,description) in enumerate(s['deliver']))}</div></div></section><section class="section workflow"><div class="container"><span class="eyebrow">HOW IT COMES TOGETHER</span><h2>Clear steps. Shared expectations.</h2><div class="workflow-grid">{''.join(f'<div><span class="step-number">0{i+1}</span><h3>{title}</h3><p>{description}</p></div>' for i,(title,description) in enumerate(s['steps']))}</div></div></section><section class="section faq-section"><div class="container faq-grid"><div><span class="eyebrow">BEFORE WE START</span><h2>Your questions,<br><em>answered.</em></h2></div>{faq(s['faq'])}</div></section><section class="section related"><div class="container"><span class="eyebrow">KEEP EXPLORING</span><div class="related-grid">{''.join(f'<a href="/platform/{x["slug"]}/">{icon(x["icon"])}<h3>{x["name"]}</h3><p>{x["desc"]}</p><span class="text-link">Explore service {icon("arrow")}</span></a>' for x in other)}</div></div></section>{cta()}'''
 write(f'platform/{s["slug"]}/index.html',doc(s['title']+' | Revixly',s['desc'],body,f'/platform/{s["slug"]}/'))

about=f'''<section class="section about-hero"><div class="container"><span class="eyebrow">OUR APPROACH</span><h1>Good businesses.<br>Real people.<br><em>Thoughtful work.</em></h1><div class="about-intro"><p class="lede">Revixly is an AI marketing agency that helps service businesses turn the expertise their customers already value into reasons for the next customer to call.</p><p>Running a business asks a lot of you. Keeping profiles active, details accurate, and conversations moving is another job in itself. We handle that work and personally qualify the business opportunities we introduce.</p></div></div></section><section class="section workflow"><div class="container"><span class="eyebrow">WHAT GUIDES US</span><div class="workflow-grid"><div><span class="step-number">01</span><h3>Clarity before complexity.</h3><p>Start with the business need. Agree on the scope. Make the next step easy to understand.</p></div><div><span class="step-number">02</span><h3>Your voice matters.</h3><p>Good marketing should feel like your business. Your knowledge and feedback belong in the process.</p></div><div><span class="step-number">03</span><h3>Useful technology. Human judgment.</h3><p>Tools can help move the work forward. People set the direction, review the details, and stay accountable.</p></div></div></div></section><section class="section"><div class="container intro-grid"><span class="eyebrow">A RELATIONSHIP, WITH A RHYTHM</span><div><h2>Know what’s happening.<br><em>Know what’s next.</em></h2><p>We agree on deliverables, feedback, and reporting before work begins. The goal is a working relationship where the responsibilities are clear and progress is easy to discuss.</p>{link('See the workspace preview','/platform/dashboard/','text-button')}</div></div></section>{cta()}'''
write('about/index.html',doc('Our approach | Revixly','A practical plan, hands-on support, and a shared view of your online presence. Learn how Revixly works.',about,'/about/'))
contact=f'''<section class="section contact-section"><div class="container contact-grid"><div><span class="eyebrow">LET’S TALK</span><h1>Talk to <em>Revixly.</em></h1><p class="lede">Tell us about your business, what’s working, and what you’d like to improve.</p></div><div class="contact-options"><a href="/book-demo/">{icon('clock')}<h2>Request a website review.</h2><p>Request a 15-minute review of what a customer sees when they look you up.</p><span class="text-link">Arrange your review {icon('arrow')}</span></a><a href="mailto:info@revixly.com">{icon('mail')}<h2>Start with a note.</h2><p>Prefer email? Tell us a little about your business and the support you’re looking for.</p><span class="text-link">info@revixly.com {icon('arrow')}</span></a></div></div></section>'''
contact += f'''<section class="contact-location"><div class="container model-layout">
<div><h2>Our address</h2>{contact_details()}</div>
<iframe loading="lazy" title="Map of Revixly’s Wilmington address" width="640" height="340"
    referrerpolicy="strict-origin-when-cross-origin"
    src="https://maps.google.com/maps?q={MAP_QUERY}&amp;z=16&amp;output=embed"></iframe>
</div></section>'''
write('contact/index.html',doc('Contact Revixly','Book a 15-minute review or email info@revixly.com to discuss your business and online presence.',contact,'/contact/'))
review_email = ('mailto:info@revixly.com?subject=Request%20a%2015-minute%20website%20review'
                '&amp;body=My%20website%3A%20%0AService%20area%3A%20%0A'
                'Customers%20I%20want%20to%20reach%3A%20%0APreferred%20times%20and%20time%20zone%3A%20')
book = f'''<section class="section booking-section"><div class="container booking-grid"><div>
<span class="eyebrow">15-MINUTE WEBSITE &amp; LISTINGS REVIEW</span><h1>See what a referral <em>finds.</em></h1>
<p class="lede">In 15 minutes, we’ll review your website and Google listing together. Leave with one issue you can verify, one recommended fix, and a way to measure it.</p>
<div class="booking-agenda"><div><span>01</span><p>Look at what appears when someone searches your name.</p></div>
<div><span>02</span><p>Compare what your team does best with what a customer can find.</p></div>
<div><span>03</span><p>Pick the kind of work you want more of and discuss what we’d change and measure first.</p></div></div></div>
<div class="booking-card"><h2>Choose a time for your review</h2><p>Choose a 15-minute Google Meet with Deepanshu Misra. Bring the website and service you want to review.</p>
{review_link()}
<p>Prefer email? <a class="text-link" href="{review_email}">Request a time by email</a>.</p></div></div></section>'''
write('book-demo/index.html',doc('Request a 15-Minute Website & Listings Review | Revixly',
    'Discuss what your next customer finds online and what a qualified introduction looks like for your business. Request a 15-minute conversation with Revixly.',book,REVIEW))
preview=f'''<section class="section preview-hero"><div class="container"><span class="eyebrow">A SHARED VIEW OF THE WORK</span><h1>Stay close.<br><em>Without chasing updates.</em></h1><p class="lede">Explore an example of the customer experience.<br>All content below is sample data; actions stay in this demonstration.</p></div></section><section class="preview-section"><div class="container"><div class="demo-app"><div class="demo-sidebar"><strong>Revixly</strong><span class="micro">SAMPLE WORKSPACE</span><div class="demo-account"><span>AP</span><div>Austin Pro HVAC<small>Illustrative business</small></div></div><div class="demo-tabs" role="tablist" aria-label="Workspace preview"><button role="tab" id="tab-social" aria-controls="panel-social" aria-selected="true" data-tab="social">{icon('social')}Social calendar</button><button role="tab" id="tab-reviews" aria-controls="panel-reviews" aria-selected="false" tabindex="-1" data-tab="reviews">{icon('reviews')}Reputation</button><button role="tab" id="tab-inquiries" aria-controls="panel-inquiries" aria-selected="false" tabindex="-1" data-tab="inquiries">{icon('chat')}Conversations</button></div><p class="demo-disclaimer">A product demonstration.<br>No live customer data.</p></div><div class="demo-main"><div class="demo-toolbar"><span>YOUR WORK, IN VIEW</span><span class="sample-tag">Demo mode</span></div><section id="panel-social" role="tabpanel" aria-labelledby="tab-social"><h2>Your content, coming together.</h2><p class="demo-sub">Review a sample post or explore the weekly schedule.</p><div class="demo-stats"><div><span>Planned this week</span><strong>3 posts</strong></div><div><span>Needs your feedback</span><strong id="pending-count">1 post</strong></div><div><span>Included channels</span><strong>3 channels</strong></div></div><div class="post-review"><div class="post-creative"><span>AUSTIN PRO HVAC</span><h3>A little care.<br>A lot more<br>comfort.</h3><span>Seasonal maintenance tips</span></div><div class="post-details"><span class="eyebrow">FACEBOOK · SAMPLE POST</span><h3>Make comfort part of the plan.</h3><p>A small maintenance check can help you spot issues early. If your system needs some attention, talk to our team about the next step.</p><span class="status" id="approval-status">Awaiting your review</span><div class="review-actions"><button class="button primary" id="approve-post">Approve sample post {icon('check')}</button><button class="button secondary" id="edit-post" aria-expanded="false" aria-controls="edit-panel">Request a change</button></div><div id="edit-panel" hidden><label for="edit-note">What would you change?</label><textarea id="edit-note" rows="3" maxlength="600" placeholder="For example: mention our maintenance plan."></textarea><button class="button primary small" id="save-edit">Save demo feedback</button></div><button class="reset-demo" id="reset-demo" hidden>Reset demonstration</button></div></div><div class="schedule-list"><div><span>MON</span><strong>Seasonal maintenance tips</strong><span>Facebook</span></div><div><span>WED</span><strong>A closer look at our work</strong><span>Instagram</span></div><div><span>FRI</span><strong>Meet the people behind the service</strong><span>LinkedIn</span></div></div></section><section id="panel-reviews" role="tabpanel" aria-labelledby="tab-reviews" hidden><h2>Keep your reputation in view.</h2><p class="demo-sub">Illustrative feedback and listing checks, organized for review.</p><div class="demo-review"><span class="stars">★★★★★</span><blockquote>“Clear communication, thoughtful service, and a team that took the time to explain.”</blockquote><span class="micro">Example review · Not a real customer testimonial</span></div><div class="listing-checks"><h3>Business information checklist</h3><p>{icon('check')}Business name and contact details</p><p>{icon('check')}Opening hours and service area</p><p>{icon('check')}Services and website destination</p></div></section><section id="panel-inquiries" role="tabpanel" aria-labelledby="tab-inquiries" hidden><h2>A conversation with a next step.</h2><p class="demo-sub">A sample inquiry handoff. This is not a live chatbot.</p><div class="bubble incoming">I’m considering a new system. Where should I start?</div><div class="bubble outgoing">The team can help you explore the options. What would you like them to know about your home?</div><div class="bubble incoming">It’s a two-story house and the upstairs gets warm.</div><div class="inquiry-summary"><span class="eyebrow">HANDOFF SUMMARY</span><h3>System replacement inquiry</h3><p>Customer wants to discuss options for a two-story home with uneven cooling.</p><span class="status">Example next step: team follow-up</span></div></section><div class="demo-feedback" role="status" aria-live="polite"></div></div></div><div class="preview-bottom"><p>Want to see what this could look like for your business?<br>We’ll confirm available features and your workflow together.</p>{link('Book a walkthrough','/book-demo/')}</div></div></section>{cta()}'''
write('platform/dashboard/index.html',doc('Workspace preview | Revixly','Explore a sample Revixly customer workspace for content approvals, reputation, and inquiries.',preview,'/platform/dashboard/'))
legal={
 'privacy':('Website privacy notice','This notice describes the information handled by this marketing website.',[
 ('Who operates this website','This website is operated by Revixly, LLC. For website privacy questions, contact info@revixly.com.'),
 ('Information you choose to share','When you submit a chat inquiry, we store the email address and message you submit, the page you sent it from, the time, and any campaign label in our private Supabase inquiry database. We use these details to reply and understand which campaigns generate inquiries. You can edit the note before sending. Share only the information needed for us to help.'),
 ('Booking a conversation','You can request a review by email or book a 15-minute review through Calendly. Booking links can carry campaign labels to help us identify how invitees found us. If you schedule a meeting, the information you enter is handled through that service and is available to the meeting organizer. Review Calendly’s privacy information before submitting your details.'),
 ('Technical information','Website hosting providers may process technical request information, such as IP addresses and browser details, to deliver and protect the website. This site does not include advertising trackers or analytics scripts in its published code.'),
 ('Demonstration data','The interactive workspace preview uses illustrative content. Demo approvals and feedback are held only in the current page session and are not sent to Revixly by this website.'),
 ('Address map','The contact page embeds Google Maps. When the map loads, your browser connects to Google to display the address.'),
 ('Other services','The customer portal and external websites are separate services. This notice does not describe all data processing involved in a customer engagement; applicable service and data terms should be agreed as part of that engagement.'),
 ('Questions and requests','Email info@revixly.com with questions about information you have shared with Revixly. We will review your request and discuss the appropriate next steps.')]),
 'terms':('Website terms','Please read these terms when using the Revixly marketing website.',[
 ('About this website','Revixly, LLC provides this website to explain its services and help prospective customers contact the team.'),
 ('Service information','Website descriptions are general information. They do not replace a proposal or service agreement. Deliverables, availability, integrations, timelines, fees, and responsibilities must be confirmed in writing for a specific engagement.'),
 ('Examples and demonstrations','The workspace preview and illustrative interface content use sample information. They are not reports of actual customer results. Demo interactions do not approve, publish, or send real campaigns or messages.'),
 ('Outcomes','Marketing and business outcomes depend on many factors. Nothing on this website guarantees a particular ranking, review score, lead volume, or financial result.'),
 ('Use of the website','Please use the website lawfully and do not attempt to disrupt its operation, gain unauthorized access, or misrepresent Revixly or another person.'),
 ('External links','This website links to services including Calendly and the Revixly customer portal. Those services may have their own terms and privacy information.'),
 ('Contact','For questions about this website or to discuss a service agreement, email info@revixly.com.')])}
for slug,(title,intro,sections) in legal.items():
 body=f'<section class="section legal"><div class="container narrow"><span class="eyebrow">REVIXLY, LLC</span><h1>{title}</h1><p class="lede">{intro}</p>'+''.join(f'<section><h2>{h}</h2><p>{p}</p></section>' for h,p in sections)+'</div></section>'
 write(slug+'/index.html',doc(title+' | Revixly',intro,body,'/'+slug+'/'))
write('404.html',doc('Page not found | Revixly','Find your way back to Revixly.',f'<section class="section missing"><div class="container"><span class="eyebrow">404 · A SMALL DETOUR</span><h1>Let’s get you<br><em>back on track.</em></h1><p>This page could not be found.</p>{link("Back to Revixly","/")}</div></section>'))
write('robots.txt','User-agent: *\nAllow: /\nSitemap: https://www.revixly.com/sitemap.xml\n')
routes=['/', PROPERTY, '/hvac/', REMODEL]+[f'/platform/{s["slug"]}/' for s in SERVICES]+['/platform/dashboard/','/about/','/contact/','/book-demo/','/privacy/','/terms/']
write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>https://www.revixly.com{r}</loc></url>' for r in routes)+'</urlset>')
write('_headers','/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n/assets/*\n  Cache-Control: public, max-age=86400\n')
# A compact favicon derived from the same R form, used only as interface branding.
write('assets/favicon.svg','<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#f5fafc"/><path d="M15 12h21c24 0 24 30 0 30H24l9-9h3c11 0 11-12 0-12H24v22l-9 9Z" fill="#146fa0"/><path d="M25 46h13l16 15H39Z" fill="#00a389"/></svg>')
(ROOT/'vercel.json').write_text(json.dumps({'version':2,'buildCommand':'', 'framework':None,'outputDirectory':'dist','cleanUrls':True,'trailingSlash':True},indent=2))
print('Built',len(routes),'pages plus a custom 404.')


