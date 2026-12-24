// vercel.json: the live site's 210 pattern redirects (/browse/... -> readable addresses), kept, plus one
// rule per old address that no longer has a page of its own (sermons now share pages; divisions are anchors).
// Run by hand when the page grouping changes; the output is committed so it can be read.
import fs from "node:fs";
import { books, allPages, hrefOfUnit } from "../src/lib/data.mjs";
const old = JSON.parse(fs.readFileSync("../site/vercel.json", "utf8")).redirects;
const have = new Set(allPages().map((p) => p.path));
for (const b of books) { have.add(b.path); if (b.slug === "sentences") for (const d of b.distinctions) if (d.id > 0) have.add(d.path); }
const extra = [], skipped = [];
const add = (source, destination) => extra.push({ source, destination, permanent: true });
for (const b of books) for (const d of b.distinctions) {
  if (!d.path.includes("#") && !have.has(d.path)) skipped.push(d.path);
  for (const q of d.questions) if (!have.has(q.path)) { const h = hrefOfUnit(q.path); h ? add(q.path, h) : skipped.push(q.path); }
}
add("/tome/:n(5|6|7|8|9|10)", "/#volumes");
add("/browse", "/");
extra.push({ source: "/progress", destination: "/about", permanent: true });
fs.writeFileSync("vercel.json", JSON.stringify({ redirects: [...old, ...extra] }, null, 2) + "\n");
console.log(`kept ${old.length}, added ${extra.length}; addresses with no destination: ${skipped.length}`, skipped.slice(0, 5));
