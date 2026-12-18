---
name: dental-blog-writing
description: How to write or update an article in /articles for Vital Dental Care & Implant Center, Dehradun. Plain static HTML, medically reviewed, no keyword stuffing, no invented prices.
---

# Dental blog writing (Vital Dental Care & Implant Center)

The site is **static HTML/CSS/JS with no build step**, deployed on Vercel at
`https://www.vitaldentaldoon.in`. There is no Markdown pipeline, no Tailwind and
no React. Every article is one hand-written file in `articles/`.

## 1. Facts that must always match (NAP and people)

Copy these exactly. Do not paraphrase the address and do not change the PIN.

| Item | Value |
|---|---|
| Clinic name | Vital Dental Care &amp; Implant Center |
| Address | Haripuram Colony, 2, GMS Rd, Engineers Enclave, Kanwali, Dehradun, Uttarakhand 248171 |
| Phone / WhatsApp | +91 92868 98353 (`tel:+919286898353`, `https://wa.me/919286898353`) |
| Hours | Sunday to Friday, 10:00–14:00 and 16:00–20:00. Closed Saturday. |
| Google profile | `https://share.google/1E5aOGVYuPMQtEQG3` |
| Lead dentist | Dr. Pragati Singh, B.D.S., M.D.S. — Endodontist. Profile: `../team.html#pragati-singh` |
| Second dentist | Dr. Kajol Verma. Profile: `../team.html#kajol-verma` |

Treatments Dr. Pragati does include root canal, single-sitting root canal,
root canal **re-treatment (re-RCT)** and **apicoectomy**.

## 2. Writing rules

- **Answer the question first.** The first paragraph after the H1 should answer
  what the title asks in two or three plain sentences. AI search engines and
  featured snippets quote this paragraph.
- **One topic per article.** If an existing article already covers the topic,
  update it instead of writing a near-duplicate.
- **No keyword stuffing.** Do not write "Best Dentist in Dehradun" or
  "Best Dental Clinic in Dehradun" into headings or body copy. Mention Dehradun
  where it is natural (the local box, the closing section, local context such as
  hard water or tea drinking).
- **No invented numbers.** No prices, success rates, patient counts or review
  counts unless the clinic has supplied them. Cost articles explain what changes
  the price; they do not quote figures until the clinic gives a price list.
  Clinical figures (e.g. success rates) need a source the reviewer agrees with.
- **No promises.** Avoid "100% painless", "guaranteed", "permanent". Say what is
  usual and what to call about.
- **Say when to seek care.** Each medical article has a short "when to call"
  part (swelling, fever, pain that is getting worse, trauma).
- Tone: warm, calm, specific, Indian English, short paragraphs. Use `&mdash;`,
  `&ndash;`, `&rsquo;` entities as the existing files do.

## 3. Medical review (required)

Every new article, and every change to medical content in an existing one, must
be checked by **Dr. Pragati Singh** before it is merged. List the claims she
needs to check in the pull request or a `REVIEW-*.md` file (Markdown is not
deployed: `.vercelignore` excludes `*.md`).

After she approves:
- set `dateModified` in the JSON-LD and the "Updated" date in the hero to the
  approval date;
- leave `datePublished` as it was for an existing article.

## 4. File template

Start from a recently rewritten article (e.g. `articles/painless-root-canal.html`)
and keep its structure:

1. `<head>`
   - `<title>`: under about 60 characters, ends with `| Vital Dental`.
   - `meta description`: 140–160 characters, says what the reader will learn.
   - `canonical`, `og:*` (`og:image` from `Photos/og/*.jpg` with width 1200 and
     height 630), `og:site_name`, `twitter:card`.
   - Shared assets exactly as the other articles: `/styles/fonts.css?v=1`,
     `main.css`, `vdc-service.css`, `/scripts/lenis.min.js`, `gsap.min.js`,
     `ScrollTrigger.min.js`, `app.js`, `animations.js` (copy the current `?v=`
     numbers from an existing article). No CDN links, no Google Fonts links.
   - One JSON-LD `@graph` with:
     - `BlogPosting`: headline, description, image, `datePublished`,
       `dateModified`, author by `@id` `https://www.vitaldentaldoon.in/team.html#pragati-singh`,
       publisher (`Dentist`), `mainEntityOfPage`;
     - `BreadcrumbList`: Home › Blog › article;
     - `FAQPage`: the same questions and answers as the visible FAQ, word for word.
2. Hero (`section.inner-hero`): breadcrumb, H1, one-line summary, then the meta
   line: by Dr. Pragati Singh (linked to `../team.html#pragati-singh`) ·
   Published date · Updated date · clinic name. Use `<time datetime="YYYY-MM-DD">`.
3. Body (`.inner-article-body`): the direct answer, then H2 sections. H3 only
   inside an H2. Use lists where the reader would scan.
4. `Frequently asked questions` H2 with 3–5 H3 questions and short answers.
5. `Talk to a dentist in Dehradun` H2 with the `.svc-local` box: address, hours,
   written by, appointments, and a "Related:" line linking the matching service
   page and 2–3 related articles.
6. WhatsApp CTA block. Its `?text=` must name this article's title.
7. Related cards and the standard footer (copy from an existing article).

## 5. Images

Use real clinic photos from `Photos/` (`Photos/small/*` for cards). Give every
`<img>` `width`, `height` and a descriptive `alt`. The first large image in the
viewport gets `fetchpriority="high"` and no `loading="lazy"`. Do not use
AI-generated pictures of patients or results.

## 6. After writing

1. Add a card to `blog.html` and an entry to its `ItemList` JSON-LD.
2. Add the URL to `llms.txt` if it is a main topic.
3. Run `python3 tools/update_sitemap.py` (adds or refreshes `lastmod`).
4. Check: all links and images resolve, the JSON-LD parses, the page renders on
   a 390 px wide screen with no console errors.
5. Commit with a message such as `content: add article on <topic>`.
