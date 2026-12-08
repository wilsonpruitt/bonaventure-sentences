/**
 * Shared helpers for the open-corpus reading layer (siblings + export).
 * See ~/open-corpus/PLAN.md §3/§4/Appendix E for the contract this implements.
 *
 * Sibling URL scheme deviates from the other sites' plain `.txt`/`.json`
 * convention: Next's static export already writes a `<slug>.txt` RSC
 * prefetch payload next to every `<slug>.html` page, so our plain-text
 * sibling lives at `<slug>.plain.txt` instead. `.json` was free and is
 * unchanged.
 */

const SITE_URL = "https://bonaventure.wrootpress.com";
const AUTHOR = "St. Bonaventure";
// The two works of the Tome VII Appendix (p. 655 gate, ruling 197; Open
// Corpus PLAN Appendix E: "author_note if disputed"): no author is named.
const DUBIUM_NOTE =
  "Printed in the Appendix of Tome VII of the Quaracchi Opera Omnia of St. Bonaventure as at the least doubtful (saltem dubium).";
// Chunk-level verdicts (Vol VIII rulings 14, 19; "tabula", ruling 222): an additamentum printed
// after a genuine work carries the editors' judgement on itself; the
// export names no author for it and says why.
// Work-level authorship notes (ruling 548/563): emitted on every chunk of the work while
// `author` stays the work default (the note qualifies, it does not remove, the author).
const WORK_AUTHOR_NOTES = {
  "constitutiones-narbonenses":
    "Compiled and promulgated by Bonaventure as general Minister under the authority of the general chapter of Narbonne (1260); the text rests on a single codex, Vat. 7339, and the Quaracchi editors hold it genuine and authentic (Prolegomena c. II \u00a7 8; p. 449 n. 1). The Trier question-and-answer explanations printed in the apparatus are of doubtful attribution to Bonaventure (p. 450 n. 4).",
};
function chunkAuthorNote(book, q) {
  const work = book.titleLa || book.title;
  if (q.attribution === "spurium")
    return `Printed by the Quaracchi editors after ${work} as an additamentum, judged spurious.`;
  if (q.attribution === "compilatio")
    return `Printed by the Quaracchi editors after ${work} as an additamentum, compiled by a later hand from Bonaventure's works.`;
  if (q.attribution === "adauctum")
    return `Printed by the Quaracchi editors after ${work} as an additamentum: the genuine verses as reworked and expanded by later hands.`;
  if (q.attribution === "interpolatio")
    return `Printed after ${work} in the Quaracchi edition as an additamentum: a later interpolation into the text, removed by the editors from the genuine work.`;
  if (q.attribution === "tabula")
    return `Printed by the Quaracchi editors after ${work} as an additamentum: a table of the work's principal sentences, transmitted after the Prologus in the collated Munich codex and the first edition (Strasbourg 1495); the editors do not name its author.`;
  if (q.attribution === "minus-certum")
    return `Part II of ${work}, earlier printed as a separate Liber apologeticus: the Quaracchi editors hold its authenticity less certain (minus certum), at least as to the opusculum as a whole, yet keep it among Bonaventure's works (Prolegomena, c. II § 3 c).`;
  if (q.attribution === "alius-capituli")
    return `Printed by the Quaracchi editors after ${work} as an additamentum: they hold these decrees to belong not to the Narbonne Chapter but, probably, to a later one, and so probably of another author; Ehrle identifies it with the Chapter of Lyons, 1274 (p. 467 n. 2).`;
  return null;
}
const LICENSE_SOURCE = "Public Domain Mark 1.0";
const LICENSE_TRANSLATION = "CC BY-NC 4.0";
const LICENSE_APPARATUS = "CC BY-NC 4.0";
const SOURCE_EDITION_TITLE = "Opera Omnia (Quaracchi critical edition)";
const SOURCE_EDITION_PUBLISHER = "Collegii S. Bonaventurae";
const SOURCE_EDITION_YEARS = "1882-1902";

// Strip footnote markers ([^id]) and page-break comments (<!-- page N -->)
// for the plain-text sibling; keep them in the JSON's `latin`/`english`
// fields since they carry real information (apparatus anchors).
export function toPlainText(md) {
  if (!md) return "";
  return md
    .replace(/<!--\s*page\s+\d+\s*-->/gi, "")
    .replace(/\[\^[^\]]+\]/g, "")
    .replace(/\n{3,}/g, "\n\n")
    .trim();
}

export function firstPage(md) {
  if (!md) return null;
  const m = md.match(/<!--\s*page\s+(\d+)\s*-->/i);
  return m ? parseInt(m[1], 10) : null;
}

export function lastPage(md) {
  if (!md) return null;
  const all = [...md.matchAll(/<!--\s*page\s+(\d+)\s*-->/gi)];
  if (!all.length) return null;
  return parseInt(all[all.length - 1][1], 10);
}

// The readable address stamped into content.json by scripts/lib/addresses.mjs.
export function chunkUrl(q) {
  return `${SITE_URL}${q.path}`;
}

// One record per chunk, shared by the .json sibling and the bulk export.
export function buildRecord({ book, dist, q }) {
  const p1 = firstPage(q.latin) ?? firstPage(q.english);
  const p2 = lastPage(q.latin) ?? lastPage(q.english);
  const pagination = p1 && p2 ? (p1 === p2 ? `p. ${p1}` : `pp. ${p1}-${p2}`) : null;

  return {
    id: q.id,
    url: chunkUrl(q),
    site: "bonaventure",
    collection: book.title,
    title: q.title,
    title_alt: [q.titleLa, q.titleEn].filter(Boolean),
    author: book.attribution === "dubium" || chunkAuthorNote(book, q) ? null : AUTHOR,
    ...(book.attribution === "dubium" ? { author_note: DUBIUM_NOTE, attribution: "dubium" } : {}),
    ...(book.attribution !== "dubium" && chunkAuthorNote(book, q)
      ? { author_note: chunkAuthorNote(book, q), attribution: q.attribution }
      : {}),
    ...(book.attribution !== "dubium" && !chunkAuthorNote(book, q) && WORK_AUTHOR_NOTES[book.slug]
      ? { author_note: WORK_AUTHOR_NOTES[book.slug] }
      : {}),
    languages: ["en", "la"],
    source_edition: {
      title: SOURCE_EDITION_TITLE,
      publisher: SOURCE_EDITION_PUBLISHER,
      years: SOURCE_EDITION_YEARS,
      volume: book.tome ?? book.id,
      pagination,
    },
    // An edition plate hosted by this chunk (Vol VIII ruling 78): the image
    // reference, its alt text and origin line, and the plate's transcription.
    ...(book.plate && book.plate.chunk === q.id
      ? {
          plate: {
            image: `${SITE_URL}${book.plate.src}`,
            width: book.plate.width,
            height: book.plate.height,
            alt: book.plate.alt,
            title: book.plate.title,
            origin: book.plate.origin,
            transcription: book.plate.transcription,
          },
        }
      : {}),
    source_text: q.latin || null,
    english: q.english || null,
    apparatus: {
      // Unanchored editorial notes (Vol VIII ruling 68) carry `unanchored: true`.
      notes: (q.apparatus || []).map((a) =>
        a.unanchored
          ? { id: a.id, la: a.la, en: a.en, unanchored: true }
          : { id: a.id, la: a.la, en: a.en }
      ),
      latin_scholion: q.latinScholion || null,
      english_scholion: q.englishScholion || null,
      working_notes: q.notes || null,
    },
    provenance: {
      method:
        "LLM-assisted translation from the Quaracchi Latin, verified chunk-by-chunk against the printed plates (apparatus roster, cross-references, page/gutter boundaries).",
      corrected_against_scan: true,
    },
    license_source: LICENSE_SOURCE,
    license_translation: LICENSE_TRANSLATION,
    license_apparatus: LICENSE_APPARATUS,
    generated: new Date().toISOString().slice(0, 10),
  };
}

export function plainTextSibling(record) {
  const lines = [
    record.title,
    record.author ? `by ${record.author}` : record.author_note,
    `Source text: ${record.license_source}. English translation/apparatus/encoding: ${record.license_translation}, Wroot Press.`,
    record.url,
    "-".repeat(40),
    "",
    toPlainText(record.english || ""),
  ];
  return lines.join("\n");
}

export { SITE_URL, AUTHOR, DUBIUM_NOTE, LICENSE_SOURCE, LICENSE_TRANSLATION, LICENSE_APPARATUS };
