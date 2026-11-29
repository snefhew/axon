"""Bouwt de losse pagina's van de Axon-site uit content/pages.md.

Gebruik:  python build_pages.py
Bij livegang op een eigen domein: zet BASE op het domein en LIVE op True,
draai dit script opnieuw en haal ook de noindex uit index.html.
"""
import html, json, re, datetime, pathlib

ROOT = pathlib.Path(__file__).parent
BASE = "https://snefhew.github.io/axon"   # bij livegang: https://axonwebdesign.nl (bijvoorbeeld)
LIVE = False                               # False = noindex + robots Disallow
TODAY = datetime.date.today().isoformat()
GROUPS = ["Voor zzp", "Voor mkb", "Websites", "Hosting", "Vindbaarheid", "Extra's", "Werk", "Branches", "Kennis"]
SECTIONS = {"zzp": "Voor zzp", "mkb": "Voor mkb"}
SHOTS = {"werk/mentink-op-maat": ("werk-mentink-lang.webp", "mentinkopmaat.nl", 2400),
         "werk/le-grand-service": ("werk-legrand-lang.webp", "legrandservice.nl", 3416)}

LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="#78a2dc"/>'
        '<path d="M8 24 16 7l8 17" fill="none" stroke="#0e2140" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
        '<circle cx="16" cy="19" r="2.4" fill="#0e2140"/></svg>')


def parse(path):
    pages = []
    for chunk in path.read_text(encoding="utf-8").split("=== ")[1:]:
        head, body = chunk.split("\n---\n", 1)
        meta = {"faq": []}
        for line in head.strip().splitlines():
            k, v = line.split(":", 1)
            k, v = k.strip(), v.strip()
            if k == "faq":
                q, a = v.split("||"); meta["faq"].append((q.strip(), a.strip()))
            else:
                meta[k] = v
        meta["related"] = [r.strip() for r in meta.get("related", "").split(",") if r.strip()]
        meta["body"] = body.strip()
        pages.append(meta)
    return pages


def prefix(slug):
    return "../" * (slug.count("/") + 1) if slug else ""


def link(href, pre):
    """Interne links (/slug/ of /) relatief maken, zodat het ook onder /axon/ werkt."""
    if href.startswith("/"):
        return pre + href.lstrip("/") if href != "/" else (pre or "./")
    return href


def inline(t, pre):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    def a(m):
        h = link(m.group(2), pre)
        ext = ' target="_blank" rel="noopener"' if h.startswith("http") else ""
        return f'<a href="{h}"{ext}>{m.group(1)}</a>'
    return re.sub(r"\[(.+?)\]\((.+?)\)", a, t)


def md(src, pre):
    out, lines, i = [], src.splitlines(), 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1; continue
        if ln.startswith("## "):
            out.append(f"<h2>{inline(ln[3:], pre)}</h2>"); i += 1
        elif ln.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(f"<li>{inline(lines[i][2:], pre)}</li>"); i += 1
            out.append('<ul class="checks">' + "".join(items) + "</ul>")
        elif re.match(r"\d+\. ", ln):
            items = []
            while i < len(lines) and re.match(r"\d+\. ", lines[i]):
                items.append(f"<li>{inline(re.sub(r'^\d+\. ', '', lines[i]), pre)}</li>"); i += 1
            out.append('<ol class="steps">' + "".join(items) + "</ol>")
        elif ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            cell = lambda c: '<span class="yes" aria-label="ja"></span>' if c == "Ja" else inline(c, pre)
            t = '<div class="table"><table><thead><tr>' + "".join(f"<th>{inline(c, pre)}</th>" for c in rows[0]) + "</tr></thead><tbody>"
            t += "".join("<tr>" + "".join(f"<td>{cell(c)}</td>" for c in r) + "</tr>" for r in rows[2:])
            out.append(t + "</tbody></table></div>")
        elif ln.startswith("> "):
            out.append(f'<p class="callout">{inline(ln[2:], pre)}</p>'); i += 1
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not re.match(r"(## |- |\d+\. |\||> )", lines[i]):
                para.append(lines[i]); i += 1
            out.append(f"<p>{inline(' '.join(para), pre)}</p>")
    return "\n".join(out)


def url(slug):
    return f"{BASE}/{slug}/" if slug else f"{BASE}/"


def head(title, desc, slug, h1, ld, ogtype="website"):
    pre = prefix(slug)
    robots = "index, follow, max-image-preview:large" if LIVE else "noindex, nofollow"
    e = lambda s: html.escape(s, quote=True)
    return f"""<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="{robots}">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url(slug)}">
<meta property="og:type" content="{ogtype}">
<meta property="og:title" content="{e(h1)} | Axon">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url(slug)}">
<meta property="og:image" content="{BASE}/og.jpg">
<meta name="theme-color" content="#0e2140">
<link rel="icon" href="{pre}axon-logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Funnel+Display:wght@400;500;600&family=Funnel+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}pages.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<header class="top">
  <div class="wrap bar">
    <a href="{pre or './'}" class="logo">{LOGO}Axon</a>
    <nav class="links" aria-label="Navigatie">
      <a href="{pre or './'}">Home</a>
      <a href="{pre}#werk">Werk</a>
      <a href="{pre}#prijzen">Prijzen</a>
      <a href="{pre}meer/">Alle pagina's</a>
      <a href="{pre}#contact" class="cta">Offerte</a>
    </nav>
  </div>
</header>
"""


def foot(pre):
    return f"""<section class="band">
  <div class="wrap band-in">
    <h2>Zin in een site die werkt?</h2>
    <p>Vanaf €199, binnen twee weken online. Je krijgt binnen twee werkdagen een vaste prijs.</p>
    <a class="btn" href="{pre}#contact">Vraag een offerte aan</a>
  </div>
</section>
<footer class="foot">
  <div class="wrap foot-in">
    <a href="{pre or './'}" class="logo">{LOGO}Axon</a>
    <nav><a href="{pre or './'}">Home</a><a href="{pre}#prijzen">Prijzen</a><a href="{pre}zzp/">Voor zzp</a><a href="{pre}mkb/">Voor mkb</a><a href="{pre}meer/">Alle pagina's</a><a href="{pre}#contact">Contact</a></nav>
    <span>© 2026 Axon</span>
  </div>
</footer>
</body>
</html>
"""


def crumbs(p):
    items = [("Home", "")]
    if p["slug"] != "meer":
        items.append(("Alle pagina's", "meer"))
        top = p["slug"].split("/")[0]
        if "/" in p["slug"] and top in SECTIONS:
            items.append((SECTIONS[top], top))
        items.append((p["h1"], p["slug"]))
    else:
        items.append(("Alle pagina's", "meer"))
    return items


def jsonld(p):
    canon = url(p["slug"])
    graph = [{"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": n + 1, "name": name, "item": url(s)} for n, (name, s) in enumerate(crumbs(p))]}]
    org = {"@type": "ProfessionalService", "@id": f"{BASE}/#axon", "name": "Axon", "url": f"{BASE}/"}
    if p["group"] == "Kennis":
        graph.append({"@type": "Article", "headline": p["h1"], "description": p["description"], "url": canon,
                      "inLanguage": "nl-NL", "dateModified": TODAY, "author": org, "publisher": org})
    elif p["group"] == "Werk":
        graph.append({"@type": "CreativeWork", "name": f"Website {p['h1']}", "description": p["description"],
                      "url": canon, "creator": org})
    else:
        graph.append({"@type": "Service", "name": p["h1"], "description": p["description"], "url": canon,
                      "provider": org, "areaServed": {"@type": "Country", "name": "Nederland"}})
    if p["faq"]:
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)


def page_html(p, by_slug):
    pre = prefix(p["slug"])
    out = head(p["title"], p["description"], p["slug"], p["h1"], jsonld(p),
               "article" if p["group"] == "Kennis" else "website")
    cr = crumbs(p)
    bc = " <span>/</span> ".join(
        f'<a href="{link("/" + s + "/" if s else "/", pre)}">{html.escape(n)}</a>' if k < len(cr) - 1
        else f'<span aria-current="page">{html.escape(n)}</span>' for k, (n, s) in enumerate(cr))
    out += f"""<main>
<section class="hero">
  <div class="wrap">
    <nav class="crumbs" aria-label="Kruimelpad">{bc}</nav>
    <p class="group">{html.escape(p['group'])}</p>
    <h1>{html.escape(p['h1'])}</h1>
    <p class="lede">{inline(p['lede'], pre)}</p>
  </div>
</section>
<div class="wrap layout">
  <article class="prose">
"""
    if p["slug"] in SHOTS:
        img, host, h = SHOTS[p["slug"]]
        out += (f'<a class="shot" href="https://{host}" target="_blank" rel="noopener" aria-label="Open {host}">'
                f'<div class="shot-bar"><i></i><i></i><i></i><span>{host}</span></div>'
                f'<div class="shot-view"><img src="{pre}{img}" alt="De website {host}" width="1200" height="{h}"></div></a>\n')
    out += md(p["body"], pre) + "\n"
    if p["faq"]:
        out += '<h2>Vragen</h2>\n<div class="faq">' + "".join(
            f"<details><summary>{html.escape(q)}</summary><p>{inline(a, pre)}</p></details>" for q, a in p["faq"]) + "</div>\n"
    if p["slug"] in SECTIONS:
        kids = [x for x in by_slug.values() if x["slug"].startswith(p["slug"] + "/")]
        out += f'<h2>Alles {SECTIONS[p["slug"]].lower()}</h2><div class="kids">' + "".join(
            f'<a href="{pre}{k["slug"]}/"><strong>{html.escape(k["h1"])}</strong><span>{html.escape(k["description"])}</span></a>' for k in kids) + "</div>\n"
    out += f"""  </article>
  <aside class="card">
    <p class="card-h">Website vanaf <strong>€199</strong></p>
    <ul class="checks small"><li>Eigen ontwerp</li><li>Binnen twee weken online</li><li>SEO en GEO</li><li>Hosting vanaf €14,99 per maand</li></ul>
    <a class="btn" href="{pre}#contact">Vraag een offerte aan</a>
    <a class="small-link" href="{pre}#prijzen">Bekijk alle prijzen</a>
  </aside>
</div>
"""
    rel = [by_slug[r] for r in p["related"] if r in by_slug]
    if rel:
        out += '<section class="related"><div class="wrap"><h2>Verder lezen</h2><div class="rel-grid">' + "".join(
            f'<a class="rel" href="{pre}{r["slug"]}/"><span class="tag">{html.escape(r["group"])}</span>'
            f'<strong>{html.escape(r["h1"])}</strong><span>{html.escape(r["lede"])}</span></a>' for r in rel) + "</div></div></section>\n"
    return out + "</main>\n" + foot(pre)


def hub_html(pages):
    p = {"slug": "meer", "h1": "Alle pagina's", "group": "", "faq": []}
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": url("")},
            {"@type": "ListItem", "position": 2, "name": "Alle pagina's", "item": url("meer")}]},
        {"@type": "CollectionPage", "name": "Alle pagina's", "url": url("meer"),
         "hasPart": [{"@type": "WebPage", "name": x["h1"], "url": url(x["slug"])} for x in pages]}]}, ensure_ascii=False)
    pre = prefix("meer")
    out = head("Alle pagina's: websites, hosting, extra's en kennis | Axon",
               "Alles van Axon op één plek: websites voor zzp en mkb, hosting, SEO en GEO, chatbots, automatiseringen, cases en uitleg.",
               "meer", "Alle pagina's", ld)
    out += f"""<main>
<section class="hero"><div class="wrap">
  <nav class="crumbs" aria-label="Kruimelpad"><a href="{pre}">Home</a> <span>/</span> <span aria-current="page">Alle pagina's</span></nav>
  <h1>Alle pagina's</h1>
  <p class="lede">Websites, hosting, extra's, ons werk en uitleg. Alles van Axon op één plek.</p>
</div></section>
<div class="wrap hub">
"""
    for g in GROUPS:
        items = [x for x in pages if x["group"] == g]
        out += f'<section><h2>{g}</h2><div class="rel-grid">' + "".join(
            f'<a class="rel" href="{pre}{x["slug"]}/"><strong>{html.escape(x["h1"])}</strong><span>{html.escape(x["lede"])}</span></a>'
            for x in items) + "</div></section>\n"
    return out + "</div>\n</main>\n" + foot(pre)


def main():
    pages = parse(ROOT / "content" / "secties.md") + parse(ROOT / "content" / "pages.md")
    by_slug = {p["slug"]: p for p in pages}
    for p in pages:
        assert p["group"] in GROUPS, p["slug"]
        for r in p["related"]:
            assert r in by_slug, f"{p['slug']}: onbekende related {r}"
        for m in re.findall(r"\]\((/[^)]*)\)", p["body"]):
            assert m == "/" or m.strip("/") in by_slug, f"{p['slug']}: dode link {m}"
        d = ROOT / p["slug"]; d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page_html(p, by_slug), encoding="utf-8", newline="\n")
    (ROOT / "meer").mkdir(exist_ok=True)
    (ROOT / "meer" / "index.html").write_text(hub_html(pages), encoding="utf-8", newline="\n")
    for folder in {p["slug"].split("/")[0] for p in pages if "/" in p["slug"]} - set(by_slug):
        (ROOT / folder / "index.html").write_text(
            f'<!doctype html><html lang="nl"><head><meta charset="utf-8"><title>Axon</title><meta name="robots" content="noindex, follow">'
            f'<meta http-equiv="refresh" content="0; url=../meer/"></head><body><a href="../meer/">Alle pagina\'s</a></body></html>\n',
            encoding="utf-8", newline="\n")

    slugs = [""] + ["meer"] + [p["slug"] for p in pages]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += [f"  <url><loc>{url(s)}</loc><lastmod>{TODAY}</lastmod></url>" for s in slugs]
    (ROOT / "sitemap.xml").write_text("\n".join(sm + ["</urlset>", ""]), encoding="utf-8", newline="\n")
    if LIVE:
        robots = f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n"
    else:
        robots = "# Nog niet live: niet indexeren\nUser-agent: *\nDisallow: /\n"
    (ROOT / "robots.txt").write_text(robots, encoding="utf-8", newline="\n")

    llms = ("# Axon\n\n> Axon bouwt websites voor zzp'ers en het mkb. Een site kost vanaf €199 eenmalig en staat binnen twee weken online. "
            "Hosting kost €14,99 per maand, of €19,99 per maand met onderhoud (updates, kleine aanpassingen, SEO en GEO bijhouden). "
            "Extra's zoals een AI-chatbot, automatiseringen, een prijscalculator of online afspraken gaan in overleg, met een vaste prijs vooraf. "
            "Alle prijzen exclusief btw.\n\n## Pagina's\n")
    for g in GROUPS:
        llms += f"\n### {g}\n\n" + "".join(f"- [{p['h1']}]({url(p['slug'])}): {p['description']}\n" for p in pages if p["group"] == g)
    (ROOT / "llms.txt").write_text(llms, encoding="utf-8", newline="\n")
    print(f"{len(pages) + 1} pagina's gebouwd (LIVE={LIVE})")


if __name__ == "__main__":
    main()
