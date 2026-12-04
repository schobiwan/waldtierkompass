# -*- coding: utf-8 -*-
"""Ausrüstungsempfehlungen mit Amazon-Werbelinks: Produkte, Beispielfotos, Auswahl je Art und Gruppe."""
from .config import TAG, TAGS
from .helpers import esc
from .icons import ICON, PICON


def amazon(path):
    """Produktadresse ohne Partner-Tag; der Tag hängt vom Werbeplatz ab (siehe link)."""
    return f"https://www.amazon.de/{path}"


def link(key, place):
    """Werbelink mit der Tracking-ID des Werbeplatzes (start, art, spuren, ratgeber)."""
    return f'{PRODUCTS[key]["url"]}tag={TAGS.get(place, TAG)}'


PRODUCTS = {
 "fernglas": dict(cat="Fernglas", name="Celestron Nature DX 8x42", by="Celestron", tip=True, icon="binoc",
   why="Helles Einsteigerglas für die Dämmerung: 8-fache Vergrößerung, wasserdicht und leicht genug für lange Ansitze.",
   url=amazon("dp/B00B73JONS?")),
 "wildkamera": dict(cat="Wildkamera", name="Wildkamera mit Nachtsicht", by="Auswahl bei Amazon", tip=True, icon="cam",
   why="Zeigt dir, wer nachts am Bau oder an der Futterstelle vorbeikommt. Achte auf unsichtbares Infrarot (No-Glow), damit die Tiere nicht gestört werden.",
   url=amazon("s?k=wildkamera+no+glow&")),
 "lampe": dict(cat="Stirnlampe", name="Stirnlampe mit Rotlicht", by="Auswahl bei Amazon", tip=False, icon="lamp",
   why="Rotes Licht blendet Tiere kaum und schont deine Nachtsicht, ideal für Kröten- und Salamanderabende.",
   url=amazon("s?k=stirnlampe+rotlicht&")),
 "buch": dict(cat="Buch", name="Bestimmungsbuch Tierspuren", by="Auswahl bei Amazon", tip=True, icon="book",
   why="Ein Spurenführer mit Zeichnungen der Trittsiegel in Originalgröße hilft draußen beim Vergleichen.",
   url=amazon("s?k=tierspuren+bestimmen+buch&")),
 "detektor": dict(cat="Zubehör", name="Fledermaus-Detektor", by="Auswahl bei Amazon", tip=False, icon="wave",
   why="Macht die Ultraschallrufe der Fledermäuse hörbar. Schon einfache Geräte zeigen, wer über dem Weg jagt.",
   url=amazon("s?k=fledermaus+detektor&")),
 "lupe": dict(cat="Zubehör", name="Einschlaglupe 10-fach", by="Auswahl bei Amazon", tip=False, icon="lens",
   why="Für Fraßspuren an Nüssen und Zapfen: Zahnspuren werden mit der Lupe eindeutig.",
   url=amazon("s?k=einschlaglupe+10x&")),
 "waermebild": dict(cat="Wärmebild", name="Wärmebildkamera für Naturbeobachtung", by="Auswahl bei Amazon", tip=False, icon="binoc",
   why="Zeigt warme Tierkörper auch in völliger Dunkelheit und hinter dünnem Gebüsch. So entdeckst du Reh, Fuchs oder Dachs, ohne Licht zu machen.",
   url=amazon("s?k=w%C3%A4rmebildkamera+monokular&")),
 "gips": dict(cat="Spuren", name="Modellgips für Spurenabdrücke", by="Auswahl bei Amazon", tip=False, icon="book",
   why="Mit etwas Gips hältst du ein Trittsiegel aus dem Matsch dauerhaft fest. Ein schönes Projekt für Kinder und Spurensammler.",
   url=amazon("s?k=modellgips&")),
 "igelhaus": dict(cat="Garten", name="Igelhaus für den Garten", by="Auswahl bei Amazon", tip=False, icon="book",
   why="Ein geschützter Platz für den Winterschlaf. Stelle es an eine ruhige, schattige Stelle unter Hecken oder Laub.",
   url=amazon("s?k=igelhaus+winterfest&")),
 "fledermauskasten": dict(cat="Garten", name="Fledermauskasten aus Holzbeton", by="Auswahl bei Amazon", tip=False, icon="wave",
   why="Ersatzquartier für Fledermäuse wie das Braune Langohr. In drei bis fünf Metern Höhe aufhängen, möglichst ohne Lampe in der Nähe.",
   url=amazon("s?k=fledermauskasten+holzbeton&")),
 "futterkasten": dict(cat="Garten", name="Futterkasten für Eichhörnchen", by="Auswahl bei Amazon", tip=False, icon="book",
   why="Mit Klappdeckel, damit Vögel nicht mitfressen. Am Baumstamm aufgehängt, siehst du die Kletterer aus nächster Nähe.",
   url=amazon("s?k=eichh%C3%B6rnchen+futterkasten&")),
 # Neu (Dez. 2026): konkrete Bücher statt Suchlinks, dazu Ausrüstung für Ansitz, Spuren und Garten
 "buch-lebensgross": dict(cat="Buch", name="Tierspuren lebensgroß", by="Kosmos", tip=True, icon="book",
   why="Die Trittsiegel sind in Originalgröße gezeichnet: Buch neben die Spur legen und vergleichen. Neu aufgelegt, 75 Arten.",
   url=amazon("dp/3440185648?")),
 "buch-olsen": dict(cat="Buch", name="Tier-Spuren: Fährten, Fraßspuren, Losungen", by="Lars-Henrik Olsen · BLV", tip=False, icon="book",
   why="Das ausführliche Nachschlagewerk: Fährten, Losungen, Gewölle, Baue und Fraßspuren mit Fotos und Zeichnungen auf 280 Seiten.",
   url=amazon("dp/3835417614?")),
 "buch-basic": dict(cat="Buch", name="BASIC Tierspuren", by="Frank Hecker · Kosmos", tip=False, icon="book",
   why="Klein, leicht und in drei Schritten zur Spur: 92 Spuren für die Jackentasche.",
   url=amazon("dp/3440173941?")),
 "buch-kinder-spuren": dict(cat="Kinderbuch", name="Welche Tierspur ist das? Kindernaturführer", by="Kosmos", tip=False, icon="book",
   why="Für Kinder ab etwa 8 Jahren: Spuren im Schnee und im Matsch selbst bestimmen, mit vielen Ideen zum Mitmachen.",
   url=amazon("dp/3440182479?")),
 "buch-kinder-wald": dict(cat="Kinderbuch", name="Was lebt im Wald? Kindernaturführer", by="Kosmos", tip=False, icon="book",
   why="85 Tiere und Pflanzen des Waldes, kindgerecht erklärt. Ein guter Begleiter für den Familienspaziergang.",
   url=amazon("dp/3440175758?")),
 "waldfuehrer": dict(cat="Buch", name="Der Kosmos Waldführer", by="Kosmos", tip=False, icon="book",
   why="Über 550 Tiere, Pflanzen und Pilze des Waldes in einem Band, auch Amphibien, Reptilien und Käfer.",
   url=amazon("s?k=kosmos+waldf%C3%BChrer&")),
 "monokular": dict(cat="Fernglas", name="Monokular 8x42", by="Auswahl bei Amazon", tip=False, icon="binoc",
   why="Halb so schwer wie ein Fernglas und passt in die Jackentasche. Gut für spontane Blicke auf den Waldrand.",
   url=amazon("s?k=monokular+8x42&")),
 "nachtsicht": dict(cat="Nachtsicht", name="Digitales Nachtsichtgerät", by="Auswahl bei Amazon", tip=False, icon="binoc",
   why="Zeigt Dachs, Fuchs und Wildschwein in der Nacht. Stelle die Infrarotleuchte auf die schwächste Stufe, das stört die Tiere am wenigsten.",
   url=amazon("s?k=nachtsichtger%C3%A4t+digital&")),
 "tarnzelt": dict(cat="Ansitz", name="Tarnzelt für die Naturbeobachtung", by="Auswahl bei Amazon", tip=False, icon="binoc",
   why="Darin sitzt du verborgen am Waldrand, und Rehe ziehen in Ruhe vorbei. Nur auf Flächen aufstellen, wo du darfst.",
   url=amazon("s?k=tarnzelt+naturfotografie&")),
 "hocker": dict(cat="Ansitz", name="Faltbarer Dreibeinhocker", by="Auswahl bei Amazon", tip=False, icon="binoc",
   why="Wer still sitzt, sieht mehr. Ein leichter Hocker macht eine Stunde Warten am Waldrand bequem.",
   url=amazon("s?k=dreibeinhocker+faltbar&")),
 "notizbuch": dict(cat="Zubehör", name="Wetterfestes Notizbuch", by="Auswahl bei Amazon", tip=False, icon="book",
   why="Hält Regen und Nebel aus. Notiere Ort, Datum und Spurenmaße gleich draußen, bevor du sie vergisst.",
   url=amazon("s?k=wetterfestes+notizbuch&")),
 "messschieber": dict(cat="Spuren", name="Messschieber aus Kunststoff", by="Auswahl bei Amazon", tip=False, icon="lens",
   why="Länge und Breite eines Trittsiegels auf den Millimeter: oft der entscheidende Unterschied zwischen Fuchs und Hund oder Reh und Damhirsch.",
   url=amazon("s?k=messschieber+kunststoff&")),
 "handschuhe": dict(cat="Spuren", name="Einweghandschuhe aus Nitril", by="Auswahl bei Amazon", tip=False, icon="lens",
   why="Losung und Gewölle nie mit bloßen Händen anfassen. Mit Handschuhen kannst du eine Probe sicher auseinanderzupfen.",
   url=amazon("s?k=einweghandschuhe+nitril&")),
 "becherlupe": dict(cat="Für Kinder", name="Becherlupe für kleine Forscher", by="Auswahl bei Amazon", tip=False, icon="lens",
   why="Eine Waldameise oder einen Käfer kurz vergrößert ansehen und danach wieder genau dort freilassen, wo er war.",
   url=amazon("s?k=becherlupe+kinder&")),
 "bilchkasten": dict(cat="Garten", name="Nistkasten für Haselmaus und Siebenschläfer", by="Auswahl bei Amazon", tip=False, icon="book",
   why="Bilche brauchen Baumhöhlen. Ein Kasten mit Öffnung zum Stamm hin bietet Ersatz in Gärten mit Hecken und Obstbäumen.",
   url=amazon("s?k=haselmaus+nistkasten&")),
}

# Beispielfotos (nicht das verlinkte Produkt): Schlüssel → (Urheber, Lizenz, Quelle)
PHOTO = {
 "wildkamera": ("DYVER", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Wildkamera_mit_Bewegungsmelder_%26_Nachtsicht_-_1.jpg"),
 "lampe": ("jd", "Public Domain", "https://commons.wikimedia.org/wiki/File:Petzl_Tikka.jpeg"),
 "buch": ("Dat doris", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Tierspuren_im_Sand.JPG"),
 "detektor": ("Gilles San Martin", "CC BY-SA 2.0", "https://commons.wikimedia.org/wiki/File:Bat_detector_(2861898848).jpg"),
 "lupe": ("KENPEI", "CC BY-SA 3.0", "https://commons.wikimedia.org/wiki/File:Loupe.jpg"),
 "gips": ("Gormo", "CC0", "https://commons.wikimedia.org/wiki/File:Procyon_lotor_tracks_in_mud.jpg"),
 "waermebild": ("Vitaly V. Kuzmin", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:PT-2_thermal_imaging_monocular.jpg"),
 "igelhaus": ("14GTR", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Insect_%26_hedgehog_hotel,_Manor_Corner,_Bristol.jpg"),
 "fledermauskasten": ("Marie-Lan Taÿ Pamart", "CC BY 4.0", "https://commons.wikimedia.org/wiki/File:Schwegler_Bat_Box_2FN_Chanteraines.jpg"),
 "futterkasten": ("Richard Webb", "CC BY-SA 2.0", "https://commons.wikimedia.org/wiki/File:Squirrel_feeder_in_use_-_geograph.org.uk_-_7138613.jpg"),
}

# Empfehlungen auf den Artseiten: erst nach Art, sonst nach Gruppe
GEAR_GRP = {
 "Huftiere": ["fernglas", "tarnzelt", "wildkamera"],
 "Raubtiere": ["wildkamera", "waermebild", "buch-lebensgross"],
 "Kleinsäuger": ["wildkamera", "lupe", "buch-basic"],
 "Amphibien": ["lampe", "waldfuehrer", "notizbuch"],
 "Reptilien": ["fernglas", "waldfuehrer", "hocker"],
 "Insekten": ["becherlupe", "lupe", "waldfuehrer"],
}
GEAR_FOR = {
 "reh": ["fernglas", "tarnzelt", "hocker"],
 "rothirsch": ["fernglas", "waermebild", "tarnzelt"],
 "damhirsch": ["fernglas", "tarnzelt", "buch-lebensgross"],
 "wildschwein": ["wildkamera", "waermebild", "buch-lebensgross"],
 "dachs": ["wildkamera", "nachtsicht", "gips"],
 "luchs": ["wildkamera", "buch-olsen", "gips"],
 "wildkatze": ["wildkamera", "buch-olsen", "gips"],
 "igel": ["igelhaus", "wildkamera", "lampe"],
 "braunes-langohr": ["fledermauskasten", "detektor", "lampe"],
 "eichhoernchen": ["futterkasten", "fernglas", "lupe"],
 "siebenschlaefer": ["bilchkasten", "wildkamera", "lampe"],
 "haselmaus": ["bilchkasten", "lupe", "wildkamera"],
 "rotfuchs": ["wildkamera", "waermebild", "gips"],
 "wolf": ["gips", "buch-olsen", "wildkamera"],
 "feuersalamander": ["lampe", "notizbuch", "waldfuehrer"],
 "hirschkaefer": ["becherlupe", "waldfuehrer", "lampe"],
 "rote-waldameise": ["becherlupe", "lupe", "waldfuehrer"],
}


def gear_for(s):
    return GEAR_FOR.get(s["k"]) or GEAR_GRP[s["grp"]]


def gear_for_pair(grp):
    """Empfehlungen auf den Vergleichsseiten: Ausrüstung der Tiergruppe, dazu ein Bestimmungsbuch."""
    ks = list(GEAR_GRP.get(grp, ("fernglas", "buch", "wildkamera")))
    if "buch" not in ks:
        ks = ks[:2] + ["buch"]
    return tuple(ks[:3])


def gear_for_month(m):
    """Empfehlungen je Jahreszeit auf den Monatsseiten."""
    if m in (10, 11, 12, 1, 2):
        return ("buch-lebensgross", "igelhaus", "futterkasten", "waermebild")
    if m in (3, 4, 5):
        return ("lampe", "waldfuehrer", "fledermauskasten", "wildkamera")
    return ("fledermauskasten", "detektor", "becherlupe", "wildkamera")


ADNOTE = '<p class="adnote"><span aria-hidden="true">*</span> Werbelink: Wenn du über diesen Link etwas kaufst, erhält der Waldtierkompass eine kleine Provision von Amazon. Für dich ändert sich am Preis nichts. Als Amazon-Partner verdiene ich an qualifizierten Verkäufen.</p>'


def pcred(R, key, cls):
    a, lic, _ = PHOTO[key]
    return f'<a class="cred {cls}" href="{R}bildnachweis/index.html#p-{key}">Beispielfoto · Foto: {esc(a)}, {esc(lic)}<span class="sr-only"> – Lizenzangaben im Bildnachweis</span></a>'


def product(R, key, compact=False, sizes="(max-width: 560px) 46vw, 280px", place="ratgeber"):
    """Produktkarte; compact = schmale Fassung für die Seitenleiste der Artseiten."""
    p = PRODUCTS[key]
    has_photo = key in PHOTO
    tip = '<span class="ptip">Mein Tipp</span>' if p["tip"] and not compact else ""
    why = f'<p class="pwhy">{esc(p["why"])}</p>' if not compact else ""
    meta = f'<span>{p["cat"]}{" · Mein Tipp" if (p["tip"] and compact) else ""}</span>'
    if has_photo:
        sz = "88px" if compact else sizes
        pic = (f'<picture><source type="image/avif" srcset="{R}photos/p-{key}-400.avif 400w, {R}photos/p-{key}.avif 720w" sizes="{sz}">'
               f'<img src="{R}photos/p-{key}-400.webp" srcset="{R}photos/p-{key}-400.webp 400w, {R}photos/p-{key}.webp 720w" '
               f'sizes="{sz}" alt="" width="400" height="300" loading="lazy" decoding="async"></picture>')
    else:
        pic = f'<span class="picon"><svg viewBox="0 0 24 24" aria-hidden="true">{PICON[p["icon"]]}</svg></span>'
    under = pcred(R, key, "pcred") if (has_photo and not compact) else ""
    inside = pcred(R, key, "pcred2") if (has_photo and compact) else ""
    return (f'<li class="product{" pick" if p["tip"] else ""}"> <div class="pimg">{pic}{tip}</div>{under} '
            f'<div class="pbody"> <p class="pmeta">{meta}<span class="pad">Anzeige</span></p> <h3 class="pname">{esc(p["name"])}</h3> <p class="pby">{esc(p["by"])}</p> {why} {inside} '
            f'<a class="plink" href="{link(key, place)}" target="_blank" rel="sponsored nofollow noopener"><span>Bei Amazon ansehen<span aria-hidden="true">*</span></span>{ICON["arrow"]}'
            f'<span class="sr-only"> {esc(p["name"])} (Werbelink, öffnet in neuem Fenster)</span></a> </div> </li>')


def gearband(R, title, picks, place="ratgeber"):
    """Band mit Empfehlungen über die ganze Breite (Startseite, Spuren, Monatsseiten)."""
    return (f'<section class="gearband" aria-labelledby="h-gear"><div class="wrap"><div class="head-row"><h2 id="h-gear">{title}</h2>'
            f'<a class="gearmore" href="{R}ausruestung/index.html">Alle Empfehlungen ansehen</a></div>'
            f'<ul class="products">{"".join(product(R, g, place=place) for g in picks)}</ul>{ADNOTE}</div></section>')
