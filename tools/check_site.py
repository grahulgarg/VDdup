"""Check a deployed copy of the site before and after a merge.

    python3 tools/check_site.py https://<preview>.vercel.app      # before merge
    python3 tools/check_site.py https://www.vitaldentaldoon.in --live   # after merge
    python3 tools/check_site.py http://localhost:8765            # local server

Checks every page in sitemap.xml (the repository copy):
  - returns 200 with HTML, no redirect chain
  - canonical tag and og:url name the production URL of that page
  - every JSON-LD block parses
  - every internal link, image, script and stylesheet returns 200
  - a page showing "Medically reviewed by" also has reviewedBy / lastReviewed
And for the site as a whole:
  - /index.html redirects to /, 404.html is served for unknown paths
  - robots.txt, sitemap.xml and llms.txt are served
  - repository-only files (*.md, *.py, skills/) are NOT served
  - with --live: security headers, and http:// and the bare domain
    redirect to https://www.

Standard library only. Exit code 1 if anything failed. Not deployed
(.vercelignore excludes *.py).
"""
import concurrent.futures as cf, html.parser, json, re, sys, urllib.error, urllib.parse, urllib.request

PROD = 'https://www.vitaldentaldoon.in/'
UA = 'Mozilla/5.0 (site-check)'


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


opener = urllib.request.build_opener(NoRedirect)


def fetch(url, follow=False):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    try:
        r = (urllib.request.urlopen if follow else opener.open)(req, timeout=30)
        return r.status, dict(r.headers), r.read()
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read()
    except Exception as e:  # network error
        return 0, {}, str(e).encode()


class Links(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(); self.refs = []; self.canonical = None; self.ogurl = None
        self.ld = []; self._in_ld = False; self._buf = ''

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'link' and a.get('rel') == 'canonical':
            self.canonical = a.get('href')
        if tag == 'meta' and a.get('property') == 'og:url':
            self.ogurl = a.get('content')
        for k in ('href', 'src'):
            if a.get(k) and not (tag == 'link' and a.get('rel') in ('canonical', 'preconnect', 'dns-prefetch')):
                self.refs.append(a[k])
        if tag == 'script' and a.get('type') == 'application/ld+json':
            self._in_ld = True; self._buf = ''

    def handle_endtag(self, tag):
        if tag == 'script' and self._in_ld:
            self.ld.append(self._buf); self._in_ld = False

    def handle_data(self, d):
        if self._in_ld:
            self._buf += d


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    live = '--live' in sys.argv
    if not args:
        print(__doc__); sys.exit(2)
    base = args[0].rstrip('/') + '/'
    fails, notes = [], []

    def fail(msg):
        fails.append(msg); print('FAIL', msg)

    locs = re.findall(r'<loc>(.*?)</loc>', open('sitemap.xml', encoding='utf-8').read())
    paths = [u[len(PROD):] for u in locs]
    assets = set()

    def check_page(path):
        url = base + path
        st, hd, body = fetch(url)
        out = []
        if st != 200:
            return [f'{path}: status {st}'], set()
        text = body.decode('utf-8', 'replace')
        p = Links(); p.feed(text)
        want = PROD + path
        if p.canonical != want:
            out.append(f'{path}: canonical {p.canonical!r}')
        if p.ogurl != want:
            out.append(f'{path}: og:url {p.ogurl!r}')
        for i, block in enumerate(p.ld):
            try:
                json.loads(block)
            except Exception as e:
                out.append(f'{path}: JSON-LD block {i} does not parse ({e})')
        if 'Medically reviewed by' in text and ('"reviewedBy"' not in text or '"lastReviewed"' not in text):
            out.append(f'{path}: shows "Medically reviewed by" but reviewedBy/lastReviewed is missing from its structured data')
        refs = set()
        for r in p.refs:
            if r.startswith(('mailto:', 'tel:', 'javascript:', '#', 'data:')):
                continue
            full = urllib.parse.urljoin(url, r).split('#')[0]
            if full.startswith(base):
                refs.add(full)
        return out, refs

    print(f'Checking {len(paths)} pages at {base}')
    with cf.ThreadPoolExecutor(8) as ex:
        for out, refs in ex.map(check_page, paths):
            for m in out:
                fail(m)
            assets |= refs

    page_urls = {base + p for p in paths}
    others = sorted(assets - page_urls)
    print(f'Checking {len(others)} linked files')
    with cf.ThreadPoolExecutor(8) as ex:
        for u, (st, hd, _) in zip(others, ex.map(lambda u: fetch(u, follow=True), others)):
            if st != 200:
                fail(f'linked file {u[len(base):]}: status {st}')

    # site-level
    st, hd, _ = fetch(base + 'index.html')
    loc = hd.get('Location') or hd.get('location') or ''
    if st not in (301, 308) or loc not in ('/', base):
        notes.append(f'/index.html returned {st} {loc!r} (expected a permanent redirect to /)')
    for f in ('robots.txt', 'sitemap.xml', 'llms.txt'):
        if fetch(base + f)[0] != 200:
            fail(f'{f} not served')
    st, _, body = fetch(base + 'this-page-does-not-exist-12345')
    if st != 404:
        fail(f'unknown path returned {st}, expected 404')
    for f in ('SEO-AUDIT.md', 'REVIEW-BATCH3.md', 'tools/update_sitemap.py', 'skills/dental-blog-writing/SKILL.md'):
        if fetch(base + f)[0] == 200:
            fail(f'{f} is publicly served (should be excluded from the deploy)')

    if live:
        st, hd, _ = fetch(base)
        h = {k.lower(): v for k, v in hd.items()}
        for k in ('strict-transport-security', 'x-content-type-options', 'referrer-policy',
                  'x-frame-options', 'permissions-policy'):
            if k not in h:
                fail(f'header {k} missing')
        host = urllib.parse.urlparse(base).hostname
        bare = host[4:] if host.startswith('www.') else host
        for start in (f'http://{host}/', f'https://{bare}/', f'http://{bare}/'):
            st, hd, _ = fetch(start)
            loc = hd.get('Location') or hd.get('location') or ''
            if st == 0:
                notes.append(f'{start} could not be reached from this machine; check it in a browser')
                continue
            if st not in (301, 307, 308) or not loc.startswith(f'https://{host}'):
                fail(f'{start} returned {st} {loc!r}, expected one redirect to https://{host}/')

    for n in notes:
        print('NOTE', n)
    print(f'\n{len(fails)} failure(s), {len(notes)} note(s)')
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
