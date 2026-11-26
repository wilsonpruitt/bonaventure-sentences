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
