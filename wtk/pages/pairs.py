# -*- coding: utf-8 -*-
"""Doppelgänger: Übersicht (/unterscheiden/) und je Paar eine Vergleichsseite."""
import random

from data import PAIRS, PAIR_DEEP, PAIR_TITLES, PAIR_DESC
from ..helpers import BY, esc, write, name_of, art_of, pair_title
from ..components import pair_card, photo_pair
from ..layout import page
from ..products import gearband, gear_for_pair
from ..article import faq_ld, sources_section, section, paras


# Fragen zu Merkmalen und Spuren: Karten unter den Vergleichen (Adresse, Titel, Text)
QUESTIONS = [("unterscheiden/marder-erkennen/", "Wie sieht ein Marder aus?", "Körperbau, Kehlfleck und der Unterschied zu Katze und Waschbär."),
             ("unterscheiden/molch-mit-orangem-bauch/", "Schwarzer Molch mit orangem Bauch", "Bergmolch, Kammmolch oder Teichmolch: Die Flecken entscheiden."),
             ("spuren/marder-oder-katzenspur/", "Marder- oder Katzenspur?", "Zehen zählen, Krallen suchen: Pfotenabdruck auf Auto und Terrasse."),
             ("spuren/waschbaerkot-oder-marderkot/", "Waschbärkot oder Marderkot?", "Form, Größe und Fundort im Vergleich, dazu Tipps zum Entfernen.")]

# Rückverweis auf die passende Merkmalseite: Paar → (Überschrift, Absatz)
PAIR_QUESTION = {
    "baummarder-oder-steinmarder": ("War es überhaupt ein Marder?", "Körperbau, Schwanz und Pfoten im Vergleich mit Katze und Waschbär zeigt die Seite [[unterscheiden/marder-erkennen/|Marder erkennen]]."),
    "rotfuchs-oder-steinmarder": ("Marder sicher erkennen", "Wie ein Marder aussieht und was ihn von Katze und Waschbär trennt, steht auf der Seite [[unterscheiden/marder-erkennen/|Marder erkennen]]."),
    "bergmolch-oder-teichmolch": ("Schwarzer Rücken, oranger Bauch?", "Alle vier heimischen Molche im Vergleich findest du auf der Seite [[unterscheiden/molch-mit-orangem-bauch/|Molch mit orangem Bauch]]."),
    "wildkatze-oder-hauskatze": ("Nur ein Pfotenabdruck?", "Ob Katze oder Marder gelaufen ist, klärt die Seite [[spuren/marder-oder-katzenspur/|Marder- oder Katzenspur]]."),
}


def question_section(R):
    lis = "".join(f'<li><a href="{R}{href}index.html"><b>{esc(t)}</b><span>{esc(d)}</span></a></li>' for href, t, d in QUESTIONS)
    return f'<section class="block" aria-labelledby="h-frage"><div class="wrap"><h2 id="h-frage">An Merkmalen und Spuren erkennen</h2><ul class="explore">{lis}</ul></div></section>'


def build_index():
    R = "../"
    body = (f'<section class="block page"> <div class="wrap"> <h1>Doppelgänger unterscheiden</h1> <p class="intro">Viele Waldtiere sehen sich auf den ersten Blick ähnlich '
            f'oder hinterlassen fast gleiche Spuren. Diese Merkmale helfen beim Unterscheiden.</p> <ul class="pairs">{"".join(pair_card(R, p) for p in PAIRS)}</ul> </div> </section>'
            f'{question_section(R)}'
            f'{gearband(R, "Zum Unterscheiden draußen", ("fernglas", "buch", "gips", "lupe"))}')
    write("unterscheiden/index.html", page("unterscheiden/index.html", "Doppelgänger unterscheiden",
                                           "Reh oder Rothirsch, Baummarder oder Steinmarder, Ringelnatter oder Kreuzotter: Waldtiere sicher unterscheiden.",
                                           body, active="unterscheiden", crumbs=[("Doppelgänger", "")]))


def related(p):
    """Drei weitere Vergleiche, bevorzugt aus derselben Tiergruppe; feste Zufallsfolge je Paar, damit der Build gleich bleibt."""
    others = [q for q in PAIRS if q["k"] != p["k"]]
    rnd = random.Random(p["k"])
    g0 = art_of(p["a"])[1]
    same = [q for q in others if art_of(q["a"])[1] == g0]
    rest = [q for q in others if q not in same]
    rnd.shuffle(same)
    rnd.shuffle(rest)
    return (same + rest)[:3]


def deep_sections(d):
    """Vertiefte Inhalte (Fließtext, häufige Fragen, Quellen) und FAQPage-Strukturdaten."""
    if not d:
        return "", None
    out = "".join(f'<section class="deep" aria-labelledby="h-t{i}"> <h2 id="h-t{i}">{esc(h)}</h2> <p>{esc(t)}</p> </section> ' for i, (h, t) in enumerate(d["text"]))
    out += ('<section class="faq" aria-labelledby="h-faq"> <h2 id="h-faq">Häufige Fragen</h2> '
            + "".join(f'<div class="qa"> <h3>{esc(q)}</h3> <p>{esc(a)}</p> </div> ' for q, a in d["faq"]) + '</section> ')
    out += sources_section(d["sources"], d["updated"])
    return out, faq_ld(d["faq"])


def build(p):
    R = "../../"
    a, b = p["a"], p["b"]
    na, nb = esc(name_of(a)), esc(name_of(b))
    rows = "".join(f'<tr><th scope="row">{esc(x)}</th><td data-label="{na}">{esc(y)}</td><td data-label="{nb}">{esc(z)}</td></tr>' for x, y, z in p["rows"])
    btns = " ".join(f'<a class="btn{"" if i == 0 else " ghost"}" href="{R}arten/{k}/index.html">{esc(name_of(k))} im Porträt</a>'
                    for i, k in enumerate([x for x in (a, b) if x in BY]))
    d = PAIR_DEEP.get(p["k"])
    deep, ld = deep_sections(d)
    if p["k"] in PAIR_QUESTION:
        h, t = PAIR_QUESTION[p["k"]]
        deep = section(h, paras(R, [t])) + deep
    body = (f'<article class="wrap pairpage"> <h1>{na} oder {nb}?</h1> <p class="intro">{esc(p["short"])}</p> {photo_pair(R, (a, b))}'
            f'<section aria-labelledby="h-cmp"> <h2 id="h-cmp">Die Unterschiede</h2> <div class="cmp-wrap"><table class="cmp"> '
            f'<thead><tr><td></td><th scope="col">{na}</th><th scope="col">{nb}</th></tr></thead> <tbody>{rows}</tbody> </table></div> '
            f'<p class="merksatz"><b>Merkhilfe:</b> {esc(p["tip"])}</p> <p class="actions"> {btns} </p> </section> '
            f'{deep}<section class="related" aria-labelledby="h-more"> <h2 id="h-more">Weitere Doppelgänger</h2> '
            f'<ul class="pairs three">{"".join(pair_card(R, q, "h3") for q in related(p))}</ul> </section> </article>'
            f'{gearband(R, "Zum Unterscheiden draußen", gear_for_pair(art_of(a)[1]))}')
    title = PAIR_TITLES.get(p["k"]) or f"{pair_title(p)}? Die Unterschiede"
    desc = PAIR_DESC.get(p["k"]) or p["short"]
    if p["k"] not in PAIR_DESC and len(desc) + len(" Aussehen, Spuren und Merkhilfe im Vergleich.") <= 160:
        desc += " Aussehen, Spuren und Merkhilfe im Vergleich."
    write(f"unterscheiden/{p['k']}/index.html", page(f"unterscheiden/{p['k']}/index.html", title, d["desc"] if d else desc, body,
                                                     active="unterscheiden", ld=ld, crumbs=[("Doppelgänger", "unterscheiden/index.html"), (pair_title(p), "")]))


def build_all():
    build_index()
    for p in PAIRS:
        build(p)
