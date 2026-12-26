import { allPages, books } from "../lib/data.mjs";
import { books as sBooks } from "../lib/scripture.mjs";
import { authors, loadAuthor } from "../lib/authorities.mjs";
const BASE = "https://bonaventure.wrootpress.com";
export function GET() {
  const u = ["/", "/downloads", "/about", "/rights", "/export", "/search", "/scripture", "/authorities", "/lectionary", "/lectionary/a", "/lectionary/b", "/lectionary/c", "/lectionary/feasts"];
  const seen = new Set();
  for (const b of books) if (!seen.has(b.path)) { seen.add(b.path); u.push(b.path); }
  for (const p of allPages()) { u.push(p.path); if (p.dist?.path && !p.dist.path.includes("#")) u.push(p.dist.path); }
  for (const b of sBooks) u.push(`/scripture/${b.slug}`);
  for (const a of authors) { u.push(`/authorities/${a.id}`); for (const w of loadAuthor(a.id).works) u.push(`/authorities/${a.id}/${w.id}`); }
  const body = [...new Set(u)].map((x) => `<url><loc>${BASE}${x}</loc></url>`).join("\n");
  return new Response(`<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${body}\n</urlset>\n`, { headers: { "Content-Type": "application/xml" } });
}
