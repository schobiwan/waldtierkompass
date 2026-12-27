# -*- coding: utf-8 -*-
"""Vertiefte Spurenseiten unter /spuren/<seite>/: Marder-, Wildschwein-, Wolfs-, Waschbär-, Reh- und Hirschspuren, Fährten lesen, Spuren im Schnee.
Dazu Winterseiten unter /waldjahr/<seite>/ (area="waldjahr"): Fuchsranz, Wildschweine im Winter, Fransenfledermaus (Tier des Jahres 2027), Winterschlaf/Winterruhe/Winterstarre.
Die Seiten zu Suchfragen („X oder Y?“, Merkmale) stehen in question_pages.py.
Jede Seite: Trittsiegel-Zeichnungen, Fließtext, häufige Fragen (mit FAQPage-Strukturdaten) und Weiterverweise."""
from ..helpers import esc, write
from ..components import photo_pair
from ..layout import page, ld_script
from ..products import gearband, text_ad, ADNOTE
from ..article import rich, paras, section, table, faq_section, faq_ld, more_section, webpage_ld, sources_section
from . import question_pages

# Am Ende jeder Spurenseite: die Übersichtsseiten zum Weiterlesen
HUB_LINKS = [("Losung bestimmen", "spuren/losung-bestimmen/"), ("Fährten lesen", "spuren/faehrten-lesen/"), ("Alle Tierspuren", "spuren/")]


PAGES = [
    dict(
        slug="marderspuren",
        title="Marderspuren: Fußabdruck und Trittsiegel erkennen",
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
               "<b>Hauskatze:</b> vier Zehen, rundlicher Abdruck und keine Krallen, weil sie eingezogen sind ([[spuren/marder-oder-katzenspur/|Marder- oder Katzenspur]]).",
               "<b>Dachs:</b> größer, fünf Zehen mit langen Krallen, der Abdruck wirkt fast wie eine Hand.",
               "<b>Waschbär:</b> lange, fingerartige Zehen und ein handähnlicher Abdruck (<a href=\"../../spuren/waschbaerspuren/index.html\">Waschbärspuren</a>).",
               "<b>Hermelin:</b> viel kleiner, der Abdruck misst nur etwa zwei Zentimeter."]]),
            ("Wo du Marderspuren findest",
             ["Im Schnee, im feuchten Lehm von Waldwegen und im Schlamm an Wegrändern. Steinmarder hinterlassen im Dorf Abdrücke auf Autodächern und Motorhauben, besonders nach Regen. "
              "Auf dem Dachboden zeigt feiner, ausgestreuter Sand oder etwas Mehl, wer nachts unterwegs ist."]),
        ],
        faq=[
            ("Wie groß ist ein Marder-Fußabdruck?",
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
              ("Marder- oder Katzenspur?", "spuren/marder-oder-katzenspur/"), ("Marder erkennen", "unterscheiden/marder-erkennen/"), ("Waschbärkot oder Marderkot?", "spuren/waschbaerkot-oder-marderkot/")] + HUB_LINKS,
        gear=("Für die Spurensuche", ("buch-lebensgross", "messschieber", "gips", "wildkamera")),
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
             ["Sieh dir Spuren und Wühlstellen in Ruhe an, aber halte Abstand zu den Tieren, besonders zu Bachen mit Frischlingen. Füttere Wildschweine nie und nimm Hunde an die Leine. "
              "Woran du merkst, dass sie gerade nah sind, steht unter [[spuren/wildschweine-in-der-naehe/|Wildschweine in der Nähe]]."]),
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
        more=[("Wildschwein", "arten/wildschwein/"), ("Wildschweine in der Nähe?", "spuren/wildschweine-in-der-naehe/"), ("Reh- und Hirschspuren", "spuren/reh-und-hirschspuren/")] + HUB_LINKS,
        gear=("Für die Spurensuche", ("buch-lebensgross", "messschieber", "wildkamera", "waermebild")),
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
              ("Wolfsspuren", "spuren/wolfsspuren/"), ("Waschbärspuren", "spuren/waschbaerspuren/"), ("Reh- und Hirschspuren", "spuren/reh-und-hirschspuren/"),
              ("Losung bestimmen", "spuren/losung-bestimmen/"), ("Doppelgänger unterscheiden", "unterscheiden/"), ("Ausrüstung", "ausruestung/")],
        gear=("Für die Spurensuche", ("buch-lebensgross", "buch-basic", "messschieber", "notizbuch")),
    ),
    dict(
        slug="wolfsspuren",
        title="Wolfsspuren erkennen: Trittsiegel von Wolf und Hund",
        desc="Wolfsspuren erkennen: Trittsiegel des Wolfs, Unterschied zu Hund und Fuchs, Schnüren im Schnee und was du bei einem Fund tun kannst.",
        h1="Wolfsspuren erkennen",
        crumb="Wolfsspuren",
        intro=("Wölfe leben wieder in Teilen Deutschlands, zu sehen bekommst du sie aber fast nie. Ihre Trittsiegel auf Sandwegen und im Schnee sind der realistischste Hinweis. "
               "Hier lernst du, sie von Hunde- und Fuchsspuren zu trennen."),
        groups=[("So sieht das Trittsiegel aus", ["wolf"]),
                ("Zum Vergleich", ["rotfuchs", "marderhund", "luchs"])],
        text=[
            ("Das Trittsiegel",
             ["Das Wolfs-Trittsiegel ist oval, etwa neun bis elf Zentimeter lang und damit deutlich größer als das eines Fuchses. Vier Zehen liegen eng beieinander, die Krallen drücken sich meist mit ab. "
              "Dahinter sitzt der große Ballen. Die Vorderpfote hinterlässt den größeren Abdruck."]),
            ("Wolf oder Hund?",
             ["Die Abdrücke eines großen Hundes können dem Wolf täuschend ähnlich sehen. Ein Hinweis ist die Spur: Der Wolf läuft zielstrebig und gleichmäßig, die Abdrücke liegen wie an einer Schnur. "
              "Hunde laufen oft im Zickzack, bleiben stehen, schnuppern und kehren um. Beim Wolf stehen die Zehen eher dicht zusammen, beim Hund spreizen sie sich häufiger. "
              "Ein einzelner Abdruck reicht nie für eine sichere Bestimmung. Mehr dazu im Vergleich [[unterscheiden/wolf-oder-hund/|Wolf oder Hund]]."]),
            ("Die Fährte: geschnürt",
             ["Wolf und Fuchs schnüren: Sie setzen die Hinterpfote genau in den Abdruck der Vorderpfote, sodass eine fast gerade Linie entsteht. "
              "Auf langen Strecken laufen Wölfe im Trab und legen dabei in einer Nacht weite Wege zurück. Folgst du der Spur im Schnee, siehst du, dass sie selten abbiegt und Wegen und Forststraßen folgt."]),
            ("Nicht verwechseln mit …",
             [["<b>Rotfuchs:</b> nur etwa fünf Zentimeter lang, schlank und ebenfalls geschnürt.",
               "<b>Marderhund:</b> klein, etwa viereinhalb Zentimeter, rundliche Zehen mit Krallen.",
               "<b>Luchs:</b> Katzenabdruck ohne Krallen, rundlich und etwa acht Zentimeter groß.",
               "<b>Hund:</b> sehr unterschiedlich groß, oft gespreizte Zehen und eine unruhige Spur."]]),
            ("Was tun bei einem Fund?",
             ["Fotografiere das Trittsiegel von oben mit einem Lineal oder Schlüssel daneben und notiere Ort und Datum. "
              "Funde und Beobachtungen kannst du der Wolfsstelle deines Bundeslandes melden. Bei einer Begegnung bleibst du stehen, machst dich bemerkbar und gehst langsam zurück. "
              "Füttere Wölfe nie und nimm Hunde in Wolfsgebieten an die Leine."]),
        ],
        faq=[
            ("Wie groß ist ein Wolfs-Trittsiegel?",
             "Etwa neun bis elf Zentimeter lang und oval. Das ist deutlich größer als ein Fuchsabdruck mit rund fünf Zentimetern."),
            ("Wie erkenne ich eine Wolfsspur im Schnee?",
             "An einer fast geraden, geschnürten Linie großer, ovaler Abdrücke mit sichtbaren Krallen. Die Spur biegt selten ab und folgt oft Wegen."),
            ("Wie unterscheide ich Wolfs- und Hundespuren?",
             "Wolfsspuren laufen zielstrebig geradeaus, Hundespuren oft im Zickzack. Beim Wolf sitzen die Zehen enger zusammen. Ein einzelner Abdruck ist nie sicher."),
            ("Wo kann ich Wolfsspuren melden?",
             "Bei der Wolfsstelle oder dem Wolfsmonitoring deines Bundeslandes. Ein Foto mit Lineal, Ort und Datum hilft dort bei der Einschätzung."),
        ],
        more=[("Wolf", "arten/wolf/"), ("Wolf oder Hund?", "unterscheiden/wolf-oder-hund/"), ("Rotfuchs", "arten/rotfuchs/")] + HUB_LINKS,
        gear=("Für die Spurensuche", ("buch-lebensgross", "gips", "messschieber", "wildkamera")),
    ),
    dict(
        slug="waschbaerspuren",
        title="Waschbärspuren: Trittsiegel erkennen",
        desc="Waschbärspuren erkennen: handähnliche Trittsiegel mit fünf langen Fingern, Unterschied zu Marder und Marderhund, Fundorte am Bach und am Haus.",
        h1="Waschbärspuren erkennen",
        crumb="Waschbärspuren",
        intro=("Der Waschbär hinterlässt Abdrücke, die wie kleine Kinderhände aussehen. Du findest sie im Schlamm am Bach, auf Terrassen und manchmal auf dem Dach. "
               "So erkennst du sie und trennst sie von Marder, Marderhund und Dachs."),
        groups=[("So sieht das Trittsiegel aus", ["waschbaer"]),
                ("Zum Vergleich", ["baummarder", "marderhund", "dachs", "wildkatze"])],
        text=[
            ("Das Trittsiegel",
             ["Der Waschbär geht auf der ganzen Sohle. Die Vorderpfote hinterlässt einen handähnlichen Abdruck mit fünf langen, getrennten Fingern, die Hinterpfote einen längeren Abdruck, der an einen kleinen Kinderfuß erinnert. "
              "Die Länge liegt bei etwa sechs bis sieben Zentimetern, Krallen sind oft zu sehen."]),
            ("Waschbär oder Marder?",
             ["Marder haben ebenfalls fünf Zehen, doch ihre Zehen sind kürzer und der Abdruck wirkt kompakter. Beim Waschbären stehen die Finger weit auseinander und sind deutlich länger. "
              "Der Dachs hinterlässt einen breiten Abdruck mit sehr langen Grabekrallen. Mehr zu den Tieren: [[arten/waschbaer/|Waschbär]] und [[arten/baummarder/|Baummarder]], "
              "zur Verwechslung mit dem Marderhund [[unterscheiden/waschbaer-oder-marderhund/|Waschbär oder Marderhund]]."]),
            ("Wo du Waschbärspuren findest",
             ["Am häufigsten im weichen Schlamm an Bächen, Teichen und Ufern, wo der Waschbär nach Futter tastet. Auch auf Terrassen, Dächern und an Regenrinnen, über die er klettert, bleiben nach Regen Abdrücke zurück. "
              "In der Dämmerung und nachts ist er unterwegs, tagsüber schläft er in Baumhöhlen, auf Dachböden oder in Schuppen."]),
            ("Nicht verwechseln mit …",
             [["<b>Marder:</b> kleiner, Zehen kurz und beisammen, oft Sprungspur in Paaren.",
               "<b>Marderhund:</b> vier Zehen mit Krallen, länglicher Abdruck, hundeähnlich.",
               "<b>Dachs:</b> breiter Abdruck, fünf Zehen mit sehr langen Krallen.",
               "<b>Hauskatze:</b> rundlich, vier Zehen, keine Krallen."]]),
            ("Spuren am Haus",
             ["Kratzspuren an Fallrohren und Baumstämmen, aufgerissene Mülltonnen und umgestürzte Blumentöpfe weisen auf einen Waschbären hin. "
              "Sichere Mülltonnen und lass kein Tierfutter draußen stehen. Kotstellen, sogenannte Latrinen, fasst du nicht an, weil der Kot Krankheitserreger enthalten kann. "
              "Mehr dazu unter [[spuren/waschbaerkot-oder-marderkot/|Waschbärkot oder Marderkot]]."]),
        ],
        faq=[
            ("Wie sieht eine Waschbärspur aus?",
             "Wie eine kleine Kinderhand: fünf lange, getrennte Finger vorn, hinten ein längerer Abdruck wie ein kleiner Fuß. Die Länge beträgt etwa sechs bis sieben Zentimeter."),
            ("Woran erkenne ich Waschbärspuren im Schlamm?",
             "An den weit gespreizten, langen Fingern, die man einzeln erkennt. Marderspuren sind kompakter und zeigen kürzere Zehen."),
            ("Wo laufen Waschbären?",
             "Vor allem an Bächen und Teichen, in Parks, Gärten und auf Dächern. Sie sind in der Dämmerung und nachts unterwegs."),
            ("Wie unterscheide ich Waschbär und Marder?",
             "Der Waschbär hat längere, weit auseinanderstehende Finger und hinterlässt einen handähnlichen Abdruck. Beim Marder wirken Zehen und Ballen gedrungener."),
        ],
        more=[("Waschbär", "arten/waschbaer/"), ("Waschbär oder Marderhund?", "unterscheiden/waschbaer-oder-marderhund/"), ("Waschbärkot oder Marderkot?", "spuren/waschbaerkot-oder-marderkot/"),
              ("Marderspuren", "spuren/marderspuren/")] + HUB_LINKS,
        gear=("Für die Spurensuche", ("buch-basic", "gips", "wildkamera", "messschieber")),
    ),
    dict(
        slug="reh-und-hirschspuren",
        title="Reh- und Hirschspuren: Trittsiegel erkennen",
        desc="Rehspuren und Hirschspuren erkennen: Trittsiegel von Reh, Damhirsch und Rothirsch, Unterschied zu Wildschwein und Schaf, dazu Fege- und Verbissspuren.",
        h1="Reh- und Hirschspuren erkennen",
        crumb="Reh- und Hirschspuren",
        intro=("Reh, Damhirsch und Rothirsch laufen auf zwei Zehenspitzen und hinterlassen zweigeteilte Abdrücke, die Schalen. Sie unterscheiden sich vor allem in der Größe. "
               "Hier lernst du, die drei Tiere an den Trittsiegeln zu trennen."),
        groups=[("So sehen die Trittsiegel aus", ["reh", "damhirsch", "rothirsch"]),
                ("Zum Vergleich", ["wildschwein"])],
        text=[
            ("Das Trittsiegel",
             ["Der Abdruck besteht aus zwei Schalen, die vorn spitz zulaufen und sich in der Mitte berühren. Ein Reh-Trittsiegel misst etwa vier bis fünf Zentimeter, "
              "beim Damhirsch sind es rund sechs, beim Rothirsch acht bis neun Zentimeter. Auf festem Boden siehst du nur die Schalen. Im Schlamm, im Schnee und beim Laufen drücken sich dahinter die Afterklauen ab."]),
            ("Reh oder Hirsch?",
             ["Vergleiche vor allem die Größe. Das Reh hinterlässt einen schlanken, spitzen Abdruck, der Rothirsch einen deutlich größeren mit breiteren Schalen. "
              "Der Damhirsch liegt dazwischen. Sicher entscheidest du nur mit Lineal und dem Fundort: Rothirsche leben in großen Waldgebieten, Rehe findest du fast überall. "
              "Zu den Tieren: [[arten/reh/|Reh]], [[arten/damhirsch/|Damhirsch]], [[arten/rothirsch/|Rothirsch]], zum Vergleich [[unterscheiden/reh-oder-rothirsch/|Reh oder Rothirsch]] "
              "und [[unterscheiden/rothirsch-oder-damhirsch/|Rothirsch oder Damhirsch]]."]),
            ("Hirsch oder Wildschwein?",
             ["Das Wildschwein hat stumpfere, rundere Schalen, und die Afterklauen drücken sich schon auf weichem Boden deutlich ab. Mehr dazu auf der Seite "
              "[[spuren/wildschweinspuren/|Wildschweinspuren]]. Schafe und Ziegen sehen ähnlich aus wie Rehe, ihre Schalen sind aber meist kürzer und runder."]),
            ("Die Fährte",
             ["Im Schritt liegen die Abdrücke hintereinander in einer fast geraden Linie. Auf der Flucht springen die Tiere, die Abdrücke liegen weit auseinander, die Schalen sind gespreizt und die Afterklauen deutlich zu sehen. "
              "Trittsiegel in einer Gruppe stammen oft von einem Sprung oder einem Rudel."]),
            ("Weitere Spuren",
             [["<b>Verbiss:</b> Triebe und Knospen sind abgerupft, die Enden wirken ausgefranst, weil Rehe keine oberen Schneidezähne haben.",
               "<b>Fegen:</b> Böcke und Hirsche reiben ihr Geweih an jungen Bäumen und schaben die Rinde ab.",
               "<b>Schälen:</b> Rothirsche nagen im Winter Rindenstreifen von Stämmen ab.",
               "<b>Bett:</b> Eine flache, warme Mulde im Gras oder Laub zeigt, wo ein Reh geruht hat."]]),
            ("Rücksicht und Abstand",
             ["Beobachte Rehe und Hirsche aus der Ferne und bleibe auf den Wegen, besonders in der Dämmerung und im Winter. Ein allein liegendes Kitz ist nicht verlassen, also nicht anfassen. Hunde gehören an die Leine."]),
        ],
        faq=[
            ("Wie groß ist eine Rehspur?",
             "Das Trittsiegel ist etwa vier bis fünf Zentimeter lang, schmal und vorn spitz. Es besteht aus zwei Schalen."),
            ("Wie unterscheide ich Reh- und Hirschspuren?",
             "Über die Größe: Das Reh misst vier bis fünf, der Damhirsch etwa sechs und der Rothirsch acht bis neun Zentimeter. Mit einem Lineal neben dem Abdruck gelingt der Vergleich am besten."),
            ("Woran erkenne ich Wildschweinspuren im Vergleich zu Rehspuren?",
             "Wildschweine haben stumpfere, rundere Schalen und deutlich sichtbare Afterklauen, auch auf mäßig weichem Boden. Rehabdrücke sind schmaler und spitzer."),
            ("Wie sehen Rehspuren im Schnee aus?",
             "Als Reihe zweigeteilter, spitzer Abdrücke. Beim schnellen Laufen spreizen sich die Schalen und die Afterklauen sind mit zu sehen."),
            ("Was ist Verbiss?",
             "Verbiss nennt man abgefressene Knospen und Triebe an Jungbäumen. Bei Rehen sind die Bissstellen ausgefranst, weil ihnen die oberen Schneidezähne fehlen."),
        ],
        more=[("Reh", "arten/reh/"), ("Rothirsch", "arten/rothirsch/"), ("Damhirsch", "arten/damhirsch/"), ("Reh oder Rothirsch?", "unterscheiden/reh-oder-rothirsch/"),
              ("Wildschweinspuren", "spuren/wildschweinspuren/"), ("Alle Tierspuren", "spuren/")],
        gear=("Für die Spurensuche", ("buch-lebensgross", "messschieber", "fernglas", "notizbuch")),
    ),
    dict(
        slug="losung-bestimmen",
        title="Losung bestimmen: Tierkot im Wald erkennen",
        desc="Losung bestimmen: Kot von Reh, Fuchs, Dachs, Marder, Hase und Wildschwein an Form, Größe und Fundort erkennen. Mit Hinweisen zum Schutz vor dem Fuchsbandwurm.",
        h1="Losung bestimmen: Tierkot im Wald erkennen",
        crumb="Losung bestimmen",
        intro=("Losung nennen Jäger den Kot von Wildtieren. Du findest sie auf Wegen, an Wegkreuzungen, auf Steinen und Baumstümpfen. "
               "Sie verrät, wer unterwegs war, auch wenn du das Tier nie siehst. Hier lernst du, die häufigsten Arten an Form, Größe und Fundort zu unterscheiden."),
        groups=[],
        text=[
            ("So gehst du vor",
             ["Sieh dir vier Dinge an. Die Angaben sind Richtwerte, denn Form und Farbe hängen auch davon ab, was das Tier gerade gefressen hat.",
              ["<b>Form:</b> Kügelchen, Wurst, Fladen oder Haufen?",
               "<b>Größe:</b> Lege einen Stift oder eine Münze daneben und fotografiere die Losung.",
               "<b>Inhalt:</b> Haare, Federn, Kerne, Käferpanzer oder pflanzliche Fasern zeigen, was das Tier gefressen hat.",
               "<b>Fundort:</b> Mitten auf dem Weg, auf einem Stein, in einer kleinen Grube oder unter einem Baum?"]]),
            ("Pillen und Köttel: Reh, Hirsch und Hase",
             ["Pflanzenfresser hinterlassen meist runde oder ovale Kügelchen. Die Losung des [[arten/reh/|Rehs]] besteht aus dunklen Kügelchen von etwa einem Zentimeter, oft zu kleinen Häufchen abgesetzt. "
              "Beim [[arten/rothirsch/|Rothirsch]] sind die Kügelchen deutlich größer. Wenn die Tiere im Sommer viel saftiges Gras fressen, kleben sie zu weichen Haufen zusammen.",
              "Köttel vom [[arten/feldhase/|Feldhasen]] sind rund und abgeflacht, hellbraun und faserig, mit etwa eineinhalb bis zwei Zentimetern. "
              "Das [[arten/wildkaninchen/|Wildkaninchen]] setzt kleinere, rundere Köttel ab, oft als Haufen an festen Plätzen."]),
            ("Wurstförmig: Fuchs, Marder und Dachs",
             ["Raubtiere hinterlassen strangförmige Losung mit Resten der Beute. Die Losung des [[arten/rotfuchs/|Fuchses]] ist wurstförmig, an einem Ende oft spitz ausgezogen und enthält häufig Haare, Federn oder Kerne. "
              "Der Fuchs setzt sie gern gut sichtbar ab, zum Beispiel auf Steinen, Grasbüscheln oder in der Wegmitte. So markiert er sein Revier.",
              "Marderlosung ist dünner und oft gedreht, meist dunkel und mit Haaren, Beerenkernen oder Insektenresten. Fundorte sind Wege, Baumstümpfe und im Dorf Dachböden oder Garagen. "
              "Welcher Marder es war, lässt sich an der Losung kaum sagen, mehr dazu bei [[spuren/marderspuren/|Marderspuren]].",
              "Der [[arten/dachs/|Dachs]] hat eigene Toiletten: kleine, flache Gruben, die er selbst gräbt. Sie liegen in der Nähe des Baus und am Rand des Reviers. "
              "Die Losung darin ist weich bis breiig und enthält oft Käferpanzer, Fruchtkerne oder Getreidereste."]),
            ("Weitere Hinweise",
             [["<b>Wildschwein:</b> Je nach Nahrung wurstförmig bis fladenartig und groß, mit Pflanzenresten und Eichelschalen. Dazu passen Wühlstellen und Suhlen ([[spuren/wildschweinspuren/|Wildschweinspuren]]).",
               "<b>Igel:</b> kleine, dunkle, oft glänzende Würstchen mit glitzernden Resten von Käferpanzern.",
               "<b>Waschbär:</b> Er nutzt feste Plätze, etwa umgestürzte Stämme, Baumstümpfe oder Dächer. Die Losung ähnelt der vom Hund und enthält oft Kerne und Fruchtreste ([[spuren/waschbaerkot-oder-marderkot/|Waschbärkot oder Marderkot]]).",
               "<b>Wolf:</b> dick, oft voller Haare und Knochensplitter, an Wegen und Kreuzungen abgesetzt. Von Hundekot lässt sie sich nach dem Aussehen allein nicht sicher trennen."]]),
            ("Nicht anfassen und Hände waschen",
             ["Fass Losung nicht mit bloßen Händen an. Im Kot von Fuchs, Hund und Katze können Eier des Fuchsbandwurms stecken. Er ist selten, wird aber gefährlich, wenn die Eier in den Mund gelangen. "
              "Schau dir die Losung an und nimm bei Bedarf einen Stock. Wasch dir nach dem Ausflug die Hände und wasche Beeren aus Bodennähe vor dem Essen gründlich. "
              "Lass die Losung liegen: Für die Tiere ist sie eine Markierung."]),
        ],
        faq=[
            ("Was bedeutet Losung?",
             "Losung ist das Jägerwort für den Kot von Wildtieren. Bei Hase und Kaninchen spricht man auch von Kötteln, bei Rehen und Hirschen von Pillen."),
            ("Wie sieht Fuchslosung aus?",
             "Wurstförmig, oft acht bis zehn Zentimeter lang, an einem Ende spitz ausgezogen und gedreht. Sie enthält häufig Haare, Federn, Kerne und Insektenreste. Frisch ist sie dunkel, später wird sie hell und bröckelig."),
            ("Wie erkenne ich Dachslosung?",
             "Typisch sind die Dachslatrinen: kleine Gruben, die er selbst gräbt und mit Losung füllt. Du findest sie in der Nähe des Baus. Die Losung ist weich, oft breiig und enthält Käferpanzer und Fruchtkerne."),
            ("Wie unterscheide ich Hasen- und Kaninchenköttel?",
             "Hasenköttel sind größer, abgeflacht und faserig. Kaninchenköttel sind kleiner und runder. Kaninchen setzen sie außerdem häufig als Haufen an immer demselben Platz ab."),
            ("Wie erkenne ich Rehlosung?",
             "An kleinen, dunklen, ovalen Kügelchen von etwa einem Zentimeter, die meist als Häufchen liegen. Sie ist bei Rehen deutlich kleiner als bei Rothirschen."),
            ("Ist Wildtierkot gefährlich?",
             "Er kann Krankheitserreger enthalten, zum Beispiel die Eier des Fuchsbandwurms. Fass Losung deshalb nicht mit bloßen Händen an und wasch dir nach dem Aufenthalt im Wald die Hände."),
        ],
        more=[("Dachs", "arten/dachs/"), ("Rotfuchs", "arten/rotfuchs/"), ("Reh", "arten/reh/"), ("Waschbärkot oder Marderkot?", "spuren/waschbaerkot-oder-marderkot/"), ("Marderspuren", "spuren/marderspuren/")] + HUB_LINKS,
        gear=("Für die Spurensuche", ("handschuhe", "buch-lebensgross", "lupe", "notizbuch")),
    ),

    dict(
        slug="tierspuren-im-schnee",
        title="Tierspuren im Schnee erkennen: Wer lief hier?",
        desc="Tierspuren im Schnee erkennen: Fuchs, Reh, Hase, Marder und Wildschwein an Trittsiegel und Gangart bestimmen. Mit Tipps für Neuschnee und Winterruhe.",
        h1="Tierspuren im Schnee erkennen",
        crumb="Tierspuren im Schnee",
        updated="2026-12-09",
        intro=("Nach einer Schneenacht erzählt der Waldweg, wer unterwegs war. Im Schnee bleiben Abdrücke besonders klar stehen, und du siehst auch, wie sich das Tier bewegt hat. "
               "So findest du heraus, welche Spur das ist."),
        groups=[("Fünf Spuren im Schnee", ["rotfuchs", "feldhase", "reh", "wildschwein", "steinmarder"])],
        text=[
            ("Welche Spur ist das? Die Gangart verrät es",
             [["<b>Schnurgerade Perlenkette:</b> Fuchs. Er schnürt und setzt die Hinterpfote in den Abdruck der Vorderpfote.",
               "<b>Paare von Abdrücken:</b> Marder. Er springt, die Abdrücke liegen in Zweier- oder Dreiergruppen.",
               "<b>Zwei Schalen:</b> Reh, Hirsch oder Wildschwein. Auf der Flucht spreizen sich die Schalen und die Afterklauen drücken sich mit ab.",
               "<b>Große Hinterpfoten vor den kleinen Vorderpfoten:</b> Feldhase und Eichhörnchen.",
               "<b>Zickzack mit Krallen:</b> meist ein Hund."]]),
            ("Fuchs oder Marder?",
             ["Beide laufen nachts durch Gärten und Waldränder. Der Fuchsabdruck ist mit etwa fünf Zentimetern deutlich größer als der des Steinmarders mit etwa dreieinhalb. "
              "Mehr dazu im Vergleich [[unterscheiden/rotfuchs-oder-steinmarder/|Fuchs oder Marder]] und auf der Seite [[spuren/marderspuren/|Marderspuren]]."]),
            ("Wann ist der beste Zeitpunkt?",
             ["Früh am Morgen nach Neuschnee. Dann sind die Abdrücke der Nacht noch frisch und die Kanten scharf. Je länger die Sonne darauf scheint, desto schneller verlaufen sie."]),
            ("Spuren festhalten",
             ["Lege ein Lineal oder einen Schlüssel neben das Trittsiegel und fotografiere es von oben. Streiflicht macht Zehen und Krallen deutlicher. Notiere Ort und Datum. "
              "Eine Anleitung für Einsteiger steht auf der Seite [[spuren/faehrten-lesen/|Fährten lesen]]."]),
            ("Dem Tier Ruhe lassen",
             ["Im Winter müssen Wildtiere Energie sparen. Bleib auf den Wegen, folge einer Fährte nicht bis zum Tier und nimm Hunde an die Leine. "
              "Auch Felder meidest du, denn dort liegt der Feldhase in einer flachen Mulde."]),
        ],
        faq=[
            ("Wie erkenne ich Fuchsspuren im Schnee?",
             "An einer fast geraden Linie ovaler Abdrücke mit vier Zehen und Krallen. Der Fuchs schnürt: Die Hinterpfote tritt in den Abdruck der Vorderpfote, die Spur sieht aus wie eine Perlenkette."),
            ("Wie sehen Rehspuren im Schnee aus?",
             "Als Reihe zweigeteilter, spitzer Abdrücke, die Schalen. Beim schnellen Laufen spreizen sie sich und die Afterklauen sind mit zu sehen."),
            ("Woran erkenne ich Marderspuren im Schnee?",
             "Marder springen. Ihre Abdrücke liegen paarweise oder in Dreiergruppen, dazwischen sind deutliche Lücken."),
            ("Woran erkenne ich Hasenspuren im Schnee?",
             "Der Hase setzt die langen Hinterpfoten beim Sprung vor die Vorderpfoten. Die großen Abdrücke liegen deshalb vor den kleinen."),
            ("Wann ist der beste Zeitpunkt für Spuren im Schnee?",
             "Früh am Morgen nach einer Schneenacht. Dann sind die Abdrücke frisch und scharf."),
        ],
        more=[("Fährten lesen", "spuren/faehrten-lesen/"), ("Marderspuren", "spuren/marderspuren/"), ("Reh- und Hirschspuren", "spuren/reh-und-hirschspuren/"),
              ("Wildschweinspuren", "spuren/wildschweinspuren/"), ("Fuchs oder Marder?", "unterscheiden/rotfuchs-oder-steinmarder/"), ("Waldtiere im Januar", "waldjahr/januar/"), ("Winterschlaf, Winterruhe, Winterstarre", "waldjahr/winterschlaf-winterruhe-winterstarre/"), ("Alle Tierspuren", "spuren/")],
        gear=("Für die Spurensuche", ("buch-lebensgross", "messschieber", "gips", "wildkamera")),
        sources=[("ANL Bayern: Tierspuren in Schnee und Matsch", "https://www.anl.bayern.de/projekte/tierelive/doc/14_tierspuren_a1.pdf"),
                 ("waldwissen.net: Die Kunst des Fährtenlesens", "https://www.waldwissen.net/de/lebensraum-wald/tiere-im-wald/die-kunst-des-faehrtenlesens"),
                 ("leinetal24: So helfen Sie Wildtieren im Winter", "https://www.leinetal24.de/leben/so-helfen-sie-wildtieren-im-winter-zr-94031376.html")],
    ),
    dict(
        slug="fuchsranz",
        area="waldjahr",
        title="Fuchsranz: Warum Füchse im Winter schreien",
        desc="Fuchsranz im Januar: Was das Bellen und Schreien in der Nacht bedeutet, wann die Ranzzeit ist und wie du Füchse im Winter beobachtest, ohne zu stören.",
        h1="Fuchsranz: Was ist das nächtliche Schreien im Winter?",
        crumb="Fuchsranz",
        updated="2026-12-09",
        intro=("Hörst du im Januar nachts ein heiseres Bellen oder einen schrillen Schrei, ist das meist ein Fuchs. "
               "Es ist die Ranzzeit, die Paarungszeit der Füchse. Das Schreien klingt unheimlich, ist aber normal."),
        groups=[],
        text=[
            ("Wann ist Ranzzeit?",
             ["Die Paarungszeit des Rotfuchses liegt im Winter. Sie wird durch heiseres Bellen von Anfang Januar bis Mitte Februar angekündigt, die Hauptranz findet im Januar und Februar statt. "
              "Der Fuchs ist dann auch tagsüber häufiger zu sehen als sonst."]),
            ("Was bedeuten die Laute?",
             ["Füchse sind meist Einzelgänger. In der Ranzzeit rufen sie sich mit einem heiseren, weithin hörbaren Bellen. "
              "Der schrille Schrei, den du nachts hörst, stammt meist von der Fähe, dem Weibchen, die damit Rüden anlockt. "
              "Die Fähe ist nur wenige Tage empfängnisbereit, deshalb bleibt der Rüde in ihrer Nähe."]),
            ("Und danach?",
             ["Nach einer Tragzeit von etwa 50 bis 52 Tagen bringt die Fähe im Frühjahr meist drei bis fünf Welpen zur Welt, bei gutem Nahrungsangebot auch mehr. "
              "Die Geburt erfolgt meist im April."]),
            ("Fuchs im Dorf: Was tun?",
             ["Füchse in der Ranzzeit sind nicht gefährlich, sondern beschäftigt. Bleib ruhig, geh langsam weiter und füttere sie nicht. Hunde gehören an die Leine. "
              "Im Winter verrät dir außerdem eine Perlenkette im Schnee, wo ein Fuchs gelaufen ist, mehr dazu bei [[spuren/tierspuren-im-schnee/|Tierspuren im Schnee]]."]),
        ],
        faq=[
            ("Wann ist die Fuchsranz?",
             "Die Ranzzeit beginnt Anfang Januar und dauert bis Mitte Februar. Die Hauptranz liegt im Januar und Februar."),
            ("Warum schreien Füchse im Winter?",
             "In der Paarungszeit rufen sie sich mit heiserem Bellen und schrillen Schreien, um Partner zu finden. Den Schrei stößt meist die Fähe aus."),
            ("Ist das Schreien eines Fuchses gefährlich?",
             "Nein. Das Schreien gehört zur Paarungszeit. Du solltest dem Tier trotzdem nicht zu nahe kommen und es nicht füttern."),
            ("Wie lange ist die Fähe trächtig?",
             "Etwa 50 bis 52 Tage. Danach bringt sie meist drei bis fünf Welpen zur Welt, meist im April."),
            ("Wie unterscheide ich Fuchs und Marder in der Nacht?",
             "Das Fuchsbellen und die Schreie hörst du im Januar und Februar. Ein Poltern auf dem Dachboden stammt dagegen meist vom Steinmarder. Mehr im Vergleich Fuchs oder Marder."),
        ],
        more=[("Rotfuchs", "arten/rotfuchs/"), ("Fuchs oder Marder?", "unterscheiden/rotfuchs-oder-steinmarder/"), ("Rotfuchs oder Haushund?", "unterscheiden/rotfuchs-oder-hund/"),
              ("Tierspuren im Schnee", "spuren/tierspuren-im-schnee/"), ("Waldtiere im Januar", "waldjahr/januar/"), ("Wildschweine im Winter", "waldjahr/wildschweine-im-winter/"),
              ("Winterschlaf, Winterruhe, Winterstarre", "waldjahr/winterschlaf-winterruhe-winterstarre/")],
        gear=("Für Beobachtungen im Winter", ("fernglas", "wildkamera", "lampe", "buch-lebensgross")),
        sources=[("Berlin.de: Der Fuchs", "https://www.berlin.de/sen/uvk/natur-und-gruen/jagd-und-wildtiere/wildtiere-im-stadtgebiet/fuchs/"),
                 ("t-online: Das steckt hinter dem Schreien der Füchse", "https://www.t-online.de/leben/alltagswissen/id_100107474/fuechse-darum-schreien-die-tiere-im-januar.html"),
                 ("Spektrum: Eulbergs tönende Tierwelt, der Rotfuchs", "https://www.spektrum.de/kolumne/eulbergs-toenende-tierwelt-der-rotfuchs/2245693"),
                 ("Freie Hansestadt Bremen: Jagdstrecke Fuchs", "https://umwelt.bremen.de/sixcms/media.php/13/Jagdstrecke_HB_Fuchs.pdf")],
    ),
    dict(
        slug="wildschweine-im-winter",
        area="waldjahr",
        title="Machen Wildschweine Winterschlaf? Nein, sie kuscheln",
        desc="Wildschweine halten keinen Winterschlaf: Bei Frost rückt die Rotte im Unterholz zusammen. Was sie dann fressen und wie ihre Spuren im Schnee aussehen.",
        h1="Wildschweine im Winter",
        crumb="Wildschweine im Winter",
        updated="2026-12-19",
        intro=("Wildschweine halten keinen Winterschlaf. Sie sind auch bei Frost und Schnee unterwegs, suchen Futter und ziehen in dieser Zeit oft Aufmerksamkeit auf sich. "
               "Hier erfährst du, wie sie durch die kalte Jahreszeit kommen und woran du sie erkennst."),
        groups=[("So sieht das Trittsiegel aus", ["wildschwein"])],
        text=[
            ("Aktiv im Winter",
             ["Wildschweine, Füchse, Rehe und Rothirsche sind auch im Winter aktiv. Die Wildschweine schützt eine dichte Unterwolle vor Nässe und Kälte. "
              "Wird es sehr eisig, kuscheln sich die Tiere einer Rotte im Unterholz aneinander und wärmen sich gegenseitig."]),
            ("Was sie jetzt fressen",
             ["Im Herbst zieht es die Rotten in den Wald, wo es Eicheln und Bucheckern gibt, die Idealnahrung des Wildschweins. In Mastjahren, wenn die Bäume üppig Früchte tragen, kommen fast alle Tiere gut durch den Winter. "
              "Auf der Suche nach Nahrung wühlen sie den Boden um, mehr dazu bei [[spuren/wildschweinspuren/|Wildschweinspuren]]."]),
            ("Paarungszeit im Winter",
             ["Für gewöhnlich paaren sich Wildschweine im Winter, die Paarungszeit beginnt im November und endet im Januar. "
              "Die Keiler, die sonst allein leben, kehren dann zur Rotte zurück. Frischlinge können heute das ganze Jahr über zur Welt kommen."]),
            ("Spuren im Schnee",
             ["Im Schnee fallen Wildschweine durch tiefe Abdrücke mit zwei breiten Schalen und deutlichen Afterklauen auf. Wie du sie von Reh und Hirsch trennst, "
              "steht bei [[spuren/tierspuren-im-schnee/|Tierspuren im Schnee]] und [[spuren/reh-und-hirschspuren/|Reh- und Hirschspuren]]."]),
            ("Abstand halten",
             ["Beobachte Wildschweine nur aus der Ferne, füttere sie nie und nimm Hunde an die Leine. Besonders Bachen mit Frischlingen reagieren auf Störungen. "
              "Bleib im Winter auf den Wegen, damit die Tiere Energie sparen können.",
              "[[https://vogelkompass.de/aktuell/silvester-voegel-feuerwerk/|Wie sich Silvesterfeuerwerk auf Vögel auswirkt]], erklärt der Vogelkompass."]),
        ],
        faq=[
            ("Halten Wildschweine Winterschlaf?",
             "Nein. Wildschweine sind auch im Winter aktiv. Eine dichte Unterwolle schützt sie vor Kälte."),
            ("Wie kommen Wildschweine durch den Winter?",
             "Mit dichter Unterwolle und im Rudel: Bei Eis und Frost kuscheln sich die Tiere der Rotte im Unterholz aneinander. Im Wald finden sie Eicheln und Bucheckern."),
            ("Wann ist die Paarungszeit der Wildschweine?",
             "Meist von November bis Januar."),
            ("Was fressen Wildschweine im Winter?",
             "Vor allem Eicheln und Bucheckern, dazu Wurzeln, Larven und andere Nahrung, die sie beim Wühlen im Boden finden."),
            ("Soll ich Wildschweine im Winter füttern?",
             "Nein. Beobachte Wildschweine lieber aus der Ferne und lass sie in Ruhe."),
        ],
        more=[("Wildschwein", "arten/wildschwein/"), ("Wildschweinspuren", "spuren/wildschweinspuren/"), ("Wildschweine in der Nähe?", "spuren/wildschweine-in-der-naehe/"), ("Tierspuren im Schnee", "spuren/tierspuren-im-schnee/"),
              ("Fuchsranz", "waldjahr/fuchsranz/"), ("Winterschlaf, Winterruhe, Winterstarre", "waldjahr/winterschlaf-winterruhe-winterstarre/"),
              ("Waldtiere im Dezember", "waldjahr/dezember/"), ("Waldtiere im Januar", "waldjahr/januar/")],
        gear=("Für Beobachtungen im Winter", ("fernglas", "wildkamera", "waermebild", "buch-lebensgross")),
        sources=[("NABU: Wildschwein", "https://www.nabu.de/tiere-und-pflanzen/saeugetiere/sonstige-saeugetiere/28522.html"),
                 ("leinetal24: So helfen Sie Wildtieren im Winter", "https://www.leinetal24.de/leben/so-helfen-sie-wildtieren-im-winter-zr-94031376.html"),
                 ("waldwissen.net: Wildschweinproblem", "https://www.waldwissen.net/de/lebensraum-wald/wald-und-wild/wildtiermanagement/wildschweinproblem"),
                 ("Wohllebens Waldakademie: Tiere im Winter", "https://www.wohllebens-waldakademie.de/en/blogs/wald-blog/tiere-im-winter-kalte-fuesse-und-liebesspiele")],
    ),
    dict(
        slug="fransenfledermaus-tier-des-jahres-2027",
        area="waldjahr",
        place="ratgeber",
        title="Tier des Jahres 2027: die Fransenfledermaus",
        desc="Die Fransenfledermaus ist Tier des Jahres 2027: Woher ihr Name kommt, wie sie mit der Flughaut Spinnen erbeutet und was ihr in Wäldern fehlt.",
        h1="Fransenfledermaus: Tier des Jahres 2027",
        crumb="Tier des Jahres 2027",
        updated="2026-12-26",
        intro=("Die Deutsche Wildtier Stiftung hat die Fransenfledermaus zum Tier des Jahres 2027 gekürt. Sie jagt mit ihrer Schwanzflughaut wie mit einem Kescher "
               "und ist eine der heimischen Fledermausarten, die kaum jemand kennt. Hier steht, was die Stiftung über sie schreibt."),
        groups=[],
        text=[
            ("Die Wahl",
             ["Die Deutsche Wildtier Stiftung aus Hamburg gab die Fransenfledermaus (Myotis nattereri) am 18. November 2026 als Tier des Jahres 2027 bekannt. "
              "Zur Wahl standen außerdem der Waldiltis und die Zwergmaus, alle drei sind nachtaktiv. Die Stiftung führt die Wahl seit 2017 durch.",
              "Mit der Wahl will die Stiftung auf eine unterschätzte und wenig bekannte Art aufmerksam machen."]),
            ("Woher kommt der Name?",
             ["Am Rand der Schwanzflughaut sitzen kammartige, nach innen gebogene Borsten. Sie sehen aus wie Fransen und geben der Art ihren Namen."]),
            ("Jagen mit der Flughaut",
             ["Die Fransenfledermaus nutzt die Schwanzflughaut wie einen Kescher. Damit streift sie Spinnen, Asseln und Käfer von Blättern, Ästen oder Wänden ab. "
              "Im Rüttelflug kann sie Beute auch von Pflanzen oder vom Boden aufsammeln und fängt außerdem Fliegen, besonders in Ställen. "
              "Gefunden wird die Beute mit Echoortung, also mit Ultraschall, der Fledermäusen auch in völliger Dunkelheit den Weg zeigt.",
              "Ähnlich geht das [[arten/braunes-langohr/|Braune Langohr]] vor: Es sammelt Spinnen und Käfer ebenfalls direkt von Blättern ab."]),
            ("Größe und Verbreitung",
             ["Die Kopf-Rumpf-Länge beträgt 43 bis 48 Millimeter, die Art zählt damit zu den mittelgroßen Fledermäusen. "
              "Sie ist fast in ganz Deutschland zu finden, vor allem in strukturreichen Wäldern, an Gewässern sowie in Parks und auf Streuobstwiesen. "
              "Deutschland hat insgesamt 25 heimische Fledermausarten."]),
            ("Quartiere im Sommer und im Winter",
             ["Tagsüber schläft die Fransenfledermaus im Sommer in Baumhöhlen und Baumspalten, in Gebäuden oder in Fledermauskästen. "
              "Im Frühsommer bilden die Weibchen Wochenstuben, die Jungen sind nach etwa vier Wochen flugfähig. "
              "Ab Oktober hält die Art Winterschlaf in frostfreien Höhlen, Felsspalten und Kellern."]),
            ("Nicht gefährdet, aber nicht sorgenfrei",
             ["Auf der Roten Liste der Säugetiere Deutschlands gilt die Fransenfledermaus als nicht gefährdet. Die Stiftung weist trotzdem darauf hin, dass ihre Lebensgrundlagen bedroht sind. "
              "Pestizide treffen Spinnentiere und Insekten, ihre Hauptnahrung. Dazu kommen Versiegelung, zerschnittene Landschaften und Windräder im Wald. "
              "In Wäldern fehlen außerdem zunehmend Totholz und alte Bäume, die ihr als Unterschlupf dienen, und moderne Gebäude bieten weniger geeignete Quartiere."]),
            ("Was du tun kannst",
             ["Tote und alte Bäume, in denen Spechte Höhlen zimmern, bieten Fledermäusen Verstecke. Nach dem Bayerischen Landesamt für Umwelt sollen sie stehen bleiben, damit neue Höhlen entstehen können. "
              "Das gilt dort, wo es sicher ist: Wo ein Baum eine Gefahr darstellt, kann nach dem Landesamt oft ein Teil des Stamms erhalten bleiben. "
              "Ein Fledermauskasten kann im Garten zusätzlichen Platz zum Schlafen bieten, die Stiftung nennt Kästen als mögliches Sommerquartier der Art. Nach dem Landesamt sind sie aber auf Dauer kein Ersatz für natürliche Quartiere. "
              "Im Winter sparen Fledermäuse Energie, und jedes Aufwachen kostet sie viel davon. Störe sie deshalb nicht in ihren Winterquartieren; waldwissen.net schreibt, dass Störungen für die Tiere lebensbedrohlich sein können. "
              "Schau sie dir lieber bei einer Abendexkursion eines Naturschutzverbands an.",
              "Liegt im Winter eine Fledermaus im Haus? Die ersten Schritte stehen im Gartentierkompass: [[https://gartentierkompass.de/ratgeber/fledermaus-im-winter-gefunden/|Fledermaus im Haus gefunden]]"]),
        ],
        faq=[
            ("Warum heißt die Fransenfledermaus so?",
             "Am Rand ihrer Schwanzflughaut sitzen kammartige, nach innen gebogene Borsten, die wie Fransen aussehen."),
            ("Wie jagt die Fransenfledermaus?",
             "Sie nutzt die Schwanzflughaut wie einen Kescher und streift Spinnen, Asseln und Käfer von Blättern, Ästen oder Wänden ab. Im Rüttelflug sammelt sie Beute auch von Pflanzen oder vom Boden."),
            ("Ist die Fransenfledermaus gefährdet?",
             "Auf der Roten Liste der Säugetiere Deutschlands gilt sie als nicht gefährdet. Ihre Lebensgrundlagen sind laut Deutscher Wildtier Stiftung trotzdem bedroht, etwa durch fehlendes Totholz und alte Bäume."),
            ("Wie groß ist die Fransenfledermaus?",
             "Die Kopf-Rumpf-Länge beträgt 43 bis 48 Millimeter. Damit gehört sie zu den mittelgroßen Fledermausarten."),
            ("Wo schläft die Fransenfledermaus im Winter?",
             "Ab Oktober hält sie Winterschlaf in frostfreien Höhlen, Felsspalten und Kellern."),
        ],
        more=[("Braunes Langohr", "arten/braunes-langohr/"), ("Waldtiere im Dezember", "waldjahr/dezember/"), ("Fuchsranz", "waldjahr/fuchsranz/"),
              ("Wildschweine im Winter", "waldjahr/wildschweine-im-winter/"), ("Winterschlaf, Winterruhe, Winterstarre", "waldjahr/winterschlaf-winterruhe-winterstarre/"), ("Alle Arten", "arten/")],
        gear=("Für Fledermausfreunde", ("fledermauskasten", "detektor")),
        sources=[("Deutsche Wildtier Stiftung: Die Fransenfledermaus ist Tier des Jahres 2027", "https://www.deutschewildtierstiftung.de/aktuelles/artikel/die-fransenfledermaus-ist-tier-des-jahres-2027"),
                 ("Deutsche Wildtier Stiftung: Pressemitteilung zur Wahl zum Tier des Jahres 2027 (PDF)", "https://www.deutschewildtierstiftung.de/media/pages/presse/8791d1dd7c-1787290433/260811_pm_wahl-tier-des-jahres-2027.pdf"),
                 ("ZDFheute: Fransenfledermaus ist Tier des Jahres", "https://www.zdfheute.de/panorama/fledermaus-tier-des-jahres-100.html"),
                 ("Volksstimme: Die Fransenfledermaus ist Tier des Jahres 2027", "https://www.volksstimme.de/panorama/die-fransenfledermaus-ist-tier-des-jahres-2027-4358390"),
                 ("Bayerisches Landesamt für Umwelt: Fledermausschutz im Wald", "https://www.lfu.bayern.de/natur/fledermausschutz/doc/fledermausschutz_wald.pdf"),
                 ("waldwissen.net: Fledermäuse im Winter, was sie tun und warum Ruhe überlebenswichtig ist", "https://www.waldwissen.net/de/lebensraum-wald/tiere-im-wald/saeugetiere/fledermaeuse-im-winter-was-sie-tun-und-warum-ruhe-ueberlebenswichtig-ist")],
    ),
    dict(
        slug="winterschlaf-winterruhe-winterstarre",
        area="waldjahr",
        title="Winterschlaf, Winterruhe, Winterstarre: Unterschied",
        desc="Winterschlaf, Winterruhe oder Winterstarre? Der Unterschied einfach erklärt, mit Tabelle: was Igel, Eichhörnchen, Dachs, Frosch und Fuchs im Winter machen.",
        h1="Winterschlaf, Winterruhe, Winterstarre: Welches Waldtier macht was?",
        crumb="Winterschlaf, Winterruhe, Winterstarre",
        updated="2026-12-26",
        intro=("Der Igel hält Winterschlaf, das Eichhörnchen Winterruhe und der Frosch fällt in Winterstarre. Der Unterschied liegt vor allem in der Körpertemperatur "
               "und darin, ob ein Tier zwischendurch aufwacht. Andere Waldtiere wie Fuchs und Reh bleiben den ganzen Winter aktiv."),
        groups=[],
        table=("Der Unterschied auf einen Blick", "Winterschlaf, Winterruhe, Winterstarre und aktive Tiere im Vergleich: Körpertemperatur, Aufwachen, Nahrung, Beispiele",
               ["Strategie", "Temperatur", "Aufwachen", "Nahrung", "Beispiele"],
               [["Winterschlaf", "sinkt stark, beim Igel auf 1 bis 8 °C", "kurze Wachphasen, dazwischen Tage bis Wochen Schlaf", "Fettreserven", "Igel, Siebenschläfer, Haselmaus, Fledermäuse"],
                ["Winterruhe", "bleibt weitgehend normal", "häufig", "Fettreserven und Futter in den Wachphasen", "Eichhörnchen, Dachs, Waschbär"],
                ["Winterstarre", "folgt der Umgebung", "erst, wenn es wärmer wird", "keine", "Frösche, Eidechsen, viele Insekten"],
                ["Aktiv", "bleibt normal", "kein Winterquartier", "tägliche Suche", "Rotfuchs, Wolf, Reh, Wildschwein"]]),
        text=[
            ("Winterschlaf: Igel, Bilche und Fledermäuse",
             ["Winterschläfer fahren ihren Körper weit herunter. Beim [[arten/igel/|Igel]] fällt die Körpertemperatur laut NABU von 36 Grad auf ein bis acht Grad. "
              "Sein Herz schlägt dann noch etwa fünfmal statt 200-mal pro Minute, und er atmet nur ein- bis zweimal.",
              "Auch der [[arten/siebenschlaefer/|Siebenschläfer]] und die [[arten/haselmaus/|Haselmaus]] halten Winterschlaf. "
              "Der Siebenschläfer verschwindet schon im September und kommt erst im Mai oder Juni wieder hervor.",
              "Fledermäuse wie das [[arten/braunes-langohr/|Braune Langohr]] und die [[waldjahr/fransenfledermaus-tier-des-jahres-2027/|Fransenfledermaus]] ziehen sich in Höhlen, Stollen und Keller zurück. "
              "Zwischen zwei Atemzügen können bei Fledermäusen 60 bis 90 Minuten liegen.",
              "Durchgehend ist der Winterschlaf nicht: Lange Schlafphasen wechseln sich mit kurzen Wachphasen ab."]),
            ("Winterruhe: Eichhörnchen, Dachs und Waschbär",
             ["In der Winterruhe schlafen die Tiere viel, ihre Körpertemperatur senken sie aber nicht wie Winterschläfer ab. Sie sind häufig wach und wechseln die Schlafposition.",
              "Das [[arten/eichhoernchen/|Eichhörnchen]] bleibt an kalten, grauen Tagen im Kobel. Scheint die Sonne, holt es sich Nüsse und Samen aus seinen Verstecken. "
              "Der [[arten/dachs/|Dachs]] bleibt bei Frost oft wochenlang im Bau, wacht aber zwischendurch auf. Auch der [[arten/waschbaer/|Waschbär]] hält Winterruhe."]),
            ("Winterstarre: Frösche, Eidechsen und Insekten",
             ["Wechselwarme Tiere können ihre Körpertemperatur nicht selbst halten. Wird es kalt, kühlen sie mit der Umgebung aus und werden starr. Aus eigener Kraft wachen sie nicht auf, erst Wärme macht sie wieder beweglich.",
              "Wichtig ist deshalb ein frostfreies Versteck. Die [[arten/erdkroete/|Erdkröte]] verkriecht sich in Laubhaufen, zwischen Baumwurzeln oder in feuchten Erdlöchern, "
              "die [[arten/zauneidechse/|Zauneidechse]] in Holzhaufen, Baumstümpfen und Gesteinsspalten. "
              "Beim [[arten/grasfrosch/|Grasfrosch]] ist die Starre weniger streng: Überwintert er im Gewässer, kann er sich dort auch im Winter bewegen.",
              "Die meisten Insekten verbringen den Winter als Ei, Larve oder Puppe. Mehr dazu im Gartentierkompass: [[https://gartentierkompass.de/ratgeber/insekten-ueberwintern/|Wo überwintern Insekten im Garten?]]"]),
            ("Diese Waldtiere bleiben aktiv",
             ["[[arten/rotfuchs/|Rotfuchs]], [[arten/wolf/|Wolf]] und [[arten/wildkatze/|Wildkatze]] gehen auch bei Schnee auf die Jagd. Beim Fuchs ist im Januar und Februar sogar Paarungszeit, "
              "mehr dazu bei der [[waldjahr/fuchsranz/|Fuchsranz]].",
              "[[arten/reh/|Reh]] und [[arten/rothirsch/|Rothirsch]] tragen ein dickeres Fell und vermeiden unnötige Anstrengung. "
              "[[arten/wildschwein/|Wildschweine]] schützt eine dichte Unterwolle, siehe [[waldjahr/wildschweine-im-winter/|Wildschweine im Winter]]. "
              "Wer gerade unterwegs ist, zeigt dir die Seite [[waldjahr/januar/|Waldtiere im Januar]]."]),
            ("Nicht stören",
             ["Jedes ungeplante Aufwachen kostet einen Winterschläfer viel Energie, und seine Fettreserven müssen bis zum Frühjahr reichen. "
              "Betritt im Winter keine Höhlen und Stollen, in denen Fledermäuse schlafen, und lass Laub- und Reisighaufen liegen. "
              "Bleib im Wald auf den Wegen und nimm Hunde an die Leine, denn auch Reh und Hirsch müssen jetzt Kraft sparen.",
              "Du hast im Winter einen Igel gefunden? Wann er Hilfe braucht und wann nicht, steht im Gartentierkompass: [[https://gartentierkompass.de/ratgeber/igel-im-winter/|Igel im Winter]]"]),
            ("Ein Winterquartier im Garten",
             ["Am besten hilfst du mit einer ruhigen Ecke, in der Laub, Reisig und Totholz liegen bleiben. Das kostet nichts und nützt Igeln, Kröten und Insekten zugleich. "
              "Wo dafür der Platz fehlt, kann ein Igelhaus unter einer Hecke das Versteck ersetzen. Stell es schon im Herbst auf und schau im Winter nicht hinein."]),
        ],
        ad=("Ein Beispiel mit Boden und verwinkeltem Eingang:", "igelhaus", "Igelhaus XL bei Amazon"),
        faq=[
            ("Was ist der Unterschied zwischen Winterschlaf und Winterruhe?",
             "Im Winterschlaf sinken Körpertemperatur, Herzschlag und Atmung stark ab. In der Winterruhe bleibt die Körpertemperatur weitgehend normal, die Tiere sind häufig wach und fressen zwischendurch."),
            ("Hält das Eichhörnchen Winterschlaf?",
             "Nein, es hält Winterruhe. An kalten Tagen bleibt es im Kobel, an sonnigen Tagen sucht es seine versteckten Nüsse und Samen."),
            ("Hält der Dachs Winterschlaf?",
             "Nein, auch der Dachs hält Winterruhe. Bei Frost bleibt er oft wochenlang im Bau, wacht aber zwischendurch auf."),
            ("Welche Waldtiere halten Winterschlaf?",
             "Zum Beispiel Igel, Siebenschläfer, Haselmaus und Fledermäuse."),
            ("Wachen Tiere in Winterstarre von selbst auf?",
             "Nein. Ihr Körper hat die Temperatur der Umgebung. Sie werden erst wieder beweglich, wenn es wärmer wird."),
            ("Hält der Fuchs Winterschlaf?",
             "Nein. Füchse sind den ganzen Winter aktiv und jagen Mäuse. Im Januar und Februar ist ihre Paarungszeit."),
        ],
        more=[("Das Waldjahr", "waldjahr/"), ("Waldtiere im Januar", "waldjahr/januar/"), ("Wildschweine im Winter", "waldjahr/wildschweine-im-winter/"), ("Fuchsranz", "waldjahr/fuchsranz/"),
              ("Tier des Jahres 2027", "waldjahr/fransenfledermaus-tier-des-jahres-2027/"), ("Tierspuren im Schnee", "spuren/tierspuren-im-schnee/")],
        sources=[("NABU: Winterschlaf und Winterruhe", "https://www.nabu.de/tiere-und-pflanzen/saeugetiere/02722.html"),
                 ("NABU: Winterquartiere im Garten", "https://www.nabu.de/aktiv-werden/naturnah-gaertnern/tiere-im-garten/winterquartiere-im-garten"),
                 ("wetter.com: Winterschlaf, Winterruhe oder Winterstarre?", "https://www.wetter.com/magazin/winterschlaf-winterruhe-und-winterstarre-das-sind-die-unterschiede-und-welches-tier-was-haelt_aid_6ae86d0ebfbf2ccceb023493.html"),
                 ("leinetal24: So helfen Sie Wildtieren im Winter", "https://www.leinetal24.de/leben/so-helfen-sie-wildtieren-im-winter-zr-94031376.html"),
                 ("wissen.de: Was machen Amphibien im Winter?", "https://www.wissen.de/was-machen-amphibien-im-winter")],
    ),
]

PAGES += question_pages.PAGES

BY_SLUG = {p["slug"]: p for p in PAGES}
# Artseiten, auf denen ein Verweis zur passenden Spurenseite steht
PAGE_OF_SPECIES = {"baummarder": "marderspuren", "steinmarder": "marderspuren", "wildschwein": "wildschweinspuren", "wolf": "wolfsspuren", "waschbaer": "waschbaerspuren",
                   "reh": "reh-und-hirschspuren", "rothirsch": "reh-und-hirschspuren", "damhirsch": "reh-und-hirschspuren",
                   "dachs": "losung-bestimmen", "rotfuchs": "losung-bestimmen"}


# Spurenseiten nachtaktiver Tiere: zusätzlich Link zur Wildkamera-Beratung
WILDKAMERA_PAGES = {"marderspuren", "wildschweinspuren", "waschbaerspuren", "losung-bestimmen", "wildschweine-im-winter", "fuchsranz"}


# Bereich der Adresse → Übersichtsseite für die Brotkrumen
HUBS = {"spuren": ("Spuren", "spuren/index.html"), "waldjahr": ("Waldjahr", "waldjahr/index.html"), "unterscheiden": ("Doppelgänger", "unterscheiden/index.html")}


def build_page(p, track_item):
    R = "../../"
    area = p.get("area", "spuren")
    sections = "".join(section(h, f'<ul class="trkgrid">{"".join(track_item(R, k) for k in ks)}</ul>') for h, ks in p["groups"])
    if p.get("table"):
        h, caption, cols, rows = p["table"]
        sections += section(h, table(R, cols, rows, caption))
    sections += "".join(section(h, paras(R, content)) for h, content in p["text"])
    if p.get("ad"):   # statt des Empfehlungsbands: ein einzelner Werbelink im Text
        lead, key, label = p["ad"]
        sections = sections.removesuffix("</section> ") + f"<p>{esc(lead)} {text_ad(key, label, p.get("place", "ratgeber"))}</p>{ADNOTE}</section> "
    if p.get("steps"):
        h, steps = p["steps"]
        sections += section(h, '<ol class="steps3">' + "".join(f"<li><b>{esc(a)}</b><span>{esc(b)}</span></li>" for a, b in steps) + "</ol>")
    sections += "".join(section(h, paras(R, content)) for h, content in p.get("text2", []))
    more = p["more"] + ([("Welches Spurenbuch?", "ausruestung/tierspuren-buch/")] if p.get("gear") else [])
    if p["slug"] in WILDKAMERA_PAGES:
        more.append(("Wildkamera", "ausruestung/wildkamera/"))
    sections += faq_section(p["faq"])
    if p.get("sources"):
        sections += sources_section(p["sources"], p["updated"])
    sections += more_section(R, more)
    body = (f'<article class="wrap pairpage trackpage"> <h1>{esc(p["h1"])}</h1> <p class="intro">{rich(p["intro"], R)}</p> {photo_pair(R, p["photos"]) if p.get("photos") else ""}{sections} </article>'
            + (gearband(R, *p["gear"], p.get("place", "spuren")) if p.get("gear") else ""))
    body += ld_script(faq_ld(p["faq"]), safe=True)   # FAQPage als eigenes Skript (je Skript ein Objekt)
    path = f'{area}/{p["slug"]}/index.html'
    write(path, page(path, p["title"], p["desc"], body, active=area, ld=webpage_ld(p, f'{area}/{p["slug"]}/'),
                     crumbs=[HUBS[area], (p["crumb"], "")]))
