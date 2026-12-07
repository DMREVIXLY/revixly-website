# Revixly website

Complete responsive marketing website with 13 pages, custom brand artwork, scroll animations, service pages, booking links and an illustrative workspace demo.

## Deploy
Serve `dist/` as the static web root. All built HTML and assets are committed; no dependency installation or build is required. `vercel.json` configures the static output directory. In Vercel, import this repository using the Other framework preset with Output Directory `dist` and no build command. Assign the marketing domain only; the app.revixly.com customer portal is separate.

## Edit
Edit page content in `build.py`, then run `python3 build.py`. Styles and interactions live in `dist/assets/site.css` and `dist/assets/site.js`. Assets live in `dist/assets/`. Python uses only its standard library.

## Behavior
The 15-minute website review opens a prefilled email request. The separate 30-minute option opens the existing Revixly Calendly page. The property management outreach page is at /property-management/. Contact opens email. Customer login links to the existing portal. The workspace is explicitly illustrative: approvals and feedback exist only in browser memory and never update customer data. No analytics, tracking cookies, or website forms are installed.

## Validation
Static routes, local links, fragment targets, image assets, font metadata and JavaScript syntax checked. Responsive and reduced-motion styles included. Browser visual QA has not been performed. Domain cutover requires access to the current hosting project.

