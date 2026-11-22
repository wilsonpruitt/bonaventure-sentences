// The Tome VII Appendix status line (Vol VII ruling 162): printed under the
// work title wherever it is printed (tome list, landing page, chunk header),
// in the editors' own grade, *saltem dubium*. Renders nothing for any other
// work.
import type { Book } from "@/lib/content";

export function AttributionStatus({ book, style }: { book: Book; style?: React.CSSProperties }) {
  if (book.attribution !== "dubium") return null;
  return (
    <p className="card-meta attribution-status" style={style}>
      {book.appendix ? "Appendix \u00b7 " : ""}at the least doubtful (<em>saltem dubium</em>)
    </p>
  );
}
