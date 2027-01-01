// Läuft auf jeder Seite: Navigation, Schnellsuche, Monatsangaben, Falt-Abschnitte
import "./nav.js";
import "./quicksearch.js";
import { $$, NOW, NOW_NAME, MSLUG, href } from "./util.js";

// Falt-Abschnitte: Am Computer gibt es nichts aufzuklappen: Die Überschrift zieht dort aus der summary in ein einfaches div um,
// sonst melden Screenreader einen Schalter, der nichts tut (WCAG 4.1.2). Auf dem Handy starten Abschnitte mit data-fold zugeklappt.
const mq = matchMedia("(max-width: 760px)");
const folds = $$("details.fold").map((d) => {
  const plain = document.createElement("div");
  plain.className = "foldtitle";
  return { d, summary: d.querySelector("summary"), plain };
});
const syncFolds = () => folds.forEach(({ d, summary, plain }) => {
  if (!mq.matches || d.hasAttribute("data-fold")) d.open = !mq.matches;
  summary.style.display = mq.matches ? "" : "none";
  if (mq.matches) { summary.append(...plain.childNodes); plain.remove(); }
  else { plain.append(...summary.childNodes); summary.after(plain); }
});
syncFolds();
mq.addEventListener("change", syncFolds);

// Seitlich scrollende Bereiche: Chrome holt halb verdeckte Ziele beim Durchtabben nicht ganz ins Bild (WCAG 2.4.11)
document.addEventListener("focusin", (e) => {
  const box = e.target.closest(".nowcards, .hchips, .cal-wrap");
  if (!box || e.target === box || !e.target.matches(":focus-visible")) return;
  const card = e.target.closest(".nowcards li");
  (card || e.target).scrollIntoView({ block: "nearest", inline: card ? "start" : "nearest", behavior: "instant" });
});

// Schatten unter der Navigation beim Scrollen
const nav = document.querySelector(".appnav");
const onScroll = () => nav?.classList.toggle("scrolled", window.scrollY > 4);
addEventListener("scroll", onScroll, { passive: true });
onScroll();

// Aktueller Monat
$$("[data-now-name]").forEach((el) => { el.textContent = NOW_NAME; });
$$("a[data-now-link]").forEach((a) => { a.href = href(`waldjahr/${MSLUG[NOW - 1]}/`); });
$$("[data-month]").forEach((el) => { if (Number(el.dataset.month) === NOW) el.classList.add("now"); });
$$("thead th.now a").forEach((a) => a.setAttribute("aria-current", "date"));

// Kalender auf dem Handy zum aktuellen Monat scrollen
$$(".cal-wrap").forEach((wrap) => {
  const th = wrap.querySelector(`thead th[data-month="${NOW}"]`), n = wrap.querySelector(".n");
  if (th && wrap.scrollWidth > wrap.clientWidth) wrap.scrollLeft = Math.max(0, th.offsetLeft - (n ? n.offsetWidth : 0) - th.offsetWidth * 2);
});
