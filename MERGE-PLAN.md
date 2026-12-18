# Merge plan: `claude/relaxed-pascal-a6j2iw` → `main`

Not published on the website (`*.md` is excluded from deploys).

## Decision (18 December 2026)

The clinic asked for everything to be merged now, without waiting for Dr.
Pragati's review. Everything was merged in one go. The only thing held back is
the claim that a doctor reviewed the pages: the "Medically reviewed by Dr.
Pragati Singh" lines and their structured data were removed before merging, and
the editorial policy says pages show that line only once she has reviewed them.
When she has read a page, run `python3 tools/mark_reviewed.py <YYYY-MM-DD> <page>`.

The rest of this file is the original two-stage plan, kept for reference; the
"after merging" checks below still apply.

## Where things stood before the decision

- The branch is **8 commits ahead of `main`** (150 files). `main` has not changed
  since the branch started, so it **merges cleanly**. There are no conflicts.
- Vercel built a **preview** of the latest commit successfully.
- Merging to `main` makes Vercel deploy to **www.vitaldentaldoon.in**.

| Commit | What it does | Needs medical sign-off? |
|---|---|---|
| `d5dea63` | SEO audit document (not deployed) | No |
| `b4f211e` | Fix stuck loader, self-host libraries, stronger H1, author links | No |
| `047b8c6` | 253 Google reviews, current Google profile link | No |
| `6040bd2` | Loading screen removed; one address with PIN 248171 | No |
| `e66d4c7` | **Batch 1**: structured data, link previews, sitemap, security headers, `llms.txt` | No |
| `5ba26ec` | **Batch 2**: faster homepage, self-hosted fonts, smaller images | No |
| `0d4f1d8` | **Batch 3**: 11 rewritten articles; "Medically reviewed by Dr. Pragati" on 8 service pages | **Yes**, see `REVIEW-BATCH3.md` |
| `2a93a65` | **Batch 4**: treatments, contact, privacy, editorial and re-treatment pages | **Yes**, see `REVIEW-BATCH4.md` |

## Recommended: merge in two stages

The first six commits change no medical content. They carry most of the speed
and structured-data gains, so there is no reason to hold them back.

**Stage A: now.** Merge up to and including `5ba26ec` (batch 2). Checked locally:
every page, link and image of that version passes `tools/check_site.py`.
**Stage B: after sign-off.** Merge the rest once Dr. Pragati has approved
`REVIEW-BATCH3.md` and `REVIEW-BATCH4.md`, and the clinic has answered the
privacy and editorial questions in `REVIEW-BATCH4.md`. Any corrections she asks
for are made on the branch first.

Decide before Stage A: the homepage hero says **5.0** stars while the stats
band says **4.9**. Send the current Google rating and both will be made to match.

### How to merge each stage

On GitHub, open a pull request into `main`:

- **Stage A:** a pull request from a branch cut at `5ba26ec`. The developer
  creates it with `git branch stage-a 5ba26ec` and pushes it.
- **Stage B:** a pull request from `claude/relaxed-pascal-a6j2iw`.

Use **"Create a merge commit"**, not squash. That way each batch stays a
separate commit and can be undone on its own.

## Checks before merging (on the Vercel preview)

### 1. Automatic check

From the repository root:

```bash
python3 tools/check_site.py https://<preview-url>.vercel.app
```

It must end with **0 failure(s)**. It checks:

- every page in the sitemap returns 200;
- canonical tags and `og:url` are correct;
- all structured data parses;
- any page that shows "Medically reviewed by" also carries the matching review data;
- every internal link, image, script and stylesheet loads;
- unknown paths return 404;
- `robots.txt`, `sitemap.xml` and `llms.txt` are served;
- repository-only files (`*.md`, `*.py`, `skills/`) are **not** served.

If Vercel's preview protection asks for a log-in, the check cannot run. Either
turn protection off for this preview, or run it only after merging (Stage A is low risk).

### 2. Visual check (about 10 minutes, phone and computer)

| Page | What to check |
|---|---|
| Home | No loading screen; heading and photos appear at once; scroll story plays; "253 Google reviews" opens the Google profile |
| Home and Contact | Booking form opens WhatsApp with name, phone, service and time filled in; "Open now / Closed" is right for the time of day; map shows |
| Any page | Services menu lists "Root Canal Re-treatment" and "All treatments"; footer shows Privacy, Editorial policy and Medical disclaimer links |
| A treatment page | "Medically reviewed by…" line is centred under the heading; FAQ opens and closes |
| An article (e.g. root canal pain) | Author line, published and updated dates, FAQ, address box |
| Gallery | Photos and the full-screen viewer work |
| Careers | Form sends (use a test entry, then delete it from the sheet) |
| Phone | Menu opens and closes; WhatsApp button shows; no sideways scrolling |

### 3. Google's tools on the preview (optional)

- [Rich Results Test](https://search.google.com/test/rich-results) on the homepage,
  one treatment page, one article and the re-treatment page. Expect no errors.
- [PageSpeed Insights](https://pagespeed.web.dev/) on the homepage, mobile.
  The hero should no longer be the slow part.

## Checks after each merge (on the live site, within an hour)

1. **Automatic check, live mode:**

   ```bash
   python3 tools/check_site.py https://www.vitaldentaldoon.in --live
   ```

   On top of the preview checks, this confirms:
   - the security headers are present;
   - `http://`, `vitaldentaldoon.in` (without www) and `/index.html` each
     redirect once to the right address.

2. **Google Search Console:**
   - re-submit `sitemap.xml`;
   - use **URL inspection → Request indexing** for the homepage and, after Stage B,
     the 5 new pages and the 11 rewritten articles (about 10 requests a day are
     allowed, so spread them over two days).
3. **Bing Webmaster Tools:** re-submit `sitemap.xml`. Bing feeds ChatGPT search.
4. **Google Business Profile** (after Stage B): set the website to the homepage and
   the **appointment link to `https://www.vitaldentaldoon.in/contact.html`**.
5. **Social preview:** paste the homepage link into WhatsApp. The preview should
   show the new 1200×630 image (WhatsApp may cache the old one for a day).

## Over the following weeks

- Search Console → **Pages**: the new pages move to "Indexed". "Crawled –
  currently not indexed" for a few days is normal.
- Search Console → **Core Web Vitals**: mobile should improve over 28 days as
  field data replaces old data.
- Search Console → **Enhancements**: breadcrumbs and FAQ detected without errors.
- Ask ChatGPT, Gemini and Perplexity "root canal specialist in Dehradun" and
  "dentist open on Sunday in Dehradun" monthly and note whether the clinic is named.

## If something goes wrong

- **Fastest:** Vercel dashboard → Deployments → the previous production deployment
  → **Instant Rollback**. The old site is back within seconds, and nothing in Git changes.
- **Then fix properly:** revert the merge commit on GitHub (the pull request page
  has a **Revert** button), or fix forward on the branch and merge again.
- Undoing one batch only: revert that batch's commit (each batch is a single commit).

## Baseline: live site before merging (checked 18 December 2026)

`python3 tools/check_site.py https://www.vitaldentaldoon.in --live` on the
current production site:

- All 84 existing pages, links and images load; canonical tags and structured
  data are fine. `https://vitaldentaldoon.in` redirects correctly to `www`.
- **Expected to be fixed by Stage A:** `llms.txt` missing; the
  `X-Content-Type-Options`, `Referrer-Policy`, `X-Frame-Options` and
  `Permissions-Policy` headers missing (HSTS is already there).
- **Expected to be fixed by Stage B:** the 5 new pages return 404.
- `http://` addresses could not be tested from the checking machine; open
  `http://vitaldentaldoon.in` in a browser and confirm it lands on
  `https://www.vitaldentaldoon.in/`.

The Vercel preview could not be checked automatically: it is behind Vercel's
log-in (Deployment Protection). Either do the visual check while logged in to
Vercel, or turn off protection for previews in Vercel → Project → Settings →
Deployment Protection while checking.
