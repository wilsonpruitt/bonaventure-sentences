"use client";

import { Fragment, useEffect, useState } from "react";
import type { ApparatusEntry } from "@/lib/content";
import { PAGE_ONLY_RE, HEADING_START_RE, CONCLUSION_RE, isOutline, joinPageTurns } from "@/lib/paragraphs";

type PageMode = "off" | "margin" | "inline";

const PAGE_MODE_KEY = "bonaventure.pageMode";
const PAGE_MODE_ORDER: PageMode[] = ["off", "margin", "inline"];
const PAGE_MODE_LABEL: Record<PageMode, string> = {
  off: "Page markers: off",
  margin: "Page markers: margin",
  inline: "Page markers: inline",
};

export function TextReader({
  latin,
  english,
  latinScholion,
  englishScholion,
  apparatus,
  hasTranslation,
  anchorIds = [],
  englishAnchors = false,
  paraRange,
}: {
  latin: string;
  english: string;
  latinScholion: string;
  englishScholion: string;
  apparatus: ApparatusEntry[];
  hasTranslation: boolean;
  /** Ids for the body's headings in order (src/lib/headings.ts), placed on the
   *  Latin headings, or on the English ones in English-only view when the two
   *  carry the same headings (`englishAnchors`). Exactly one column has them. */
  anchorIds?: string[];
  englishAnchors?: boolean;
  /** Quaracchi paragraph numbers this chunk owns; each gets `#n-N` once. */
  paraRange?: [number, number];
}) {
  const [viewMode, setViewMode] = useState(hasTranslation ? "parallel" : "latin");
  const [pageMode, setPageMode] = useState<PageMode>("margin");

  useEffect(() => {
    try {
      const saved = localStorage.getItem(PAGE_MODE_KEY) as PageMode | null;
      if (saved && PAGE_MODE_ORDER.includes(saved)) setPageMode(saved);
    } catch {}
  }, []);

  useEffect(() => {
    try {
      localStorage.setItem(PAGE_MODE_KEY, pageMode);
    } catch {}
  }, [pageMode]);

  const cyclePageMode = () => {
    const idx = PAGE_MODE_ORDER.indexOf(pageMode);
    setPageMode(PAGE_MODE_ORDER[(idx + 1) % PAGE_MODE_ORDER.length]);
  };

  const modes = hasTranslation
    ? [
        { key: "parallel", label: "Parallel" },
        { key: "latin", label: "Latin Only" },
        { key: "english", label: "English Only" },
      ]
    : [
        { key: "latin", label: "Latin Only" },
        { key: "english", label: "English (Pending)" },
      ];

  const hasApparatus = apparatus.length > 0;

  return (
    <>
      <div className="view-toggle" data-pagefind-ignore>
        {modes.map((m) => (
          <button
            key={m.key}
            onClick={() => setViewMode(m.key)}
            className={`view-btn ${viewMode === m.key ? "active" : ""}`}
          >
            {m.label}
          </button>
        ))}
        <button
          onClick={cyclePageMode}
          className="view-btn"
          style={{ marginLeft: "auto" }}
          title="Toggle page-break marker display"
        >
          {PAGE_MODE_LABEL[pageMode]}
        </button>
      </div>

      {viewMode === "parallel" ? (
        <ParallelText
          anchorIds={anchorIds}
          paraRange={paraRange}
          latin={latin}
          english={english}
          latinScholion={latinScholion}
          englishScholion={englishScholion}
          pageMode={pageMode}
          hasTranslation={hasTranslation}
        />
      ) : viewMode === "latin" ? (
        <div style={{ maxWidth: "700px" }}>
          <TextColumn
            label="Textus Latinus"
            body={latin}
            scholion={latinScholion}
            pageMode={pageMode}
            className="latin-text"
            anchors={cursor(anchorIds, paraRange)}
          />
        </div>
      ) : (
        <div style={{ maxWidth: "700px" }}>
          <TextColumn
            label="English Translation"
            body={english}
            scholion={englishScholion}
            pageMode={pageMode}
            className="english-text"
            pendingFallback={!hasTranslation}
            anchors={englishAnchors ? cursor(anchorIds, paraRange) : undefined}
          />
        </div>
      )}

      {hasApparatus && <ApparatusBlock apparatus={apparatus} />}
    </>
  );
}

// Parallel view. When the Latin and the English carry the same heading
// sequence (2,132 of 2,163 chunks at 2026-10-12), each heading opens a new grid
// row, so the two columns re-align at every section — Conclusio, Doubt,
// Chapter — instead of drifting apart down a long question. Where the
// sequences differ the two columns run free, as before. At phone width the
// grid is one column and `order` puts all the Latin before all the English.
function ParallelText({
  anchorIds,
  paraRange,
  latin,
  english,
  latinScholion,
  englishScholion,
  pageMode,
  hasTranslation,
}: {
  latin: string;
  english: string;
  latinScholion: string;
  englishScholion: string;
  pageMode: PageMode;
  hasTranslation: boolean;
  anchorIds: string[];
  paraRange?: [number, number];
}) {
  const anchors = cursor(anchorIds, paraRange);
  const la = splitSections(joinPageTurns(latin));
  const en = splitSections(joinPageTurns(english));
  if (!hasTranslation || !sameShape(la, en)) {
    return (
      <div className="parallel-grid">
        <TextColumn
          label="Textus Latinus"
          body={latin}
          scholion={latinScholion}
          pageMode={pageMode}
          className="latin-text"
          anchors={anchors}
        />
        <TextColumn
          label="English Translation"
          body={english}
          scholion={englishScholion}
          pageMode={pageMode}
          className="english-text"
          pendingFallback={!hasTranslation}
        />
      </div>
    );
  }
  const n = la.length;
  const laCtx: Ctx = { page: null, section: "", ids: anchorIds };
  const enCtx: Ctx = { page: null, section: "", ids: anchorIds };
  return (
    <div className="parallel-grid parallel-sync">
      <div className="section-title" style={{ fontSize: "12px", gridColumn: 1, gridRow: 1, order: 0 }}>
        Textus Latinus
      </div>
      <div className="section-title" style={{ fontSize: "12px", gridColumn: 2, gridRow: 1, order: 3 }}>
        English Translation
      </div>
      {la.map((sec, i) => (
        <div key={`la-${i}`} className="text-column" style={{ gridColumn: 1, gridRow: i + 2, order: 1 }}>
          {renderParas(sec, "latin-text", pageMode, anchors, laCtx)}
        </div>
      ))}
      {en.map((sec, i) => (
        <div key={`en-${i}`} className="text-column" style={{ gridColumn: 2, gridRow: i + 2, order: 4 }}>
          {renderParas(sec, "english-text", pageMode, undefined, enCtx)}
        </div>
      ))}
      {latinScholion && (
        <div style={{ gridColumn: 1, gridRow: n + 2, order: 2 }}>
          <Scholion text={latinScholion} className="latin-text" pageMode={pageMode} />
        </div>
      )}
      {englishScholion && (
        <div style={{ gridColumn: 2, gridRow: n + 2, order: 5 }}>
          <Scholion text={englishScholion} className="english-text" pageMode={pageMode} />
        </div>
      )}
    </div>
  );
}

function TextColumn({
  label,
  body,
  scholion,
  pageMode,
  className,
  pendingFallback,
  anchors,
}: {
  label: string;
  body: string;
  scholion: string;
  pageMode: PageMode;
  className: string;
  pendingFallback?: boolean;
  anchors?: Cursor;
}) {
  return (
    <div>
      <div className="section-title" style={{ fontSize: "12px" }}>
        {label}
      </div>
      <div className="text-column">
        {pendingFallback ? (
          <p className={className} style={{ color: "#8B6914", fontStyle: "italic" }}>
            Translation not yet available for this section.
          </p>
        ) : (
          renderBody(body, className, pageMode, anchors)
        )}
      </div>
      {scholion && !pendingFallback && (
        <Scholion text={scholion} className={className} pageMode={pageMode} />
      )}
    </div>
  );
}

function Scholion({
  text,
  className,
  pageMode,
}: {
  text: string;
  className: string;
  pageMode: PageMode;
}) {
  return (
    <div className="scholion-block">
      <div className="scholion-label">Scholion</div>
      <div className="text-column">{renderBody(text, className, pageMode)}</div>
    </div>
  );
}

function ApparatusBlock({ apparatus }: { apparatus: ApparatusEntry[] }) {
  // Translator's notes (`tr-` labels) are ours, not Quaracchi's: they render in
  // their own block, after the edition's apparatus, and are never mixed into it.
  // Unanchored editorial notes (Vol VIII ruling 68) render FIRST, labelled
  // "p. N (unnumbered)", with no anchor target and their paragraphs kept.
  const unanchored = apparatus.filter((e) => e.unanchored);
  const editorial = apparatus.filter((e) => !e.unanchored && !isTranslatorNote(e.id));
  const translator = apparatus.filter((e) => !e.unanchored && isTranslatorNote(e.id));
  return (
    <div className="apparatus-block">
      {(unanchored.length > 0 || editorial.length > 0) && (
        <>
          <div className="section-title" style={{ fontSize: "12px" }}>
            Apparatus Criticus
          </div>
          <ol className="apparatus-list">
            {unanchored.map((e) => (
              <li key={e.id} className="apparatus-entry apparatus-entry-unanchored">
                <span className="apparatus-num">{unanchoredLabel(e.id)}</span>
                <div className="apparatus-la">{renderParagraphs(e.la)}</div>
                {e.en && <div className="apparatus-en">{renderParagraphs(e.en)}</div>}
              </li>
            ))}
            {editorial.map((e) => (
              <li key={e.id} id={`fn-${e.id}`} className="apparatus-entry">
                <span className="apparatus-num">{displayLabel(e.id)}</span>
                <div className="apparatus-la">{renderLines(e.la)}</div>
                {e.en && <div className="apparatus-en">{renderLines(e.en)}</div>}
              </li>
            ))}
          </ol>
        </>
      )}
      {translator.length > 0 && (
        <div className="translator-notes">
          <div className="section-title" style={{ fontSize: "12px" }}>
            Translator&rsquo;s Notes
          </div>
          <ol className="apparatus-list">
            {translator.map((e) => (
              <li key={e.id} id={`fn-${e.id}`} className="apparatus-entry apparatus-entry-tr">
                <span className="apparatus-num">{displayLabel(e.id)}</span>
                <div className="apparatus-en">{renderLines(e.en)}</div>
              </li>
            ))}
          </ol>
        </div>
      )}
    </div>
  );
}

// `p526-ed` → "p. 526 (unnumbered)".
function unanchoredLabel(id: string): string {
  const m = id.match(/^p(\d+)-ed$/);
  return m ? `p. ${m[1]} (unnumbered)` : id;
}

// A numbered or tr- note's hard-broken lines ("\n", kept by cleanApparatusEntry)
// render as <br/>; identical to renderInline for text without "\n" (ruling 214).
function renderLines(text: string): React.ReactNode {
  if (!text.includes("\n")) return renderInline(text);
  return text.split("\n").map((line, i) => (
    <Fragment key={i}>
      {i > 0 && <br />}
      {renderInline(line)}
    </Fragment>
  ));
}

// An unanchored note's paragraphs are the printed ones: keep each as a block.
function renderParagraphs(text: string): React.ReactNode {
  const paras = text.split(/\n\n+/).filter(Boolean);
  if (paras.length <= 1) return renderInline(text);
  return paras.map((p, i) => (
    <p key={i} className="apparatus-para" style={{ margin: i === 0 ? 0 : "0.5em 0 0" }}>
      {renderInline(p)}
    </p>
  ));
}

// Translator's notes (the dikaisune rule, 2026-09-15): an English-only note in
// our own voice, labelled `tr-<word>` in the chunk and shown as "tr.".
function isTranslatorNote(id: string): boolean {
  return id.startsWith("tr-");
}

// --- Rendering helpers ------------------------------------------------------

// Apparatus labels are page-qualified internally (`p909-1`, `p983c-2`, `p904-n1`)
// so that Quaracchi's per-printed-page footnote restarts can't collide into
// duplicate definitions — a duplicate silently drops entries at render time.
// The reader should still see the number the page actually prints, so strip the
// `p<page>` namespace and show the rest. Bare labels (`12`, `2b`) pass through.
function displayLabel(id: string): string {
  if (isTranslatorNote(id)) return "tr.";
  const m = id.match(/^p\d+[a-z]*-(.+)$/);
  return m ? m[1] : id;
}

// Split paragraphs into sections, each opening at a heading. A heading opens a
// new section only once the current one has body text: a stack of headings
// (Articulus over Quaestio) is one section start however the two languages
// happen to break it into paragraphs, and a standalone page marker just before
// a heading travels with the heading rather than ending the previous section.
function splitSections(paras: string[]): string[][] {
  const sections: string[][] = [[]];
  let hasBody = false;
  for (const para of paras) {
    if (HEADING_START_RE.test(para)) {
      if (hasBody) {
        const current = sections[sections.length - 1];
        const carried: string[] = [];
        while (current.length > 0 && PAGE_ONLY_RE.test(current[current.length - 1])) {
          carried.unshift(current.pop()!);
        }
        sections.push(carried);
        hasBody = false;
      }
    } else if (!PAGE_ONLY_RE.test(para)) {
      hasBody = true;
    }
    sections[sections.length - 1].push(para);
  }
  return sections;
}

function sameShape(a: string[][], b: string[][]): boolean {
  if (a.length !== b.length) return false;
  const level = (sec: string[]) => sec.find((p) => !PAGE_ONLY_RE.test(p))?.match(/^#+/)?.[0] ?? "";
  return a.every((sec, i) => level(sec) === level(b[i]));
}

// Hands out heading ids in render order, and `n-N` ids to the first paragraph
// opening with each Quaracchi number in the chunk's own range (a quaestio inside
// a pericope restarts its arguments at 1., which must not take the id).
// One cursor per rendered column, so exactly one column carries the ids.
type Cursor = {
  ids: string[];
  i: number;
  range?: [number, number];
  used: Set<number>;
  taken: Set<string>;
};
const cursor = (ids: string[], range?: [number, number]): Cursor => ({
  ids,
  i: 0,
  range,
  used: new Set(),
  taken: new Set(ids),
});
// Running position inside one rendered column: the printed page and the
// nearest heading in force. Every body paragraph carries them as data-*
// attributes so the citation box (cite-box.tsx) can cite a selection down to
// its paragraph. One Ctx per column, shared across that column's sections.
type Ctx = { page: number | null; section: string; ids?: string[]; heads?: number; secId?: string };
const MARKER_G = /<!--\s*page\s+(\d+)\s*-->/g;
const plainSection = (h: string) =>
  h.replace(/<!--[\s\S]*?-->/g, "").replace(/\[\^[^\]]*\]/g, "").replace(/[*_]/g, "").trim();
const PARA_NUM_RE = /^(?:<!--\s*page\s+\d+\s*-->)?(\d+)\.\s/;
// A dubium set as a bold opener (`**Dub. VI.** Item quaeritur…`, the Vol II
// style) gets the same `#dub-N` a `#### Dub. VI.` heading would.
const DUB_OPENER_RE = /^(?:<!--\s*page\s+\d+\s*-->)?\*\*Dub(?:ium)?\.\s*([IVXL]+)\.?\*\*/i;
const romanToInt = (s: string) => {
  const V: Record<string, number> = { I: 1, V: 5, X: 10, L: 50 };
  let n = 0;
  const u = s.toUpperCase();
  for (let i = 0; i < u.length; i++) n += V[u[i]] < (V[u[i + 1]] ?? 0) ? -V[u[i]] : V[u[i]];
  return n;
};
function paraId(text: string, anchors?: Cursor): string | undefined {
  if (!anchors) return undefined;
  const d = text.match(DUB_OPENER_RE);
  if (d) {
    const id = `dub-${romanToInt(d[1])}`;
    if (anchors.taken.has(id)) return undefined;
    anchors.taken.add(id);
    return id;
  }
  if (!anchors.range) return undefined;
  const m = text.match(PARA_NUM_RE);
  if (!m) return undefined;
  const n = Number(m[1]);
  if (n < anchors.range[0] || n > anchors.range[1] || anchors.used.has(n)) return undefined;
  anchors.used.add(n);
  return `n-${n}`;
}

function renderBody(body: string, className: string, pageMode: PageMode, anchors?: Cursor) {
  return renderParas(joinPageTurns(body), className, pageMode, anchors, { page: null, section: "", ids: anchors?.ids });
}

function renderParas(
  paragraphs: string[],
  className: string,
  pageMode: PageMode,
  anchors?: Cursor,
  ctx: Ctx = { page: null, section: "" }
) {
  if (paragraphs.length === 0) return null;
  const nodes: React.ReactNode[] = [];
  paragraphs.forEach((para, i) => {
    const trimmed = para.trim();
    if (!trimmed) return;

    const pageOnly = trimmed.match(PAGE_ONLY_RE);
    if (pageOnly) {
      ctx.page = Number(pageOnly[1]);
      if (pageMode !== "off") {
        nodes.push(
          <PageMarker key={`p-${i}`} page={pageOnly[1]} mode={pageMode} standalone />
        );
      }
      return;
    }

    const headingRe = /^(####|###)\s+([^\n]+)(?:\n([\s\S]*))?$/;
    if (headingRe.test(trimmed)) {
      let remainder: string = trimmed;
      let headingIdx = 0;
      while (remainder.length > 0) {
        const m: RegExpMatchArray | null = remainder.match(headingRe);
        if (!m) break;
        const [, hashes, headingText, rest] = m;
        const Tag = hashes === "####" ? "h4" : "h3";
        ctx.section = plainSection(headingText);
        ctx.secId = ctx.ids?.[ctx.heads ?? 0];
        ctx.heads = (ctx.heads ?? 0) + 1;
        const cls = hashes === "####" ? "reader-h4" : "reader-h3";
        nodes.push(
          <Tag
            key={`h-${i}-${headingIdx}`}
            className={cls}
            id={anchors ? anchors.ids[anchors.i++] : undefined}
          >
            {renderInline(headingText, pageMode)}
          </Tag>
        );
        headingIdx += 1;
        remainder = rest?.trim() ?? "";
      }
      if (remainder.length > 0) {
        nodes.push(
          <p key={`h-${i}-rest`} className={className} style={{ marginBottom: "1rem" }}>
            {renderInline(remainder, pageMode)}
          </p>
        );
      }
      return;
    }

    if (trimmed.startsWith("> ")) {
      const quoted = trimmed.replace(/^>\s?/gm, "");
      // VERSE: a blockquote whose lines end in a Markdown hard break (two
      // trailing spaces) keeps its line breaks — the Lignum vitae table,
      // strophes and Additamentum, the Threni verses. A blockquote without
      // hard breaks (`> **Conclusio.** …`, apparatus intros) is unchanged.
      if (/ {2,}\n/.test(quoted)) {
        const lines = quoted.split(/ {2,}\n/);
        nodes.push(
          <blockquote key={i} className={`reader-blockquote reader-verse ${className}`}>
            {lines.map((line, li) => (
              <span key={li} className="verse-line">
                {renderInline(line.replace(/\n/g, " "), pageMode)}
              </span>
            ))}
          </blockquote>
        );
        return;
      }
      nodes.push(
        <blockquote key={i} className={`reader-blockquote ${className}`}>
          {renderInline(quoted, pageMode)}
        </blockquote>
      );
      return;
    }

    // A paragraph whose every line is a `- ` item (two spaces of indent per
    // level) is a NESTED INDENTED OUTLINE — the printed bracket-tree schemata
    // (Vol VI ruling 18: Commentarius in Ecclesiasten, Schemata I–IV). No other
    // body paragraph in the corpus has this shape, so nothing else changes.
    if (isOutline(para)) {
      const outlineLines = para.split("\n").filter((l) => l.trim().length > 0);
      nodes.push(
        <div key={i} className={className} style={{ marginBottom: "1rem" }}>
          {renderOutline(outlineLines, pageMode)}
        </div>
      );
      return;
    }

    if (CONCLUSION_RE.test(trimmed)) {
      nodes.push(
        <p key={i} className="conclusion-header">
          {trimmed}
        </p>
      );
      return;
    }

    // Citation data: the page this paragraph opens on (a marker at its head
    // moves us first), the last page it reaches, its Quaracchi number, and the
    // heading in force. Read by cite-box.tsx.
    const markers = [...trimmed.matchAll(MARKER_G)];
    const startsWithMarker = markers.length > 0 && trimmed.startsWith(markers[0][0]);
    if (startsWithMarker) ctx.page = Number(markers[0][1]);
    const pgStart = ctx.page;
    if (markers.length > 0) ctx.page = Number(markers[markers.length - 1][1]);
    const numM = trimmed.match(PARA_NUM_RE);
    nodes.push(
      <p
        key={i}
        className={className}
        style={{ marginBottom: "1rem" }}
        id={paraId(trimmed, anchors)}
        data-lang={className.startsWith("latin") ? "la" : "en"}
        data-pg={pgStart ?? undefined}
        data-pg-end={ctx.page ?? undefined}
        data-para={numM ? numM[1] : undefined}
        data-sec={ctx.section || undefined}
        data-sec-id={ctx.secId}
      >
        {renderInline(trimmed, pageMode)}
      </p>
    );
  });
  return nodes;
}

type OutlineNode = { text: string; children: OutlineNode[] };

// Parse `- ` lines (depth = leading spaces / 2) into a tree and render it as
// nested lists. Each level below the root is indented and carries a faint
// left rule standing for the printed brace, so the depth reads at phone width.
function renderOutline(lines: string[], pageMode: PageMode): React.ReactNode {
  const root: OutlineNode = { text: "", children: [] };
  const stack: { depth: number; node: OutlineNode }[] = [{ depth: -1, node: root }];
  for (const line of lines) {
    const m = line.match(/^( *)- (.*)$/);
    if (!m) continue;
    const depth = Math.floor(m[1].length / 2);
    const node: OutlineNode = { text: m[2], children: [] };
    while (stack.length > 1 && stack[stack.length - 1].depth >= depth) stack.pop();
    stack[stack.length - 1].node.children.push(node);
    stack.push({ depth, node });
  }
  const renderLevel = (nodes: OutlineNode[], depth: number, keyPrefix: string): React.ReactNode => (
    <ul
      style={{
        listStyle: "none",
        margin: depth === 0 ? 0 : "0.15rem 0 0.15rem 0.3rem",
        padding: depth === 0 ? 0 : "0 0 0 0.7rem",
        borderLeft: depth === 0 ? "none" : "1px solid rgba(128, 128, 128, 0.45)",
      }}
    >
      {nodes.map((n, idx) => (
        <li key={`${keyPrefix}-${idx}`} style={{ margin: "0.1rem 0" }}>
          {renderInline(n.text, pageMode)}
          {n.children.length > 0 && renderLevel(n.children, depth + 1, `${keyPrefix}-${idx}`)}
        </li>
      ))}
    </ul>
  );
  return renderLevel(root.children, 0, "o");
}

function renderInline(text: string, pageMode: PageMode = "off"): React.ReactNode[] {
  const tokens: React.ReactNode[] = [];
  // `\*` is a printed asterisk (the liturgical responsory / repetendum mark,
  // Vol VIII ruling 262, bon-offpass), not emphasis: matched first, so an
  // emphasis run can neither open on it nor swallow it, and emitted as "*".
  const regex = /(\\\*)|<!--\s*page\s+(\d+)\s*-->|\[\^([^\]]+)\]|\*\*([^*]+)\*\*|\*([^*]+)\*/g;
  let lastIndex = 0;
  let m: RegExpExecArray | null;
  let key = 0;
  while ((m = regex.exec(text)) !== null) {
    if (m.index > lastIndex) {
      tokens.push(text.slice(lastIndex, m.index));
    }
    if (m[1] !== undefined) {
      tokens.push("*");
    } else if (m[2] !== undefined) {
      if (pageMode !== "off") {
        tokens.push(<PageMarker key={`pm-${key++}`} page={m[2]} mode={pageMode} />);
      }
    } else if (m[3] !== undefined) {
      const id = m[3];
      tokens.push(
        <sup key={`fn-${key++}`} className={isTranslatorNote(id) ? "fn-ref fn-ref-tr" : "fn-ref"}>
          <a href={`#fn-${id}`}>{displayLabel(id)}</a>
        </sup>
      );
    } else if (m[4] !== undefined) {
      tokens.push(<strong key={`b-${key++}`}>{m[4]}</strong>);
    } else if (m[5] !== undefined) {
      tokens.push(<em key={`i-${key++}`}>{m[5]}</em>);
    }
    lastIndex = regex.lastIndex;
  }
  if (lastIndex < text.length) tokens.push(text.slice(lastIndex));
  return tokens;
}

function PageMarker({
  page,
  mode,
  standalone,
}: {
  page: string;
  mode: PageMode;
  standalone?: boolean;
}) {
  const label = `p. ${page}`;
  if (standalone) {
    return (
      <div className={`page-marker page-marker-${mode} page-marker-standalone`}>
        {label}
      </div>
    );
  }
  return <span className={`page-marker page-marker-${mode}`}>{label}</span>;
}
