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
