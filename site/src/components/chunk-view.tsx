import Link from "next/link";
import { PlateFigure } from "@/components/plate-figure";
import {
  AttributionStatus,
  ChunkAttributionStatus,
  chunkAttributionCite,
  chunkAttributionDescription,
} from "@/components/attribution-status";
import { loadAllContent, tomeSequence, chunkHref, pageSpan, type ReadingStop } from "@/lib/content";
import { collectHeadings, headingIds, plainHeading } from "@/lib/headings";
import progress from "@/data/progress.json";
import { CrossDivider } from "@/components/decorations";
import { TextReader } from "@/components/text-reader";
import { OG_BASE } from "@/lib/og";
import { CiteBox } from "@/components/cite-box";
import { CitedBy } from "@/components/cited-by";
import { AuthoritiesCited } from "@/components/authorities-cited";

const SITE_URL = "https://bonaventure.wrootpress.com";

/** Metadata for a chunk page, at its readable address. */
export function chunkMetadata(stop: ReadingStop | undefined) {
  if (!stop) return {};
  // A shared link has no breadcrumb around it, so its title names the text and the work:
  // `Sermo II` alone says nothing. Sermons are known by their day, given in brackets in dist.title.
  const day = stop.q.type === "sermo" ? stop.dist.title.match(/ \((.+)\)$/)?.[1] : undefined;
  const heading = stop.q.titleEn || stop.q.title;
  const where = day ?? stop.book.titleEn ?? stop.book.title;
  const shareTitle = `${heading} · St. Bonaventure, ${where}`;
  return {
    title: stop.q.title,
    alternates: { canonical: `${SITE_URL}${stop.q.path}` },
    openGraph: { ...OG_BASE, title: shareTitle },
    twitter: { card: "summary_large_image" as const, images: ["/og.png"], title: shareTitle },
  };
}

export function ChunkView({ stop }: { stop: ReadingStop }) {
  const { book, dist, q: question } = stop;
  const books = loadAllContent();

  // Prev/next run across divisions and works, within the tome.
  const seq = tomeSequence(books, book);
  const pos = seq.findIndex((st) => st.q.id === question.id && st.book.id === book.id);
  const prevStop = pos > 0 ? seq[pos - 1] : null;
  const nextStop = pos >= 0 && pos < seq.length - 1 ? seq[pos + 1] : null;
  // When a step leaves this division (or work), say where it goes.
  const context = (st: ReadingStop) =>
    st.book.id !== book.id ? st.book.title : st.dist.id !== dist.id ? st.dist.title : null;

  const canonicalUrl = `${SITE_URL}${question.path}`;

  // In-chunk contents: ids from the Latin headings; labels in English when the
  // two languages carry the same headings. Shown for 3+ sections, or 2+ over
  // more than three printed pages.
  const laHeads = collectHeadings(question.latin);
  const enHeads = question.hasTranslation ? collectHeadings(question.english) : [];
  const ids = headingIds(laHeads);
  const englishAnchors = enHeads.length === laHeads.length && laHeads.length > 0;
  const span = question.pages ? question.pages[1] - question.pages[0] + 1 : 0;
  const showContents = laHeads.length >= 3 || (laHeads.length >= 2 && span > 3);
  const labels = (englishAnchors ? enHeads : laHeads).map(plainHeading);

  // Cite this: author, work, Quaracchi tome + pages, unit; the translation.
  const tomeN = book.tome ?? book.id;
  // A work that is one chunk is its own unit: the citation names no unit.
  const oneChunk = book.distinctions.flatMap((d) => d.questions).length === 1;
  const vol = (progress.volumes as { n: number; tome: string; year: number }[]).find((v) => v.n === tomeN);
  // Chunk-level verdict (Vol VIII ruling 19): no author, and say why.
  const chunkDescription = chunkAttributionDescription(book, question);
  const chunkCite = chunkAttributionCite(question);
  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "CreativeWork",
    "@id": canonicalUrl,
    url: canonicalUrl,
    name: question.title,
    ...(book.attribution === "dubium"
      ? {
          disambiguatingDescription:
            "Printed in the Appendix of Tome VII of the Quaracchi Opera Omnia of St. Bonaventure as at the least doubtful (saltem dubium).",
        }
      : chunkDescription
        ? { disambiguatingDescription: chunkDescription }
        : { author: { "@type": "Person", name: "St. Bonaventure" } }),
    translator: { "@type": "Organization", name: "Wroot Press" },
    publisher: {
      "@type": "Organization",
      name: "Wroot Press",
      url: "https://bonaventure.wrootpress.com",
    },
    inLanguage: ["en", "la"],
    isBasedOn: {
      "@type": "Book",
      name: "Opera Omnia (Quaracchi critical edition)",
      volumeNumber: book.tome ?? book.id,
    },
    isPartOf: { "@type": "Collection", "@id": `${SITE_URL}${book.path}` },
    license: "https://creativecommons.org/licenses/by-nc/4.0/",
    dateModified: new Date().toISOString().slice(0, 10),
  };

  const tomeLabel = `Tome ${["I","II","III","IV","V","VI","VII","VIII","IX","X"][(book.tome ?? book.id) - 1]}`;
  return (
    // Pagefind indexes chunk pages only (data-pagefind-body), with work and
    // tome as filters; navigation and cited-by panels are excluded.
    <div data-pagefind-body>
      <span data-pagefind-filter="work" data-pagefind-ignore hidden>{book.title}</span>
      <span data-pagefind-filter="tome" data-pagefind-ignore hidden>{tomeLabel}</span>
      <span data-pagefind-meta="context" data-pagefind-ignore hidden>{`${book.title} · ${dist.title}`}</span>
      <script
        type="application/ld+json"
        // eslint-disable-next-line react/no-danger
        dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }}
      />
      <Link href={dist.path} className="back-link" data-pagefind-ignore>
        &larr; Back to {dist.title}
      </Link>

      <h2 className="h2" style={{ fontSize: "22px", marginBottom: "0.25rem" }} data-pagefind-meta="title">
        {question.title}
      </h2>
      <p
        style={{
          fontSize: "13px",
          color: "#8B6914",
          fontFamily: "var(--font-cinzel), serif",
          letterSpacing: "0.08em",
          marginBottom: "0.5rem",
        }}
      >
        {book.title} &middot; {dist.title}
      </p>
      <AttributionStatus book={book} style={{ marginTop: "-0.25rem", marginBottom: "0.5rem" }} />
      <ChunkAttributionStatus question={question} style={{ marginTop: "-0.25rem", marginBottom: "0.5rem" }} />

      <CrossDivider />

      {book.plate && book.plate.chunk === question.id && <PlateFigure plate={book.plate} />}

      {showContents && (
        <details className="chunk-contents" data-pagefind-ignore open={laHeads.length <= 12}>
          <summary>Contents</summary>
          <ol>
            {labels.map((label, i) => (
              <li key={ids[i]}>
                <a href={`#${ids[i]}`}>{label}</a>
              </li>
            ))}
          </ol>
        </details>
      )}

      <CiteBox
        titleLa={book.titleLa}
        titleEn={book.titleEn}
        chunkTitle={oneChunk ? null : question.title.replace(/\.$/, "")}
        tome={tomeN}
        year={vol?.year ?? null}
        pages={question.pages ?? null}
        url={canonicalUrl}
        paraRange={question.paragraphs ?? null}
        dubium={book.attribution === "dubium"}
      />

      <TextReader
        anchorIds={ids}
        englishAnchors={englishAnchors}
        paraRange={question.paragraphs}
        latin={question.latin}
        english={question.english}
        latinScholion={question.latinScholion ?? ""}
        englishScholion={question.englishScholion ?? ""}
        apparatus={question.apparatus ?? []}
        hasTranslation={question.hasTranslation}
      />

      <section className="cite-this" data-pagefind-ignore aria-label="How to cite">
        <div className="section-title" style={{ fontSize: "12px" }}>Cite this</div>
        <p>
          {book.attribution === "dubium" ? (
            <>
              <em>{book.titleLa}</em> (at the least doubtful, <em>saltem dubium</em>)
              {oneChunk ? "" : `, ${question.title.replace(/\.$/, "")}`}, in S. Bonaventurae{" "}
            </>
          ) : chunkCite ? (
            <>
              <em>{book.titleLa}</em>, {question.title.replace(/\.$/, "")} ({chunkCite}), in S. Bonaventurae{" "}
            </>
          ) : (
            <>
              St. Bonaventure, <em>{book.titleLa}</em>, {question.title.replace(/\.$/, "")}, in{" "}
            </>
          )}
          <em>Opera Omnia</em> (Quaracchi{vol ? `, ${vol.year}` : ""}), tom. {vol?.tome ?? tomeN}
          {book.appendix ? ", Appendix" : ""}
          {question.pages ? `, ${pageSpan(question.pages)}` : ""}.
        </p>
        <p>
          English translation: Wroot Press, Bonaventure <em>Opera Omnia</em> Translation Project,{" "}
          <a href={canonicalUrl}>{canonicalUrl.replace("https://", "")}</a>. Licensed{" "}
          <a href="/rights">CC BY-NC 4.0</a>.
        </p>
      </section>

      <div data-pagefind-ignore>
        <AuthoritiesCited chunkId={question.id} />
        <CitedBy chunkId={question.id} />
      </div>

      {(prevStop || nextStop) && (
        <nav
          data-pagefind-ignore
          aria-label="Reading order"
          style={{
            display: "flex",
            justifyContent: "space-between",
            gap: "1.5rem",
            marginTop: "2rem",
            paddingTop: "1rem",
            borderTop: "1px solid rgba(139,105,20,0.2)",
          }}
        >
          {prevStop ? (
            <Link href={chunkHref(prevStop)} className="back-link" rel="prev">
              {context(prevStop) && <span className="seq-context">{context(prevStop)}</span>}
              &larr; {prevStop.q.title}
            </Link>
          ) : (
            <span />
          )}
          {nextStop && (
            <Link
              href={chunkHref(nextStop)}
              className="back-link"
              rel="next"
              style={{ textAlign: "right" }}
            >
              {context(nextStop) && <span className="seq-context">{context(nextStop)}</span>}
              {nextStop.q.title} &rarr;
            </Link>
          )}
        </nav>
      )}
    </div>
  );
}
