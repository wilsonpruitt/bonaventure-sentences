"use client";

// Paragraph-level citation aid. A slim bar at the top of the reading area:
// select a passage (or tap a paragraph) and it names the printed page, the
// Quaracchi paragraph number and the heading in force, and offers Chicago,
// APA and MLA with one-click copy. The locator is read from data-* attributes
// text-reader.tsx puts on every body paragraph (data-pg, data-pg-end,
// data-para, data-sec, data-lang). With nothing chosen it cites the chunk.

import { useCallback, useEffect, useRef, useState } from "react";

export type CiteProps = {
  /** Work title, Latin and English. */
  titleLa: string;
  titleEn: string;
  /** Chunk title; named only when the work has several chunks. */
  chunkTitle: string | null;
  tome: number;
  /** Quaracchi publication year of the tome, if known. */
  year: number | null;
  /** First/last printed page of the chunk. */
  pages: [number, number] | null;
  /** Absolute URL of the chunk page. */
  url: string;
  /** Paragraph numbers that carry `#n-N` anchors on this page. */
  paraRange: [number, number] | null;
  /** Editors' grade for a doubtful work, if any (kept in the citation). */
  dubium: boolean;
};

type Loc = {
  lang: "la" | "en";
  pgStart: number | null;
  pgEnd: number | null;
  para: number | null;
  section: string;
  secId: string;
};

type Style = "chicago" | "apa" | "mla";
const STYLES: { id: Style; label: string }[] = [
  { id: "chicago", label: "Chicago" },
  { id: "apa", label: "APA" },
  { id: "mla", label: "MLA" },
];

const PUBLISHER = "Collegium S. Bonaventurae";
const PLACE = "Quaracchi";

// "Chapter XI. On the intelligence…" -> "Chapter XI". Nothing long survives:
// a locator is a label, not a sentence.
function shortSection(sec: string): string {
  const head = sec.split(/\.\s/)[0].replace(/\.$/, "").trim();
  return head.length > 0 && head.length <= 32 ? head : "";
}

function pagesText(a: number | null, b: number | null): string {
  if (a == null) return "";
  return b != null && b !== a ? `${a}–${b}` : `${a}`;
}

// A piece of a citation: plain text, or italic text. Kept as parts so the
// same citation can be shown with real italics and copied as HTML + plain.
type Part = string | { i: string };
const plain = (parts: Part[]) => parts.map((p) => (typeof p === "string" ? p : p.i)).join("");
const html = (parts: Part[]) =>
  parts
    .map((p) => {
      const t = (typeof p === "string" ? p : p.i).replace(/&/g, "&amp;").replace(/</g, "&lt;");
      return typeof p === "string" ? t : `<i>${t}</i>`;
    })
    .join("");

function build(style: Style, c: CiteProps, loc: Loc | null, link: string, today: Date): Part[] {
  const en = loc?.lang === "en";
  const title = en ? c.titleEn : c.titleLa;
  const sec = loc ? shortSection(loc.section) : "";
  const pp = loc ? pagesText(loc.pgStart, loc.pgEnd) : c.pages ? pagesText(c.pages[0], c.pages[1]) : "";
  const multi = loc ? loc.pgEnd != null && loc.pgStart != null && loc.pgEnd !== loc.pgStart : !!c.pages && c.pages[0] !== c.pages[1];
  const para = loc?.para != null ? `¶ ${loc.para}` : "";
  const where = [sec, para].filter(Boolean).join(", ");
  const yr = c.year ?? "n.d.";
  const mon = today.toLocaleString("en-US", { month: "long" });
  const accessed = `${today.getDate()} ${mon} ${today.getFullYear()}`;
  const accessedUS = `${mon} ${today.getDate()}, ${today.getFullYear()}`;
  const unit = c.chunkTitle && !en ? c.chunkTitle : "";
  const tr = "trans. Wroot Press";
  const dub = c.dubium ? " (at the least doubtful)" : "";

  if (style === "chicago") {
    // Note form; the same line works as a bibliography-ready reference.
    const p: Part[] = ["Bonaventure, ", { i: title }, dub];
    if (unit) p.push(`, ${unit.replace(/\.$/, "")}`);
    if (where) p.push(`, ${where}`);
    if (en) p.push(`, ${tr}`);
    p.push(", in ", { i: "Opera omnia" }, `, vol. ${c.tome} (${PLACE}: ${PUBLISHER}, ${yr})`);
    if (pp) p.push(`, ${pp}`);
    p.push(`, ${link}`);
    if (en) p.push(`. English text: Wroot Press, Bonaventure Opera Omnia Translation Project (CC BY-NC 4.0)`);
    p.push(`. Accessed ${accessedUS}.`);
    return p;
  }
  if (style === "apa") {
    const p: Part[] = [`Bonaventure. (${yr}). `, { i: title }, dub];
    if (en) p.push(" (Wroot Press, Trans.)");
    if (unit || where) p.push(` [${[unit.replace(/\.$/, ""), where].filter(Boolean).join(", ")}]`);
    p.push(". In ", { i: "Opera omnia" }, ` (Vol. ${c.tome}`);
    if (pp) p.push(`, ${multi ? "pp." : "p."} ${pp}`);
    p.push(`). ${PUBLISHER}. ${link}`);
    return p;
  }
  // MLA 9
  const p: Part[] = ["Bonaventure. ", { i: title }, `${dub}. `];
  if (unit) p.push(`${unit.replace(/\.$/, "")}. `);
  if (where) p.push(`${where}. `);
  if (en) p.push("Translated by Wroot Press. ");
  p.push({ i: "Opera omnia" }, `, vol. ${c.tome}, ${PUBLISHER}, ${yr}`);
  if (pp) p.push(`, ${multi ? "pp." : "p."} ${pp}`);
  p.push(`. ${link}. Accessed ${accessed}.`);
  return p;
}

// Walk up from a selection/click target to the body paragraph that owns it.
function paraOf(node: Node | null): HTMLElement | null {
  let el: Node | null = node;
  while (el && el.nodeType !== 1) el = el.parentNode;
  return (el as HTMLElement | null)?.closest?.("p[data-pg], p[data-para], p[data-sec]") ?? null;
}

function locOf(p: HTMLElement, fallbackPage: number | null): Loc {
  const num = (v: string | undefined) => (v !== undefined && v !== "" ? Number(v) : null);
  const d = p.dataset;
  return {
    lang: d.lang === "en" ? "en" : "la",
    pgStart: num(d.pg) ?? fallbackPage,
    pgEnd: num(d.pgEnd) ?? num(d.pg) ?? fallbackPage,
    para: num(d.para),
    section: d.sec ?? "",
    secId: d.secId ?? "",
  };
}

export function CiteBox(props: CiteProps) {
  const [open, setOpen] = useState(false);
  const [style, setStyle] = useState<Style>("chicago");
  const [loc, setLoc] = useState<Loc | null>(null);
  const [copied, setCopied] = useState<Style | null>(null);
  const [today, setToday] = useState<Date | null>(null);
  const barRef = useRef<HTMLDivElement>(null);
  const firstPage = props.pages ? props.pages[0] : null;

  useEffect(() => setToday(new Date()), []);

  const take = useCallback(
    (node: Node | null) => {
      const p = paraOf(node);
      if (p) setLoc(locOf(p, firstPage));
    },
    [firstPage]
  );

  useEffect(() => {
    // A real selection inside the text wins. A collapsed selection leaves the
    // last choice alone, so clicking the bar's own buttons doesn't lose it.
    const onSel = () => {
      const sel = window.getSelection();
      if (!sel || sel.isCollapsed || sel.rangeCount === 0) return;
      if (barRef.current?.contains(sel.anchorNode)) return;
      take(sel.anchorNode);
    };
    // A tap on a paragraph (nothing selected) chooses it: the phone path.
    const onClick = (e: MouseEvent) => {
      const sel = window.getSelection();
      if (sel && !sel.isCollapsed) return;
      const t = e.target as Node;
      if (barRef.current?.contains(t)) return;
      if ((t as HTMLElement).closest?.("a, button, sup")) return;
      take(t);
    };
    document.addEventListener("selectionchange", onSel);
    document.addEventListener("click", onClick);
    return () => {
      document.removeEventListener("selectionchange", onSel);
      document.removeEventListener("click", onClick);
    };
  }, [take]);

  // Permalink: `#n-N` exists on the first paragraph carrying each Quaracchi
  // number in this chunk's own range; otherwise the chunk address.
  const link =
    loc?.para != null && props.paraRange && loc.para >= props.paraRange[0] && loc.para <= props.paraRange[1]
      ? `${props.url}#n-${loc.para}`
      : loc?.secId
        ? `${props.url}#${loc.secId}`
        : props.url;
  const when = today ?? new Date(0);
  const parts = build(style, props, loc, link, when);

  const label = loc
    ? [
        shortSection(loc.section),
        loc.para != null ? `¶ ${loc.para}` : "",
        loc.pgStart != null ? `p. ${pagesText(loc.pgStart, loc.pgEnd)}` : "",
        loc.lang === "en" ? "English" : "Latin",
      ]
        .filter(Boolean)
        .join(" · ")
    : null;

  const copy = async () => {
    const text = plain(parts);
    try {
      if (typeof ClipboardItem !== "undefined" && navigator.clipboard?.write) {
        await navigator.clipboard.write([
          new ClipboardItem({
            "text/plain": new Blob([text], { type: "text/plain" }),
            "text/html": new Blob([html(parts)], { type: "text/html" }),
          }),
        ]);
      } else {
        await navigator.clipboard.writeText(text);
      }
      setCopied(style);
      setTimeout(() => setCopied(null), 1600);
    } catch {
      /* clipboard refused: the citation is still selectable on screen */
    }
  };

  return (
    <div className="cite-bar" ref={barRef} data-pagefind-ignore>
      <button type="button" className="cite-bar-toggle" aria-expanded={open} onClick={() => setOpen((o) => !o)}>
        <span>Cite</span>
        <span className="cite-bar-loc">
          {label ?? "select a passage to cite it by paragraph"}
        </span>
        <span aria-hidden="true">{open ? "▴" : "▾"}</span>
      </button>
      {open && (
        <div className="cite-bar-panel">
          <div className="cite-bar-tabs" role="tablist">
            {STYLES.map((s) => (
              <button
                key={s.id}
                type="button"
                role="tab"
                aria-selected={style === s.id}
                className={style === s.id ? "on" : ""}
                onClick={() => setStyle(s.id)}
              >
                {s.label}
              </button>
            ))}
            {loc && (
              <button type="button" className="cite-bar-clear" onClick={() => setLoc(null)}>
                cite whole chunk
              </button>
            )}
          </div>
          <p className="cite-bar-text">
            {parts.map((p, i) => (typeof p === "string" ? <span key={i}>{p}</span> : <em key={i}>{p.i}</em>))}
          </p>
          <button type="button" className="cite-bar-copy" onClick={copy}>
            {copied === style ? "Copied" : "Copy"}
          </button>
          {loc?.para == null && loc && (
            <p className="cite-bar-hint">This passage has no printed paragraph number; cited by page.</p>
          )}
        </div>
      )}
    </div>
  );
}
