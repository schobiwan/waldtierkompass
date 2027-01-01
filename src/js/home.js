// Startseite: Suche, Filter und Sortierung
import "./app.js";
import "./nowband.js";
import { $, $$, nums, fold, escapeHtml, debounce, NOW, reduced, setPressed, focusEl, IDX } from "./util.js";
import { distance, prepare, rank } from "./search.js";
import { sisterFor, sisterHint } from "./sisters.js";

const grid = $("grid");
const q = $("q");
const sortSel = $("sort");
const animals = $$("#grid > li.bird").map((li) => ({
  li,
  key: li.dataset.key,
  name: li.dataset.name,
  search: fold(li.dataset.search),
  words: [...new Set(fold(li.dataset.search).split(/[^a-z0-9]+/).filter((w) => w.length > 2))],
  grp: li.dataset.grp,
  act: li.dataset.act.split("|"),
  hab: li.dataset.hab.split("|"),
  size: li.dataset.size,
  mid: Number(li.dataset.mid),
  present: nums(li.dataset.present),
  peak: nums(li.dataset.peak),
}));
const TOTAL = animals.length;
const SETS = ["grp", "act", "hab", "size"];
const LABEL = {
  act: { tag: "tagaktiv", daemmerung: "dämmerungsaktiv", nacht: "nachtaktiv" },
  size: { s: "bis Maus", m: "bis Eichhörnchen", l: "bis Fuchs", xl: "größer als ein Fuchs" },
};

const state = {
  q: "", grp: new Set(), act: new Set(), hab: new Set(), size: new Set(), now: false, sort: "now",
  count() { return SETS.reduce((n, k) => n + this[k].size, 0) + (this.now ? 1 : 0); },
  reset(keepQuery = false) {
    if (!keepQuery) { this.q = ""; q.value = ""; }
    SETS.forEach((k) => this[k].clear());
    this.now = false;
  },
  matches(a) {
    const term = fold(this.q.trim());
    return (!term || fuzzy(a, term))
      && (!this.grp.size || this.grp.has(a.grp))
      && (!this.act.size || a.act.some((x) => this.act.has(x)))
      && (!this.hab.size || a.hab.some((x) => this.hab.has(x)))
      && (!this.size.size || this.size.has(a.size))
      && (!this.now || a.present.includes(NOW));
  },
};

// Tippfehler verzeihen: Levenshtein-Abstand (gemeinsam mit der Schnellsuche), auch gegen den Wortanfang
const tolerance = (t) => (t.length >= 7 ? 2 : t.length >= 3 ? 1 : 0);
function fuzzy(a, term) {
  if (a.search.includes(term)) return true;
  const k = tolerance(term);
  if (!k || term.includes(" ")) return false;
  return a.words.some((w) => distance(term, w) <= k || (w.length > term.length && distance(term, w.slice(0, term.length)) <= k));
}
function suggest(term) {
  let best = null, bd = 99;
  animals.forEach((a) => a.words.forEach((w) => {
    const d = Math.min(distance(term, w), w.length > term.length ? distance(term, w.slice(0, term.length)) + 1 : 99);
    if (d < bd) { bd = d; best = a; }
  }));
  return bd <= tolerance(term) + (term.length >= 5 ? 1 : 0) ? best : null;
}

const byName = (a, b) => a.name.localeCompare(b.name, "de");
const nowRank = (a) => (a.peak.includes(NOW) ? 0 : a.present.includes(NOW) ? 1 : 2);
let lastOrder = "";
// Handy: ohne Suche und Filter nur die ersten Arten zeigen, der Rest kommt per Knopf.
// Der Zustand steht im Verlaufseintrag, damit „Zurück“ von einer Artseite wieder an derselben Stelle landet.
const FIRST = 12;
const phone = matchMedia("(max-width: 760px)");
let expanded = Boolean(history.state?.alle);
const sep = document.createElement("li");
sep.className = "grid-sep";
sep.innerHTML = "<span>Gerade kaum zu sehen</span>";

// Beide Suchfelder (Kopfbereich und Raster) zeigen denselben Text
const hq = $("hq");
function setQuery(v, { sync = true } = {}) {
  state.q = v;
  if (sync) { q.value = v; if (hq) hq.value = v; }
}

// Vorschlag bei leerem Ergebnis ansagen: Die Statuszeile steht immer im Dokument; gleicher Text würde sonst doppelt vorgelesen (WCAG 4.1.3)
const announce = (el, text) => { if (el.textContent !== text) el.textContent = text; };
const say = (text) => announce($("suggest-say"), text);

function render() {
  $$(".hchip").forEach((b) => b.setAttribute("aria-pressed", String(state.grp.size === 1 && state.grp.has(b.dataset.hgrp))));
  const list = animals.filter((a) => state.matches(a));
  if (state.sort === "az") list.sort(byName);
  else if (state.sort === "size") list.sort((a, b) => a.mid - b.mid || byName(a, b));
  else list.sort((a, b) => nowRank(a) - nowRank(b) || byName(a, b));
  // Wörtliche Treffer vor ähnlich geschriebenen („Luchs“ vor „Fuchs“), in jedem Monat
  const words = fold(state.q.trim()), loose = (a) => Number(!a.search.includes(words));
  if (words) list.sort((a, b) => loose(a) - loose(b));
  const full = list.length;
  const collapsed = phone.matches && !expanded && !state.q.trim() && !state.count() && full > FIRST;
  if (collapsed) list.length = FIRST;
  $("gridmore").hidden = !collapsed;
  const order = state.sort + ":" + list.map((a) => a.key).join();
  grid.classList.toggle("calm", order === lastOrder);
  if (order !== lastOrder) {
    animals.forEach((a) => { a.li.hidden = true; });
    sep.remove();
    // Alles in einem Zug einsetzen (ein Layout statt vieler)
    const frag = document.createDocumentFragment();
    list.forEach((a, i) => {
      a.li.hidden = false;
      a.li.style.setProperty("--i", String(Math.min(i, 14)));
      if (state.sort === "now" && i > 0 && nowRank(a) === 2 && nowRank(list[i - 1]) < 2) frag.appendChild(sep);
      frag.appendChild(a.li);
    });
    grid.appendChild(frag);
    // Einblenden neu starten: nur nach Filter oder Sortierung, nicht beim ersten Laden, und mit einem einzigen Layout für alle Karten
    if (lastOrder && !reduced()) {
      list.forEach((a) => { a.li.style.animation = "none"; });
      void grid.offsetWidth;
      list.forEach((a) => { a.li.style.animation = ""; });
    }
  }
  lastOrder = order;
  $("empty").hidden = list.length > 0;
  const sg = $("empty-suggest"), term = fold(state.q.trim());
  const hit = !list.length && term ? suggest(term) : null;
  const sister = !list.length && term ? sisterFor(term) : null;
  sg.hidden = !hit && !sister;
  if (sister) sg.innerHTML = sisterHint(sister);
  else if (hit) sg.innerHTML = `Meintest du <button type="button" class="linkbtn" data-try="${escapeHtml(hit.name)}">${escapeHtml(hit.name)}</button>?`;
  // Kein Tier, aber vielleicht ein Thema („Spuren“, „Brunft“): passende Seite anbieten
  if (!list.length && term && !sister && !hit) pageHint(state.q.trim()).then((p) => {
    if (!p || fold(state.q.trim()) !== term) return;
    sg.innerHTML = `Passende Seite: <a class="linkbtn" href="${p.href}${IDX}">${escapeHtml(p.name)}</a>`;
    sg.hidden = false; say(sg.textContent);
  });
  say(sg.hidden ? "" : sg.textContent);

  const n = state.count();
  const fc = $("fcount");
  fc.hidden = !n;
  fc.innerHTML = `${n}<span class="sr-only"> aktiv</span>`;
  announce($("rcount"), full === TOTAL ? `${TOTAL} Arten` : `${full} von ${TOTAL} Arten`);

  $$(".fchips .chip").forEach((c) => {
    const g = c.dataset.g, v = c.dataset.v;
    setPressed(c, g === "flag" ? state[v] : state[g].has(v));
  });

  const chips = [];
  const chip = (attrs, label) => `<button type="button" ${attrs} aria-label="Filter ${escapeHtml(label)} entfernen">${escapeHtml(label)}</button>`;
  if (state.q.trim()) chips.push(chip('data-rm="q"', `Suche: „${state.q.trim()}“`));
  SETS.forEach((g) => state[g].forEach((v) => chips.push(chip(`data-rm="${g}" data-v="${escapeHtml(v)}"`, LABEL[g]?.[v] || v))));
  if (state.now) chips.push(chip('data-rm="now"', "Jetzt aktiv"));
  if (chips.length > 1) chips.push('<button type="button" class="clear" data-rm="all">Alles zurücksetzen</button>');
  const act = $("active");
  act.innerHTML = chips.join("");
  act.hidden = !chips.length;
}

// Themenseiten aus den Suchdaten (erst laden, wenn die Startseite kein Tier findet)
let pages = null;
async function pageHint(query) {
  try {
    pages ??= (await (await fetch("search.json")).json()).filter((r) => r.length > 5)
      .map(([name, , names, alt, marks, href]) => ({ name, href, e: prepare(names, alt, marks.split("|")) }));
  } catch { return null; }
  return pages.map((p) => ({ ...p, r: rank(p.e, query) })).filter((p) => p.r >= 0).sort((a, b) => a.r - b.r)[0] || null;
}

const typed = debounce((v) => { setQuery(v); render(); }, 120);
q.addEventListener("input", () => { if (hq) hq.value = q.value; typed(q.value); });
// Escape leert die Suche; eine noch ausstehende Eingabe darf sie nicht wiederherstellen
q.addEventListener("keydown", (e) => { if (e.key === "Escape" && q.value) { e.preventDefault(); typed.cancel(); setQuery(""); render(); } });
sortSel.addEventListener("change", () => { state.sort = sortSel.value; render(); });

const panel = $("fpanel"), toggle = $("f-toggle");
const showPanel = (on = panel.hidden) => { panel.hidden = !on; toggle.setAttribute("aria-expanded", String(on)); };
// 2.4.3: Nach dem Öffnen steht der Fokus auf der ersten Filteroption
toggle.addEventListener("click", () => { showPanel(); if (!panel.hidden) panel.querySelector(".chip")?.focus(); });
[panel, toggle].forEach((el) => el.addEventListener("keydown", (e) => { if (e.key === "Escape" && !panel.hidden) { showPanel(false); toggle.focus(); } }));
// Mit vielen gewählten Filtern wird die feste Leiste am Handy hoch: Abstand beim Springen mitführen, damit sie den Fokus
// nicht verdeckt (WCAG 2.4.11). Nimmt sie fast das halbe Fenster ein, rollt sie mit.
const bar = $("arten");
new ResizeObserver(() => {
  const many = panel.hidden && !$("active").hidden, h = many ? bar.offsetHeight : 0;
  bar.classList.toggle("flow", h > innerHeight * 0.45);
  document.documentElement.style.scrollPaddingTop = many && !bar.classList.contains("flow") ? `${h + 76}px` : "";
}).observe(bar);
// Wandert der Tastaturfokus aus der Filterleiste hinaus, schließt das Feld, sonst verdeckt es die Karten (WCAG 2.4.11)
document.addEventListener("focusin", (e) => {
  if (panel.hidden || bar.contains(e.target) || !e.target.matches(":focus-visible")) return;
  showPanel(false); e.target.scrollIntoView({ block: "nearest", behavior: "instant" });
});
$("f-done").addEventListener("click", () => { showPanel(false); toggle.focus(); });
$("f-reset").addEventListener("click", () => { state.reset(true); render(); });
$("empty-reset").addEventListener("click", () => { state.reset(); setQuery(""); render(); focusEl(q); });
$("empty").addEventListener("click", (e) => {
  const tryB = e.target.closest("[data-try]"), g = e.target.closest("[data-sgrp]");
  if (tryB) { setQuery(tryB.dataset.try); render(); focusEl(q); }
  if (g) { state.reset(); setQuery(""); state.grp.add(g.dataset.sgrp); render(); focusEl($("rcount")); }
});
panel.addEventListener("click", (e) => {
  const c = e.target.closest(".fchips .chip");
  if (!c) return;
  const g = c.dataset.g, v = c.dataset.v;
  if (g === "flag") state[v] = !state[v];
  else state[g].has(v) ? state[g].delete(v) : state[g].add(v);
  render();
});
$("active").addEventListener("click", (e) => {
  const b = e.target.closest("[data-rm]");
  if (!b) return;
  const r = b.dataset.rm;
  if (r === "all") state.reset();
  else if (r === "q") setQuery("");
  else if (r === "now") state.now = false;
  else state[r].delete(b.dataset.v);
  render();
  focusEl($("active").querySelector("button") || q);
});
const cardLinks = () => $$("#grid > li.bird:not([hidden]) a.open");
$("more-btn").addEventListener("click", () => {
  const n = cardLinks().length;
  expanded = true; history.replaceState({ ...history.state, alle: true }, "");
  render(); focusEl(cardLinks()[n]);
});
phone.addEventListener("change", render);
// Suchbegriff aus der Schnellsuche anderer Seiten übernehmen (index.html?q=…#arten)
const fromUrl = new URLSearchParams(location.search).get("q");
if (fromUrl) setQuery(fromUrl);
render();
grid.classList.add("calm");

// Zum Raster springen: die Suchleiste klebt oben, deshalb Ziel selbst berechnen
function toResults() {
  const top = grid.getBoundingClientRect().top + scrollY - (bar.classList.contains("flow") ? 0 : bar.offsetHeight) - 12;
  scrollTo({ top: Math.max(0, top), behavior: reduced() ? "auto" : "smooth" });
}
// Tiergruppen im Kopfbereich setzen den Gruppenfilter, ein zweiter Klick hebt ihn auf
$$(".hchip").forEach((b) => b.addEventListener("click", () => {
  const on = state.grp.size === 1 && state.grp.has(b.dataset.hgrp);
  state.grp.clear(); if (!on) state.grp.add(b.dataset.hgrp); render();
  if (!on) toResults();
}));

// Suche im Kopfbereich steuert das Raster
$("hsearch")?.addEventListener("submit", (e) => {
  e.preventDefault();
  typed.cancel(); setQuery(hq.value); render();
  toResults();
});
hq?.addEventListener("input", () => { q.value = hq.value; typed(hq.value); });

