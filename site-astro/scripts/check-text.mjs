// Nothing lost: every word and note mark of every unit must appear in the rendered
// rows, in order, per language. Run from site-astro/.
import { books, anchorIds, allPages, subjectOf, conclusio } from "../src/lib/data.mjs";
import { renderUnit, align, toBlocks } from "../src/lib/text.mjs";
const strip = (h) => h.replace(/<br>|<\/(p|h\d|li|span|blockquote)>/g, " ").replace(/<[^>]+>/g, "").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&amp;/g, "&");
const norm = (s) => s.replace(/[\\\s*#>-]+/g, "");
const src = (md) => norm((md || "").replace(/<!--\s*page\s+(\d+)\s*-->/g, "$1").replace(/<!--[\s\S]*?-->/g, "").replace(/\[\^(?:tr-[^\]]+)\]/g, "tr.").replace(/\[\^(?:p\d+[a-z]*-)?([^\]]+)\]/g, "$1"));
let units = 0, bad = 0, rows = 0, one = 0, noteOff = 0, live = [];
const byBook = {};
for (const b of books) for (const d of b.distinctions) for (const q of d.questions) {
  units++;
  const { html } = renderUnit(q, anchorIds(q));
  for (const [cls, body, sch] of [["la", q.latin, q.latinScholion], ["en", q.english, q.englishScholion]]) {
    const cells = [...html.matchAll(new RegExp(`<div class="${cls}"[^>]*>([\\s\\S]*?)</div>(?=<div class="en">|</div>)`, "g"))].map((m) => m[1]);
    let got = norm(strip(cells.join(" ")));
    if (q.latinScholion || q.englishScholion) { /* our own label, not the text */ got = norm(strip([...renderUnit({ ...q, latinScholion: "", englishScholion: "" }, anchorIds(q)).html.matchAll(new RegExp(`<div class="${cls}"[^>]*>([\\s\\S]*?)</div>(?=<div class="en">|</div>)`, "g"))].map((m) => m[1]).join(" "))) + norm(strip([...html.slice(html.indexOf("row scholion\"")).matchAll(new RegExp(`<div class="${cls}"[^>]*>([\\s\\S]*?)</div>(?=<div class="en">|</div>)`, "g"))].map((m) => m[1]).join(" "))); }
    const want = src(body) + src(sch);
    if (got !== want) { bad++; if (bad <= 6) { let i = 0; while (got[i] === want[i]) i++; console.log("DIFF", q.id, cls, JSON.stringify(want.slice(i - 25, i + 30)), "|", JSON.stringify(got.slice(i - 25, i + 30))); } }
  }
  const o = (byBook[b.slug] ??= [0, 0]);
  for (const r of align(toBlocks(q.latin), toBlocks(q.english))) {
    rows++; o[0]++;
    if (r.la.length === 1 && r.en.length === 1) { one++; o[1]++; }
    const N = (s) => s.flatMap((x) => [...x.text.matchAll(/\[\^([^\]]+)\]/g)].map((m) => m[1]).filter((x) => !x.startsWith("tr-"))).sort().join();
    if (N(r.la) !== N(r.en)) { noteOff++; if (noteOff % 60 === 1) console.log("notes differ:", q.id, N(r.la), "|", N(r.en)); }
  }
}
console.log({ units, textMismatches: bad, rows, oneToOne: (100 * one / rows).toFixed(1) + "%", rowsWhoseNotesDiffer: noteOff });
console.log(Object.entries(byBook).filter(([k]) => /sentences|brevi|tempore/.test(k)).map(([k, v]) => `${k} ${(100 * v[1] / v[0]).toFixed(1)}%`).join("  "));
let back = 0, D = 0, none = [], miss = [], qn = 0, cn = 0;
for (const b of books.slice(0, 4)) for (const d of b.distinctions) {
  D++; let last = 0, off = false;
  for (const q of d.questions) { if (q.pages) { if (q.pages[0] < last) off = q.id; last = q.pages[0]; } if (q.type === "quaestio" && q.quaestio) { qn++; if (conclusio(q)) cn++; else miss.push(q); } }
  if (off) { back++; console.log("out of printed order:", off); }
  if (d.id && subjectOf(d).kind === "none") none.push(`${b.id}.${d.id}`);
}
console.log({ distinctions: D, outOfPrintedOrder: back, questions: qn, withConclusio: cn, noPrintedSubject: none.length, none: none.join(" ") });
const pages = allPages(); console.log({ readingPages: pages.length, dupPaths: pages.length - new Set(pages.map((p) => p.path)).size, unitsPlaced: pages.reduce((s, p) => s + p.units.length, 0) });

for (const q of miss) { const bs = toBlocks(q.english); const i = bs.findIndex((b) => /conclu/i.test(b.text)); if (process.argv[2]) console.log(q.id, "|", bs.slice(i, i + 2).map((b) => b.t + ":" + b.text.slice(0, 90)).join(" || ")); }
