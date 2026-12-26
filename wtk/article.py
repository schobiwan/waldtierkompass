# -*- coding: utf-8 -*-
"""Bausteine für Textseiten (Spurenseiten, Kaufberatung, Vergleiche): Verweise im Text, Absätze, Abschnitte,
häufige Fragen mit FAQPage-Strukturdaten, Weiterlesen-Kapseln und WebPage-Strukturdaten."""
import re

from .config import DOMAIN, CONTENT_ISO, AUTHOR, MONTHS
from .helpers import esc, slug
from .media import new_tab

LINK = re.compile(r"\[\[(.+?)\|(.+?)\]\]")


def rich(t, R):
    """Text mit Verweisen: [[arten/dachs/|Dachs]] wird zum Link (Adresse relativ zur Wurzel); [[https://…|Text]] verweist auf eine andere Seite."""
    return links(esc(t), R)


def links(html, R):
    """Ersetzt die Verweise in fertigem HTML (z. B. in Listenpunkten)."""
    def link(m):
        if m.group(1).startswith("https://"):
            return f'<a href="{m.group(1)}" rel="noopener">{m.group(2)}</a>'
        return f'<a href="{R}{m.group(1)}index.html">{m.group(2)}</a>'
    return LINK.sub(link, html)


def paras(R, items):
    """Absätze (Text mit Verweisen) und Listen (Liste von HTML-Punkten) in der angegebenen Reihenfolge."""
    out = ""
    for it in items:
        if isinstance(it, list):
            out += '<ul class="tiplist">' + "".join(f"<li>{links(x, R)}</li>" for x in it) + "</ul>"
        else:
            out += f"<p>{rich(it, R)}</p>"
    return out


def section(h, inner):
    """Abschnitt mit Überschrift; die Kennung ergibt sich aus der Überschrift."""
    sid = "h-" + slug(h)
    return f'<section class="deep" aria-labelledby="{sid}"><h2 id="{sid}">{esc(h)}</h2>{inner}</section> '


def table(R, cols, rows, caption=""):
    """Vergleichstabelle mit Spalten- und Zeilenköpfen; caption = Beschriftung für Screenreader. Zellen dürfen Verweise enthalten."""
    cap = f'<caption class="sr-only">{esc(caption)}</caption>' if caption else ""
    thead = "".join(f'<th scope="col">{esc(c)}</th>' for c in cols)
    trs = "".join(f'<tr><th scope="row">{esc(r[0])}</th>' + "".join(f'<td data-label="{esc(c)}">{rich(v, R)}</td>' for c, v in zip(cols[1:], r[1:])) + "</tr>"
                  for r in rows)
    return f'<div class="cmp-wrap"><table class="cmp">{cap}<thead><tr>{thead}</tr></thead><tbody>{trs}</tbody></table></div>'


def faq_section(faq):
    return ('<section class="faq" aria-labelledby="h-faq"><h2 id="h-faq">Häufige Fragen</h2>'
            + "".join(f'<div class="qa"><h3>{esc(q)}</h3><p>{esc(a)}</p></div>' for q, a in faq) + "</section> ")


def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def more_section(R, links):
    """Weiterlesen als Kapseln; links = [(Text, Pfad relativ zur Wurzel)]."""
    return ('<section class="more" aria-labelledby="h-more"><h2 id="h-more">Weiterlesen</h2><ul class="pills">'
            + "".join(f'<li><a href="{R}{href}index.html">{esc(lab)}</a></li>' for lab, href in links) + "</ul></section>")


def webpage_ld(p, path):
    """WebPage-Strukturdaten; path = Adresse ohne Domain, z. B. spuren/marderspuren/."""
    return {"@context": "https://schema.org", "@type": "WebPage", "name": p["h1"], "description": p["desc"], "inLanguage": "de-DE",
            "url": f"{DOMAIN}/{path}", "dateModified": CONTENT_ISO, "author": AUTHOR}


def sources_section(sources, updated):
    """Quellenliste mit Stand; sources = [(Name, Adresse)], updated = ISO-Datum."""
    y, mo, _ = updated.split("-")
    return ('<section class="more" aria-labelledby="h-src"><h2 id="h-src">Quellen</h2><ul class="morelinks">'
            + "".join(f'<li>{new_tab(esc(u), esc(n))}</li>' for n, u in sources)
            + f'</ul><p class="stand">Stand: <time datetime="{updated}">{MONTHS[int(mo)-1]} {y}</time></p></section> ')
