// goto.json for the go-to box: the live file with every path moved to its address in this site.
// Run before `astro build` (needs ../site/public/goto.json from tools/build-index-json.py).
import fs from "node:fs";
import { hrefOfUnit } from "../src/lib/data.mjs";
const g = JSON.parse(fs.readFileSync("../site/public/goto.json", "utf8"));
const m = (p) => hrefOfUnit(p) ?? p;
g.chunks.forEach((c) => (c.path = m(c.path)));
for (const k of Object.keys(g.pages)) g.pages[k] = [...new Set(g.pages[k].map(m))];
fs.writeFileSync("public/goto.json", JSON.stringify(g));
console.log("goto.json:", g.chunks.length, "chunks,", Object.keys(g.pages).length, "pages");
