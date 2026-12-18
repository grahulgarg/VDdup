"""Add or remove the "Medically reviewed by Dr. Pragati Singh" marking on pages.

Use only for pages Dr. Pragati has actually read and approved:

    python3 tools/mark_reviewed.py 2027-01-10 services/dental-implants.html services/root-canal-treatment.html
    python3 tools/mark_reviewed.py --remove services/dental-implants.html

Adding writes, on each page:
  - the visible line under the hero subcopy:
    "Medically reviewed by Dr. Pragati Singh, B.D.S., M.D.S. — Endodontist · Last reviewed <Month YYYY>"
  - "reviewedBy" and "lastReviewed" on the page's MedicalWebPage / WebPage
    structured data.
Removing takes both away. Afterwards run python3 tools/update_sitemap.py.
Not deployed (.vercelignore excludes *.py).
"""
import datetime, json, re, sys

PERSON = {"@type": "Person", "@id": "https://www.vitaldentaldoon.in/team.html#pragati-singh",
          "name": "Dr. Pragati Singh"}
LINE_RE = re.compile(r'\n[ \t]*<p class="article-meta">Medically reviewed by.*?</p>', re.S)
LD_RE = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
PAGE_TYPES = {"MedicalWebPage", "WebPage"}


def page_nodes(data):
    nodes = data.get('@graph', [data]) if isinstance(data, dict) else data
    return [n for n in nodes if isinstance(n, dict) and n.get('@type') in PAGE_TYPES]


def edit_ld(html, date):
    def repl(m):
        data = json.loads(m.group(2))
        nodes = page_nodes(data)
        if not nodes:
            return m.group(0)
        for n in nodes:
            n.pop('reviewedBy', None); n.pop('lastReviewed', None)
            if date:
                n['reviewedBy'] = PERSON; n['lastReviewed'] = date
        body = json.dumps(data, indent=2, ensure_ascii=False)
        return m.group(1) + '\n' + body + '\n    ' + m.group(3)
    return LD_RE.sub(repl, html)


def main():
    args = sys.argv[1:]
    remove = '--remove' in args
    args = [a for a in args if a != '--remove']
    date = None
    if not remove:
        if not args or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', args[0]):
            print(__doc__); sys.exit(2)
        date = args.pop(0)
    for path in args:
        html = open(path, encoding='utf-8').read()
        html = LINE_RE.sub('', html)
        if date:
            d = datetime.date.fromisoformat(date)
            prefix = '../' if path.startswith(('services/', 'articles/')) else '/'
            line = (f'\n                <p class="article-meta">Medically reviewed by <a href="{prefix}team.html#pragati-singh">'
                    f'Dr. Pragati Singh</a>, B.D.S., M.D.S. &mdash; Endodontist &nbsp;&middot;&nbsp; Last reviewed '
                    f'<time datetime="{date}">{d.strftime("%B %Y")}</time></p>')
            html, n = re.subn(r'(<section class="inner-hero".*?<p class="hero-subcopy">.*?</p>)', lambda m: m.group(1) + line, html, count=1, flags=re.S)
            if not n:
                print(f'{path}: no hero subcopy found, visible line not added')
        html = edit_ld(html, date)
        open(path, 'w', encoding='utf-8').write(html)
        print(('removed from ' if remove else f'marked reviewed {date}: ') + path)


if __name__ == '__main__':
    main()
