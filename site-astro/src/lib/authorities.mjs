import fs from "node:fs";
import path from "node:path";
import { hrefOfLocus } from "./data.mjs";

const DIR = path.resolve(process.cwd(), "../site/src/data");
export const UNASSIGNED = "unassigned";
export const authors = JSON.parse(fs.readFileSync(path.join(DIR, "index-authorities-toc.json"), "utf8")).authors;
export const loadAuthor = (id) => JSON.parse(fs.readFileSync(path.join(DIR, "authorities", `${id}.json`), "utf8"));
export const locusHref = (l) => hrefOfLocus(l.url);
const roman = (n) => { let o = ""; for (const [v, s] of [[1000, "M"], [900, "CM"], [500, "D"], [400, "CD"], [100, "C"], [90, "XC"], [50, "L"], [40, "XL"], [10, "X"], [9, "IX"], [5, "V"], [4, "IV"], [1, "I"]]) while (n >= v) { o += s; n -= v; } return o; };
/** The printed locus with its book numeral, e.g. "XII, c. 19. n. 24". */
export function locusLabel(l) {
  if (l.role === "same-passage" && !l.locus) return "on this passage";
  return [l.book ? roman(Number(l.book)) : "", l.locus].filter(Boolean).join(", ") || "—";
}

const byChunk = JSON.parse(fs.readFileSync(path.join(DIR, "authorities-by-chunk.json"), "utf8")).chunks;
const toc = new Map(authors.map((a) => [a.id, a]));
/** Authors and works a chunk cites, grouped by author, for the "Authorities cited here" line. */
export function authoritiesIn(chunkId) {
  const groups = [];
  for (const [aid, wid, n] of byChunk[chunkId] ?? []) {
    const a = toc.get(aid);
    if (!a) continue;
    let g = groups.find((x) => x.id === aid);
    if (!g) groups.push((g = { id: aid, en: a.en, works: [] }));
    g.works.push({ id: wid, la: wid === UNASSIGNED ? "work not identified" : a.works.find((w) => w.id === wid)?.la ?? wid, n });
  }
  return groups;
}
const inbound = JSON.parse(fs.readFileSync(path.join(DIR, "index-crossref.json"), "utf8")).inbound;
export const citedBy = (chunkId) => inbound[chunkId] ?? [];
