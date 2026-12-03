#!/usr/bin/env python3
"""
Erzeugt aus index.html (Vorlage = Startseite) für jeden Bereich eine eigene Seite,
z. B. /urunler/index.html, mit eigenem <title>, meta description, canonical und og-Tags.
Außerdem: Routen-Tabelle in alle Seiten eintragen und sitemap.xml neu schreiben.

Ausführen nach JEDER Änderung an index.html oder scripts/routes.json:
    python3 scripts/build_routes.py
"""
import datetime, html, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / 'scripts/routes.json').read_text(encoding='utf-8'))
SITE, ROUTES = CFG['site'], CFG['routes']
TODAY = datetime.date.today().isoformat()


def attr(v):
    return html.escape(v, quote=True)


def sub1(pattern, repl, text, label):
    new, n = re.subn(pattern, lambda m: repl, text, count=1, flags=re.S)
    if n != 1:
        sys.exit(f'FEHLER: {label} nicht gefunden – index.html geändert? Muster: {pattern}')
    return new


def set_head(doc, r):
    url = SITE + r['path']
    doc = sub1(r'<title>.*?</title>', f'<title>{html.escape(r["title"])}</title>', doc, 'title')
    doc = sub1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{attr(r["description"])}">', doc, 'description')
    doc = sub1(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', doc, 'canonical')
    doc = sub1(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', doc, 'og:url')
    doc = sub1(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{attr(r["title"])}">', doc, 'og:title')
    doc = sub1(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{attr(r["description"])}">', doc, 'og:description')
    return doc


def main():
    src_path = ROOT / 'index.html'
    src = src_path.read_text(encoding='utf-8')

    # 1) Routen-Tabelle für den Router (Klick ohne Neuladen) eintragen
    table = {r['id']: {'path': r['path'], 'title': r['title'], 'description': r['description']} for r in ROUTES}
    src = sub1(r'/\*ROUTES\*/.*?/\*END_ROUTES\*/',
               '/*ROUTES*/window.MNZ_ROUTES=' + json.dumps(table, ensure_ascii=False) + ';/*END_ROUTES*/', src, 'ROUTES-Marker')
    home = next(r for r in ROUTES if r['id'] == 'home')
    src = set_head(src, home)
    src = sub1(r'<body data-route="[^"]*">', '<body data-route="home">', src, 'body data-route')
    src_path.write_text(src, encoding='utf-8')

    # 2) Unterseiten erzeugen
    for r in ROUTES:
        if r['id'] == 'home':
            continue
        doc = set_head(src, r)
        doc = sub1(r'<body data-route="[^"]*">', f'<body data-route="{r["id"]}">', doc, 'body data-route')
        # FAQ-Schema nur auf der Startseite behalten (keine doppelten FAQ-Daten)
        m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', doc, re.S)
        if m:
            data = [d for d in json.loads(m.group(2)) if d.get('@type') != 'FAQPage']
            doc = doc[:m.start(2)] + '\n' + json.dumps(data, ensure_ascii=False) + '\n' + doc[m.end(2):]
        out = ROOT / r['path'].strip('/') / 'index.html'
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(doc, encoding='utf-8')
        print('  erzeugt', r['path'])

    # 3) sitemap.xml: Startseite, Bereiche, eigenständige Seiten (Ordner mit index.html), Rechtstexte
    route_paths = [r['path'] for r in ROUTES]
    skip = {'assets', 'scripts', '.git'}
    other = sorted('/' + p.parent.name + '/' for p in ROOT.glob('*/index.html')
                   if p.parent.name not in skip and '/' + p.parent.name + '/' not in route_paths)
    entries = [('/', '1.0', 'weekly')] + [(p, '0.7', 'monthly') for p in route_paths if p != '/']
    entries += [(p, '0.9' if p == '/buca-perde/' else '0.8', 'monthly') for p in other]
    entries += [('/cerez-politikasi.html', '0.2', 'yearly'), ('/kvkk-aydinlatma-metni.html', '0.2', 'yearly')]
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    xml += [f'  <url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod><changefreq>{c}</changefreq><priority>{pr}</priority></url>'
            for p, pr, c in entries]
    xml.append('</urlset>')
    (ROOT / 'sitemap.xml').write_text('\n'.join(xml) + '\n', encoding='utf-8')
    print(f'  sitemap.xml: {len(entries)} Adressen')


if __name__ == '__main__':
    main()
