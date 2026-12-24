// Text handling: markdown chunk -> blocks -> aligned Latin/English rows -> HTML.
// joinPageTurns and its helpers are carried over from site/src/lib/paragraphs.ts.

const PAGE_ONLY = /^<!--\s*page\s+(\d+)\s*-->$/;
const HEAD = /^#{2,6}\s/;
const CONCL_LINE = /^(CONCLUSION\.|DOUBT\s+[IVXLCDM]+\.?)$/i;

const isOutline = (p) => {
  const l = p.split("\n").filter((x) => x.trim());
  return l.length > 0 && l.every((x) => /^( *)- \S/.test(x));
};
const isProse = (p) =>
  !HEAD.test(p) && !p.startsWith(">") && !p.startsWith("<!--") && !p.startsWith("---") && !CONCL_LINE.test(p) && !isOutline(p);

function continuesAcross(prev, next) {
  if (/^\d+\.\s/.test(next) || next.startsWith("**")) return false;
  if (/^\p{Ll}/u.test(next)) return true;
  return !/[.!?»)\]*"”]$/.test(prev.split("\n").pop().trimEnd());
}

export function joinPageTurns(body) {
  const paras = (body || "").split(/\n{2,}/).map((p) => p.trimEnd().replace(/^\n+/, "")).filter((p) => p.trim());
  const out = [];
  for (let i = 0; i < paras.length; i++) {
    const para = isOutline(paras[i]) ? paras[i] : paras[i].trim();
    const next = paras[i + 1]?.trim();
    if (!PAGE_ONLY.test(para) || next === undefined || !isProse(next)) {
      // The English carries no page marker where the Latin sentence crosses a
      // page, so its two halves arrive as separate paragraphs. A paragraph that
      // opens in lower case after one with no closing punctuation is one sentence.
      const prev = out[out.length - 1];
      if (prev && isProse(prev) && isProse(para) && /^\p{Ll}/u.test(para) && /[\p{L},\]]$/u.test(prev)) {
        out[out.length - 1] = prev.endsWith("-") ? prev + para : `${prev} ${para}`;
        continue;
      }
      out.push(para);
      continue;
    }
    const prev = out[out.length - 1];
    if (prev !== undefined && isProse(prev) && continuesAcross(prev, next)) {
      out[out.length - 1] = prev.endsWith("-") ? prev + para + next : `${prev} ${para}${next}`;
    } else out.push(para + next);
    i += 1;
  }
  return out;
}

/** Blocks: { t: h|p|quote|outline|rule, level?, text }. Page markers beside headings ride on the next block. */
export function toBlocks(body) {
  const out = [];
  let carry = "";
  const push = (b) => {
    // A paragraph with nothing in it but page markers hands them to the next block.
    if (b.t === "p" && !b.text.replace(/<!--[\s\S]*?-->/g, "").trim()) { carry += b.text.trim(); return; }
    if (carry && b.t !== "outline" && b.t !== "rule") { b.text = carry + b.text; carry = ""; }
    out.push(b);
  };
  // A heading, or a page marker and then a heading, on the line right after prose belongs to its own block.
  const split = joinPageTurns(body).flatMap((p) => (/^>/.test(p) ? [p] : p.split(/\n(?=(?:<!--\s*page\s+\d+\s*-->[ \t]*\n)?#{2,6}\s)/)));
  for (let para of split) {
    if (PAGE_ONLY.test(para)) { carry += para; continue; }
    // `<!-- page 71 -->` on the line above a heading or quote: the marker is carried, the rest parsed on its own.
    const lead = para.match(/^(<!--\s*page\s+\d+\s*-->)[ \t]*\n(?=#{2,6}\s|>)/);
    if (lead) { carry += lead[1]; para = para.slice(lead[0].length); }
    if (HEAD.test(para)) {
      let rest = para;
      let m;
      while ((m = rest.match(/^(#{2,6})\s+([^\n]+)(?:\n([\s\S]*))?$/))) {
        push({ t: "h", level: m[1].length, text: m[2] });
        rest = m[3]?.trim() ?? "";
      }
      if (rest) push({ t: "p", text: rest });
    } else if (/^>/.test(para)) {
      // Some Conclusiones are quoted heading and all (`> ### Conclusion.`):
      // lift the heading out. `quoted` keeps it out of the #sec-N count.
      let rest = para.replace(/^>[ \t]?/gm, "");
      let m;
      while ((m = rest.match(/^(#{2,6})\s+([^\n]+)(?:\n([\s\S]*))?$/))) {
        push({ t: "h", level: m[1].length, text: m[2], quoted: true });
        rest = m[3]?.trim() ?? "";
      }
      if (rest) push({ t: "quote", text: rest });
    }
    else if (isOutline(para)) push({ t: "outline", text: para });
    else if (/^-{3,}$/.test(para)) push({ t: "rule", text: "" });
    else push({ t: "p", text: para });
  }
  const host = out.findLast((b) => b.t !== "outline" && b.t !== "rule");
  if (carry) { if (host) host.text += carry; else out.push({ t: "p", text: carry }); }
  return out;
}

// --- Alignment ---------------------------------------------------------------
// Monotonic: rows only ever group neighbours, so no text is moved or lost; a bad
// match costs a taller row, nothing else. Evidence: shared footnote labels,
// leading argument numbers, block kind, and length.
const notesOf = (b) => [...b.text.matchAll(/\[\^([^\]]+)\]/g)].map((m) => m[1]).filter((x) => !x.startsWith("tr-"));
const numOf = (b) => b.text.replace(/<!--[\s\S]*?-->/g, "").match(/^(?:\*\*)?(\d+)\./)?.[1];
const lenOf = (b) => b.text.replace(/<!--[\s\S]*?-->|\[\^[^\]]*\]|[*_#]/g, "").length + 8;
const SHAPES = [[1, 1], [1, 2], [2, 1], [2, 2], [1, 3], [3, 1], [1, 0], [0, 1]];

export function align(la, en) {
  if (!la.length || !en.length) return [...la.map((b) => ({ la: [b], en: [] })), ...en.map((b) => ({ la: [], en: [b] }))];
  const f = (b) => ({ h: b.t === "h", notes: notesOf(b), num: numOf(b), len: lenOf(b) });
  const L = la.map(f), E = en.map(f);
  const n = L.length, m = E.length;
  const cost = (i, j, a, b) => {
    if (!a || !b) return 7;
    const A = L.slice(i, i + a), B = E.slice(j, j + b);
    let c = [0, 0, 2.2, 3.4, 4.4][a + b] ?? 5;
    if (a + b === 2) c = 0;
    if (A.some((x) => x.h) !== B.some((x) => x.h)) c += 9;
    if (a > 1 && A.some((x) => x.h) !== A.every((x) => x.h)) c += 5;
    if (b > 1 && B.some((x) => x.h) !== B.every((x) => x.h)) c += 5;
    const na = A.flatMap((x) => x.notes), nb = B.flatMap((x) => x.notes);
    for (const x of na) if (!nb.includes(x)) c += 3;
    for (const x of nb) if (!na.includes(x)) c += 3;
    if (A[0].num !== B[0].num) c += 2.5;
    const r = Math.log(B.reduce((s, x) => s + x.len, 0) / (A.reduce((s, x) => s + x.len, 0) * 1.18));
    return c + Math.min(4, Math.abs(r) * 3);
  };
  const D = Array.from({ length: n + 1 }, () => new Float64Array(m + 1).fill(Infinity));
  const from = Array.from({ length: n + 1 }, () => new Array(m + 1));
  D[0][0] = 0;
  for (let i = 0; i <= n; i++) for (let j = 0; j <= m; j++) {
    if (D[i][j] === Infinity) continue;
    for (const [a, b] of SHAPES) {
      if (i + a > n || j + b > m) continue;
      const c = D[i][j] + cost(i, j, a, b);
      if (c < D[i + a][j + b]) { D[i + a][j + b] = c; from[i + a][j + b] = [a, b]; }
    }
  }
  const rows = [];
  for (let i = n, j = m; i || j;) {
    const [a, b] = from[i][j];
    rows.unshift({ la: la.slice(i - a, i), en: en.slice(j - b, j) });
    i -= a; j -= b;
  }
  return rows;
}

// --- HTML ----------------------------------------------------------------------
export const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

export const noteLabel = (id) => (id.startsWith("tr-") ? "tr." : id.match(/^p\d+[a-z]*-(.+)$/)?.[1] ?? id);

/** `ns` keeps ids unique when several units share a page; `refs` false drops note markers (guide pages). */
export function inline(text, { ns = "", refs = true, seen } = {}) {
  const re = /(\\\*)|<!--\s*page\s+(\d+)\s*-->|\[\^([^\]]+)\]|\*\*((?:[^*]|\*(?!\*))+)\*\*|\*([^*]+)\*|<!--[\s\S]*?-->/g;
  let out = "", last = 0, m;
  while ((m = re.exec(text))) {
    out += esc(text.slice(last, m.index));
    if (m[1]) out += "*";
    else if (m[2]) out += refs ? `<span class="pg" title="Quaracchi page ${m[2]}">${m[2]}</span>` : "";
    else if (m[3]) out += refs ? `<a class="fn${m[3].startsWith("tr-") ? " tr" : ""}" href="#fn-${ns}${esc(m[3])}">${esc(noteLabel(m[3]))}</a>` : "";
    else if (m[4]) out += `<strong>${inline(m[4], { ns, refs })}</strong>`;
    else if (m[5]) out += `<em>${inline(m[5], { ns, refs })}</em>`;
    last = re.lastIndex;
  }
  return (out + esc(text.slice(last))).replace(/\*\*/g, ""); // an unpaired `**` in the source is dropped, not printed
}
export const lines = (t, o) => t.split(/\n\n+/).map((p) => p.split("\n").map((l) => inline(l, o)).join("<br>")).join("<br><br>");
export const plain = (s) =>
  s.replace(/<!--[\s\S]*?-->|\[\^[^\]]*\]/g, "").replace(/\\\*/g, "\u0001").replace(/[*_]/g, "").replace(/\u0001/g, "*").replace(/\s+/g, " ").trim();

function outline(text, o) {
  let html = "", depth = -1;
  for (const l of text.split("\n")) {
    const m = l.match(/^( *)- (.*)$/);
    if (!m) continue;
    const d = Math.min(Math.floor(m[1].length / 2), depth + 1);
    if (d > depth) html += "<ul><li>";
    else html += "</li></ul>".repeat(depth - d) + "</li><li>";
    depth = d;
    html += inline(m[2], o);
  }
  return `<div class="outline">${html}${"</li></ul>".repeat(depth + 1)}</div>`;
}

export function block(b, o) {
  if (b.t === "h") { const L = Math.min(b.level, 4); return `<h${L} class="sec">${inline(b.text, o)}</h${L}>`; }
  if (b.t === "outline") return outline(b.text, o);
  if (b.t === "rule") return "<hr>";
  if (b.t === "quote") {
    if (/ {2,}\n/.test(b.text)) return `<blockquote class="verse">${b.text.split(/ {2,}\n/).map((l) => `<span>${inline(l.replace(/\n/g, " "), o)}</span>`).join("")}</blockquote>`;
    return `<blockquote>${b.text.split(/\n\s*\n/).map((p) => inline(p, o)).join("<br><br>")}</blockquote>`;
  }
  return `<p>${inline(b.text, o)}</p>`;
}

const isConclHead = (b) => b.t === "h" && /^\(?conclusi/i.test(plain(b.text));
const isConclInline = (b) => /^\(?\*{0,3}\(?conclusi(o|on)\b/i.test(b.text.replace(/<!--[\s\S]*?-->/g, "")) && b.t !== "h";

/** Rows for one unit, each { html, ids, heading } ready to print. */
export function renderUnit(q, ids, ns = "") {
  const rows = align(toBlocks(q.latin), toBlocks(q.english));
  let h = 0, conclNext = false;
  const usedN = new Set();
  const heads = [];
  const out = rows.map((r) => {
    const laH = r.la.filter((b) => b.t === "h");
    const my = laH.map(() => ids[h++]);
    laH.forEach((b, k) => {
      const e = r.en.filter((x) => x.t === "h")[k];
      heads.push({ id: ns + my[k], label: plain((e ?? b).text) });
    });
    const all = [...r.la, ...r.en];
    let cls = "";
    if (all.some(isConclHead)) { conclNext = all.every((b) => b.t === "h"); cls = " concl-head"; if (!conclNext) cls += " concl"; }
    else if (all.some(isConclInline)) cls = " concl";
    else if (conclNext) { cls = " concl"; conclNext = false; }
    if (all.length && all.every((b) => b.t === "h")) cls += " heads";
    const num = r.la.map(numOf).find(Boolean) ?? r.en.map(numOf).find(Boolean);
    let pid = "";
    if (num && q.paragraphs && +num >= q.paragraphs[0] && +num <= q.paragraphs[1] && !usedN.has(num)) { usedN.add(num); pid = `n-${num}`; }
    const [first, ...more] = [...my.map((x) => ns + x), ...(pid ? [ns + pid] : [])];
    const o = { ns };
    return `<div class="row${cls}"${first ? ` id="${first}"` : ""}>${more.map((x) => `<i id="${x}"></i>`).join("")}` +
      `<div class="la" lang="la">${r.la.map((b) => block(b, o)).join("")}</div><div class="en">${r.en.map((b) => block(b, o)).join("")}</div></div>`;
  });
  if (q.latinScholion || q.englishScholion) {
    const sid = ns + (ids.includes("scholion") ? "scholion-2" : "scholion");
    out.push(`<div class="row scholion-head" id="${sid}"><div class="la" lang="la"><h3 class="sec">Scholion</h3></div><div class="en"><h3 class="sec">Editors’ scholion</h3></div></div>`);
    heads.push({ id: sid, label: "Editors’ scholion" });
    for (const r of align(toBlocks(q.latinScholion), toBlocks(q.englishScholion)))
      out.push(`<div class="row scholion"><div class="la" lang="la">${r.la.map((b) => block(b, { ns })).join("")}</div><div class="en">${r.en.map((b) => block(b, { ns })).join("")}</div></div>`);
  }
  return { html: out.join("\n"), heads };
}

export function renderNotes(q, ns = "") {
  const li = (e) => {
    const label = e.unanchored ? `p. ${e.id.match(/^p(\d+)/)?.[1]}` : noteLabel(e.id);
    return `<li id="fn-${ns}${esc(e.id)}"><b>${esc(label)}</b><div>${e.en ? `<div class="en">${lines(e.en, { ns })}</div>` : ""}${e.la ? `<div class="la" lang="la">${lines(e.la, { ns })}</div>` : ""}</div></li>`;
  };
  const ap = q.apparatus ?? [];
  const tr = ap.filter((e) => e.id.startsWith("tr-"));
  const ed = [...ap.filter((e) => e.unanchored), ...ap.filter((e) => !e.unanchored && !e.id.startsWith("tr-"))];
  return (ed.length ? `<h2>Notes of the Quaracchi editors</h2><ol>${ed.map(li).join("")}</ol>` : "") +
    (tr.length ? `<h2>Translator’s notes</h2><ol>${tr.map(li).join("")}</ol>` : "");
}

/** The printed one-sentence answer, as text; null when the question has none we can find. */
export function conclusio(q) {
  const bs = toBlocks(q.english);
  for (let i = 0; i < bs.length; i++) {
    if (isConclHead(bs[i])) { const n = bs[i + 1]; if (n && n.t !== "h") return plain(n.text).replace(/^conclusi(on|o)\.?\s*/i, ""); }
    if (isConclInline(bs[i])) {
      const t = plain(bs[i].text).replace(/^\(?conclusi(on|o)\s*[.:]?\)?\s*/i, "");
      if (t.length > 8) return t;
      if (bs[i + 1] && bs[i + 1].t !== "h") return plain(bs[i + 1].text);
    }
  }
  return null;
}
