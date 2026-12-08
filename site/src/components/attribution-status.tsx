// The Tome VII Appendix status line (Vol VII ruling 162): printed under the
// work title wherever it is printed (tome list, landing page, chunk header),
// in the editors' own grade, *saltem dubium*. Renders nothing for any other
// work.
import type { Book, ChunkAttribution, Question } from "@/lib/content";

export function AttributionStatus({ book, style }: { book: Book; style?: React.CSSProperties }) {
  if (book.attribution !== "dubium") return null;
  return (
    <p className="card-meta attribution-status" style={style}>
      {book.appendix ? "Appendix · " : ""}at the least doubtful (<em>saltem dubium</em>)
    </p>
  );
}

// Chunk-level verdicts (Vol VIII ruling 14): an additamentum printed after a
// genuine work carries the editors' judgement on itself, not on the work.
const CHUNK_STATUS: Record<ChunkAttribution, { line: string; tag: string }> = {
  spurium: {
    line: "An additamentum: the Quaracchi editors print this after the work and judge it spurious.",
    tag: "spurious",
  },
  compilatio: {
    line: "An additamentum: the Quaracchi editors print this after the work as a later compilation from passages of Bonaventure’s own works.",
    tag: "later compilation",
  },
  // Vol VIII ruling 83 (Lignum vitae's Additamentum; p. 86 add. n. 1,
  // *a subsequentibus auctoribus multipliciter mutatus et adauctus*).
  adauctum: {
    line: "An additamentum: the Quaracchi editors print this after the work as the genuine verses as reworked and expanded by later hands.",
    tag: "reworked and expanded by later hands",
  },
  // Vol VIII ruling 109 (De quinque festivitatibus' Additamenta; Prolegomena
  // c. I § 4 a, *primitivo textui esse posterius inserta*); made
  // witness-neutral by ruling 292 (Vitis mystica's Additamenta, the long
  // recension's insertions): the witnesses go in each chunk's Notes.
  interpolatio: {
    line: "An additamentum, printed after the work in the Quaracchi edition: a later interpolation into the text, removed by the editors from the genuine work.",
    tag: "later interpolation",
  },
  // Vol VIII ruling 222 (De sex alis Seraphim's Additamentum; p. 151 n. 1,
  // *Haec tabula, quae refert principales sententias praecedentis
  // opusculi*): the editors neither call it spurious nor claim it for the
  // author.
  tabula: {
    line: "An additamentum: a table of the work’s principal sentences, transmitted after the Prologus in the collated Munich codex and the first edition (Strasbourg 1495) and printed by the Quaracchi editors after the work; they do not name its author.",
    tag: "table of contents",
  },
  // Vol VIII ruling 418 (Determinationes quaestionum, Pars II; Prolegomena
  // c. II § 3 c, *nos tamen hoc minus certum esse putamus, saltem quoad
  // integrum opusculum*): kept in the catalogue, the doubt partial.
  "minus-certum": {
    line: "Part II of the work, which earlier editions printed as a separate Liber apologeticus: the Quaracchi editors hold its authenticity less certain (minus certum), at least as to the opusculum as a whole, yet keep it among Bonaventure’s works (Prolegomena, c. II § 3 c).",
    tag: "less certain (minus certum)",
  },
  // Vol VIII ruling 550 (Constitutiones Narbonenses' Additamentum; p. 467 n. 2,
  // *attribuenda videntur non Narbonensi, sed posteriori alicui Capitulo ...
  // utpote probabiliter alius auctoris*): the editors hedge, so neither
  // spurious nor interpolation.
  "alius-capituli": {
    line: "An additamentum: the Quaracchi editors print this after the work; they hold these decrees to belong not to the Narbonne Chapter but, probably, to a later one, and so probably of another author; Ehrle identifies it with the Chapter of Lyons, 1274 (p. 467 n. 2).",
    tag: "later chapter",
  },
};

/** The status line on a chunk page, under the title. Renders nothing for a
 *  chunk without a chunk-level attribution. */
export function ChunkAttributionStatus({ question, style }: { question: Question; style?: React.CSSProperties }) {
  if (!question.attribution) return null;
  return (
    <p className="card-meta attribution-status" style={style}>
      {CHUNK_STATUS[question.attribution].line}
    </p>
  );
}

/** The short tag beside a chunk's entry in a work's chunk list. */
export function chunkAttributionTag(question: Question): string | null {
  return question.attribution ? CHUNK_STATUS[question.attribution].tag : null;
}

/** JSON-LD `disambiguatingDescription` for a chunk with a chunk-level verdict
 *  (Vol VIII ruling 19): such a chunk names no `author`. */
export function chunkAttributionDescription(book: Book, question: Question): string | null {
  if (question.attribution === "spurium")
    return `Printed by the Quaracchi editors after ${book.titleLa} as an additamentum, judged spurious.`;
  if (question.attribution === "compilatio")
    return `Printed by the Quaracchi editors after ${book.titleLa} as an additamentum, compiled by a later hand from Bonaventure’s works.`;
  if (question.attribution === "adauctum")
    return `Printed by the Quaracchi editors after ${book.titleLa} as an additamentum: the genuine verses as reworked and expanded by later hands.`;
  if (question.attribution === "interpolatio")
    return `Printed after ${book.titleLa} in the Quaracchi edition as an additamentum: a later interpolation into the text, removed by the editors from the genuine work.`;
  if (question.attribution === "tabula")
    return `Printed by the Quaracchi editors after ${book.titleLa} as an additamentum: a table of the work’s principal sentences, transmitted after the Prologus in the collated Munich codex and the first edition (Strasbourg 1495); the editors do not name its author.`;
  if (question.attribution === "minus-certum")
    return `Part II of ${book.titleLa}, earlier printed as a separate Liber apologeticus: the Quaracchi editors hold its authenticity less certain (minus certum), at least as to the opusculum as a whole, yet keep it among Bonaventure’s works (Prolegomena, c. II § 3 c).`;
  if (question.attribution === "alius-capituli")
    return `Printed by the Quaracchi editors after ${book.titleLa} as an additamentum: they hold these decrees to belong not to the Narbonne Chapter but, probably, to a later one, and so probably of another author; Ehrle identifies it with the Chapter of Lyons, 1274 (p. 467 n. 2).`;
  return null;
}

/** The parenthesis Cite this gives a chunk with a chunk-level verdict. */
export function chunkAttributionCite(question: Question): string | null {
  if (question.attribution === "spurium") return "judged spurious by the editors";
  if (question.attribution === "compilatio") return "compiled by a later hand from Bonaventure’s works, per the editors";
  if (question.attribution === "adauctum") return "the genuine verses as reworked and expanded by later hands, per the editors";
  if (question.attribution === "interpolatio") return "a later interpolation into the text, per the editors";
  if (question.attribution === "tabula") return "a table of the work’s principal sentences; the editors do not name its author";
  if (question.attribution === "minus-certum") return "less certain (minus certum) as to the whole opusculum, per the editors";
  if (question.attribution === "alius-capituli") return "decrees the editors attribute probably to a later chapter and another author, not to Narbonne";
  return null;
}
