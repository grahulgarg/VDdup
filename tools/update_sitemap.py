"""Rewrite sitemap.xml so each <lastmod> is the page's real last change.

Run from the repository root after committing page changes:
    python3 tools/update_sitemap.py

The date is the last commit that touched the file; a file with uncommitted
changes gets today's date. URL order is kept from the existing sitemap, and
any indexable page missing from it is appended. Not deployed (.vercelignore
excludes *.py).
"""
import datetime, glob, os, re, subprocess

DOMAIN = 'https://www.vitaldentaldoon.in/'
EXCLUDE = {'404.html'}


def page_for(url):
    path = url[len(DOMAIN):]
    return path or 'index.html'


def last_change(path):
    dirty = subprocess.run(['git', 'status', '--porcelain', '--', path],
                           capture_output=True, text=True).stdout.strip()
    if dirty:
        return datetime.date.today().isoformat()
    out = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', path],
                         capture_output=True, text=True).stdout.strip()
    return out or datetime.date.today().isoformat()


def main():
    urls = re.findall(r'<loc>(.*?)</loc>', open('sitemap.xml', encoding='utf-8').read())
    pages = sorted(glob.glob('*.html') + glob.glob('services/*.html') + glob.glob('articles/*.html'))
    known = {page_for(u) for u in urls}
    for p in pages:
        if p not in known and p not in EXCLUDE:
            urls.append(DOMAIN + ('' if p == 'index.html' else p))
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        p = page_for(u)
        if not os.path.exists(p):
            print('dropping missing page', u)
            continue
        lines += ['  <url>', f'    <loc>{u}</loc>', f'    <lastmod>{last_change(p)}</lastmod>', '  </url>']
    lines.append('</urlset>')
    open('sitemap.xml', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print(len(urls), 'URLs written')


if __name__ == '__main__':
    main()
