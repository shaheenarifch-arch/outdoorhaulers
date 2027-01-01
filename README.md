OutdoorHaulers.site - Production Ready
Domain: outdoorhaulers.site (not .com)
Contact: 313-729-1534 | agents@getservices.ai
Awin ID: 117613 Aff 3067297
Features:
Clean premium home (6 featured racks, 2 per row 50/50)
All 18 OUTFITR banners (s=4504458,4702651,4718144,4889996 etc) - no blank images with fallback
Roof Racks: s=4504458 q=561269 + s=4702651 q=596539
Cargo: s=4718144 q=596539 + s=4702651
Guides + Blogs under menu (hash router)
10 SEO/AEO blogs 1200 words, FAQ, tables, CTAs
Free cloud newsletter (Google Sheets free forever + Formspree 50/mo + localStorage backup)
Mobile speed: lazy loader, IntersectionObserver, hero eager, LD JSON
Deploy: Upload index.html to hosting, or push to GitHub Pages / Vercel / Netlify for outdoorhaulers.site
Free Newsletter Setup (Google Sheets):
sheets.google.com > New Sheet
Extensions > Apps Script > paste script from newsletter-setup.md
Deploy Web App > copy URL to GOOGLE_SHEET_URL in index.html


Look and tools (Dec 2026)
- assets/look.css and tools/apply_look.py give every page the same header, font and colors. New pages get them from the Product carousel workflow. When you change look.css, raise the ?v= number in the pages and in tools/apply_look.py so Cloudflare serves the new file.
- The rack finder on the home page reads each rack's limits from the data- attributes on its card: data-n (bikes), data-per (lb per bike), data-tot (lb total), data-tire (widest tire in inches, 0 = not listed), data-ramp, data-rv (lb allowed behind an RV, 0 = not listed), data-rec (hitch openings) and data-p (price). Copy them from the store page. Never guess a limit.
- gear.html (/gear) lists every product.
