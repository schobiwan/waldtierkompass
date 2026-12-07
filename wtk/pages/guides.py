# -*- coding: utf-8 -*-
"""Kaufberatung unter /ausruestung/<seite>/: Wildkamera, Fernglas, Spurenbuch, Geschenke.
Seiten mit Kaufabsicht: Erklärung zuerst, Empfehlungen (Werbeplatz „ratgeber“) dort, wo sie zur Frage passen.
Jede Seite: Fließtext, Empfehlungen, häufige Fragen (FAQPage-Strukturdaten) und Weiterverweise."""
from ..config import DOMAIN, CONTENT_ISO, AUTHOR
from ..helpers import esc, write, slug
from ..layout import page, ld_script
from ..products import product, ADNOTE
from .track_pages import rich, paras, faq_ld

# Inhalt je Abschnitt: ("text", Überschrift, [Absätze oder Liste]), ("products", Überschrift, Einleitung, [Produkte]),
# ("table", Überschrift, [Spaltenköpfe], [[Zeilen]]). In Texten wird [[pfad/|Text]] zum Link (Pfad relativ zur Wurzel).
PAGES = [
    dict(
        slug="wildkamera",
        card="Wildkamera",
        teaser="No-Glow oder Low-Glow, Auslösezeit, Standort und was rechtlich gilt.",
        title="Wildkamera kaufen: Worauf es ankommt",
        desc="Wildkamera für die Tierbeobachtung: unsichtbares Infrarot, Auslösezeit, Batterien, richtiger Standort und was du im Wald und Garten beachten musst.",
        h1="Wildkamera für die Tierbeobachtung",
        crumb="Wildkamera",
        intro=("Dachs, Fuchs und Wildschwein sind vor allem nachts unterwegs. Eine Wildkamera zeigt dir, wer an einem Wechsel, am Bau oder im Garten vorbeikommt, "
               "ohne dass du selbst stundenlang im Dunkeln sitzt. Hier erfährst du, worauf es beim Kauf ankommt und wie du die Kamera aufstellst, ohne die Tiere zu stören."),
        blocks=[
            ("text", "Unsichtbares oder schwaches Infrarot?",
             ["Nachts leuchten Wildkameras mit Infrarot. Bei 940 Nanometern (No-Glow) ist das Licht für Menschen unsichtbar und für Tiere kaum wahrnehmbar. "
              "Bei 850 Nanometern (Low-Glow) glimmen die Leuchtdioden schwach rot, die Bilder werden dafür etwas heller und reichen weiter.",
              "Für die Tierbeobachtung ist No-Glow die bessere Wahl: Scheue Tiere wie Fuchs oder Wildkatze bleiben ruhig, und die Kamera fällt Spaziergängern weniger auf."]),
            ("text", "Darauf achtest du beim Kauf",
             [["<b>Auslösezeit:</b> Je kürzer, desto seltener zeigt das Bild nur noch das Hinterteil. Eine halbe Sekunde oder weniger ist gut.",
               "<b>Video:</b> Kurze Clips verraten mehr über das Verhalten als Einzelbilder, etwa wie ein Dachs am Bau gräbt.",
               "<b>Batterien:</b> Lithium-Batterien halten bei Frost deutlich länger als Alkaline-Batterien.",
               "<b>Speicherkarte:</b> Meist ist keine dabei. Nimm eine microSD-Karte in der Größe, die das Handbuch der Kamera angibt.",
               "<b>Befestigung:</b> Ein Gurt reicht für den Baumstamm. Schrauben oder Nägel schaden dem Baum."]]),
            ("products", "Meine Empfehlung",
             "Eine solide Kamera mit unsichtbarem Infrarot, die für Garten und Waldrand reicht:",
             ["wildkamera"]),
            ("text", "Der richtige Standort",
             ["Am meisten siehst du an Stellen, die Tiere regelmäßig nutzen: Wechsel quer über einen Weg, der Rand einer Lichtung, eine Suhle oder der Eingang eines Baus. "
              "Frische Trittsiegel und Losung verraten dir solche Stellen, siehe [[spuren/faehrten-lesen/|Fährten lesen]] und [[spuren/losung-bestimmen/|Losung bestimmen]].",
              ["Hänge die Kamera in Kniehöhe auf, etwa 50 bis 80 Zentimeter über dem Boden, für Rehe und Wildschweine etwas höher.",
               "Richte sie möglichst nach Norden. Morgen- und Abendsonne direkt ins Objektiv löst ständig leere Bilder aus.",
               "Leg kein Futter aus. Du willst sehen, wie die Tiere sich von selbst verhalten, und Futter zieht Ratten und streunende Katzen an.",
               "Halte Abstand zu Bauen und Nestern, solange dort Junge sind, und schau nicht jeden Tag nach. Dein Geruch bleibt an der Stelle."]]),
            ("text", "Was rechtlich gilt",
             ["Im Wald brauchst du die Erlaubnis des Eigentümers oder des Jagdpächters. Richte die Kamera nie auf Wege, Bänke oder Parkplätze: "
              "Menschen dürfen ohne ihre Einwilligung nicht gefilmt werden. Im eigenen Garten gilt dasselbe für Nachbargrundstücke und den Gehweg.",
              "Wenn doch einmal ein Mensch aufs Bild gerät, lösche die Aufnahme. Ich bin kein Jurist; im Zweifel fragst du beim Forstamt oder der Gemeinde nach."]),
            ("products", "Im Garten: Igel beobachten und ihnen helfen",
             "Im Garten ist die Wildkamera ideal für Igel. Mit einem Igelhaus an einer ruhigen Stelle siehst du, ob es bewohnt ist, ohne hineinzuschauen.",
             ["igelhaus"]),
            ("products", "Lieber selbst hinsehen?",
             "Mit Wärmebild oder Nachtsicht beobachtest du live in der Dunkelheit, statt am nächsten Morgen die Speicherkarte auszulesen:",
             ["waermebild", "nachtsicht"]),
        ],
        faq=[
            ("Wie hoch hänge ich eine Wildkamera auf?",
             "Für Fuchs, Dachs, Marder und Igel in Kniehöhe, etwa 50 bis 80 Zentimeter über dem Boden. Für Rehe und Wildschweine etwas höher. Die Kamera zeigt leicht nach unten."),
            ("No-Glow oder Low-Glow?",
             "No-Glow mit 940 Nanometern ist unsichtbar und stört Tiere am wenigsten. Low-Glow mit 850 Nanometern liefert etwas hellere Nachtbilder, glimmt aber schwach rot."),
            ("Darf ich eine Wildkamera im Wald aufstellen?",
             "Nur mit Erlaubnis des Waldeigentümers oder Jagdpächters und nie auf Wege gerichtet, auf denen Menschen unterwegs sind. Im eigenen Garten darfst du nur dein Grundstück filmen."),
            ("Welche Batterien sind die besten?",
             "Lithium-Batterien: Sie halten bei Kälte deutlich länger durch als Alkaline-Batterien. Das zählt vor allem im Winter, wenn die Spuren im Schnee am besten sind."),
        ],
        more=[("Dachs", "arten/dachs/"), ("Rotfuchs", "arten/rotfuchs/"), ("Wildschwein", "arten/wildschwein/"), ("Igel", "arten/igel/"),
              ("Fährten lesen", "spuren/faehrten-lesen/"), ("Fernglas für die Dämmerung", "ausruestung/fernglas/"), ("Alle Ausrüstungstipps", "ausruestung/")],
    ),
    dict(
        slug="fernglas",
        card="Fernglas",
        teaser="8x42 oder 10x42? Was die Zahlen bedeuten und welches Glas in der Dämmerung hilft.",
        title="Fernglas für Tierbeobachtung: 8x42 oder 10x42?",
        desc="Welches Fernglas für Reh, Fuchs und Wildschwein in der Dämmerung? Was 8x42 bedeutet, 8- oder 10-fach, Tipps für Brillenträger und Alternativen.",
        h1="Das richtige Fernglas für die Tierbeobachtung",
        crumb="Fernglas",
        intro=("Die meisten Waldtiere zeigen sich in der Dämmerung, am Waldrand und auf Lichtungen. Mit einem guten Fernglas siehst du dann ein Reh, "
               "das mit bloßem Auge nur ein Schatten ist. Hier erfährst du, was die Zahlen bedeuten und welches Glas zu dir passt."),
        blocks=[
            ("text", "Was bedeutet 8x42?",
             ["Die erste Zahl ist die Vergrößerung: Ein Reh in 80 Metern Entfernung erscheint, als stünde es zehn Meter vor dir. Die zweite Zahl ist der Durchmesser "
              "der vorderen Linsen in Millimetern. Je größer die Linsen, desto mehr Licht fällt hinein.",
              "Teilst du die zweite Zahl durch die erste, erhältst du die Austrittspupille: bei 8x42 sind das 5,25 Millimeter, bei 10x42 nur 4,2 Millimeter. "
              "Je größer dieser Wert, desto heller wirkt das Bild in der Dämmerung, solange deine eigene Pupille weit genug aufgeht."]),
            ("text", "8-fach oder 10-fach?",
             ["Für den Wald empfehle ich 8x42. Das Bild ist heller, das Sehfeld größer und es wackelt weniger, wenn du das Glas frei in der Hand hältst. "
              "So findest du ein Tier zwischen den Stämmen schneller wieder.",
              "Ein 10x42 lohnt sich, wenn du vor allem über weite Wiesen und Felder schaust, etwa bei der Hirschbrunft. Ruhig halten hilft dann viel: "
              "Stütze die Ellbogen auf die Knie oder lehne dich an einen Baum."]),
            ("products", "Meine Empfehlung",
             "Ein helles Einsteigerglas, das auch in der Dämmerung gut funktioniert:",
             ["fernglas"]),
            ("text", "Darauf achtest du außerdem",
             [["<b>Wasserdicht und mit Stickstoff gefüllt:</b> So beschlägt das Glas auch dann nicht von innen, wenn du vom warmen Auto in die kalte Abendluft kommst.",
               "<b>Für Brillenträger:</b> Herausdrehbare Augenmuscheln und ein großer Augenabstand sorgen dafür, dass du mit Brille das ganze Bild siehst.",
               "<b>Gewicht:</b> Nimm das Glas vor dem Kauf eine Weile in die Hand. Nach einer Stunde Ansitz zählt jedes Gramm.",
               "<b>Trageriemen:</b> Ein breiter Riemen schont den Nacken. Ein Brustgurt hält das Glas beim Gehen ruhig."]]),
            ("products", "Leichter oder für die Nacht",
             "Ein Monokular passt in die Jackentasche. Wenn es ganz dunkel wird, hilft ein Fernglas nicht mehr: Dann zeigt eine Wärmebildkamera warme Tierkörper, "
             "ein Nachtsichtgerät ein Bild mit Infrarot.",
             ["monokular", "waermebild", "nachtsicht"]),
            ("text", "So siehst du mehr",
             [["Geh gegen den Wind, damit dich die Tiere nicht wittern.",
               "Setz dich eine halbe Stunde vor Sonnenuntergang an den Waldrand und bleib ruhig sitzen. Wer still sitzt, sieht mehr als wer läuft.",
               "Such zuerst mit bloßen Augen nach Bewegung und nimm erst dann das Fernglas an die Augen, ohne den Blick vom Tier zu nehmen."]]),
            ("products", "Für lange Ansitze",
             "Ein Hocker macht das Warten bequem, und das Buch des Wildtierguides Patrick Hundorf zeigt, wo und wann du welche Tiere am besten beobachtest:",
             ["hocker", "wildtierguide"]),
        ],
        faq=[
            ("Was ist besser für die Dämmerung, 8x42 oder 10x42?",
             "Meist 8x42. Die Austrittspupille ist mit 5,25 Millimetern größer als bei 10x42 mit 4,2 Millimetern, das Bild wirkt in der Dämmerung heller und wackelt weniger."),
            ("Was bedeuten die Zahlen auf dem Fernglas?",
             "Die erste Zahl ist die Vergrößerung, die zweite der Durchmesser der vorderen Linsen in Millimetern. 8x42 heißt also achtfache Vergrößerung mit 42 Millimeter großen Linsen."),
            ("Fernglas oder Wärmebildkamera?",
             "Das Fernglas zeigt Farben und Einzelheiten, solange noch etwas Licht da ist. Die Wärmebildkamera findet Tiere auch in völliger Dunkelheit, zeigt aber kaum Einzelheiten."),
            ("Welches Fernglas für Brillenträger?",
             "Achte auf herausdrehbare Augenmuscheln und einen großen Augenabstand. Dann kannst du die Brille aufbehalten und siehst trotzdem das ganze Bild."),
        ],
        more=[("Reh", "arten/reh/"), ("Rothirsch", "arten/rothirsch/"), ("Reh oder Rothirsch?", "unterscheiden/reh-oder-rothirsch/"),
              ("Das Waldjahr", "waldjahr/"), ("Wildkamera", "ausruestung/wildkamera/"), ("Alle Ausrüstungstipps", "ausruestung/")],
    ),
    dict(
        slug="tierspuren-buch",
        card="Welches Spurenbuch?",
        teaser="Sechs Bestimmungsbücher für Tierspuren im Vergleich, für Einsteiger, Profis und Kinder.",
        title="Tierspuren-Buch: Welcher Spurenführer passt?",
        desc="Tierspuren-Buch im Vergleich: lebensgroße Trittsiegel, Taschenführer, ausführliches Nachschlagewerk und Kinderbuch. Welches Buch zu dir passt.",
        h1="Welches Tierspuren-Buch passt zu dir?",
        crumb="Spurenbuch",
        intro=("Ein Trittsiegel im Schnee, ein Haufen Losung am Weg: Mit einem guten Buch in der Tasche bestimmst du solche Spuren gleich draußen. "
               "Die Zeichnungen auf dieser Website helfen beim Einstieg, siehe [[spuren/|Tierspuren bestimmen]]. Für unterwegs habe ich sechs Bücher verglichen."),
        blocks=[
            ("table", "Die Bücher im Vergleich",
             ["Buch", "Umfang", "Stärke", "Für wen"],
             [["Tierspuren lebensgroß (Kosmos)", "75 Arten", "Trittsiegel in Originalgröße zum Danebenlegen", "Einsteiger"],
              ["Anaconda Taschenführer Tierspuren", "70 Spuren", "Fuß-, Kot- und Fraßspuren im Jackentaschenformat", "Wanderer"],
              ["BASIC Tierspuren (Kosmos)", "92 Spuren", "Klein und leicht, in drei Schritten zur Spur", "Einsteiger"],
              ["Tier-Spuren von Lars-Henrik Olsen (BLV)", "280 Seiten", "Fährten, Losungen, Gewölle, Baue und Fraßspuren", "Fortgeschrittene"],
              ["Welche Tierspur ist das? (Kosmos)", "Kindernaturführer", "Spuren im Schnee und Matsch, mit Ideen zum Mitmachen", "Kinder ab etwa 8 Jahren"],
              ["Tiere beobachten mit dem Wildtierguide (Kosmos)", "65 Arten, 208 Seiten", "Beobachten, Tarnung und Spurenlesen", "Tierbeobachter"]]),
            ("text", "Meine Empfehlung",
             ["Für den Anfang nimm „Tierspuren lebensgroß“. Du legst das Buch einfach neben das Trittsiegel und vergleichst Form und Größe, ohne umzurechnen. "
              "Das hilft vor allem bei ähnlichen Spuren wie Fuchs und Hund, siehe [[unterscheiden/rotfuchs-oder-hund/|Rotfuchs oder Hund]].",
              "Wer schon Erfahrung hat und auch Gewölle, Baue und Fraßspuren deuten will, greift zum ausführlichen Buch von Lars-Henrik Olsen. "
              "Für die Jackentasche sind die kleinen Taschenführer ideal."]),
            ("products", "Für Einsteiger", "", ["buch-lebensgross", "buch-basic", "buch"]),
            ("products", "Zum Nachschlagen und Vertiefen", "", ["buch-olsen", "wildtierguide"]),
            ("products", "Für Kinder", "", ["buch-kinder-spuren", "buch-kinder-wald"]),
            ("text", "Kleines Zubehör, große Hilfe",
             ["Ein Trittsiegel bestimmst du am sichersten über die Maße. Miss Länge und Breite und notiere sie gleich, zusammen mit Ort und Datum. "
              "Ein besonders schönes Siegel kannst du mit Gips ausgießen und mit nach Hause nehmen."]),
            ("products", "Zum Messen und Festhalten", "", ["messschieber", "gips", "notizbuch"]),
        ],
        faq=[
            ("Welches Tierspuren-Buch ist gut für Anfänger?",
             "„Tierspuren lebensgroß“ von Kosmos: Die Trittsiegel sind in Originalgröße gezeichnet, du legst das Buch einfach neben die Spur. Klein und leicht ist „BASIC Tierspuren“."),
            ("Gibt es ein Spurenbuch für Kinder?",
             "Ja, „Welche Tierspur ist das?“ aus der Reihe der Kosmos-Kindernaturführer. Es richtet sich an Kinder ab etwa 8 Jahren und hat viele Ideen zum Mitmachen."),
            ("Reicht nicht auch das Handy?",
             "Für den Einstieg helfen die Zeichnungen auf dieser Website. Draußen ist ein Buch oft praktischer: Es braucht kein Netz und keinen Akku, und du kannst Siegel direkt vergleichen."),
        ],
        more=[("Tierspuren bestimmen", "spuren/"), ("Fährten lesen", "spuren/faehrten-lesen/"), ("Losung bestimmen", "spuren/losung-bestimmen/"),
              ("Marderspuren", "spuren/marderspuren/"), ("Geschenkideen", "ausruestung/geschenke/"), ("Alle Ausrüstungstipps", "ausruestung/")],
    ),
    dict(
        slug="geschenke",
        card="Geschenkideen",
        teaser="Für Kinder, Spurenleser, Tierbeobachter und für alle, die den Tieren im Garten helfen.",
        title="Geschenke für Naturfreunde und Waldentdecker",
        desc="Geschenkideen für Naturfreunde: Bücher, Lupen und Spurenzubehör für Kinder, Fernglas und Wildkamera für Beobachter, Igelhaus und Nistkästen für den Garten.",
        h1="Geschenke für Naturfreunde und Waldentdecker",
        crumb="Geschenkideen",
        intro=("Du suchst ein Geschenk für jemanden, der gern im Wald unterwegs ist? Hier findest du Ideen nach Interesse sortiert, "
               "von der Becherlupe für Kinder bis zum Igelhaus, das den Tieren im Garten wirklich hilft."),
        blocks=[
            ("products", "Für Kinder",
             "Kinder entdecken am liebsten selbst. Eine Lupe und ein Naturführer machen aus dem Spaziergang eine Forschungsreise:",
             ["becherlupe", "buch-kinder-wald", "buch-kinder-spuren"]),
            ("products", "Für Spurenleser",
             "Für alle, die im Schnee und im Matsch nach Trittsiegeln suchen. Welches Buch am besten passt, steht im Vergleich der Spurenbücher.",
             ["buch-lebensgross", "gips", "messschieber"]),
            ("products", "Für Tierbeobachter",
             "Für alle, die abends am Waldrand sitzen und auf Reh und Fuchs warten:",
             ["fernglas", "wildtierguide", "hocker", "wildkamera"]),
            ("products", "Ein Geschenk für die Tiere",
             "Diese Geschenke helfen Igel, Fledermaus und Haselmaus im Garten. Wichtig ist der richtige Platz: ruhig, geschützt und ohne Lampe in der Nähe.",
             ["igelhaus", "fledermauskasten", "bilchkasten"]),
            ("text", "Ein Geschenk ohne Verpackung",
             ["Das schönste Geschenk kostet nichts: ein gemeinsamer Abend am Waldrand. Schreib einen Gutschein für eine Dämmerungstour und such dir vorher eine Lichtung aus. "
              "Im [[waldjahr/|Waldjahr]] siehst du, welche Tiere im jeweiligen Monat gut zu beobachten sind."]),
        ],
        faq=[
            ("Was schenke ich Kindern, die gern im Wald sind?",
             "Eine Becherlupe und einen Kindernaturführer wie „Was lebt im Wald?“ oder „Welche Tierspur ist das?“. Damit können Kinder Käfer ansehen und Spuren selbst bestimmen."),
            ("Welches Geschenk hilft den Tieren selbst?",
             "Ein Igelhaus, ein Fledermauskasten oder ein Haselmaus-Nistkasten. Sie bieten Unterschlupf, wo alte Bäume, Hecken und Laubhaufen fehlen."),
            ("Was schenke ich jemandem, der gern Tiere beobachtet?",
             "Ein helles Fernglas im Format 8x42 oder ein Buch über die Tierbeobachtung. Für Beobachtungen in der Nacht eignet sich eine Wildkamera."),
        ],
        more=[("Wildkamera", "ausruestung/wildkamera/"), ("Fernglas", "ausruestung/fernglas/"), ("Welches Spurenbuch?", "ausruestung/tierspuren-buch/"),
              ("Igel", "arten/igel/"), ("Haselmaus", "arten/haselmaus/"), ("Alle Ausrüstungstipps", "ausruestung/")],
    ),
]


def block_html(R, b, sid):
    kind, h = b[0], b[1]
    head = f'<h2 id="{sid}">{esc(h)}</h2>'
    if kind == "text":
        return f'<section class="deep" aria-labelledby="{sid}">{head}{paras(R, b[2])}</section> '
    if kind == "products":
        intro = f"<p>{rich(b[2], R)}</p>" if b[2] else ""
        return (f'<section class="deep" aria-labelledby="{sid}">{head}{intro}'
                f'<ul class="products">{"".join(product(R, k, place="ratgeber") for k in b[3])}</ul></section> ')
    if kind == "table":
        cols, rows = b[2], b[3]
        trs = "".join(f'<tr><th scope="row">{esc(r[0])}</th>' + "".join(f'<td data-label="{esc(c)}">{esc(v)}</td>' for c, v in zip(cols[1:], r[1:])) + "</tr>"
                      for r in rows)
        thead = "".join(f'<th scope="col">{esc(c)}</th>' for c in cols)
        return (f'<section class="deep" aria-labelledby="{sid}">{head}<div class="cmp-wrap"><table class="cmp cmp-pair">'
                f'<thead><tr>{thead}</tr></thead><tbody>{trs}</tbody></table></div></section> ')
    raise ValueError(kind)


def build_page(p):
    R = "../../"
    sections = "".join(block_html(R, b, "h-" + slug(b[1])) for b in p["blocks"])
    sections += ('<section class="faq" aria-labelledby="h-faq"><h2 id="h-faq">Häufige Fragen</h2>'
                 + "".join(f'<div class="qa"><h3>{esc(q)}</h3><p>{esc(a)}</p></div>' for q, a in p["faq"]) + "</section> ")
    sections += ('<section class="more" aria-labelledby="h-more"><h2 id="h-more">Weiterlesen</h2><ul class="pills">'
                 + "".join(f'<li><a href="{R}{href}index.html">{esc(lab)}</a></li>' for lab, href in p["more"]) + "</ul></section>")
    body = (f'<article class="wrap pairpage trackpage"> <h1>{esc(p["h1"])}</h1> <p class="intro">{rich(p["intro"], R)}</p> '
            f'{sections} {ADNOTE} </article>')
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": p["h1"], "description": p["desc"], "inLanguage": "de-DE",
          "url": f'{DOMAIN}/ausruestung/{p["slug"]}/', "dateModified": CONTENT_ISO, "author": AUTHOR}
    body += ld_script(faq_ld(p), safe=True)
    path = f'ausruestung/{p["slug"]}/index.html'
    write(path, page(path, p["title"], p["desc"], body, active="ausruestung", ld=ld,
                     crumbs=[("Ausrüstung", "ausruestung/index.html"), (p["crumb"], "")]))


def cards(R):
    """Karten zur Kaufberatung (Ausrüstungsseite)."""
    lis = "".join(f'<li><a href="{R}ausruestung/{p["slug"]}/index.html"><b>{esc(p["card"])}</b><span>{esc(p["teaser"])}</span></a></li>' for p in PAGES)
    return f'<ul class="explore">{lis}</ul>'


def build_all():
    for p in PAGES:
        build_page(p)
