# -*- coding: utf-8 -*-
"""Fotos, Lizenzangaben und Links, die in einem neuen Fenster öffnen."""
import re

from data import PHOTO_ALT
from .helpers import CREDITS, esc

SIZES_CARD = "(max-width: 760px) 46vw, 320px"


def new_tab(url, text, note="öffnet in neuem Fenster", rel="noopener"):
    """Link in neuem Fenster, mit Hinweis für Screenreader (WCAG 3.2.5)."""
    return f'<a href="{url}" target="_blank" rel="{rel}">{text}<span class="sr-only"> ({note})</span></a>'


def photo_alt(key, name):
    """Alternativtext: Name der Art und was auf dem Foto zu sehen ist (PHOTO_ALT in data.py)."""
    return f"{name}: {PHOTO_ALT[key]}"


def img(R, key, alt="", eager=False, cls="", sizes=SIZES_CARD, high=False):
    lz = "eager" if eager else "lazy"
    fp = ' fetchpriority="high"' if high else ""
    c = f' class="{cls}"' if cls else ""
    # AVIF für Browser, die es können (rund ein Viertel kleiner), sonst WebP; <picture> ist per CSS display:contents
    return (f'<picture><source type="image/avif" srcset="{R}photos/{key}-400.avif 400w, {R}photos/{key}.avif 720w" sizes="{sizes}">'
            f'<img{c} src="{R}photos/{key}.webp" srcset="{R}photos/{key}-400.webp 400w, {R}photos/{key}.webp 720w" sizes="{sizes}" '
            f'alt="{esc(alt)}" width="720" height="576" loading="{lz}"{fp} decoding="async"></picture>')


def lic_url(lic):
    """Link auf den Lizenztext (Creative Commons verlangt ihn bei jeder Nutzung)."""
    m = re.match(r"CC (BY(?:-SA)?) (\d\.\d)(?: (\w\w))?$", lic)
    if m:
        return f"https://creativecommons.org/licenses/{m.group(1).lower()}/{m.group(2)}/" + (f"{m.group(3)}/" if m.group(3) else "")
    if lic == "CC0":
        return "https://creativecommons.org/publicdomain/zero/1.0/deed.de"
    return ""


def lic_link(lic):
    u = lic_url(lic)
    return new_tab(u, esc(lic), "Lizenztext, öffnet in neuem Fenster", "noopener license") if u else esc(lic)


def credit(key):
    """Vollständige Bildangabe mit verlinkter Quelle und Lizenz (Einzelseiten)."""
    a, lic, url = CREDITS[key]
    return (f'Foto: {new_tab(esc(url), esc(a), "Quelle, öffnet in neuem Fenster")}, {lic_link(lic)}, Wikimedia Commons, zugeschnitten')


def cred(key, R="", cls="cred", id_=""):
    """Bildangabe auf Karten: ein gut tippbarer Link zur passenden Zeile im Bildnachweis mit allen verlinkten Lizenzangaben."""
    a, lic, _ = CREDITS[key]
    c = f' class="{cls}"' if cls else ""
    i = f' id="{id_}"' if id_ else ""
    return f'<a{c}{i} href="{R}bildnachweis/index.html#f-{key}">Foto: {esc(a)}, {esc(lic)}<span class="sr-only"> – Lizenzangaben im Bildnachweis</span></a>'


def credit_row(anchor, label, a, lic, url):
    """Tabellenzeile im Bildnachweis."""
    return (f'<tr id="{anchor}"><th scope="row">{esc(label)}</th><td data-label="Urheber">{esc(a)}</td><td data-label="Lizenz">{lic_link(lic)}</td>'
            f'<td data-label="Quelle">{new_tab(esc(url), "Quelle", f"{esc(label)}, öffnet in neuem Fenster")}</td></tr>')
