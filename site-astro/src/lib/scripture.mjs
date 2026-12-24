import fs from "node:fs";
import path from "node:path";
import { hrefOfLocus } from "./data.mjs";

// Read at build time from the generated index (tools/build-index-json.py).
const DIR = path.resolve(process.cwd(), "../site/src/data");
export const toc = JSON.parse(fs.readFileSync(path.join(DIR, "index-scripture-toc.json"), "utf8"));
export const books = toc.books.slice().sort((a, b) => a.order - b.order);
export const loadBook = (slug) => JSON.parse(fs.readFileSync(path.join(DIR, "scripture", `${slug}.json`), "utf8"));
export const verseLabel = (l) => (l.verse === null ? "chapter" : l.verseEnd ? `${l.verse}–${l.verseEnd}` : String(l.verse));
export const locusHref = (l) => hrefOfLocus(l.url);
