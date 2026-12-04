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
 "wildkamera": dict(cat="Wildkamera", name="iZEEKER Wildkamera mit 940-nm-Infrarot", by="iZEEKER", tip=True, icon="cam",
   why="Zeigt dir, wer nachts am Bau oder an der Futterstelle vorbeikommt. Achte auf unsichtbares Infrarot (No-Glow), damit die Tiere nicht gestört werden.",
   url=amazon("dp/B0BKG2T48K?")),
 "lampe": dict(cat="Stirnlampe", name="Petzl Tikka Stirnlampe mit Rotlicht", by="Petzl", tip=False, icon="lamp",
   why="Rotes Licht blendet Tiere kaum und schont deine Nachtsicht, ideal für Kröten- und Salamanderabende.",
   url=amazon("dp/B09ZN7X4TB?")),
 "buch": dict(cat="Buch", name="Anaconda Taschenführer Tierspuren", by="Baffault, Tengs · Anaconda", tip=True, icon="book",
   why="70 Fuß-, Kot- und Fraßspuren im Jackentaschenformat, mit Zeichnungen zum Vergleichen draußen am Weg.",
   url=amazon("dp/3730613251?")),
 "detektor": dict(cat="Zubehör", name="Magenta Bat4 Fledermaus-Detektor", by="Magenta", tip=False, icon="wave",
   why="Macht die Ultraschallrufe der Fledermäuse hörbar. Schon einfache Geräte zeigen, wer über dem Weg jagt.",
   url=amazon("dp/B000VLP1CK?")),
 "lupe": dict(cat="Zubehör", name="Eschenbach Einschlaglupe 10-fach", by="Eschenbach", tip=False, icon="lens",
   why="Für Fraßspuren an Nüssen und Zapfen: Zahnspuren werden mit der Lupe eindeutig.",
   url=amazon("dp/B005LQSCW6?")),
 "waermebild": dict(cat="Wärmebild", name="HIKMICRO BE07 Wärmebild-Monokular", by="HIKMICRO", tip=False, icon="binoc",
   why="Zeigt warme Tierkörper auch in völliger Dunkelheit und hinter dünnem Gebüsch. So entdeckst du Reh, Fuchs oder Dachs, ohne Licht zu machen.",
   url=amazon("dp/B0BLBHJ1V5?")),
 "gips": dict(cat="Spuren", name="Kars Modellgips 5 kg", by="Kars", tip=False, icon="book",
   why="Mit etwas Gips hältst du ein Trittsiegel aus dem Matsch dauerhaft fest. Ein schönes Projekt für Kinder und Spurensammler.",
   url=amazon("dp/B003ZUMXPM?")),
 "igelhaus": dict(cat="Garten", name="wildlife home Igelhaus XL, winterfest", by="wildlife home", tip=False, icon="book",
   why="Holzhaus mit Boden, Labyrinth-Eingang gegen Katzen und abnehmbarem Deckel. An eine ruhige, schattige Stelle unter Hecken oder Laub stellen.",
   url=amazon("dp/B0CNPW8Y97?")),
 "fledermauskasten": dict(cat="Garten", name="Schwegler Fledermaushöhle 2FN", by="Schwegler", tip=False, icon="wave",
   why="Ersatzquartier für Fledermäuse wie das Braune Langohr. In drei bis fünf Metern Höhe aufhängen, möglichst ohne Lampe in der Nähe.",
   url=amazon("dp/B07SMNW9QK?")),
 "futterkasten": dict(cat="Garten", name="WILDLIFE FRIEND Eichhörnchen-Futterhaus", by="WILDLIFE FRIEND", tip=False, icon="book",
   why="Aus unbehandeltem Kiefernholz mit Klappdeckel, damit Vögel nicht mitfressen. Am Baumstamm aufgehängt, siehst du die Kletterer aus nächster Nähe.",
   url=amazon("dp/B085ST72WK?")),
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
 "waldfuehrer": dict(cat="Buch", name="Der Kosmos Waldführer", by="Eva-Maria und Wolfgang Dreyer · Kosmos", tip=False, icon="book",
   why="Über 550 Tiere, Pflanzen und Pilze des Waldes in einem Band, auch Amphibien, Reptilien und Käfer.",
   url=amazon("dp/3440176800?")),
 "monokular": dict(cat="Fernglas", name="HURYSIN Monokular 8x42", by="HURYSIN", tip=False, icon="binoc",
   why="Halb so schwer wie ein Fernglas und passt in die Jackentasche. Gut für spontane Blicke auf den Waldrand.",
   url=amazon("dp/B0CHDHFK61?")),
 "nachtsicht": dict(cat="Nachtsicht", name="Bresser Digital NV Binokular 3x", by="Bresser", tip=False, icon="binoc",
   why="Zeigt Dachs, Fuchs und Wildschwein in der Nacht. Stelle die Infrarotleuchte auf die schwächste Stufe, das stört die Tiere am wenigsten.",
   url=amazon("dp/B07TYGWCKK?")),
 "tarnzelt": dict(cat="Ansitz", name="B.I.G. Tent-S Tarnzelt für eine Person", by="B.I.G.", tip=False, icon="binoc",
   why="Darin sitzt du verborgen am Waldrand, und Rehe ziehen in Ruhe vorbei. Nur auf Flächen aufstellen, wo du darfst.",
   url=amazon("dp/B0CWL2W34Y?")),
 "hocker": dict(cat="Ansitz", name="Walkstool Basic Dreibeinhocker", by="Walkstool", tip=False, icon="binoc",
   why="Wer still sitzt, sieht mehr. Ein leichter Hocker macht eine Stunde Warten am Waldrand bequem.",
   url=amazon("dp/B00I2OTOE4?")),
 "notizbuch": dict(cat="Zubehör", name="Rite in the Rain Allwetter-Notizbuch", by="Rite in the Rain", tip=False, icon="book",
   why="Hält Regen und Nebel aus. Notiere Ort, Datum und Spurenmaße gleich draußen, bevor du sie vergisst.",
   url=amazon("dp/B07C1SJ3JH?")),
 "messschieber": dict(cat="Spuren", name="Kinzo Messschieber aus Kunststoff, 150 mm", by="Kinzo", tip=False, icon="lens",
   why="Länge und Breite eines Trittsiegels auf den Millimeter: oft der entscheidende Unterschied zwischen Fuchs und Hund oder Reh und Damhirsch.",
   url=amazon("dp/B00XEG2M76?")),
 "handschuhe": dict(cat="Spuren", name="Nitril-Einweghandschuhe, 100 Stück", by="SF Medical", tip=False, icon="lens",
   why="Losung und Gewölle nie mit bloßen Händen anfassen. Mit Handschuhen kannst du eine Probe sicher auseinanderzupfen.",
   url=amazon("dp/B00X81GTCQ?")),
 "becherlupe": dict(cat="Für Kinder", name="moses. 3-Wege-Becherlupe", by="moses.", tip=False, icon="lens",
   why="Eine Waldameise oder einen Käfer kurz vergrößert ansehen und danach wieder genau dort freilassen, wo er war.",
   url=amazon("dp/B002SH5L2U?")),
 "bilchkasten": dict(cat="Garten", name="Haselmaus-Nistkasten nach NABU-Vorgabe", by="Arbrikadrex", tip=False, icon="book",
   why="Bilche brauchen Baumhöhlen. Ein Kasten mit Öffnung zum Stamm hin bietet Ersatz in Gärten mit Hecken und Obstbäumen.",
   url=amazon("dp/B0BRT17LB6?")),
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
