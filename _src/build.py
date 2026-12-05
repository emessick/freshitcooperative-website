#!/usr/bin/env python3
"""Build a FITC public site from _src/ into plain HTML at the repository root.

    python3 _src/build.py

No dependencies beyond Python 3. Each file in _src/pages/ is one page: a short
header block (title, description, nav) followed by the page body. The shared
header and footer come from _src/site.json, so a navigation change is made once.
The files written at the root are what GitHub Pages serves; _src/ is not published.
"""
import datetime
import html
import json
import pathlib
import sys

SRC = pathlib.Path(__file__).resolve().parent
ROOT = SRC.parent
SITE = json.loads((SRC / "site.json").read_text(encoding="utf-8"))
TODAY = datetime.date.today().isoformat()


def parse(path):
    text = path.read_text(encoding="utf-8")
    meta = {}
    if text.startswith("---"):
        head, _, body = text[3:].partition("\n---")
        for line in head.strip().splitlines():
            key, _, value = line.partition(":")
            meta[key.strip()] = value.strip()
        text = body.lstrip("\n")
    return meta, text


def url_for(name):
    base = "https://" + SITE["domain"] + "/"
    return base if name == "index.html" else base + name


def nav_html(active):
    out = []
    for item in SITE["nav"]:
        cur = ' aria-current="page"' if item.get("key") == active else ""
        out.append('<a href="%s"%s>%s</a>' % (item["href"], cur, html.escape(item["label"])))
    cta = SITE.get("cta")
    if cta:
        out.append('<a class="btn" href="%s">%s</a>' % (cta["href"], html.escape(cta["label"])))
    return "\n        ".join(out)


def footer_html():
    cols = []
    for col in SITE["footer"]["columns"]:
        links = "".join(
            '<li><a href="%s">%s</a></li>' % (l["href"], html.escape(l["label"])) for l in col["links"]
        )
        cols.append("<div><h4>%s</h4><ul>%s</ul></div>" % (html.escape(col["title"]), links))
    return "\n        ".join(cols)


def render(name, meta, body):
    title = meta.get("title", SITE["name"])
    full_title = title if name == "index.html" else "%s | %s" % (title, SITE["name"])
    desc = html.escape(meta.get("description", SITE["description"]), quote=True)
    robots = '<meta name="robots" content="noindex">\n  ' if meta.get("index") == "no" else ""
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(full_title)}</title>
  <meta name="description" content="{desc}">
  {robots}<link rel="canonical" href="{url_for(name)}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{html.escape(SITE['name'])}">
  <meta property="og:title" content="{html.escape(full_title, quote=True)}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{url_for(name)}">
  <meta property="og:image" content="https://{SITE['domain']}/assets/img/og.png">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="{SITE['theme_color']}">
  <link rel="icon" href="/assets/img/favicon.png" type="image/png">
  <link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="{SITE['fonts']}">
  <link rel="stylesheet" href="/assets/site.css">
</head>
<body class="{SITE['theme']}">
  <a class="skip" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="wrap">
      <a class="brand" href="/" aria-label="{html.escape(SITE['name'])} home">{SITE['brand_html']}</a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
      <nav class="nav" id="site-nav" aria-label="Main">
        {nav_html(meta.get('nav', ''))}
      </nav>
    </div>
  </header>
  <main id="main">
{body.rstrip()}
  </main>
  <footer class="site-footer">
    <div class="wrap">
      <div class="foot-grid">
        <div class="foot-brand">
          <a class="brand" href="/">{SITE['brand_html']}</a>
          <p>{SITE['footer']['blurb']}</p>
        </div>
        {footer_html()}
      </div>
      <div class="foot-legal">
        <span>&copy; <span data-year>{TODAY[:4]}</span> {SITE['footer']['legal']}</span>
        <span>{SITE['footer']['address']}</span>
      </div>
    </div>
  </footer>
  <script src="/assets/site.js" defer></script>
</body>
</html>
"""


def main():
    pages = sorted((SRC / "pages").glob("*.html"))
    urls = []
    for path in pages:
        meta, body = parse(path)
        (ROOT / path.name).write_text(render(path.name, meta, body), encoding="utf-8")
        if meta.get("index") != "no":
            urls.append((path.name, meta.get("priority", "0.6")))
    urls.sort(key=lambda u: (u[0] != "index.html", u[0]))
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for name, priority in urls:
        sitemap.append("  <url><loc>%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>"
                       % (url_for(name), TODAY, priority))
    sitemap.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sitemap) + "\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\nSitemap: https://%s/sitemap.xml\n" % SITE["domain"], encoding="utf-8")
    print("built %d pages for %s" % (len(pages), SITE["domain"]))


if __name__ == "__main__":
    sys.exit(main())
