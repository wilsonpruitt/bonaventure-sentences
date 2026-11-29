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
  // c. I § 4 a, *primitivo textui esse posterius inserta*).
  interpolatio: {
    line: "An additamentum: the Quaracchi editors print this after the work as a later interpolation into the text (codd. F G and the Vatican edition), removed from the genuine work.",
    tag: "later interpolation",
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
    return `Printed by the Quaracchi editors after ${book.titleLa} as an additamentum: a later interpolation into the text (codd. F G and the Vatican edition), removed from the genuine work.`;
  return null;
}

/** The parenthesis Cite this gives a chunk with a chunk-level verdict. */
export function chunkAttributionCite(question: Question): string | null {
  if (question.attribution === "spurium") return "judged spurious by the editors";
  if (question.attribution === "compilatio") return "compiled by a later hand from Bonaventure’s works, per the editors";
  if (question.attribution === "adauctum") return "the genuine verses as reworked and expanded by later hands, per the editors";
  if (question.attribution === "interpolatio") return "a later interpolation into the text, per the editors";
  return null;
}
