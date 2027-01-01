# -*- coding: utf-8 -*-
"""Artseiten (/arten/<art>/) und die Übersicht aller Arten (/arten/)."""
from data import SPECIES, GROUPS, ACTS
from ..config import SITE, DOMAIN, CONTENT_ISO, MONTHS, MSLUG, AUTHOR
from ..helpers import (BY, CREDITS, PAIRBY, esc, write, slug, in_group, name_of, gender_of, photo_key, other_of, pair_title,
                       ein, mit_art, pronoun, join_and, mlist, mrange)
from ..components import card, actlegend, months_bar, trackbox, track_text
from ..icons import act_svg
from ..layout import page
from ..media import img, credit, lic_url, new_tab, photo_alt
from ..products import product, gear_for, gearband, ADNOTE
from .track_pages import PAGE_OF_SPECIES, BY_SLUG
from .tracks import GROUPS as TRACK_GROUPS


def build_index():
    R = "../"
    sec, n = [], 0
    for g in GROUPS:
        ss = in_group(g)
        sec.append(f'<h2 class="h3 grp-h" id="g-{slug(g)}">{g}</h2><ul class="grid">{"".join(card(R, s, i, eager=n + i < 4) for i, s in enumerate(ss))}</ul>')
        n += len(ss)
    kurz = tldr_box([(g, ", ".join(s["n"] for s in in_group(g))) for g in GROUPS])   # „Welche Waldtiere gibt es?“ als Antwort auf einen Blick
    body = (f'<section class="block page"> <div class="wrap"> <h1>Alle Waldtiere</h1> {actlegend()} <p class="intro">{len(SPECIES)} Arten, nach Gruppen geordnet. '
            f'Zum Suchen und Filtern geht es zur <a href="../index.html#arten">Startseite</a>. '
            f'Neu: <a href="../waldjahr/fransenfledermaus-tier-des-jahres-2027/index.html">Fransenfledermaus, Tier des Jahres 2027</a>.</p> {kurz} {"".join(sec)} </div> </section>'
            f'{gearband(R, "Zum Beobachten und Bestimmen", ("fernglas", "buch-lebensgross", "wildkamera", "waldfuehrer"), "art")}')
    write("arten/index.html", page("arten/index.html", "Waldtiere in Deutschland: alle Arten im Überblick", f"Waldtiere in Deutschland als Liste: {len(SPECIES)} Arten von Huftieren und Raubtieren bis zu Amphibien, Reptilien und Insekten, mit Foto und Steckbrief.",
                                   body, active="index", crumbs=[("Arten", "")]))


# Gezielte Titel und Beschreibungen für Arten, nach denen bei Google schon gesucht wird (Search Console, Dez. 2026)
SEO = {
    "roetelmaus": ("Rötelmaus: Aussehen, Spuren und Lebensweise",
                   "Rötelmaus (Clethrionomys glareolus): die rote Maus im Wald mit rotbraunem Rücken und kurzem Schwanz. So erkennst du sie, ihre Spuren und Nester."),
    "damhirsch": ("Damhirsch: Aussehen, Geweih und Lebensweise",
                  "Damhirsch (Dama dama): weiß gepunktetes Sommerfell und schaufelförmiges Geweih. Aussehen, Spuren und wann du ihn im Wald siehst."),
    "hermelin": ("Hermelin: Aussehen, Spuren und Winterfell",
                 "Hermelin (Mustela erminea): kleiner, flinker Jäger mit schwarzer Schwanzspitze, im Winter weiß. Aussehen, Spuren, Unterschied zum Mauswiesel."),
    "steinmarder": ("Steinmarder: Aussehen, Spuren und Lebensweise",
                    "Steinmarder (Martes foina): So sieht der Marder vom Dachboden aus: weißer, gegabelter Kehlfleck. Merkmale, Spuren und wann du ihn siehst."),
    "baummarder": ("Baummarder: Aussehen, Spuren und Lebensweise",
                   "Baummarder (Martes martes): So sieht der Waldmarder aus: dottergelber Kehlfleck, Kletterer. Merkmale, Spuren und Unterschied zum Steinmarder."),
}


def species_desc(s):
    """Meta-Beschreibung, höchstens 160 Zeichen."""
    if s["k"] in SEO:
        return SEO[s["k"]][1]
    for d in (f"{s['n']} ({s['lat']}): {s['short']} Merkmale, Spuren und wann du {pronoun(s['g'])} siehst.",
              f"{s['n']} ({s['lat']}): {s['short']} Merkmale und Spuren.",
              f"{s['n']}: {s['short']} Merkmale und Spuren."):
        if len(d) <= 160:
            return d
    return d[:157].rsplit(" ", 1)[0] + " …"


def species_title(s):
    """Seitentitel nach dem, was Leute suchen (wie beim Vogelkompass); mit Zusatz höchstens 65 Zeichen."""
    n = s["n"]
    if s["k"] in SEO:
        return SEO[s["k"]][0]
    opts = ([f"{n}: Spuren, Merkmale und Lebensweise", f"{n}: Spuren und Merkmale"] if track_text(s) else []) + \
           [f"{n} erkennen: Merkmale und Lebensweise", f"{n}: Merkmale und Lebensweise", f"{n} erkennen"]
    return next(t for t in opts if len(t) + len(f" · {SITE}") <= 65)


def tldr_box(rows):
    """Kasten „Kurz gesagt“ aus (Begriff, Text)."""
    return ('<section class="tldr" aria-labelledby="h-tldr"><h2 id="h-tldr">Kurz gesagt</h2><dl>'
            + "".join(f"<dt>{esc(a)}</dt><dd>{esc(b)}</dd>" for a, b in rows) + '</dl></section>')


def tldr(s):
    """„Kurz gesagt“: Kurzantwort oben auf der Artseite (für Eilige und KI-Übersichten)."""
    rows = [("Erkennen", s["short"]), ("Lebensraum", ", ".join(s["hab"])),
            ("Aktiv", f'{", ".join(ACTS[a] for a in s["act"])}, {mrange(s["p"])}'),
            ("Am besten zu sehen", mlist(s["h"]))]
    tr = track_text(s)
    if tr:
        rows.append(("Spur", tr))
    if s["alike"]:
        rows.append(("Verwechslung", name_of(other_of(PAIRBY[s["alike"]], s["k"]))))
    return tldr_box(rows)


def species_ld(s):
    """WebPage mit Art (Taxon) und Hauptfoto samt Fotograf und Lizenz, wie beim Vogelkompass."""
    k = s["k"]
    a, lic, url = CREDITS[k]
    return {"@context": "https://schema.org", "@type": "WebPage", "name": f"{s['n']} ({s['lat']})", "description": species_desc(s),
            "inLanguage": "de-DE", "url": f"{DOMAIN}/arten/{k}/", "dateModified": CONTENT_ISO,
            "author": AUTHOR,
            "about": {"@type": "Taxon", "name": s["lat"], "alternateName": s["n"], "taxonRank": "species"},
            "image": f"{DOMAIN}/photos/{k}.webp",
            "primaryImageOfPage": {"@type": "ImageObject", "contentUrl": f"{DOMAIN}/photos/{k}.webp", "creator": {"@type": "Person", "name": a},
                                   "license": lic_url(lic) or url, "acquireLicensePage": url, "creditText": f"{a}, Wikimedia Commons",
                                   "copyrightNotice": f"© {a}, {lic}"}}


def year_text(s, R):
    article = {"n": "Das", "f": "Die"}.get(s["g"], "Der")
    active = "das ganze Jahr über aktiv" if len(s["p"]) == 12 else "von " + mrange(s["p"]) + " aktiv"
    peaks = join_and(f'<a href="{R}waldjahr/{MSLUG[m-1]}/index.html">{MONTHS[m-1]}</a>' for m in s["h"])
    return f'{article} {esc(s["n"])} ist {active}. Besonders gut zu beobachten im {peaks}. {esc(s["hl"])}'


def alike_box(s, R):
    """Hinweis auf den Doppelgänger mit Foto und Link zum Vergleich."""
    if not s["alike"]:
        return ""
    p = PAIRBY[s["alike"]]
    other = other_of(p, s["k"])
    href = f'{R}arten/{other}/index.html' if other in BY else f'{R}unterscheiden/{p["k"]}/index.html'
    return (f'<section class="alike" aria-labelledby="h-alike"> <a class="alike-img" href="{href}" tabindex="-1" aria-hidden="true">{img(R, photo_key(other), "", sizes="(max-width: 900px) 96px, 140px")}</a> <div> '
            f'<h2 id="h-alike">Nicht verwechseln mit {ein(gender_of(other), "dat")} <a href="{href}">{esc(name_of(other))}</a></h2> '
            f'<p>{esc(p["short"])}</p> <p><a class="alike-main" href="{R}unterscheiden/{p["k"]}/index.html">{esc(pair_title(p))}? Alle Unterschiede</a></p> </div> </section>')


# Weitere Seiten zu einer Art (Winter, Verhalten), die zusätzlich zur Spurenseite verlinkt werden: Art → [(Pfad, Linktext)]
EXTRA_LINKS = {"rotfuchs": [("waldjahr/fuchsranz/", "Fuchsranz: Warum Füchse im Winter bellen"), ("spuren/tierspuren-im-schnee/", "Tierspuren im Schnee erkennen"),
                            ("unterscheiden/rotfuchs-oder-steinmarder/", "Fuchs oder Marder? Die Unterschiede")],
               "wildschwein": [("spuren/wildschweine-in-der-naehe/", "Sind Wildschweine in der Nähe?"), ("waldjahr/wildschweine-im-winter/", "Wildschweine im Winter")],
               "steinmarder": [("unterscheiden/marder-erkennen/", "Wie sieht ein Marder aus?"), ("unterscheiden/rotfuchs-oder-steinmarder/", "Fuchs oder Marder? Die Unterschiede")],
               "baummarder": [("unterscheiden/marder-erkennen/", "Wie sieht ein Marder aus?")],
               "waschbaer": [("spuren/waschbaerkot-oder-marderkot/", "Waschbärkot oder Marderkot?")],
               "wildkatze": [("spuren/marder-oder-katzenspur/", "Marder- oder Katzenspur?")],
               "bergmolch": [("unterscheiden/molch-mit-orangem-bauch/", "Schwarzer Molch mit orangem Bauch")],
               "braunes-langohr": [("waldjahr/fransenfledermaus-tier-des-jahres-2027/", "Fransenfledermaus: Tier des Jahres 2027")],
               "reh": [("spuren/tierspuren-im-schnee/", "Tierspuren im Schnee erkennen")],
               "siebenschlaefer": [("unterscheiden/siebenschlaefer-oder-haselmaus/", "Siebenschläfer oder Haselmaus? Die Unterschiede")],
               "haselmaus": [("unterscheiden/siebenschlaefer-oder-haselmaus/", "Siebenschläfer oder Haselmaus? Die Unterschiede")],
               "blindschleiche": [("unterscheiden/blindschleiche-oder-ringelnatter/", "Blindschleiche oder Ringelnatter? Echse oder Schlange")],
               "ringelnatter": [("unterscheiden/blindschleiche-oder-ringelnatter/", "Blindschleiche oder Ringelnatter? Echse oder Schlange")]}
# Arten aus dem Winterartikel: jede verweist zurück
for _k in ("igel", "siebenschlaefer", "haselmaus", "braunes-langohr", "eichhoernchen", "dachs", "waschbaer", "erdkroete", "zauneidechse", "grasfrosch",
           "rotfuchs", "wolf", "wildkatze", "reh", "rothirsch", "wildschwein"):
    EXTRA_LINKS.setdefault(_k, []).append(("waldjahr/winterschlaf-winterruhe-winterstarre/", "Winterschlaf, Winterruhe oder Winterstarre?"))
TRACK_GROUP = {k: (slug(t), t) for t, _, ks in TRACK_GROUPS for k in ks}


def track_more(s, R):
    """Weiter-Links von der Artseite: vertiefte Spurenseite, sonst die Gruppe auf /spuren/ (Arten mit Trittsiegel), dazu Winter- und Vergleichsseiten."""
    ps = PAGE_OF_SPECIES.get(s["k"])
    links = []
    if ps:
        links.append((f"spuren/{ps}/", BY_SLUG[ps]["h1"]))
    elif s["k"] in TRACK_GROUP and trackbox(s):
        links.append((f"spuren/#g-{TRACK_GROUP[s['k']][0]}", f"Weitere Spuren: {TRACK_GROUP[s['k']][1]}"))
    links += EXTRA_LINKS.get(s["k"], [])
    out = ""
    for href, label in links:
        path, _, frag = href.partition("#")
        out += f'<p class="trklink"><a class="moreln" href="{R}{path}index.html{"#" + frag if frag else ""}">{esc(label)}</a></p>'
    return out


GUIDE_GRP = {"Huftiere": [("Fernglas für die Dämmerung", "fernglas"), ("Welches Spurenbuch?", "tierspuren-buch")],
             "Raubtiere": [("Wildkamera", "wildkamera"), ("Welches Spurenbuch?", "tierspuren-buch")],
             "Kleinsäuger": [("Wildkamera", "wildkamera")],
             "Amphibien": [("Geschenkideen", "geschenke")],
             "Reptilien": [("Fernglas für die Dämmerung", "fernglas")],
             "Insekten": [("Geschenkideen", "geschenke")]}


# Ratgeber auf den Schwesterseiten, der unter „Mehr erfahren“ steht: Art → [(Adresse, Linktext)]
SISTER_LINKS = {"eichhoernchen": [("https://gartentierkompass.de/ratgeber/eichhoernchen-fuettern/", "Eichhörnchen im Winter füttern (Gartentierkompass)")]}


def sister_links(s):
    return "".join(f'<li><a href="{u}">{esc(t)}</a></li>' for u, t in SISTER_LINKS.get(s["k"], []))


def guide_links(s, R):
    """Interne Links zur passenden Kaufberatung (Ratgeber unter /ausruestung/)."""
    return "".join(f'<li><a href="{R}ausruestung/{k}/index.html">{esc(t)}</a></li>' for t, k in GUIDE_GRP.get(s["grp"], []))


def build(s):
    R = "../../"
    k = s["k"]
    acts = ", ".join(ACTS[a] for a in s["act"])
    habs = "".join(f"<span>{esc(h)}</span>" for h in s["hab"])
    act_tags = "".join(f'<span class="tag act-tag">{act_svg(a)}{ACTS[a]}</span>' for a in s["act"])
    facts = "".join(f"<dt>{esc(a)}</dt><dd>{esc(b)}</dd>" for a, b in s["facts"] + [("Aktiv", acts)])
    marks = "".join(f"<li>{esc(m)}</li>" for m in s["marks"])
    life = "".join(f'<details class="fold" open data-fold><summary><h3>{esc(a)}</h3></summary><p>{esc(b)}</p></details>' for a, b in s["life"])
    wiki = "https://de.wikipedia.org/w/index.php?search=" + s["lat"].replace(" ", "+")
    gear = "".join(product(R, g, True, place="art") for g in gear_for(s))
    top = (f'<div class="sp-top"> <figure class="sp-photo"> {img(R, k, photo_alt(k, s["n"]), eager=True, high=True, sizes="(max-width: 760px) 92vw, 560px")} <figcaption>{credit(k)}</figcaption> </figure> '
           f'<div class="sp-intro"> <h1>{esc(s["n"])}</h1> <p class="latin" lang="la">{esc(s["lat"])}</p> '
           f'<p class="row"><span class="tag status">{esc(s["grp"])}</span><span class="tag">{esc(s["sz"])}</span>{act_tags}</p> '
           f'<p class="habs">{habs}</p> <p class="text">{esc(s["short"])} {esc(s["hl"])}</p> {trackbox(s)}{track_more(s, R)} </div> </div>')
    main = (f'<div class="sp-main"> {tldr(s)} '
            f'<section aria-labelledby="h-marks"> <h2 id="h-marks">So erkennst du {esc(mit_art(s, "akk"))}</h2> <ul class="marks">{marks}</ul> <dl class="facts">{facts}</dl> </section> '
            f'<section aria-labelledby="h-year"> <h2 id="h-year">Wann ist {esc(mit_art(s))} zu sehen?</h2> {months_bar(s)} '
            f'<p class="sr-only">Aktiv: {mlist(s["p"])}. Hauptzeit: {mlist(s["h"])}.</p> <p class="yeartext">{year_text(s, R)}</p> </section> '
            f'<section class="life" aria-labelledby="h-life"> <h2 id="h-life">Lebensweise</h2> {life} </section> '
            f'<section class="helpbox" aria-label="Hilfe und Beobachtung"> '
            f'<details class="fold" open><summary><h2>So hilfst du {esc(mit_art(s, "dat"))}</h2></summary><p>{esc(s["help"])}</p></details> '
            f'<details class="fold" open><summary><h2>Wo und wie du {pronoun(s["g"])} beobachtest</h2></summary><p>{esc(s["tip"])}</p></details> </section> '
            f'{alike_box(s, R)} <section class="more" aria-labelledby="h-more"> <h2 id="h-more">Mehr erfahren</h2> <ul class="morelinks"> {guide_links(s, R)}{sister_links(s)}<li>{new_tab(wiki, "Wikipedia")}</li> </ul> </section> </div>')
    side = (f'<aside class="sp-side" aria-label="Empfehlungen"> <section class="gearbox" aria-labelledby="h-gear"><h2 id="h-gear">Passend dazu</h2>'
            f'<ul class="products compact"> {gear} </ul>{ADNOTE}<p class="gearall"><a href="{R}ausruestung/index.html">Alle Ausrüstungstipps ansehen</a></p></section> </aside>')
    body = f'<article class="sp wrap"> {top}\n<div class="sp-cols"> {main}\n{side} </div> </article>'
    write(f"arten/{k}/index.html", page(f"arten/{k}/index.html", species_title(s), species_desc(s), body, active="index",
                                        crumbs=[("Arten", "arten/index.html"), (s["n"], "")], og=f"og-{k}.jpg", og_alt=s["n"], og_type="article", ld=species_ld(s)))


def build_all():
    build_index()
    for s in SPECIES:
        build(s)
