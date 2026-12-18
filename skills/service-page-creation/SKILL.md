---
name: service-page-creation
description: How to create or update a treatment page in /services for Vital Dental Care & Implant Center, Dehradun. Plain static HTML, medically reviewed, consistent NAP and schema.
---
# Service page creation (Vital Dental Care & Implant Center)

The site is **static HTML/CSS/JS with no build step** (Vercel, `vercel.json` for
redirects and headers). There is no Next.js, React or Tailwind: a service page is
one HTML file in `services/` styled by `styles/main.css` and `styles/vdc-service.css`.
Start from an existing page such as `services/root-canal-treatment.html`.

## 1. Facts that must always match

- **Clinic:** Vital Dental Care &amp; Implant Center
- **Address (exact):** Haripuram Colony, 2, GMS Rd, Engineers Enclave, Kanwali, Dehradun, Uttarakhand 248171
- **Phone / WhatsApp:** +91 92868 98353
- **Hours:** Sunday to Friday, 10:00–14:00 and 16:00–20:00. Closed Saturday.
- **Google profile / map link:** `https://share.google/1E5aOGVYuPMQtEQG3`
- **Doctors:** Dr. Pragati Singh, B.D.S., M.D.S. — Endodontist (`../team.html#pragati-singh`);
  Dr. Kajol Verma (`../team.html#kajol-verma`).
- **Areas served (for the local box):** Kanwali, GMS Road, Engineers Enclave,
  Vasant Vihar, Kamla Palace, Chaman Vihar, Majra, Niranjanpur.
- **Tone:** calm, plain, specific. Explain the procedure; do not oversell it.

## 2. SEO and content rules

- **No keyword stuffing.** Do not put "Best Dentist in Dehradun" or "Best Dental
  Clinic in Dehradun" into titles, headings, alt text or link anchors. Use the
  service name + "in Dehradun" once in the title and H1, then write naturally.
- **Title:** under about 60 characters, e.g. `Root Canal Treatment in Dehradun | Vital Dental`.
- **Description:** 140–160 characters: what the treatment is for, who does it,
  where (GMS Road / Kanwali), and an invitation to book.
- **URL:** `services/<slug>.html`. Canonical, `og:url` and schema `url` must all
  use the `.html` form.
- **No invented prices, success rates or patient numbers.** Use only figures the
  clinic has supplied. Until then, explain what affects cost.
- At least ~600 words of real explanation; answer the main question in the
  first paragraph under the H1.

## 3. Medical review (required)

Dr. Pragati Singh checks every new service page and every change to medical
content before merge. The page shows, under the hero subcopy:

```html
<p class="article-meta">Medically reviewed by <a href="../team.html#pragati-singh">Dr. Pragati Singh</a>, B.D.S., M.D.S. &mdash; Endodontist &nbsp;&middot;&nbsp; Last reviewed <time datetime="YYYY-MM-DD">Month YYYY</time></p>
```

and the `MedicalWebPage` JSON-LD carries the same date:

```json
"reviewedBy": {"@type": "Person", "@id": "https://www.vitaldentaldoon.in/team.html#pragati-singh", "name": "Dr. Pragati Singh"},
"lastReviewed": "YYYY-MM-DD"
```

Only add or change these when she has actually reviewed the page. Use
`python3 tools/mark_reviewed.py YYYY-MM-DD services/<page>.html` to add both.

## 4. Page structure

1. `<head>`: title, description, canonical, `og:*` (image from `Photos/og/*.jpg`,
   1200×630, with width/height tags), `og:site_name`, `twitter:card`; the shared
   local assets (`/styles/fonts.css`, `/scripts/lenis.min.js`, `gsap.min.js`,
   `ScrollTrigger.min.js`, copying current `?v=` numbers). No CDN or Google Fonts links.
2. JSON-LD: `BreadcrumbList` Home › Treatments (`services.html`) › page; `MedicalWebPage` (with `about` → `MedicalProcedure`, `reviewedBy`,
   `lastReviewed`), and `FAQPage` matching the visible FAQ word
   for word. Refer to the clinic by its `@id` rather than repeating a full
   `Dentist` block.
3. Hero: breadcrumb, H1, 2–3 lines of subcopy, the reviewed line, a booking
   button. The hero image gets `fetchpriority="high"`, `width`/`height`, no lazy.
4. What the treatment is and who needs it.
5. Treatments offered (from the matrix below).
6. What happens at the visit, step by step; recovery; when to call.
7. Who treats you (link to the team page; no superlatives).
8. FAQ (3–6 questions).
9. Local box (`.svc-local`): address, hours, appointments, related articles.

## 5. Services matrix (source of truth for sub-services)
When prompted to build a specific page, pull the sub-services strictly from this list:

### A. Core Authority Pages (Homepage & About)
- **Target URL:** `/` (homepage) and `/team.html`
- **Keywords:** dentist in Dehradun, dental clinic in Dehradun, dental implant center GMS Road, Dr. Pragati Singh.
- **Focus:** E-E-A-T (Experience, Expertise, Authoritativeness, Trustworthiness). Highlight clinic amenities, the Google rating and review count exactly as the clinic gives them, and comprehensive care. Use `Dentist` schema instead of generic `LocalBusiness`.

### B. Pediatric Dentistry (Kids' Dental Care)
- **Target URL:** `/services/pediatric-dentistry.html`
- **Keywords:** pediatric dentist Dehradun, child-friendly dental clinic GMS road, kids tooth extraction.
- **Clinical Sub-Services:** Extraction of milk tooth, Endodontic treatment (milk tooth), Preformed Metal Crowns, Space Maintainers (One quadrant), Myofunctional appliances, Fluoride therapy, Habit breaking appliance.

### C. Oral Surgery & Extractions
- **Target URL:** `/services/oral-surgery-extractions.html`
- **Keywords:** Painless wisdom tooth removal Dehradun, safe tooth extraction Kanwali, oral surgeon near me, dry socket treatment.
- **Clinical Sub-Services:** Extraction (Anterior, Premolar, Molar), Wisdom/Impacted tooth extraction (Upper & Lower), Cyst removal, Bone plating for fracture reduction, TMJ relocation (non-surgical), Frenectomy, Interdental wiring/splinting, Apicectomy, Surgical exposure of tooth, Treatment of Dry socket.

### D. Prosthodontics (Crowns, Bridges & Dentures)
- **Target URL:** `/services/dental-crowns-dentures.html`
- **Keywords:** zirconia crowns Dehradun, affordable complete dentures, tooth cap fixing near me, PFM crowns.
- **Clinical Sub-Services:** Provisional Acrylic Crown, Indirect Ceramic Veneer, PFM Crown (Vita), Zircon + Ceramic/Monolith Crown, Co-Cr Metal Crown, Complete Dentures (Upper/Lower/Both), Flexible/Cast/Acrylic Partial Dentures, Clear Night Guard.

### E. Cosmetic Dentistry & Restorations
- **Target URL:** `/services/cosmetic-fillings.html`
- **Keywords:** Smile makeover clinic Dehradun, teeth gap filling, tooth colored fillings, dental veneers.
- **Clinical Sub-Services:** Temporary/GIC Restoration, Composite Restoration (One/Two/Three surface), Pit & Fissure Sealant, Direct composite veneer, Fiber Post Bonding.

### F. Periodontal Therapy (Gum Care & Cleaning)
- **Target URL:** `/services/teeth-cleaning-gum-care.html`
- **Keywords:** Professional teeth cleaning Dehradun, bleeding gums treatment, loose teeth splinting, scaling and polishing.
- **Clinical Sub-Services:** Oral Prophylaxis (Upper & Lower jaw), Flap Surgery (Quadrant/Full mouth), Curettage (2-3 teeth region), Splinting of teeth (3-6 teeth), Gingivectomy (Quadrant).

## 6. After building a page

1. Link it from the nav dropdown and footer services lists, the homepage services
   section, and add a card to `services.html` (and its ItemList JSON-LD).
2. Add it to the homepage `hasOfferCatalog` entry for that procedure (`url`).
3. Add it to `llms.txt`.
4. Run `python3 tools/update_sitemap.py`.
5. Check links, images, JSON-LD parsing and a 390 px mobile render with no
   console errors.
6. Commit with `feat: add service page for <service>` and push to the working
   branch. Do not merge before the medical review.
