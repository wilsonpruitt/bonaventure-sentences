// Anchor ids: carried over from site/src/lib/headings.ts so existing #links keep working.
import { plain as plainHeading } from "./text.mjs";

const ROMAN = { I: 1, V: 5, X: 10, L: 50, C: 100, D: 500, M: 1000 };
function numeral(s) {
  if (/^\d+$/.test(s)) return Number(s);
  const u = s.toUpperCase();
  if (!/^[IVXLCDM]+$/.test(u)) return null;
  let n = 0;
  for (let i = 0; i < u.length; i++) {
    const v = ROMAN[u[i]], w = ROMAN[u[i + 1]] ?? 0;
    n += v < w ? -v : v;
  }
  return n;
}

// Named units get readable ids (#coll-18, #annot-22, #dub-3, #q-2…), which is
// what Phase 3's anchor-level cross-references will point at; anything else
// is #sec-N by position.
const NAMED = [
  [/^collatio\s+([ivxlcdm]+|\d+)\b/i, "coll"],
  [/^annotatio\s+(\d+|[ivxlcdm]+)\b/i, "annot"],
  [/^dub(?:ium|\.)?\s+([ivxlcdm]+|\d+)\b/i, "dub"],
  [/^quaestio\s+([ivxlcdm]+|\d+)\b/i, "q"],
  [/^articulus\s+([ivxlcdm]+|\d+)\b/i, "a"],
  [/^capitulum\s+([ivxlcdm]+|\d+)\b/i, "c"],
  [/^pars\s+([ivxlcdm]+|\d+)\b/i, "p"],
  [/^sermo\s+([ivxlcdm]+|\d+)\b/i, "sermo"],
];
const FIXED = [
  [/^conclusio\b/i, "conclusio"],
  [/^summarium\b/i, "summarium"],
  [/^scholion\b/i, "scholion"],
  [/^prolog(?:us|i)\b/i, "prologus"],
  // Vol IX: whole-heading matches only, so no older chunk's #sec-N moves.
  [/^schema praecedentis sermonis\.?$/i, "schema"],
  [/^collatio\.?$/i, "collatio"],
];

export function headingIds(latinHeadings) {
  const used = new Set();
  return latinHeadings.map((h, i) => {
    const t = plainHeading(h);
    let id = `sec-${i + 1}`;
    for (const [re, pre] of NAMED) {
      const m = t.match(re);
      const n = m && numeral(m[1]);
      if (n) { id = `${pre}-${n}`; break; }
    }
    if (id.startsWith("sec-")) for (const [re, name] of FIXED) if (re.test(t)) { id = name; break; }
    let unique = id;
    for (let k = 2; used.has(unique); k++) unique = `${id}-${k}`;
    used.add(unique);
    return unique;
  });
}
