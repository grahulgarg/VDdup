# SEO & AI-search audit: vitaldentaldoon.in

**Audited:** 17 December 2026 · **Scope:** every page in the repository (85 HTML pages: home, 8 service pages, 71 articles, blog, team, gallery, careers, 404), plus what this code implies about the live site.
**Goal:** be the first clinic people find, in Google, Google Maps, Bing and the AI assistants (ChatGPT, Gemini / Google AI Overviews, Claude, Perplexity), when they look for a dentist or dental clinic in Dehradun.

> **What this audit could not see.** The live site, Google Business Profile, reviews, listings on other sites, backlinks and Search Console data are all outside this repository, and the live domain is blocked from this environment. Items about them are marked **(verify)**. Those off-site items decide local rankings more than anything on the website does, so check them first.

---

## 1. How ranking works for a local clinic (read this first)

People searching "dentist in Dehradun" see three kinds of result, and each is won differently:

| Where people look | What decides who is first | Share of the work |
|---|---|---|
| **Google Maps / the "map pack"** (top 3 with the map) | Google Business Profile: category, reviews (count, rating, how recent, replies), distance from the searcher, photos, activity; then the website's authority | **The largest.** Most clinic patients come from here |
| **Ordinary Google / Bing results** | Website content, links from other sites, page speed, structured data | Large |
| **AI assistants** | What they can find and trust *about* you on the web: your site, your Google profile, Practo / Justdial / Lybrate, "best dentists in Dehradun" list articles, reviews, Reddit / Quora, YouTube | Growing fast |

Where each AI assistant gets its information:

- **Google Gemini and AI Overviews**: Google's own index and Google Business Profile.
- **ChatGPT search**: largely Bing's index, plus OpenAI's own crawler (OAI-SearchBot). Being well indexed in **Bing** matters a lot.
- **Claude**: web search through Brave Search's index, plus its own crawlers.
- **Perplexity**: its own crawler, plus Bing and Google.
- **Siri / Apple Maps**: Apple Business Connect.

Distance from the searcher is a factor no one can change. A person in Rajpur or Clement Town will often be shown a nearer clinic. "Number one everywhere in Dehradun" is not realistic. "Number one in the western half of the city, and among the top 3 names every AI assistant gives for Dehradun" is.

---

## 2. Summary

**Strong already:** the website's technical foundation is better than most clinic sites in India. Every page has a unique title and description, one H1 and a correct canonical URL. Every image has alt text. There are no broken internal links or missing files. The sitemap covers all pages. Structured data is extensive. The content library (71 articles, 8 service pages) is large. The doctor's credentials and registration are stated on the site.

**The biggest gaps:**

1. **Off-site presence (verify):** Google Business Profile, review volume, Practo / Justdial / Bing / Apple listings, and links from other Dehradun sites. These matter more than any further change to the website.
2. **No analytics or Search Console evidence.** The site has no analytics code, so no one can tell which pages bring patients.
3. **The cost articles quote no prices.** The nine "… cost in Dehradun" articles have no rupee figure. This is the question people ask AI assistants most, and the answer will come from a competitor or Practo instead.
4. **Homepage speed:** a full-screen loading counter, a 3D (three.js) hero, five font families, and libraries loaded from three outside CDNs. If the CDN fails, the loading screen never goes away (tested).
5. **Entity links:** the structured data's `sameAs` lists only Instagram. AI systems use these links to confirm that the website, the Google profile and the Practo listing are the same clinic.
6. **Missing pages:** no services overview page, no dedicated contact page, no privacy policy, no page for the clinic's main specialty (failed root canal retreatment), and no teeth whitening, veneers or emergency pages, although articles on those topics exist.

---

## 3. What has been done (from the code and git history)

### Technical SEO
- [x] One real domain (`https://www.vitaldentaldoon.in`) used in every absolute URL, canonical and structured data
- [x] `/index.html` permanently redirects to `/` (vercel.json)
- [x] Unique `<title>` on every page (none duplicated); 47–72 characters
- [x] Unique meta description on every page; mostly 126–160 characters
- [x] Exactly one `<h1>` per page; sensible H2 structure
- [x] Canonical tag on every indexable page, matching the sitemap URL
- [x] `sitemap.xml` lists all 84 indexable pages with `lastmod`
- [x] `robots.txt` allows all crawlers, including AI crawlers, and points to the sitemap
- [x] 404 page with `noindex`
- [x] `lang="en-IN"`, `og:locale en_IN`
- [x] Open Graph title, description, URL and image on every indexable page
- [x] Alt text on 100% of images; width/height on almost all; lazy loading below the fold
- [x] Images converted to WebP in small and large sizes
- [x] No broken internal links or missing assets (automated check of all 85 pages)
- [x] Favicon set, Apple touch icon and 512px icon
- [x] Unused originals and build scripts kept out of the deployment (`.vercelignore`)
- [x] Skip link, ARIA labels, reduced-motion support (accessibility helps SEO indirectly)

### Structured data (schema.org)
- [x] `Dentist` on the homepage: name, address, geo coordinates, phone, hours (all 7 days, split day; Saturday added 25 Dec 2026), area served (8 neighbourhoods), founder, logo, images, map link, `isAcceptingNewPatients`
- [x] `MedicalWebPage` + `MedicalProcedure` + `FAQPage` + `BreadcrumbList` on all 8 service pages
- [x] `BlogPosting` with author, date and publisher on all 71 articles; `FAQPage` + `BreadcrumbList` on 60 of them
- [x] `AboutPage` + `Person` (with education and credentials) on the team page
- [x] `JobPosting` on the careers page

### Content and local relevance
- [x] Homepage title and description target "Dentist in Dehradun, GMS Road Kanwali", with the hours and phone in the description
- [x] 8 service pages, 750–1,030 words each, with FAQs
- [x] 71 articles, mostly about 1,000 words, including high-intent local topics (cost pages, Sunday dentist, emergency dentist, near GMS Road)
- [x] Doctor's degrees, university and state registration stated on the homepage and team page
- [x] Real clinic photography (exterior, operatory, team, before/after) instead of stock images
- [x] Self-declared superlatives replaced with facts (commit 4676050)
- [x] Neighbourhoods named (Kanwali, Engineers Enclave, Vasant Vihar, Majra, Niranjanpur and others)
- [x] Embedded Google map and directions on the homepage
- [x] Click-to-call and WhatsApp on every page; the booking form goes to WhatsApp
- [x] Careers page (a small trust and activity signal)

---

## 4. Findings and tasks

Priority: **P1** do in the next 2 weeks · **P2** within 1–2 months · **P3** ongoing or when time allows.
Owner: **Clinic** = the doctor or staff (needs logins or real-world facts) · **Web** = a change to this repository.

### A. Google Business Profile (the most important item) (verify)

- [ ] **P1 Clinic:** Confirm the profile is claimed and verified, and that you can sign in to it.
- [ ] **P1 Clinic:** Make the name exactly the real-world signboard name. Do not add keywords such as "Best Dentist Dehradun" to the name; Google suspends profiles for that.
- [ ] **P1 Clinic:** Set the primary category to **Dentist**. Add secondary categories that are true: **Endodontist**, **Dental clinic**, **Periodontist** only if a periodontist practises there (Dr. Kajol Verma has left the clinic), **Pediatric dentist** only if a pedodontist practises there, **Orthodontist** only if one does.
- [ ] **P1 Clinic:** Address, phone (+91 92868 98353), website (`https://www.vitaldentaldoon.in/`) and hours exactly as on the website: every day, Monday to Sunday, 10:00–14:00 and 16:00–20:00 (Saturday opening added 25 Dec 2026: update the profile). Add holiday hours before every festival.
- [ ] **P1 Clinic:** Add every service with a short description and, where you are comfortable, a price range.
- [ ] **P1 Clinic:** Write the business description: endodontist-led, GMS Road / Kanwali, open Sundays, the main treatments. 750 characters.
- [ ] **P1 Clinic:** Upload at least 30 real photos: signboard by day and night, entrance, reception, each operatory, equipment (X-ray, autoclave), the doctors, team, before/after cases (with consent). Add new photos every month.
- [ ] **P1 Clinic:** Set attributes: wheelchair access, online appointments, languages spoken, payment methods (UPI, cards).
- [ ] **P1 Clinic:** Set the appointment link to the website's booking section or WhatsApp.
- [ ] **P2 Clinic:** Post an update every week (a tip, a case, a holiday notice, a new photo).
- [ ] **P2 Clinic:** Add the website's FAQ answers as questions and answers where the profile still allows it.
- [ ] **P1 Web:** Copy the profile's full Google Maps URL (the long one with `cid=`, from "Share" on desktop) into the site's `hasMap` and `sameAs`. The site uses a `share.google` short link, which search engines may not tie to the profile.

### B. Reviews (verify)

Reviews are the second-largest map-pack factor, and AI assistants quote them ("patients mention painless root canals…").

- [ ] **P1 Clinic:** Find the review count and rating today, and the counts for the 3 clinics that rank above you. Set a target to beat the leader's count.
- [ ] **P1 Clinic:** Ask every satisfied patient for a review, at the chair or by WhatsApp after the visit. Make a QR code and a short link (`g.page/r/…/review`) for the reception desk. A steady 15–30 new reviews a month beats a burst.
- [ ] **P1 Clinic:** Ask patients to mention the treatment and area in their own words ("root canal", "implant", "Kanwali"); never write reviews for them, never pay or offer discounts for reviews (against Google policy).
- [ ] **P1 Clinic:** Reply to every review within 48 hours, by name, without disclosing anything medical about the patient.
- [ ] **P2 Clinic:** Collect reviews on Practo and Justdial too: AI assistants read those.
- [ ] **P1 Web (partly done):** *Review count (253) added and linked to the Google profile in both places; the rating itself is still inconsistent: the hero says 5.0 and the stats band says 4.9.* The homepage says "4.9★ Google Rating". Confirm it matches the profile, add the review count (for example "4.9★ from 180 Google reviews") and link it to the profile. Keep it updated.
- [ ] **P1 Web/Clinic:** Confirm the 9 named testimonials on the homepage are real patients who agreed to be quoted. If they are Google reviews, link to them. Do **not** add review or rating structured data for your own reviews; Google ignores it for self-serving reviews and it can trigger a manual action.

### C. Listings on other sites ("citations") (verify)

AI assistants answer "best dentist in Dehradun" mostly from these, so they matter more for AI search than for Google.

- [ ] **P1 Clinic:** **Practo**: claimed clinic page and a profile for each doctor, with photos, fees, timings and the website link. Practo is the source most often cited for Indian doctors.
- [ ] **P1 Clinic:** **Justdial**: claim and complete.
- [ ] **P1 Clinic:** **Bing Places for Business**: import from Google Business Profile. (ChatGPT search relies heavily on Bing.)
- [ ] **P1 Clinic:** **Apple Business Connect**: for Apple Maps and Siri.
- [ ] **P2 Clinic:** Lybrate, Sulekha, Credihealth, Clinicspots, Healthgrades-style Indian directories, IndiaMART (skip if not relevant), Facebook page, Instagram (exists), YouTube channel, LinkedIn page.
- [ ] **P2 Clinic:** *(Website side done: every full address on the site now reads "Haripuram Colony, 2, GMS Rd, Engineers Enclave, Kanwali, Dehradun, Uttarakhand 248171", and the postcode was corrected from 248001.)* The same name, address and phone, character for character, on every listing. Pick one written form of the address and use it everywhere. The site itself uses at least 6 variants (for example "2, GMS Rd" and "2 GMS Road"); see task F.
- [ ] **P2 Clinic:** Search for old or duplicate listings (old phone numbers, old addresses, misspellings) and correct or merge them.
- [ ] **P1 Web:** Add every claimed profile URL to `sameAs` in the homepage and team-page structured data (today only Instagram is listed).

### D. Links and mentions from other sites (verify)

- [ ] **P2 Clinic:** Get listed in "best dentists in Dehradun" articles (local blogs, news sites, directories such as Threebestrated, Dehradun-focused city guides). AI assistants lean heavily on these list articles. Contact the authors, offer verified facts and photos.
- [ ] **P2 Clinic:** Indian Dental Association (Uttarakhand / Dehradun branch) member listing, if available.
- [ ] **P2 Clinic:** College alumni pages and university faculty mentions, where they exist.
- [ ] **P2 Clinic:** Local news: free dental camps, school check-up days, oral-cancer screening drives (Amar Ujala, Dainik Jagran, Hindustan Times Dehradun, local portals). Each article is a mention and usually a link.
- [ ] **P3 Clinic:** Partnerships with nearby schools, gyms, housing societies (Engineers Enclave, Vasant Vihar RWAs), corporate offices: their websites linking to you.
- [ ] **P3 Clinic:** Answer real questions on Quora and Reddit (r/Dehradun) honestly, as the doctor, with the clinic named where relevant. AI assistants quote these threads.
- [ ] **P3 Clinic:** Do not buy links or join link schemes.

### E. Measurement (none in place)

The site has no analytics code at all, and no Search Console verification file or tag in the repository.

- [ ] **P1 Clinic/Web:** **Google Search Console**: verify the domain (DNS verification covers www and non-www), submit `sitemap.xml`, check "Pages" for indexing errors.
- [ ] **P1 Clinic/Web:** **Bing Webmaster Tools**: import from Search Console, submit the sitemap. Then set up **IndexNow** so Bing (and so ChatGPT search) learns of new or changed pages within hours.
- [ ] **P1 Web:** Add analytics (Google Analytics 4, or a lighter privacy-friendly tool such as Plausible or Vercel Web Analytics). Track **calls, WhatsApp clicks and form submissions** as conversions. Without this no one can tell what works.
- [ ] **P1 Clinic:** In Google Business Profile, watch Performance monthly: calls, direction requests, website clicks, search terms.
- [ ] **P2 Clinic:** Track map-pack ranking across the city with a grid tool (Local Falcon, BrightLocal, or similar) for "dentist", "dental clinic", "root canal", "dental implant" and "dentist near me". Check monthly.
- [ ] **P2 Clinic:** Check AI visibility monthly: ask ChatGPT, Gemini, Claude and Perplexity "best dentist in Dehradun", "root canal specialist Dehradun", "dentist open Sunday in Dehradun", "dentist near GMS Road". Note whether the clinic is named, and which sources they cite. Those sources are the next sites to get listed on.
- [ ] **P2 Clinic:** Ask every new patient "How did you find us?" and log it.

### F. On-site: structured data (Web)

- [ ] **P1:** `sameAs` (homepage and team page): add Google Maps profile, Practo, Justdial, Facebook, YouTube, LinkedIn, as each exists.
- [ ] **P1:** `hasMap`: the full Google Maps URL instead of the `share.google` short link. *Partly done: every map link on the site and `hasMap` now use the profile link the clinic supplied (`share.google/1E5aOGVYuPMQtEQG3`, replacing an older share link), and it is in `sameAs`. The long `cid=` URL is still better when available.*
- [x] **P1 (done):** **Author link on all 71 articles** points to `https://www.vitaldentaldoon.in/#about`. Point it to `https://www.vitaldentaldoon.in/team.html#pragati-singh` and add `"@id"` with the same value, so Google and AI systems tie every article to one recognised doctor. *Done; the team page's lead-doctor section now carries the `#pragati-singh` anchor.*
- [x] **P2:** Add a `WebSite` block (name "Vital Dental Care", URL) to the homepage. Google uses it for the site name shown in results. *Done.*
- [x] **P2:** In the homepage `Dentist` block add: `employee` (both doctors, by `@id`), `availableService` or `hasOfferCatalog` listing the 8 services with links, `paymentAccepted`, `currenciesAccepted: "INR"`, `knowsLanguage` (English, Hindi), `hasMap` fixed, more `image` entries. *Done: employees, currency and a catalogue of 10 treatments (including re-treatment and apicoectomy). Payment methods and languages still to add once confirmed.*
- [ ] **P2:** Add `reviewedBy` (the doctor) and `lastReviewed` to the service pages' `MedicalWebPage`, and show "Medically reviewed by Dr. Pragati Singh, M.D.S. · Updated <date>" visibly on service pages and articles. *Built, then held back at merge (18 Dec 2026) because Dr. Pragati had not yet reviewed the pages. Articles show author, published and updated dates. To mark pages once she has read them: `python3 tools/mark_reviewed.py <YYYY-MM-DD> services/<page>.html …` (adds the visible line and `reviewedBy`/`lastReviewed`).*
- [x] **P2:** Add `dateModified` that changes when an article is really updated (now it always equals `datePublished`). *Done (batch 3) for the 11 rewritten articles (`dateModified` 2026-12-18, shown as "Updated" in the hero). Change it only when an article really changes.*
- [x] **P2:** 11 older articles have no FAQ or breadcrumb structured data and are thinner (490–880 words): `best-dentist-dehradun`, `best-foods-for-teeth`, `clear-aligners-vs-braces`, `dental-crowns-and-bridges`, `dental-implants-cost`, `kids-dentistry`, `oral-health-tips`, `painless-root-canal`, `smile-makeover`, `teeth-whitening-guide`, `wisdom-tooth-extraction`. Bring them up to the newer articles' standard. *Done (batch 3): all 11 rewritten in full with a direct answer, FAQ, local box, related links, and a JSON-LD @graph (BlogPosting, BreadcrumbList, FAQPage). Article bylines across all 71 articles now link to `team.html#pragati-singh`.*
- [x] **P3:** `BreadcrumbList` on blog, gallery and careers pages; `ItemList` or `Blog` on the blog index. *Done, with the blog's 71 articles as an ItemList.*
- [ ] **P3:** Note: Google shows FAQ rich results only for a few government and health sites, so do not expect FAQ dropdowns in Google. Keep the FAQ markup anyway: AI systems and Bing read it.

### G. On-site: content (Web, with the doctor's input)

- [x] **P1:** **Put prices in the cost articles.** Nine articles are titled "… cost" (root canal, crowns, implants, full-mouth implants, braces, dentures, extraction, whitening, cleaning), and none of them, nor "why dental prices differ", contains a rupee figure. Add honest ranges ("A root canal on a front tooth here usually costs ₹X–₹Y; a molar ₹X–₹Y; a zirconia crown adds ₹X–₹Y"), what changes the price, and "last updated" month. This is the single most-asked dental question online, and AI assistants answer it with numbers from whoever publishes them. Add the same ranges, briefly, on each service page. *Done (25 Dec 2026): `prices.html` with the clinic's rates (OfferCatalog with INR price ranges); price box and a priced first FAQ in the 9 cost articles; price box on all 9 treatment pages; homepage priceRange and price ranges per treatment; prices in `llms.txt`; `PRICES-FOR-LISTINGS.md` for the Google profile and Practo. Full-mouth implants still "on consultation".*
- [x] **P1 (done):** **Homepage H1.** The visible H1 is only the brand name ("Vital Dental Care & Implant Center"); "Dentist in Dehradun" is only in a hidden `aria-label`. Put the words people search for in the visible heading or directly beside it: for example an eyebrow line "Dentist & Endodontist in Dehradun · GMS Road, Kanwali" set as part of the H1. *Done: the H1 now reads "Dentist & Endodontist in Dehradun · Vital Dental Care & Implant Center".*
- [x] **P1:** **A specialist root-canal page.** The clinic's real difference is an endodontist. Add a service page for **root canal retreatment / failed root canal**, and a page or section for **endodontic surgery (apicoectomy)** if offered. Few Dehradun competitors can say this truthfully; it is the clinic's strongest ranking opportunity. *Done (batch 4): `services/root-canal-retreatment.html` covers re-RCT and apicoectomy, with MedicalWebPage (two MedicalProcedures), FAQ and breadcrumbs; linked from the menus, footers, the root canal and oral surgery pages, and the homepage OfferCatalog. Medical review still to do (`REVIEW-BATCH4.md`); mark it with `tools/mark_reviewed.py` once done.*
- [x] **P2:** **Services overview page** (`/services.html`) linking to all service pages, each with a two-line summary. The nav and footer can link to it. *Done (batch 4): `services.html` with all 9 treatments, a CollectionPage/ItemList, and links to the cost articles. The Services menu, footer link and service-page breadcrumbs now point to it.*
- [ ] **P2:** **Missing service pages** for things the clinic does that have articles but no service page: teeth whitening, veneers / smile design, dentures (separate from crowns), gum treatment / laser (separate from cleaning), clear aligners (separate from braces), full-mouth rehabilitation, **emergency dentist** (with how to reach the clinic out of hours, if possible), TMJ / jaw pain, oral-cancer screening. Only build pages for treatments the clinic really provides.
- [x] **P2:** **Contact / location page** (`/contact.html`): full address, map, landmark directions ("on GMS Road, near …"), parking, from Ballupur / ISBT / Clock Tower, hours, phone, WhatsApp, photos of the entrance and signboard. *Done (batch 4): `contact.html` with the address, open-now status, hours, booking form, map, directions, what to do when in pain, and ContactPage markup. All "Contact" links outside the homepage go here. Entrance photos and landmark ("near …") still to come from the clinic.*
- [ ] **P2:** **About / clinic facts page**: year opened, number of chairs, equipment (RVG digital X-ray, rotary endodontics, magnification / microscope if present), sterilisation protocol, languages spoken, payment methods, EMI options, insurance or TPA tie-ups. These are the plain facts AI assistants look for and quote.
- [ ] **P2:** **Team page** is thin (170 words). Give each doctor a full bio: degrees with college and year, state registration number, years in practice, special interests, memberships (IDA), courses, a quote in their own words. Add a photo of each doctor at work.
- [ ] **P2:** **Gallery** is thin (210 words). Add short captions with the treatment and what was done; add a few documented cases (with patient consent).
- [x] **P2:** **Privacy policy page.** The careers form collects personal data and the site will have analytics; India's DPDP Act 2023 expects a notice. It is also a trust signal for health sites. *Done (batch 4): `privacy-policy.html`, linked from every footer. It says the site has no analytics: update it when analytics is added. The clinic should have it checked against the DPDP Act and Rules, and add an email address for privacy requests.*
- [x] **P2:** **Medical disclaimer and editorial policy**: one short page explaining who writes and reviews the articles, and that they do not replace an examination. Link from every article. *Done (batch 4): `editorial-policy.html` (with a `#medical-disclaimer` section), linked from every footer.*
- [ ] **P2:** **Article quality over quantity.** 71 articles appeared within about 9 months, all with the same structure and author. Google's "helpful content" and "scaled content" rules reward first-hand experience. For the 20 most important articles add things only this clinic can say: a real (anonymised) case, a photo or X-ray from the clinic, the doctor's own view, local detail. Prefer updating and merging over adding new ones. For example `wisdom-tooth-extraction` and `wisdom-tooth-removal-needed`, `teeth-whitening-guide` and `teeth-whitening-cost-dehradun`, `dental-implants-cost` and `full-mouth-implants-cost-dehradun` may compete with each other; give each a distinct purpose or merge them.
- [ ] **P2:** **Answer-first writing for AI**: start each service page and article with a 2–3 sentence direct answer (what it is, typical cost range, time, pain), then the detail. AI assistants quote opening answers and clear lists. *Partly done: the 11 rewritten articles and the 5 new pages open with a direct answer. Still to do: the 8 older service pages and the other 60 articles.*
- [ ] **P3:** **Hindi.** Many Dehradun patients search in Hindi or Hinglish ("dant ka doctor Dehradun", "दांत का डॉक्टर देहरादून"). Consider Hindi versions of the homepage and the 5 main service pages, with `hreflang` tags. Start only if someone can review the Hindi properly.
- [ ] **P3:** **Video**: a clinic tour, the doctor explaining a root canal, a patient story (with consent). Post on YouTube with a description linking to the site, and embed on the matching pages. Google AI Overviews and Gemini often cite YouTube.
- [ ] **P3:** **Neighbourhood pages**: do not create a page per locality with the same text (Google treats that as doorway pages). The existing `dental-clinic-near-gms-road` article is the right model; one more at most for a large nearby area, with genuine directions and landmarks.
- [x] **P2:** **Update the writing guides** in `skills/`. `skills/service-page-creation/SKILL.md` tells writers to put "Best Dentist in Dehradun" and "Best Dental Clinic in Dehradun" on every page, and to use Tailwind and Next.js. Both are out of date: the site is plain HTML, and self-declared superlatives were deliberately removed (commit 4676050). The phrase "Best Dentist in Dehradun" still appears 8 times. Rewrite the guides to describe the current standard so future pages don't undo the work. *Done (batch 3): both guides rewritten for the plain-HTML site, no keyword stuffing, exact NAP with PIN 248171, current article template, review and date rules, no invented prices, sitemap step.*

### H. On-site: speed and technical (Web)

Speed is a ranking factor and, more importantly, most visitors are on mobile data.

- [x] **P1 (done):** **The loading screen never disappears if the animation library fails to load** (tested: with the cdnjs CDN blocked, the full-screen loader stays forever and the site is unusable). Hide the loader in the fallback path in `scripts/animations.js` (the `revealAll` function and the `catch`), plus a safety timeout of ~2.5 s in plain CSS or JS. *Done: the fallback hides it at once, and a CSS failsafe fades it out after 4 s even with no JavaScript.*
- [x] **P1 (done):** **Self-host GSAP and ScrollTrigger.** Copies already exist in `scripts/gsap.min.js` and `scripts/ScrollTrigger.min.js` but the pages load them from cdnjs. Self-hosting removes a third-party connection and the failure above. Do the same for Lenis (jsDelivr). *Done: GSAP, ScrollTrigger, Lenis and three.js are now served from `/scripts/`; no page loads a script from a CDN.*
- [x] **P2:** **Consider removing the preloader.** It blocks the first view for at least 0.8 s on every visit, which delays Largest Contentful Paint for every visitor and for Google's measurements. *Done: removed at the clinic's request.*
- [x] **P2:** **three.js on the homepage** (about 600 KB) for the hero effect. Load it only on desktop, or after the page is interactive, or replace it with a CSS effect on mobile. *Done differently: the 3D tooth is kept on all screens, but the hero text no longer waits for it. On a slow phone the headline paints at about 1.8 s instead of 6.5 s (simulated slow 4G, compressed files).*
- [x] **P2:** **Fonts:** 5 families load from Google Fonts (Fraunces, Herr Von Muellerhoff, Inter, Cormorant Garamond, Manrope). Cut to 2–3 and self-host the files with `font-display: swap`. *Partly done: self-hosted in `/fonts/` with `font-display: swap`; the unused Herr Von Muellerhoff font removed. Four families remain (Fraunces, Inter, Cormorant Garamond, Manrope); merging them would change the design visibly, so that is left for a design decision.*
- [x] **P2:** **Hero image:** add `fetchpriority="high"` to the first visible image, and `srcset`/`sizes` so phones get the small file. The service-card images on the homepage are 1024 px for small cards; add `srcset`. *Done: `fetchpriority="high"` on the largest image of each service page, team, blog and gallery (two of these were lazy-loaded); right-sized copies in `Photos/small/` for the homepage service cards, hero thumbnails and WhatsApp button.*
- [x] **P2:** **Social share image:** `og:image` uses WebP files. Make one 1200×630 JPG per main page (or one for the site): WhatsApp and Facebook previews are more reliable with JPG/PNG. Add `og:image:width`, `og:image:height`, `og:site_name`, and `twitter:card` = `summary_large_image` (no page has Twitter/X tags). *Done: 20 JPG preview images (1200×630) in `Photos/og/`, plus the size, site-name and Twitter/X card tags on all 84 pages.*
- [ ] **P2 (verify):** On the live site confirm: `http://` and `vitaldentaldoon.in` (without www) both redirect with one 301/308 to `https://www.vitaldentaldoon.in/`; `/services/x.html` and `/services/x` do not both return the page without a redirect; the 404 page returns status 404. *Checked 18 Dec 2026 after the merge: `/services/x` without `.html` returns 404 (no duplicates, good); `/index.html` → `/` with 308; `https://vitaldentaldoon.in` → `www` but with a **307 (temporary)** redirect: in Vercel → Project → Settings → Domains, edit `vitaldentaldoon.in` and choose the permanent 308 redirect. `http://` not yet checked.*
- [ ] **P2 (verify):** Run Google PageSpeed Insights (mobile) on the homepage, one service page and one article. Targets: LCP under 2.5 s, INP under 200 ms, CLS under 0.1.
- [x] **P3:** Sitemap: set each page's `lastmod` to its real last change (13 pages share 2026-09-28); `changefreq` and `priority` can be removed (Google ignores them). *Done; run `python3 tools/update_sitemap.py` after future changes.*
- [x] **P3:** Security headers in `vercel.json`: `Strict-Transport-Security`, `X-Content-Type-Options`, `Referrer-Policy`. A small trust and best-practice signal. *Done.*
- [ ] **P3:** Keep the `.html` URLs as they are. Changing URL format now would need redirects for 84 pages and would cost ranking for weeks.

### I. AI-search specifics (Web)

- [x] AI crawlers are allowed: `robots.txt` allows everything, so GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot, PerplexityBot and Google-Extended can all read the site. Keep it that way.
- [x] Content is in plain HTML, not loaded by JavaScript, so AI crawlers (which mostly don't run JavaScript) see it all.
- [x] **P2:** Add `/llms.txt`: a short Markdown file describing the clinic (name, address, hours, phone, doctors and credentials, services with links, price ranges) and linking to the key pages. Its effect is unproven, but it is a 30-minute job. *Done; add prices when supplied.*
- [ ] **P2:** One consistent "fact sheet" everywhere: the same one-sentence description of the clinic, the same hours, the same address format, the same doctor credentials on the site, Google profile, Practo, Justdial, Facebook and Instagram. AI systems trust a fact when several sources agree.
- [ ] **P2:** Make the doctor a recognisable entity: the same name format ("Dr. Pragati Singh, M.D.S. (Endodontics)") everywhere; a Practo profile; a LinkedIn profile; the team page as the single home that all `sameAs` links point to; articles linked to it (task F).
- [ ] **P3:** Publish something others will cite: for example a yearly "Dental treatment prices in Dehradun" page, or simple local data ("what we saw in 1,000 check-ups"). Original facts earn links and AI citations.

---

## 5. Suggested order of work

**Weeks 1–2 (P1):**
1. Google Business Profile complete and correct (A); review request system started (B).
2. Search Console and Bing Webmaster Tools set up; sitemaps submitted; analytics with call and WhatsApp tracking (E).
3. Practo, Justdial, Bing Places, Apple Business Connect claimed (C).
4. Website: fix the stuck loading screen and self-host the libraries (H); fix article author links, `sameAs` and `hasMap` (F); homepage H1 (G); rating claim with count and link (B).
5. The doctor supplies price ranges → add them to the cost articles and service pages (G).

**Month 1–2 (P2):** root-canal retreatment page, services overview, contact page, clinic facts page, fuller team bios, privacy and editorial pages, `llms.txt`, speed work, updating the 11 older articles, rewriting the `skills/` guides, getting into "best dentists in Dehradun" lists.

**Ongoing (P3):** reviews every week, a Google post every week, new photos monthly, 2 strong updated or new articles a month rather than many new ones, video, local press and partnerships, monthly ranking and AI-answer checks.
