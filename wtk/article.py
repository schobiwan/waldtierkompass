# -*- coding: utf-8 -*-
"""Bausteine für Textseiten (Spurenseiten, Kaufberatung, Vergleiche): Verweise im Text, Absätze, Abschnitte,
häufige Fragen mit FAQPage-Strukturdaten, Weiterlesen-Kapseln und WebPage-Strukturdaten."""
import re

from .config import DOMAIN, CONTENT_ISO, AUTHOR
from .helpers import esc, slug

LINK = re.compile(r"\[\[(.+?)\|(.+?)\]\]")


def rich(t, R):
    """Text mit Verweisen: [[arten/dachs/|Dachs]] wird zum Link (Adresse relativ zur Wurzel)."""
    return LINK.sub(lambda m: f'<a href="{R}{m.group(1)}index.html">{m.group(2)}</a>', esc(t))


def paras(R, items):
    """Absätze (Text mit Verweisen) und Listen (Liste von HTML-Punkten) in der angegebenen Reihenfolge."""
    out = ""
    for it in items:
        if isinstance(it, list):
            out += '<ul class="tiplist">' + "".join(f"<li>{x}</li>" for x in it) + "</ul>"
        else:
            out += f"<p>{rich(it, R)}</p>"
    return out


def section(h, inner):
    """Abschnitt mit Überschrift; die Kennung ergibt sich aus der Überschrift."""
    sid = "h-" + slug(h)
    return f'<section class="deep" aria-labelledby="{sid}"><h2 id="{sid}">{esc(h)}</h2>{inner}</section> '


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
