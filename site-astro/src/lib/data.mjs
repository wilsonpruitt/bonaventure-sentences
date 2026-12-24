import fs from "node:fs";
import path from "node:path";
import { toBlocks, plain, conclusio } from "./text.mjs";
import { headingIds } from "./headings.mjs";

// One source for both sites until the switch: build it with
// `cd ../site && node scripts/build-content.mjs`.
const SRC = path.resolve(process.cwd(), "../site/src/data/content.json");
export const books = JSON.parse(fs.readFileSync(SRC, "utf8"));
export const ROMAN = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"];
export const tomeOf = (b) => b.tome ?? b.id;
export const words = (q) => [q.english, q.englishScholion].join(" ").split(/\s+/).length;

// --- Printed order -------------------------------------------------------------
// The live sort ranks by type first, so a distinction in two partes reads
// divisio, divisio, questions of both, dubia, dubia. The book closes each pars
// before opening the next: rank by first printed page, then pars, then type inside it.
const TYPE = { littera: 0, "littera-magistri": 0, divisio: 1, dubia: 3 };
for (const b of books) for (const d of b.distinctions) {
  if (b.slug !== "sentences" || d.id === 0) continue;
  const multi = d.questions.some((q) => q.pars > 1);
  if (!multi) continue;
  const key = (q) => [q.pages?.[0] ?? 0, q.pars ?? (q.type === "dubia" ? 99 : 0), TYPE[q.type] ?? 2, q.articulus ?? 0, q.quaestio ?? 0];
  d.questions = d.questions.map((q, i) => ({ q, k: [...key(q), i] }))
    .sort((x, y) => { for (let i = 0; i < x.k.length; i++) if (x.k[i] !== y.k[i]) return x.k[i] - y.k[i]; return 0; })
    .map((x) => x.q);
}

export function anchorIds(q) {
  const hs = toBlocks(q.latin).filter((b) => b.t === "h");
  // Only ### and #### carried ids on the live site; #sec-N counts those alone.
  const counted = (h) => (h.level === 3 || h.level === 4) && !h.quoted;
  const ids = headingIds(hs.filter(counted).map((h) => h.text));
  let i = 0, t = 0;
  return hs.map((h) => (counted(h) ? ids[i++] : `top-${++t}`));
}

// --- Reading pages ---------------------------------------------------------------
// Default: one unit, one page. Sermons are the exception: consecutive short ones
// share a page, in printed order, up to PACK words.
const PACK = 4200, LONG = 2500;
const sermonNo = (q) => q.id.match(/-s(\d+)$/)?.[1];
export function pagesOf(b, d) {
  const sermons = ["sermones-de-tempore", "sermones-de-sanctis"].includes(b.slug);
  if (!sermons) return d.questions.map((q) => ({ path: q.path, units: [q] }));
  const out = [];
  let run = [], n = 0;
  const flush = () => {
    if (!run.length) return;
    const a = run[0], z = run[run.length - 1];
    out.push({ path: run.length === 1 ? a.path : `${a.path}-${sermonNo(z)}`, units: run });
    run = []; n = 0;
  };
  for (const q of d.questions) {
    const w = words(q);
    if (w > LONG || !sermonNo(q)) { flush(); out.push({ path: q.path, units: [q] }); continue; }
    if (n + w > PACK) flush();
    run.push(q); n += w;
  }
  flush();
  return out;
}

const seqCache = new Map();
/** Every reading page of a volume, in printed order. */
export function sequence(tome) {
  if (!seqCache.has(tome)) seqCache.set(tome, books.filter((b) => tomeOf(b) === tome).flatMap((book) =>
    book.distinctions.flatMap((dist) => pagesOf(book, dist).map((p) => ({ book, dist, ...p })))));
  return seqCache.get(tome);
}
export const allPages = () => [...new Set(books.map(tomeOf))].flatMap(sequence);

// --- Names -------------------------------------------------------------------------
export const bookName = (b) => (b.slug === "sentences" ? `Commentary on the Sentences, ${b.titleEn}` : b.titleEn);
export const shortBook = (b) => (b.slug === "sentences" ? `Sentences ${ROMAN[b.id]}` : b.titleEn);

export function unitName(q) {
  const p = q.pars ? `, part ${q.pars}` : "";
  if (q.type === "littera" || q.type === "littera-magistri") return "Peter Lombard’s text";
  if (q.type === "divisio") return "Division of the text";
  if (q.type === "dubia") return "Doubts about Lombard’s wording";
  if (q.type === "sermo" && /^Sermo\b/.test(q.title)) return `${q.title.replace(/^Sermo/, "Sermon")}. ${q.titleEn}`;
  return (q.titleEn || q.title).replace(/\.$/, "") || p;
}
/** Where a unit stands: "part 1, question 2". */
export function unitPlace(q) {
  if (q.type === "sermo") return q.title.replace(/^Sermo/, "Sermon");
  const s = [q.pars && `part ${q.pars}`, q.articulus && `article ${q.articulus}`, q.quaestio && `question ${q.quaestio}`, q.capitulum && `chapter ${q.capitulum}`].filter(Boolean);
  return s.join(", ");
}
export const divisionName = (b, d) => {
  if (b.slug === "sentences") return d.id === 0 ? "Before the distinctions" : `Distinction ${d.id}`;
  return d.title;
};
/** "Dominica I Adventus (First Sunday of Advent)" -> [English, Latin]. */
export const splitTitle = (t) => { const m = t.match(/^(.*) \((.+)\)$/); return m ? [m[2], m[1]] : [t, null]; };
export const span = (p) => (!p ? "" : p[0] === p[1] ? `p. ${p[0]}` : `pp. ${p[0]}–${p[1]}`);

// --- What a distinction is about -------------------------------------------------
// Only the edition's own headings, never a summary of ours.
const cap = (s) => s.charAt(0).toUpperCase() + s.slice(1);
const tidy = (s) => cap(plain(s).replace(/^\((.*)\)$/, "$1").replace(/[.:]$/, ""));
export function partSubject(d, pars) {
  for (const q of d.questions) {
    if (q.type !== "divisio" || (pars && q.pars !== pars)) continue;
    for (const b of toBlocks(q.english).slice(0, 6)) {
      const m = b.t !== "quote" && b.text.trim().match(/^\*([^*]{8,170})\*(?:\[\^[^\]]+\])*$/);
      if (m && /^(on|of|concerning|how|whether)\b/i.test(m[1])) return tidy(m[1]);
    }
  }
  return null;
}
export function articleSubjects(d, pars) {
  const out = new Map();
  for (const q of d.questions) {
    if (q.type !== "quaestio" || (pars && q.pars !== pars)) continue;
    const bs = toBlocks(q.english).slice(0, 5);
    bs.forEach((b, i) => {
      if (b.t !== "h" || !/^(sole )?article\b/i.test(plain(b.text))) return;
      let t = b.text.match(/\*([^*]{6,})\*/)?.[1];
      if (!t && bs[i + 1]?.t === "h") t = bs[i + 1].text.match(/^\*([^*]{6,})\*/)?.[1];
      if (t && !/^whether/i.test(t)) out.set(q.articulus ?? 1, tidy(t));
    });
  }
  return out;
}
export function subjectOf(d) {
  const partes = [...new Set(d.questions.map((q) => q.pars).filter(Boolean))].sort();
  const got = (partes.length ? partes : [undefined]).map((p) => partSubject(d, p) ?? [...articleSubjects(d, p).values()].join("; ")).filter(Boolean);
  return got.length ? { kind: "printed", text: [...new Set(got)] } : { kind: "none", text: [] };
}
export { conclusio };

// --- Where a unit lives ----------------------------------------------------------
// Sermons share pages, so a link to a unit may need a fragment. Anything that links
// by the live address (Scripture and authority indexes, cross-references) goes through here.
let unitMap;
export function hrefOfUnit(unitPath) {
  if (!unitMap) {
    unitMap = new Map();
    for (const p of allPages()) p.units.forEach((q, i) => unitMap.set(q.path, i ? `${p.path}#s${i + 1}` : p.path));
  }
  return unitMap.get(unitPath);
}

/** A live-site address with its fragment (`/x/y#fn-9`) -> the address in this site. A unit that shares
 *  a page keeps its anchors, namespaced by its position on the page (`s2.`). */
export function hrefOfLocus(url) {
  const [base, frag] = url.split("#");
  const h = hrefOfUnit(base);
  if (!h) return url;
  const [page, unit] = h.split("#");
  if (!frag) return h;
  const ns = unit ? `${unit}.` : "";
  return `${page}#${frag.startsWith("fn-") ? `fn-${ns}${frag.slice(3)}` : ns + frag}`;
}
