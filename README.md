# Revixly website

Complete responsive marketing website with 15 public pages and an HVAC campaign comparison page, custom brand artwork, scroll animations, service pages, booking links and an illustrative workspace demo.

## Deploy
Serve `dist/` as the static web root. All built HTML and assets are committed; no dependency installation or build is required. `vercel.json` configures the static output directory. In Vercel, import this repository using the Other framework preset with Output Directory `dist` and no build command. Assign the marketing domain only; the app.revixly.com customer portal is separate.

## Edit
Edit page content in `build.py`, then run `python3 build.py`. Styles and interactions live in `dist/assets/site.css` and `dist/assets/site.js`. Assets live in `dist/assets/`. Python uses only its standard library.

## Behavior
Booking opens the Revixly Website Review event in Calendly. Follow website inquiries in the private `public.website_inquiries` table in the `revixly-app` Supabase project. The public submission function accepts an email and a message. Site visitors have no read permissions on the table. The schema is recorded under `supabase/migrations/`.

For an HVAC outreach comparison, alternate between `/hvac/` and `/hvac/overview/` with the same campaign and different `utm_content` values. The longer comparison page is excluded from the sitemap and marked noindex. Booking links pass campaign tags to Calendly. Compare attended meetings per 100 prospects sent each link, using outreach send counts and actual attendance. No tracking cookie is required.
