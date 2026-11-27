import type { Plate } from "@/lib/content";

// An edition plate (Vol VIII ruling 78): the image, its origin line, and the
// plate's text transcribed as printed and translated. The image links to the
// full-size file; the transcription tables come from the host chunk's Notes.

// Minimal inline Markdown for the Notes cells: *italic* and `code` (the
// latter only marks a form as printed, so it renders as plain text).
function inline(text: string): React.ReactNode[] {
  const out: React.ReactNode[] = [];
  const re = /\*([^*]+)\*|`([^`]+)`/g;
  let last = 0;
  let m: RegExpExecArray | null;
  let k = 0;
  while ((m = re.exec(text)) !== null) {
    if (m.index > last) out.push(text.slice(last, m.index));
    out.push(m[1] !== undefined ? <em key={k++}>{m[1]}</em> : m[2]);
    last = re.lastIndex;
  }
  if (last < text.length) out.push(text.slice(last));
  return out;
}

// The fruit table lists four leaves as `a · b · c · d`; set one per line.
function cell(text: string): React.ReactNode {
  const parts = text.split(" · ");
  if (parts.length === 1) return inline(text);
  return parts.map((p, i) => (
    <span key={i} className="plate-leaf">
      {inline(p)}
    </span>
  ));
}

export function PlateFigure({ plate, searchable = true }: { plate: Plate; searchable?: boolean }) {
  return (
    <figure
      className="plate-figure"
      {...(searchable ? {} : { "data-pagefind-ignore": "all" })}
    >
      <a href={plate.src} className="plate-image-link" title="Open the full-size image">
        <img
          src={plate.srcSmall}
          srcSet={`${plate.srcSmall} ${plate.widthSmall}w, ${plate.src} ${plate.width}w`}
          sizes="(max-width: 620px) 100vw, 480px"
          width={plate.width}
          height={plate.height}
          alt={plate.alt}
          loading="lazy"
          decoding="async"
          className="plate-image"
        />
      </a>
      <figcaption className="plate-caption">
        <p className="plate-title">{plate.title}</p>
        <p>{plate.origin}</p>
        <p className="plate-open">
          <a href={plate.src}>Open the full-size image</a>
        </p>
      </figcaption>
      <details className="plate-text" open>
        <summary>The text of the plate, as printed, with translation</summary>
        {plate.transcription.map((t, ti) => (
          <div className="plate-table-wrap" key={ti}>
            <table className="plate-table">
              <thead>
                <tr>
                  {t.header.map((h, i) => (
                    <th key={i} scope="col">
                      {h}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {t.rows.map((r, ri) => (
                  <tr key={ri}>
                    {r.map((c, ci) => (
                      <td key={ci} lang={ci === 2 ? "en" : ci === 1 || ti === 1 ? "la" : undefined}>
                        {cell(c)}
                      </td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        ))}
      </details>
    </figure>
  );
}
