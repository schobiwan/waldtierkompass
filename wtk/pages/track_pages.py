# -*- coding: utf-8 -*-
"""Vertiefte Spurenseiten unter /spuren/<seite>/: Marderspuren, Wildschweinspuren, Fährten lesen.
Jede Seite: Trittsiegel-Zeichnungen, Fließtext, häufige Fragen (mit FAQPage-Strukturdaten) und Weiterverweise."""
import re

from ..config import DOMAIN, CONTENT_ISO, AUTHOR
from ..helpers import esc, write, slug
from ..layout import page, ld_script
from ..products import gearband

LINK = re.compile(r"\[\[(.+?)\|(.+?)\]\]")


def rich(t, R):
    """Text mit Verweisen: [[arten/dachs/|Dachs]] wird zum Link (Adresse relativ zur Wurzel)."""
    return LINK.sub(lambda m: f'<a href="{R}{m.group(1)}index.html">{m.group(2)}</a>', esc(t))


GEAR = ("Für die Spurensuche", ("buch", "gips", "lupe", "wildkamera"))

PAGES = [
    dict(
        slug="marderspuren",
        title="Marderspuren erkennen: So sehen Trittsiegel aus",
        desc="Marderspuren erkennen: Trittsiegel von Baum- und Steinmarder, Unterschied zu Katze, Fuchs und Dachs, Sprungspur im Schnee und Spuren auf dem Auto.",
        h1="Marderspuren erkennen",
        crumb="Marderspuren",
        intro=("Marder sind nachts unterwegs und kaum zu sehen. Ihre Spuren findest du dagegen im Schnee, im Schlamm am Wegrand und oft auch auf Autodächern. "
               "Hier lernst du, die Trittsiegel von Baum- und Steinmarder zu erkennen und sie nicht mit Fuchs, Katze oder Dachs zu verwechseln."),
        groups=[("So sehen Marderspuren aus", ["baummarder", "steinmarder"]),
                ("Zum Vergleich", ["rotfuchs", "wildkatze", "dachs", "waschbaer"])],
        text=[
            ("Das Trittsiegel",
             ["Marder haben an jeder Pfote fünf Zehen. Das Trittsiegel ist etwa vier bis fünf Zentimeter lang, die Krallen drücken sich fast immer mit ab. "
              "Häufig zeigt der Abdruck aber nur vier Zehen deutlich, weil die fünfte schwächer aufsetzt. Dahinter liegt der breite Hauptballen."]),
            ("Baummarder oder Steinmarder?",
             ["Die Trittsiegel beider Arten sehen sich sehr ähnlich. Ein Hinweis: Der Baummarder hat behaarte Sohlen, deshalb wirken die Konturen weicher und der Ballen verschwimmt. "
              "Beim Steinmarder mit kahlen Sohlen sind Ballen und Zehen klarer zu erkennen.",
              "Sicherer als der Abdruck ist der Fundort. Spuren mitten im Wald mit alten Bäumen sprechen eher für den Baummarder, Spuren an Dörfern, Scheunen, Dachböden "
              "oder auf Autos eher für den Steinmarder. Wie du die Tiere selbst auseinanderhältst, steht im Vergleich "
              "[[unterscheiden/baummarder-oder-steinmarder/|Baummarder oder Steinmarder]]."]),
            ("Die Fährte: Sprünge in Paaren",
             ["Marder laufen selten ruhig Schritt für Schritt. Meist bewegen sie sich in Sprüngen und setzen die Hinterpfote in oder neben den Abdruck der Vorderpfote. "
              "So entstehen im Schnee Paare oder Dreiergruppen von Abdrücken, dazwischen liegen deutliche Lücken. Eine solche Reihe ist ein gutes Zeichen, dass ein Marder gelaufen ist."]),
            ("Nicht verwechseln mit …",
             [["<b>Fuchs:</b> vier Zehen, länglicher Abdruck, die Spur läuft wie an einer Schnur gezogen.",
               "<b>Hauskatze:</b> vier Zehen, rundlicher Abdruck und keine Krallen, weil sie eingezogen sind.",
               "<b>Dachs:</b> größer, fünf Zehen mit langen Krallen, der Abdruck wirkt fast wie eine Hand.",
               "<b>Waschbär:</b> lange, fingerartige Zehen und ein handähnlicher Abdruck.",
               "<b>Hermelin:</b> viel kleiner, der Abdruck misst nur etwa zwei Zentimeter."]]),
            ("Wo du Marderspuren findest",
             ["Im Schnee, im feuchten Lehm von Waldwegen und im Schlamm an Wegrändern. Steinmarder hinterlassen im Dorf Abdrücke auf Autodächern und Motorhauben, besonders nach Regen. "
              "Auf dem Dachboden zeigt feiner, ausgestreuter Sand oder etwas Mehl, wer nachts unterwegs ist."]),
        ],
        faq=[
            ("Wie groß ist eine Marderspur?",
             "Das Trittsiegel misst etwa vier bis fünf Zentimeter in der Länge und rund dreieinhalb Zentimeter in der Breite. Es ist damit so groß wie das einer Hauskatze, aber länglicher und mit Krallen."),
            ("Woran erkenne ich Marderspuren im Schnee?",
             "An Paaren oder Dreiergruppen von Abdrücken in Sprüngen und an fünf Zehen mit Krallen im einzelnen Abdruck. Oft sind nur vier Zehen deutlich zu sehen."),
            ("Wie unterscheide ich Marder- und Katzenspuren?",
             "Katzen ziehen beim Gehen die Krallen ein, ihr Abdruck ist rundlich und zeigt vier Zehen. Marderspuren sind länglicher, haben fünf Zehen und zeigen die Krallen."),
            ("Stammen Pfotenabdrücke auf dem Auto vom Steinmarder?",
             "Schlammige Abdrücke mit fünf Zehen auf Motorhaube oder Dach sprechen dafür. Wenn keine Krallen zu sehen sind, kann es auch eine Katze gewesen sein."),
            ("Wie finde ich heraus, ob ein Marder auf dem Dachboden ist?",
             "Streue abends feinen Sand oder etwas Mehl aus und sieh am Morgen nach den Abdrücken. Einschlupflöcher verschließt du erst, wenn sicher kein Tier mehr im Haus ist, und nicht in der Jungenzeit im Frühjahr."),
        ],
        more=[("Baummarder", "arten/baummarder/"), ("Steinmarder", "arten/steinmarder/"), ("Baummarder oder Steinmarder?", "unterscheiden/baummarder-oder-steinmarder/"),
              ("Fährten lesen", "spuren/faehrten-lesen/"), ("Alle Tierspuren", "spuren/")],
        gear=GEAR,
    ),
    dict(
        slug="wildschweinspuren",
        title="Wildschweinspuren: Trittsiegel, Suhlen, Wühlstellen",
        desc="Wildschweinspuren erkennen: Trittsiegel mit Afterklauen, Unterschied zu Reh und Hirsch, dazu Wühlstellen, Suhlen und Malbäume im Wald.",
        h1="Wildschweinspuren erkennen",
        crumb="Wildschweinspuren",
        intro=("Wildschweine hinterlassen die auffälligsten Spuren im Wald: tiefe Trittsiegel, umgepflügten Boden und schlammverschmierte Bäume. "
               "Oft siehst du diese Zeichen, auch wenn du das Tier selbst nie zu Gesicht bekommst."),
        groups=[("So sieht das Trittsiegel aus", ["wildschwein"]),
                ("Zum Vergleich: Reh und Hirsche", ["reh", "damhirsch", "rothirsch"])],
        text=[
            ("Das Trittsiegel",
             ["Das Wildschwein läuft wie Reh und Hirsch auf zwei Zehenspitzen, den Schalen. Der Abdruck misst etwa sechs bis sieben Zentimeter. "
              "Typisch sind die Afterklauen: zwei kleine Zehen hinter den Schalen, die sich schon auf mäßig weichem Boden als zwei Punkte oder Striche abdrücken. "
              "Bei Reh und Rothirsch zeigen sie sich meist nur in tiefem Schlamm oder Schnee und beim schnellen Lauf."]),
            ("Wildschwein oder Reh?",
             ["Das Reh-Trittsiegel ist schmal und läuft nach vorn spitz zu. Beim Wildschwein sind die Schalen stumpfer und runder, der Abdruck wirkt breiter, und die Afterklauen drücken sich deutlicher ab. "
              "Der Rothirsch hinterlässt ein viel größeres Siegel mit langen, schmalen Schalen. Mehr zu den Tieren findest du bei "
              "[[arten/reh/|Reh]], [[arten/rothirsch/|Rothirsch]] und im Vergleich [[unterscheiden/reh-oder-rothirsch/|Reh oder Rothirsch]]."]),
            ("Spuren einer Rotte",
             ["Mehrere Trittsiegel in unterschiedlicher Größe nebeneinander stammen von einer Rotte: Die kleineren Abdrücke gehören den Frischlingen und jüngeren Tieren. "
              "Einzelne große Abdrücke können von einem allein ziehenden Keiler stammen."]),
            ("Weitere Spuren im Wald",
             [["<b>Wühlstellen:</b> umgepflügter Boden, oft mehrere Quadratmeter groß. Die Tiere suchen dort nach Wurzeln, Würmern und Insektenlarven. Frische Stellen erkennst du an dunkler, feuchter Erde.",
               "<b>Suhlen:</b> Schlammlöcher in feuchten Senken. Darin wälzen sich Wildschweine, um sich abzukühlen und Parasiten loszuwerden.",
               "<b>Malbäume:</b> Baumstämme mit Schlammspuren in Rückenhöhe der Tiere. Daran reiben sich Wildschweine nach dem Bad in der Suhle."]]),
            ("Rücksicht und Abstand",
             ["Sieh dir Spuren und Wühlstellen in Ruhe an, aber halte Abstand zu den Tieren, besonders zu Bachen mit Frischlingen. Füttere Wildschweine nie und nimm Hunde an die Leine."]),
        ],
        faq=[
            ("Wie groß ist ein Wildschwein-Trittsiegel?",
             "Etwa sechs bis sieben Zentimeter lang. Hinter den beiden Schalen sitzen die Afterklauen, die sich im weichen Boden mit abdrücken."),
            ("Woran erkenne ich, dass Wildschweine in der Nähe sind?",
             "An frischen Wühlstellen, nassen Suhlen, schlammverschmierten Baumstämmen und tiefen Trittsiegeln im Weg. Die Tiere selbst sind meist in der Dämmerung und nachts unterwegs."),
            ("Woran erkenne ich frische Wühlstellen?",
             "An dunkler, feuchter Erde, frisch abgerissenen Wurzeln und fehlendem Bewuchs. Je frischer die Stelle, desto weniger Laub liegt auf der aufgeworfenen Erde."),
            ("Wie unterscheide ich Wildschwein- und Hundespuren?",
             "Ein Hund hinterlässt vier Zehen mit Krallen und läuft oft im Zickzack. Das Wildschwein zeigt zwei Schalen und dahinter die Afterklauen."),
            ("Sind Wildschweine gefährlich?",
             "Normalerweise meiden sie Menschen. Gefährlich werden können Bachen mit Frischlingen und verletzte Tiere. Bleib ruhig, geh langsam zurück und lass dem Tier den Rückzug."),
        ],
        more=[("Wildschwein", "arten/wildschwein/"), ("Reh", "arten/reh/"), ("Rothirsch", "arten/rothirsch/"),
              ("Fährten lesen", "spuren/faehrten-lesen/"), ("Alle Tierspuren", "spuren/")],
        gear=GEAR,
    ),
    dict(
        slug="faehrten-lesen",
        title="Fährten lesen: Anleitung für Einsteiger",
        desc="Fährten lesen lernen: Spuren finden, Trittsiegel bestimmen, Gangart erkennen und das Alter einer Fährte schätzen. Schritt für Schritt für Einsteiger.",
        h1="Fährten lesen: Anleitung für Einsteiger",
        crumb="Fährten lesen",
        intro=("Fährten lesen heißt, aus Abdrücken im Boden herauszulesen, welches Tier gelaufen ist, wie es sich bewegt hat und wann. "
               "Mit ein paar einfachen Regeln gelingt das auch ohne Vorkenntnisse."),
        groups=[("Vier Trittsiegel zum Üben", ["reh", "rotfuchs", "wildschwein", "baummarder"])],
        text=[
            ("Trittsiegel, Spur, Fährte: die Begriffe",
             ["Ein einzelner Abdruck heißt Trittsiegel. Mehrere Trittsiegel hintereinander ergeben eine Spur oder Fährte. "
              "Jäger sprechen bei Reh, Hirsch, Wildschwein, Wolf und Luchs von einer Fährte, bei Fuchs, Marder und Hase von einer Spur. Im Alltag sind beide Wörter gleich gut."]),
            ("Wo du suchst",
             ["Gut geeignet sind Neuschnee, feuchter Lehm am Rand von Waldwegen, Bachufer, Pfützenränder und Sandstellen. Auch Wildwechsel lohnen sich, die schmalen Pfade, "
              "die Tiere immer wieder nutzen. Am besten gehst du früh am Morgen los, dann sind die Spuren der Nacht noch frisch."]),
        ],
        steps=("In fünf Schritten zur Art",
               [("Zehen zählen", "Zwei Schalen, vier oder fünf Zehen? Damit steht die Tiergruppe meist fest."),
                ("Krallen suchen", "Hunde und Marder zeigen Krallen, Katzen nicht."),
                ("Größe messen", "Ein Lineal oder Stift daneben hilft, Fuchs und Hund oder Reh und Hirsch zu trennen."),
                ("Gangart ansehen", "Gerade Linie, Paare oder Vierergruppen verraten, wie das Tier gelaufen ist."),
                ("Umfeld prüfen", "Lebensraum, Fraßspuren, Wühlstellen oder Haare helfen bei der Entscheidung.")]),
        text2=[
            ("Gangarten lesen",
             [["<b>Schritt:</b> Die Abdrücke wechseln links und rechts und liegen in gleichmäßigem Abstand.",
               "<b>Schnüren:</b> Fuchs und Wolf setzen die Hinterpfote in den Abdruck der Vorderpfote. Die Abdrücke sind wie an einer Schnur aufgereiht.",
               "<b>Sprung:</b> Marder laufen in Paaren oder Dreiergruppen. Hase und Eichhörnchen setzen die längeren Hinterpfoten beim Springen vor die Vorderpfoten.",
               "<b>Flucht:</b> Die Abstände sind groß. Reh, Hirsch und Wildschwein spreizen die Schalen und drücken oft die Afterklauen mit ab."]]),
            ("Wie alt ist die Fährte?",
             ["Frische Trittsiegel haben scharfe Ränder, und der Boden darin sieht dunkel und feucht aus. Je älter die Spur, desto weicher werden die Kanten. "
              "Sind Laub, Regentropfen oder Neuschnee hineingefallen, ist die Fährte schon älter. Im Schnee verlaufen besonnte Abdrücke schneller als Abdrücke im Schatten."]),
            ("Fotografieren und festhalten",
             ["Lege ein Lineal, einen Stift oder einen Schlüssel neben das Trittsiegel und fotografiere es von oben. Streiflicht, etwa von der tiefstehenden Sonne, macht Zehen und Krallen deutlicher. "
              "Notiere Ort, Datum und Untergrund. Wer mag, gießt den Abdruck mit Gips aus. Passendes Zubehör findest du in der [[ausruestung/|Ausrüstung]]."]),
            ("Rücksicht auf die Tiere",
             ["Folge einer Fährte nicht bis zum Tier. Du störst es damit, besonders im Winter, wenn Wildtiere Energie sparen müssen, und in der Brut- und Setzzeit im Frühjahr. "
              "Bleib auf den Wegen, nimm Hunde an die Leine und lass Ruhezonen in Ruhe."]),
        ],
        faq=[
            ("Was ist der Unterschied zwischen Trittsiegel, Spur und Fährte?",
             "Das Trittsiegel ist ein einzelner Abdruck. Spur oder Fährte nennt man die Abfolge der Abdrücke. In der Jägersprache gilt Fährte für Schalenwild, Wolf und Luchs, Spur für Fuchs, Marder und Hase."),
            ("Wie erkenne ich Hundespuren?",
             "Hunde zeigen vier Zehen mit Krallen, ihre Spur läuft oft im Zickzack, weil sie schnuppern und hin- und herlaufen. Die Fuchsspur dagegen führt fast schnurgerade voran."),
            ("Wann sind Spuren am besten zu finden?",
             "Nach Neuschnee oder Regen und früh am Morgen. Dann sind die Abdrücke der Nacht noch frisch."),
            ("Muss ich einer Fährte folgen, um das Tier zu bestimmen?",
             "Nein. Ein einzelnes gutes Trittsiegel mit Größe und Zehenzahl reicht meist aus. Die Fährte zeigt dir zusätzlich die Gangart."),
        ],
        more=[("Alle Tierspuren", "spuren/"), ("Marderspuren", "spuren/marderspuren/"), ("Wildschweinspuren", "spuren/wildschweinspuren/"),
              ("Doppelgänger unterscheiden", "unterscheiden/"), ("Ausrüstung", "ausruestung/")],
        gear=GEAR,
    ),
]

BY_SLUG = {p["slug"]: p for p in PAGES}
# Artseiten, auf denen ein Verweis zur passenden Spurenseite steht
PAGE_OF_SPECIES = {"baummarder": "marderspuren", "steinmarder": "marderspuren", "wildschwein": "wildschweinspuren"}


def paras(R, items):
    out = ""
    for it in items:
        if isinstance(it, list):
            out += '<ul class="tiplist">' + "".join(f"<li>{x}</li>" for x in it) + "</ul>"
        else:
            out += f"<p>{rich(it, R)}</p>"
    return out


def faq_ld(p):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]}


def build_page(p, track_item):
    R = "../../"

    def secid(h):
        return "h-" + slug(h)

    sections = ""
    for h, ks in p["groups"]:
        sections += (f'<section class="deep" aria-labelledby="{secid(h)}"><h2 id="{secid(h)}">{esc(h)}</h2>'
                     f'<ul class="trkgrid">{"".join(track_item(R, k) for k in ks)}</ul></section> ')

    def text_block(items):
        out = ""
        for h, content in items:
            out += f'<section class="deep" aria-labelledby="{secid(h)}"><h2 id="{secid(h)}">{esc(h)}</h2>{paras(R, content)}</section> '
        return out

    sections += text_block(p["text"])
    if p.get("steps"):
        h, steps = p["steps"]
        sections += (f'<section class="deep" aria-labelledby="{secid(h)}"><h2 id="{secid(h)}">{esc(h)}</h2><ol class="steps3">'
                     + "".join(f"<li><b>{esc(a)}</b><span>{esc(b)}</span></li>" for a, b in steps) + "</ol></section> ")
    sections += text_block(p.get("text2", []))
    sections += ('<section class="faq" aria-labelledby="h-faq"><h2 id="h-faq">Häufige Fragen</h2>'
                 + "".join(f'<div class="qa"><h3>{esc(q)}</h3><p>{esc(a)}</p></div>' for q, a in p["faq"]) + "</section> ")
    sections += ('<section class="more" aria-labelledby="h-more"><h2 id="h-more">Weiterlesen</h2><ul class="pills">'
                 + "".join(f'<li><a href="{R}{href}index.html">{esc(lab)}</a></li>' for lab, href in p["more"]) + "</ul></section>")
    body = (f'<article class="wrap pairpage trackpage"> <h1>{esc(p["h1"])}</h1> <p class="intro">{rich(p["intro"], R)}</p> {sections} </article>'
            f'{gearband(R, *p["gear"])}')
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": p["h1"], "description": p["desc"], "inLanguage": "de-DE",
          "url": f'{DOMAIN}/spuren/{p["slug"]}/', "dateModified": CONTENT_ISO, "author": AUTHOR}
    body += ld_script(faq_ld(p), safe=True)   # FAQPage als eigenes Skript (je Skript ein Objekt)
    path = f'spuren/{p["slug"]}/index.html'
    write(path, page(path, p["title"], p["desc"], body, active="spuren", ld=ld,
                     crumbs=[("Spuren", "spuren/index.html"), (p["crumb"], "")]))
