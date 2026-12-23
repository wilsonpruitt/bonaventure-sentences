/**
 * Pre-build script: reads Latin chunks and translations from the repo,
 * outputs a single content.json that the Next.js app imports at build time.
 *
 * This avoids filesystem reads from parent directories at build time,
 * which fails on Vercel where the deploy root is site/.
 */

import fs from "fs";
import { assignAddresses } from "./lib/addresses.mjs";
import path from "path";
import { fileURLToPath } from "url";
import SERMON_DAYS from "./lib/sermon-days.json" with { type: "json" };

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const SITE_DIR = path.resolve(__dirname, "..");
const REPO_ROOT = path.resolve(SITE_DIR, "..");

// Scan all volume dirs; each dir's files declare their own `book:` in frontmatter.
const VOL_DIRS = ["vol1", "vol2", "vol3", "vol4", "vol5", "vol6", "vol7", "vol8", "vol9"]
  .map((v) => path.join(REPO_ROOT, v))
  .filter((p) => fs.existsSync(p));
const TRANS_DIR = path.join(REPO_ROOT, "translations", "vol1");
const OUT_FILE = path.join(SITE_DIR, "src", "data", "content.json");

function parseFrontmatter(content) {
  const match = content.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
  if (!match) return { meta: {}, body: content };
  const meta = {};
  for (const line of match[1].split("\n")) {
    const m = line.match(/^(\w+):\s*"?([^"]*)"?\s*$/);
    if (m) meta[m[1]] = m[2];
  }
  return { meta, body: match[2] };
}

// Match a section header at either h2 (##) or h3 (###). Legacy format uses
// ### Latin / ### English / ### Notes in separate files; new unified format
// uses ## Latin / ## English / ## Apparatus / ## Notes in a single file.
function extractSection(body, header) {
  const h3 = body.match(new RegExp(`### ${header}\\n([\\s\\S]*?)(?=\\n### |\\n## |$)`));
  if (h3) return cleanSection(h3[1]);
  const h2 = body.match(new RegExp(`## ${header}\\n([\\s\\S]*?)(?=\\n## |$)`));
  if (h2) return cleanSection(h2[1]);
  return "";
}

// Extract a language block and split off a trailing ### Scholion subsection if
// present. Returns { body, scholion } as normalized strings. Page-break
// comments and [^N] footnote markers are PRESERVED — the client reader now
// handles them.
function extractLanguageBlock(body, header) {
  // Only terminate on known sibling-section headings, not arbitrary `## ` subheadings
  // (e.g. `## Commentarius in Distinctionem V` inside a Latin block).
  const sentinel = `\\n## (?:Latin|English|Apparatus|Notes|Scholion|---)`;
  let raw = "";
  const h2 = body.match(
    new RegExp(`## ${header}\\n([\\s\\S]*?)(?=${sentinel}|$)`)
  );
  if (h2) {
    raw = h2[1];
  } else {
    const h3 = body.match(
      new RegExp(`### ${header}\\n([\\s\\S]*?)(?=\\n### |${sentinel}|$)`)
    );
    if (h3) raw = h3[1];
  }
  if (!raw) return { body: "", scholion: "" };
  const scholionMatch = raw.match(/\n### Scholion\n([\s\S]*)$/);
  const bodyText = scholionMatch ? raw.slice(0, scholionMatch.index) : raw;
  const scholion = scholionMatch ? scholionMatch[1] : "";
  return { body: cleanSection(bodyText), scholion: cleanSection(scholion) };
}

// Parse the ## Apparatus section into structured entries. Each entry is a
// markdown footnote definition of the form:
//   [^1]: **La** — <latin apparatus text><br>
//         **En** — <english translation>
function parseApparatus(body) {
  const app = body.match(/## Apparatus\n([\s\S]*?)(?=\n## |$)/);
  if (!app) return [];
  // Append a sentinel entry so the lookahead reliably terminates the last
  // real entry without needing to match end-of-string.
  // A `---` rule between the last entry and `## Notes` is not part of that entry
  // (ruling (c), Vol VI Ecclesiastes work-close gate, 2026-10-11).
  const { rest, unanchored } = extractUnanchoredBlocks(app[1]);
  const text = rest.replace(/\n\s*-{3,}\s*$/, "") + "\n[^__SENTINEL__]:";
  const entries = [...unanchored];
  const re =/\[\^([^\]]+)\]:\s*([\s\S]*?)(?=\n\[\^[^\]]+\]:)/g;
  let m;
  while ((m = re.exec(text)) !== null) {
    if (m[1] === "__SENTINEL__") break;
    const id = m[1];
    const content = m[2];
    const laMatch = content.match(/\*\*La\.?\*\*\s*(?:[—–-]\s*)?([\s\S]*?)(?=\*\*En\.?\*\*|$)/);
    const enMatch = content.match(/\*\*En\.?\*\*\s*(?:[—–-]\s*)?([\s\S]*)$/);
    entries.push({
      id,
      la: laMatch ? cleanApparatusEntry(laMatch[1]) : "",
      en: enMatch ? cleanApparatusEntry(enMatch[1]) : "",
    });
  }
  return entries;
}

// Unanchored editorial notes (Vol VIII ruling 68, 2026-11-27). Quaracchi
// occasionally prints a register note with no numeral and no body anchor; the
// chunk carries it in `## Apparatus` as a block of the form
//   **Unanchored, p. N[ — caption]** (description): **La.** <text>
//   [further Latin paragraphs]
//        **En.** <text>
//   [further English paragraphs]
// before or among the `[^id]:` defs (`bon-praec-c6` p. 526,
// `bon-sol-c4-n20-27` p. 67). Each becomes
// `{ id: "p<N>-ed", la, en, unanchored: true }`, with paragraph breaks kept as
// "\n\n". The block runs to the next def, the next such block, or the end.
// Returns the apparatus text with the blocks removed, so a block standing
// among the defs is not swallowed into the def before it.
function extractUnanchoredBlocks(appText) {
  const unanchored = [];
  const blockRe =
    /(^|\n)\*\*Unanchored, p\. (\d+)[^*]*\*\*([\s\S]*?)(?=\n\[\^[^\]]+\]:|\n\*\*Unanchored, p\. |\n\s*-{3,}\s*$|$)/g;
  const rest = appText.replace(blockRe, (_all, lead, page, content) => {
    const laMatch = content.match(/\*\*La\.?\*\*\s*([\s\S]*?)(?=\*\*En\.?\*\*|$)/);
    const enMatch = content.match(/\*\*En\.?\*\*\s*([\s\S]*)$/);
    unanchored.push({
      id: `p${page}-ed`,
      la: laMatch ? cleanParagraphs(laMatch[1]) : "",
      en: enMatch ? cleanParagraphs(enMatch[1]) : "",
      unanchored: true,
    });
    return lead;
  });
  return { rest, unanchored };
}

// Like cleanApparatusEntry, but keeps paragraph breaks ("\n\n") — used only
// for unanchored editorial notes, whose paragraphs are the printed ones.
function cleanParagraphs(text) {
  return text
    .split(/\n\s*\n/)
    .map((p) => cleanApparatusEntry(p))
    .filter(Boolean)
    .join("\n\n");
}

// Hard breaks (two trailing spaces) are kept as "\n" — the only line structure
// an apparatus half keeps (Vol VIII ruling 214: p. 128 n. 3's brace schema). A
// blank line directly before a hard-broken line opens that display on its own
// line. Text without hard breaks collapses exactly as before.
function cleanApparatusEntry(text) {
  return text
    .replace(/<br>\s*/g, " ")
    .replace(/\n[ \t]*\n[ \t]*(?=[^\n]*? {2,}\n)/g, "\u0000")
    .replace(/ {2,}\n\s*/g, "\u0000")
    .replace(/\s+/g, " ")
    .replace(/ *\u0000 */g, "\n")
    .trim();
}

// Preserves page-break comments and [^N] markers; only normalizes whitespace.
function cleanSection(text) {
  return text.replace(/\n{3,}/g, "\n\n").trim();
}

function parseTranslationFile(content) {
  // Legacy translations/vol1/*.md files use ### English / ### Notes headers.
  const englishMatch = content.match(/### English\n([\s\S]*?)(?=\n### Notes|$)/);
  const notesMatch = content.match(/### Notes\n([\s\S]*)$/);
  return {
    english: englishMatch ? cleanSection(englishMatch[1]) : "",
    notes: notesMatch ? notesMatch[1].trim() : "",
  };
}

// Front-matter chunk types for the Sentences books (vol1–4). These sit BEFORE
// Distinction I and so carry `distinctio: 0`, which the prolegomena skip below
// would otherwise drop — the mechanism that kept all four books' Proemia out of
// the corpus until 2026-08-19. Keep this set tight: the skip is what stops
// vol1/bon-sent-I-proleg.md (a bare 77k-word OCR dump with no `type:`) from
// publishing itself, so only named, deliberately-built types are exempted.
// `praelocutio` is BOOK II ONLY and is deliberately a type of its own, not a
// second `proemium`: Vol II prints TWO display-headed units before the Master's
// text — the PRAELOCUTIO (pp.1–3, which Quaracchi's own p.1 n.1 says remained
// unpublished until their edition) and then the PROOEMIUM (pp.3–6). Folding the
// first into the second would bury the *pauper et tenuis compilator* passage
// inside a chunk titled "Proemium" and would print two "Proemium" entries in one
// division. Do NOT generalize it — like `-sN-` sectio in Vol IV d.49, it exists
// in exactly one place. (2026-08-20)
//
// ★★ `quaestio` IS IN THIS SET AND THAT IS ONLY SAFE BECAUSE OF `declaredType`
// (2026-08-20, at bon-sent-I-proem-q1). BOOK I — alone among the four — prints
// numbered questions in its front matter: QUAESTIONES PROOEMII I–IV, pp. 6–15,
// which Quaracchi themselves cite as `I. Sent. q. 4. Prooemii`. They are real
// quaestio chunks at distinctio 0 and have to publish.
//
// ⛔ THE TRAP, WHICH IS WORTH READING BEFORE TOUCHING THIS SET. The skip below
// kept vol1/bon-sent-I-proleg.md (a bare 77k-word OCR dump) out of the corpus —
// but NOT because the dump failed a type test on its merits. It declares no
// `type:` at all, and `chunkMeta.type` defaults to `"quaestio"`; the dump was
// excluded only because `"quaestio"` happened to be absent from this set.
// Adding `quaestio` to the set while testing the DEFAULTED type would therefore
// have published the dump silently, on the very commit that admitted Book I's
// questions. `declaredType` is the raw frontmatter value and is `undefined`
// when the file declares none, so the guard now tests what it actually means:
// a deliberately-typed chunk. Do not collapse the two back together.
//
// ⚠ `divisio` and `dubia` are deliberately NOT here yet. Book I's front also
// holds a COMMENTARIUS IN PROLOGUM MAGISTRI (pp. 22–25, divisio textus + dubia
// in three parts), but that unit has not been read at the plate and its chunk
// shape is not fixed. Add them when it is built, with titles that say
// "Prologus", not "Proemium" — it comments the Master's prologue, not the
// proemium. Same discipline as `-sN-` sectio: no convention before its case.
const SENTENCES_FRONT_TYPES = new Set([
  "praelocutio",
  "proemium",
  "capitula",
  "littera",
  "quaestio",
  // Book I only: COMMENTARIUS IN PROLOGUM MAGISTRI (pp. 22-25) — Bonaventure's
  // commentary on Lombard's prologue, which stands before d.1 and so carries
  // `distinctio: 0`. Books II-IV have no counterpart (Lombard prefixes a
  // prologue only to Book I).
  "commentary",
]);
const isSentencesFront = (meta) =>
  meta.distinctio === 0 &&
  meta.declaredType !== undefined &&
  SENTENCES_FRONT_TYPES.has(meta.declaredType);

function buildQuestionTitle(meta) {
  // Front matter names itself — there is no "Dist. 0" to breadcrumb against.
  if (isSentencesFront(meta)) {
    if (meta.declaredType === "praelocutio") return "Praelocutio";
    if (meta.declaredType === "proemium") return "Proemium";
    if (meta.declaredType === "capitula") return "Capitula";
    if (meta.declaredType === "littera") return "Textus Magistri";
    if (meta.declaredType === "commentary") return "Prologus, Commentarius";
    // Book I's prooemial questions. Quaracchi's own address for them is
    // `q. N. Prooemii`, so the number is the whole point of the label; a bare
    // "Proemium" would print five identical entries in one division.
    if (meta.declaredType === "quaestio" && meta.quaestio) {
      return `Proemium, Q. ${meta.quaestio}`;
    }
    return "Proemium";
  }
  const parts = [`Dist. ${meta.distinctio}`];
  if (meta.pars !== undefined) parts.push(`Part ${meta.pars}`);
  if (meta.articulus) parts.push(`Art. ${meta.articulus}`);
  if (meta.type === "quaestio" && meta.quaestio) {
    parts.push(`Q. ${meta.quaestio}`);
  } else if (meta.type === "dubia") {
    parts.push("Dubia");
  } else if (meta.type === "divisio") {
    parts.push("Divisio Textus");
  }
  return parts.join(", ");
}

const BOOK_TITLES = {
  1: "Book I: On the Mystery of the Trinity",
  2: "Book II: On the Creation of Things",
  3: "Book III: On the Incarnation of the Word",
  4: "Book IV: On the Sacraments",
};

// ---------------------------------------------------------------------------
// Vol V+ works registry. From Tome V onward each Quaracchi volume holds
// multiple independent works; a chunk declares `work: <slug>` in frontmatter
// and this registry supplies its book id, display metadata, and division
// titles. Book ids continue the integer sequence after the four Sentences
// books. A chunk's `division:` int is the distinctio-equivalent grouping key
// (0 is allowed for a prologue — the vol1–4 "skip distinctio 0" rule does
// not apply to work chunks).
// A tome that holds several independent works gets its own container entry in
// the browse UI, so the Opera Omnia's volume sequence still reads 1-2-3-4-5
// instead of degenerating into one top-level row per work. Tomes I-IV are a
// single work each and need no entry — their Book IS the tome.
const TOMES = {
  5: { title: "Book V: Opuscula Theologica", initial: "5" },
  6: { title: "Book VI: Commentarii in Sacram Scripturam I", initial: "6" },
  // Tome VII title page: "COMMENTARIUS IN EVANGELIUM S. LUCAE — TOMUS VII"
  // (Lucam p. 27 gate, ruling 25, Wilson 2026-11-14). Holds Luke now; the
  // Appendix works (Threni, Oratio Dominica) join it after Luke closes.
  7: { title: "Book VII: Commentarius in Evangelium S. Lucae", initial: "7" },
  // Tome VIII title page: "OPUSCULA VARIA AD THEOLOGIAM MYSTICAM ET RES
  // ORDINIS" (archive.org doctorisseraphic08bona; build-progress.mjs's
  // VOLUME_EXTENT[8].identity). Added with bon-trip-c1, the tome's first chunk,
  // as the minimum the browse/tome pages need. The Classis I / Classis II /
  // Appendix headings of Vol VIII ruling 6 are carried per work, as
  // `classis` on each WORKS entry (rulings 20, 73, 103), and rendered on
  // /tome/8 as a heading wherever the value changes; build-progress.mjs's
  // VOL8_WORKS carries the same string for /progress.
  8: { title: "Book VIII: Opuscula varia ad theologiam mysticam et res Ordinis", initial: "8" },
  // Vol IX ruling 5: each of the edition's four sections is a work, a liturgical
  // day is its division, a sermon is a chunk.
  9: { title: "Book IX: Sermones de tempore, de sanctis, de B. Virgine Maria et de diversis", initial: "9" },
};

// Factual header for each work's landing page (SITE-PLAN Phase 1; Wilson,
// 2026-11-06: factual headers only, no editorial introduction). `titleEn` is
// the English title frozen at the work's pilot (repo CLAUDE.md) where one was
// frozen; the four Vol VI titles marked (descriptive) were never frozen and are
// plain descriptions. `unit` is the noun for one chunk of the work, singular
// and plural, replacing the Sentences-shaped "question" in counts.
const WORK_FACTS = {
  breviloquium: { titleEn: "Breviloquium", genre: "Theological compendium", unit: ["chapter", "chapters"] },
  itinerarium: { titleEn: "The Journey of the Mind into God", genre: "Treatise", unit: ["chapter", "chapters"] },
  "de-reductione": { titleEn: "On the Reduction of the Arts to Theology", genre: "Treatise", unit: ["text", "texts"] },
  hexaemeron: { titleEn: "Collations on the Hexaëmeron", genre: "Collationes (a reportatio)", unit: ["collation", "collations"] },
  "septem-donis": { titleEn: "Collations on the Seven Gifts of the Holy Spirit", genre: "Collationes (a reportatio)", unit: ["collation", "collations"] },
  "decem-praeceptis": { titleEn: "Collations on the Ten Commandments", genre: "Collationes (a reportatio)", unit: ["collation", "collations"] },
  "scientia-christi": { titleEn: "Disputed Questions on the Knowledge of Christ", genre: "Disputed questions", unit: ["question", "questions"] },
  "mysterio-trinitatis": { titleEn: "Disputed Questions on the Mystery of the Trinity", genre: "Disputed questions", unit: ["article", "articles"] },
  "perfectione-evangelica": { titleEn: "Disputed Questions on Evangelical Perfection", genre: "Disputed questions", unit: ["article", "articles"] },
  "sermones-selecti": { titleEn: "Selected Sermons on Theological Matters", genre: "Sermons", unit: ["sermon", "sermons"] },
  ecclesiasten: { titleEn: "Commentary on Ecclesiastes", genre: "Scripture commentary", unit: ["pericope", "pericopes"] }, // (descriptive)
  sapientiam: { titleEn: "Commentary on the Book of Wisdom", genre: "Scripture commentary", unit: ["pericope", "pericopes"] }, // (descriptive)
  ioannem: { titleEn: "Commentary on the Gospel of John", genre: "Scripture commentary", unit: ["pericope", "pericopes"] }, // (descriptive)
  "collationes-ioannem": { titleEn: "Collations on the Gospel of John", genre: "Collationes", unit: ["chapter", "chapters"] }, // (descriptive)
  lucam: { titleEn: "Commentary on the Gospel of Luke", genre: "Scripture commentary", unit: ["pericope", "pericopes"] }, // frozen, Vol VII ruling 12
  threnos: { titleEn: "Exposition of the Lamentations of Jeremias the Prophet", genre: "Scripture commentary", unit: ["pericope", "pericopes"] }, // Vol VII Appendix, rulings 160-161
  "oratio-dominica": { titleEn: "Exposition of the Lord’s Prayer", genre: "Scripture commentary", unit: ["text", "texts"] }, // Vol VII Appendix, ruling 172 (one chunk, the De reductione's unit)
  "triplici-via": { titleEn: "On the Threefold Way", genre: "Mystical treatise", unit: ["chapter", "chapters"] }, // Vol VIII ruling 15 (subtitle "The Fire of Love", alias Incendium amoris)
  soliloquium: { titleEn: "Soliloquy on the Four Mental Exercises", genre: "Mystical dialogue", unit: ["chapter", "chapters"] }, // Vol VIII ruling 50
  "lignum-vitae": { titleEn: "The Tree of Life", genre: "Mystical treatise", unit: ["mystery", "mysteries"] }, // Vol VIII rulings 80, 87
  "quinque-festivitatibus": { titleEn: "On the Five Feasts of the Child Jesus", genre: "Mystical treatise", unit: ["feast", "feasts"] }, // Vol VIII rulings 110, 115
  "praeparatione-missam": { titleEn: "Treatise on Preparation for Mass", genre: "Treatise", unit: ["chapter", "chapters"] }, // Vol VIII rulings 136, 143
  "perfectione-vitae-sorores": { titleEn: "On the Perfection of Life, to the Sisters", genre: "Mystical treatise", unit: ["chapter", "chapters"] }, // Vol VIII rulings 161, 169
  "regimine-animae": { titleEn: "On the Governance of the Soul", genre: "Mystical treatise", unit: ["text", "texts"] }, // Vol VIII rulings 189, 199 (one chunk, the oratio-dominica unit)
  "sex-alis-seraphim": { titleEn: "On the Six Wings of the Seraph", genre: "Mystical treatise", unit: ["chapter", "chapters"] }, // Vol VIII rulings 223, 231
  "officium-passione": { titleEn: "Office of the Passion of the Lord", genre: "Liturgical office", unit: ["hour", "hours"] }, // Vol VIII ruling 258 (one chunk; the unit names the eight hours of the countLabel)
  "vitis-mystica": { titleEn: "The Mystical Vine, or Treatise on the Passion of the Lord", genre: "Passion meditation", unit: ["chapter", "chapters"] }, // Vol VIII ruling 294
  "apologia-pauperum": { titleEn: "Apology for the Poor against the Calumniator", genre: "Apologetic treatise", unit: ["chapter", "chapters"] }, // Vol VIII rulings 357-361 (title proposed at bon-apol-prol: not frozen by a ruling)
  "tribus-quaestionibus": { titleEn: "Letter on Three Questions to an Unnamed Master", genre: "Letter", unit: ["text", "texts"] }, // Vol VIII rulings 389-390 (one chunk, the regimine-animae unit)
  "determinationes-quaestionum": { titleEn: "Determinations of Questions concerning the Rule of the Friars Minor", genre: "Questions", unit: ["question", "questions"] }, // Vol VIII rulings 414-417 (eight chunks of whole quaestiones; the citation unit is `p. I. q. N` / `p. II. q. N`)
  "quare-fratres-minores": { titleEn: "Why the Friars Minor Preach and Hear Confessions", genre: "Treatise", unit: ["text", "texts"] }, // Vol VIII rulings 442-443 (the body and its Additamentum, two chunks)
  "sandaliis-apostolorum": { titleEn: "Letter on the Sandals of the Apostles", genre: "Letter", unit: ["text", "texts"] }, // Vol VIII rulings 468-476 (one chunk)
  "expositio-regulae": { titleEn: "Exposition on the Rule of the Friars Minor", genre: "Commentary", unit: ["chapter", "chapters"] }, // Vol VIII rulings 489-500 (ten chunks; the citation unit is `c. N n. M`)
  "sermo-super-regulam": { titleEn: "Sermon on the Rule of the Friars Minor", genre: "Sermon", unit: ["text", "texts"] }, // Vol VIII rulings 517-527 (two chunks, split at nn. 22 | 23; the citation unit is `n. N`)
  "constitutiones-narbonenses": { titleEn: "General Constitutions of Narbonne", genre: "Legislation", unit: ["rubric", "rubrics"] }, // Vol VIII rulings 542-553 (six chunks; Rubr. N is the cite unit, paragraphs unnumbered)
  "epistolae-officiales": { titleEn: "Official Letters", genre: "Letters", unit: ["letter", "letters"] }, // Vol VIII rulings 572-580 (one chunk, bon-epoff; seven letters, I-II paragraphs 1-5, III-VII unnumbered)
  "regula-novitiorum": { titleEn: "Rule for Novices", genre: "Manual", unit: ["chapter", "chapters"] }, // Vol VIII rulings 597-605 (four chunks; Cap. N, ¶ M is the cite unit, paragraphs restart in each chapter)
  "viginti-quinque-memorialia": { titleEn: "Epistle Containing Twenty-Five Memorials", genre: "Letter", unit: ["memorial", "memorials"] }, // Vol VIII rulings 618-627 (two chunks, bon-memor-prol and bon-memor-spec; Prologus + 25 memorials; the cite unit is the memorial number)
  "imitatione-christi": { titleEn: "Epistle on the Imitation of Christ", genre: "Letter", unit: ["paragraph", "paragraphs"] }, // Vol VIII rulings 639-648 (one chunk, bon-imit; sixteen numbered paragraphs + three unnumbered paragraphs and a closing paragraph; the cite unit is the paragraph number; attribution minus-certum, ruling 643)
  "legenda-maior": { titleEn: "The Major Life of Saint Francis", genre: "Life", unit: ["chapter", "chapters"] }, // Vol VIII rulings 659-669 (eleven chunks, bon-leg-*; Cap. N, ¶ M is the cite unit, paragraphs restart in each chapter; the Miracula by section; "Major Life", never "Legend", ruling 661)
  "legenda-minor": { titleEn: "The Minor Life of Saint Francis", genre: "Life", unit: ["lesson", "lessons"] }, // Vol VIII rulings 680-693 (Opusc. XXIV, four chunks bon-legm-*; seven titled sections of nine lessons, unnumbered in print; the cite unit is the lesson within its section, `Section N, Lesson M`; section ordinal = the chunk's `sections:` range; "Minor Life", ruling 684)
  "collatio-contemptu-saeculi": { titleEn: "Collation on Contempt of the World", genre: "Collation", unit: ["paragraph", "paragraphs"] }, // Vol VIII Appendix pilot, rulings 708-720 (Appendix Opusc. IV, one chunk, bon-ccs; eleven numbered paragraphs; dubium)
  "compendium-virtute-humilitatis": { titleEn: "Compendium on the Virtue of Humility", genre: "Compendium", unit: ["paragraph", "paragraphs"] }, // Vol VIII Appendix Opusc. V, one chunk, bon-cvh; Divisio + three chapters (paragraph numbers restart per chapter); dubium
  "speculum-disciplinae": { titleEn: "The Mirror of Discipline", genre: "Speculum", unit: ["chapter", "chapters"] }, // Vol VIII Appendix Opusculum I, pp. 583-622 (twelve chunks, `bon-spd-prol-c1-2` through `bon-spd-p2-c4-6`: Prologus, Pars I Cap. I-XXXII, Pars II Cap. I-VI to the Explicit; COMPLETE, gate pending)
  "speculum-conscientiae": { titleEn: "The Mirror of Conscience (or of the Soul)", genre: "Speculum", unit: ["chapter", "chapters"] }, // Vol VIII Appendix Opusculum II, pp. 623-645 (chunk 1 = Prooemium; chunks 2-3 = Cap. I, `-c1-a`/`-c1-b`; chunk 4 = Cap. II, `-c2`; chunks 5-6 = Cap. III, `-c3-a`/`-c3-b`; chunk 7 = Epilogus, `-epilogus`)
  "summa-gradibus-virtutum": { titleEn: "Summa of the Degrees of Virtues", genre: "Summa", unit: ["chapter", "chapters"] }, // Vol VIII Appendix Opusculum III, pp. 646-654 (chunks 1-3 of 3)
  "epistola-novitium": { titleEn: "Letter to a Certain Novice, Insolent and Unstable", genre: "Letter", unit: ["paragraph", "paragraphs"] }, // Vol VIII Appendix Opusc. VI, one chunk, bon-enov; eighteen numbered paragraphs (1-18) plus an unnumbered closing paragraph; dubium
  "rhythmica": { titleEn: "Rhythmica", genre: "Hymn", unit: ["strophe", "strophes"] }, // Vol VIII Appendix Opusc. VII, piece I, bon-rhy-laudismus; 39 strophes (Laudismus de sancta cruce), pp. 667-669; later pieces are further divisions
  "sermones-de-tempore": { titleEn: "Sermons for the Seasons", genre: "Sermons", unit: ["sermon", "sermons"] }, // Vol IX rulings 5-6
  "sermones-de-sanctis": { titleEn: "Sermons on the Saints", genre: "Sermons", unit: ["sermon", "sermons"] }, // Vol IX ruling 5
  "sermones-de-beata-virgine": { titleEn: "Sermons on the Blessed Virgin Mary", genre: "Sermons", unit: ["sermon", "sermons"] }, // Vol IX ruling 5
  "sermones-de-diversis": { titleEn: "Sermons on Various Occasions", genre: "Sermons", unit: ["sermon", "sermons"] }, // Vol IX ruling 5
  "ars-concionandi": { titleEn: "The Art of Preaching", genre: "Treatise", unit: ["section", "sections"] }, // Vol IX pp. 8-21 (chunks bon-ars-*; three Partes, paragraphs numbered 1-51 straight through; the cite unit is `n. N`)
};
const SENTENCES_FACTS = { genre: "Commentary on the Sentences of Peter Lombard", unit: ["question", "questions"] };
const SENTENCES_LA = (n) => `Commentarius in ${["I", "II", "III", "IV"][n - 1]} librum Sententiarum`;

// Vol VIII's class headings (ruling 6), as the pilot's work map prints them.
// Must match build-progress.mjs's CLASSIS_I.
const VOL8_CLASSIS_I = "Classis I. Opuscula mystica";
// Classis II: the contents list's own heading (raw L138) and the p. 231 half-title
// ("OPUSCULA AD ORDINEM SPECTANTIA"). Must match build-progress.mjs's CLASSIS_II.
const VOL8_CLASSIS_II = "Classis II. Opuscula ad Ordinem spectantia";

// A sermon's thema verse, in the Scripture index's own keys ("Isai 2:3",
// "Eccli 2:20"), so that index and any future thema index share one address.
const SCRIPTURE_KEYS = new Set(JSON.parse(fs.readFileSync(path.join(REPO_ROOT, "tools", "scripture-books.json"), "utf-8")).books.map((b) => b.key));
function checkThemaRef(meta) {
  const m = meta.thema_ref.match(/^(\S+) \d+:\d+(-\d+)?$/);
  if (!m || !SCRIPTURE_KEYS.has(m[1])) throw new Error(`build-content: ${meta.id} has a bad thema_ref "${meta.thema_ref}"`);
  return meta.thema_ref;
}

// Vol IX: division titles from the day table, Latin then English, so the
// contents of a sermon collection read as a calendar in both languages.
function sermonDivisions(slug) {
  return Object.fromEntries(SERMON_DAYS[slug].map((d) => [d.division, `${d.la} (${d.en})`]));
}

const WORKS = {
  breviloquium: {
    book: 5,
    tome: 5,
    title: "Breviloquium",
    initial: "B",
    divisionLabel: "Parts",
    divisions: {
      0: "Prologus",
      1: "Pars I: De Trinitate Dei",
      2: "Pars II: De creatura mundi",
      3: "Pars III: De corruptela peccati",
      4: "Pars IV: De incarnatione Verbi",
      5: "Pars V: De gratia Spiritus sancti",
      6: "Pars VI: De medicina sacramentali",
      7: "Pars VII: De statu finalis iudicii",
    },
  },
  itinerarium: {
    book: 6,
    tome: 5,
    title: "Itinerarium mentis in Deum",
    initial: "I",
    divisionLabel: "Chapters",
    divisions: {
      0: "Prologus",
      1: "Cap. I: De gradibus ascensionis in Deum et de speculatione ipsius per vestigia eius in universo",
      2: "Cap. II: De speculatione Dei in vestigiis suis in hoc sensibili mundo",
      3: "Cap. III: De speculatione Dei per suam imaginem naturalibus potentiis insignitam",
      4: "Cap. IV: De speculatione Dei in sua imagine donis gratuitis reformata",
      5: "Cap. V: De speculatione divinae unitatis per eius nomen primarium, quod est esse",
      6: "Cap. VI: De speculatione beatissimae Trinitatis in eius nomine, quod est bonum",
      // Settled at bon-itin-c7 (2026-08-14) against the IN-PLACE heading on
      // p. 312 — the only witness that is the text. This is the VOLUME INDEX's
      // form; the capitula table transposes `totaliter` (…per excessum
      // totaliter transeunte) and that reading is recorded at bon-itin-capitula
      // as transmitted text. Do not restore the table's form here.
      7: "Cap. VII: De excessu mentali et mystico, in quo requies datur intellectui, affectu totaliter in Deum per excessum transeunte",
      8: "Scholion",
    },
  },
  // A work that the edition itself does not divide. Quaracchi print it as 26
  // numbered paragraphs of continuous prose with no capitula and no headings,
  // and the volume's own index gives it ONE line with no sub-entries (where the
  // Itinerarium above it is indexed capitulum by capitulum and the Hexaemeron
  // below it collatio by collatio). The `Pars I.`/`Pars 2.` that appear beside
  // the text are MARGINAL glosses — the editors' running outline — and are
  // trimmed to the chunk's Marginalia list like every other gloss. So the work
  // is one chunk, and division 1 is the whole of it. See
  // manual-review/de-reductione-plate-scouting.md for the full argument.
  "de-reductione": {
    book: 7,
    tome: 5,
    title: "De reductione artium ad theologiam",
    initial: "R",
    divisionLabel: "Opusculum",
    divisions: {
      1: "De reductione artium ad theologiam",
    },
  },
  // The largest work in Vol V: 23 collationes + a work-level Scholion, a
  // reportatio. The collatio is the division the edition annotates (COLLATIO I
  // carries apparatus anchor 1) and Quaracchi's own citation unit
  // ("Hexaem. coll. N. n. M"), so it is the chunk unit. NOT the *visiones*:
  // the index describes the collationes as tractationes of four visions, but a
  // grep of the whole work returns ZERO `VISIO` headings in the body — they
  // are a description of the matter, not a printed division (the same class as
  // de-reductione's marginal `Pars`). Division titles are added ONE AT A TIME
  // as each chunk is built, each verified against the IN-PLACE printed subtitle
  // rather than copied out of the volume index — the Itinerarium's Cap. VII
  // title question is why. See manual-review/hexaemeron-pilot-scouting.md.
  hexaemeron: {
    book: 11,
    tome: 5,
    title: "Collationes in Hexaëmeron",
    initial: "H",
    divisionLabel: "Collationes",
    divisions: {
      1: "Collatio I: De qualitatibus in auditoribus divini verbi requisitis et de Christo omnium scientiarum medio",
      2: "Collatio II: De plenitudine sapientiae, in qua sermo terminandus est, scilicet de sapientiae porta et forma",
      3: "Collatio III: De plenitudine intellectus, quatenus est clavis contemplationis per intellectum Verbi increati, incarnati et inspirati",
      4: "Collatio IV: De visione prima, quae est intelligentiae per naturam inditae, tractatio prima",
      5: "Collatio V: De prima visione tractatio secunda, quae est de tertio radio sive de veritate morum, et de sapientia contemplationis",
      6: "Collatio VI: De prima visione tractatio tertia, quae est de prima virtutum causa exemplari, de virtutibus exemplaribus et de cardinalibus inde fluentibus",
      7: "Collatio VII: De prima visione tractatio quarta, quae est de triplici defectu virtutum in philosophis, secundo, de fide sanante, rectificante, ordinante",
      8: "Collatio VIII: De secunda visione, scilicet intelligentiae per fidem sublevatae, tractatio prima, quae agit de altitudine fidei",
      9: "Collatio IX: De secunda visione tractatio secunda, quae est de triplici firmitate fidei",
      10: "Collatio X: De secunda visione tractatio tertia, quae incipit agere de fidei speciositate",
      11: "Collatio XI: De secunda visione tractatio quarta, quae est secunda de speciositate fidei et agit de speculatione Dei trini",
      12: "Collatio XII: De visione secunda tractatio quinta, quae est tertia de speciositate fidei et agit de Deo, ut est exemplar omnium rerum",
      13: "Collatio XIII: De tertia visione, quae est intelligentiae per Scripturam eruditae, tractatio prima, in qua agitur de Scripturae intelligentiis spiritualibus",
      14: "Collatio XIV: De tertia visione tractatio secunda, quae incipit agere de Scripturae figuris sacramentalibus, primo in genere, et deinde de duodecim mysteriis principalibus Christum significantibus",
      15: "Collatio XV: De tertia visione tractatio tertia, quae, continuans praecedentem, primo manifestat, quomodo in duodecim mysteriis principalibus ostendatur etiam antichristus; deinde incipit agere de infinitis caelestibus theoriis germinantibus ex seminibus et fructibus Scripturae",
      16: "Collatio XVI: De tertia visione tractatio quarta, quae prosequitur agere de theoriis ex Scriptura germinantibus, et quidem ratione fructuum in coaptatione temporum, quatenus haec sibi mutuo correspondent; et in specie explicatur comparatio septenarii secundum correspondentiam trium temporum",
      17: "Collatio XVII: De tertia visione tractatio quinta, quae agit de theoriis Scripturae significatis per fructus, scilicet de considerationibus reficientibus intellectum et affectum, et primo quidem de reficientibus intellectum",
      18: "Collatio XVIII: De tertia visione tractatio sexta, quae agit de theoriis Scripturae significatis per fructus, et quidem quatenus reficiunt affectum",
      19: "Collatio XIX: De tertia visione tractatio septima et ultima, quae agit de recta via et ratione, qua fructus Scripturae percipiantur, sive qua per scientiam et sanctitatem ad sapientiam perveniatur",
      20: "Collatio XX: De quarta visione, scilicet intelligentiae per contemplationem suspensae, tractatio prima, quae agit in genere de triplici obiecto huius contemplationis sive de contemplatione caelestis hierarchiae, militantis Ecclesiae et mentis humanae hierarchizatae",
      21: "Collatio XXI: De quarta visione tractatio secunda, quae specialiter agit de primo obiecto intelligentiae per contemplationem suspensae, nempe de consideratione hierarchiae caelestis",
      22: "Collatio XXII: De quarta visione tractatio tertia, quae specialiter agit tum de secundo obiecto huius visionis, nempe de consideratione militantis Ecclesiae, tum de tertio, quod est ipsa anima hierarchizata",
      24: "Scholion",
    },
  },
  // The second reportatio: nine collationes, pp. 457-503, and NO work-level
  // Scholion (the index lists none - a real difference from both the
  // Itinerarium and the Hexaemeron). The collatio is the chunk unit here as
  // there, but it is settled by the volume index and by Quaracchi's citation
  // practice, NOT by an anchor: `COLLATIO I.` on p. 457 carries NO apparatus
  // anchor, read at 10x against p. 329's, which does. Division titles added
  // one at a time, each verified against the in-place printed subtitle.
  // See manual-review/septem-donis-pilot-scouting.md.
  "septem-donis": {
    book: 12,
    tome: 5,
    title: "Collationes de septem donis Spiritus Sancti",
    initial: "D",
    divisionLabel: "Collationes",
    divisions: {
      1: "Collatio I: Praemittitur tractatio de gratia secundum eius ortum, usum et fructum",
      2: "Collatio II: De dono timoris Domini",
      3: "Collatio III: De dono pietatis",
      4: "Collatio IV: De dono scientiae",
      5: "Collatio V: De dono fortitudinis collatio prima",
      6: "Collatio VI: De dono fortitudinis collatio secunda",
      7: "Collatio VII: De dono consilii",
      8: "Collatio VIII: De dono intellectus",
      9: "Collatio IX: De dono sapientiae",
    },
  },
  // The third reportatio: seven collationes, pp. 507-532, and NO work-level
  // Scholion (the index lists none, and the plate confirms it - the same
  // answer as the septem donis). The collatio is the chunk unit, settled by
  // the volume index and by Quaracchi's citation practice, NOT by an anchor:
  // `COLLATIO I.` on p. 507 carries NO apparatus anchor, read at 4x. Two
  // works running now answer this way, so the Hexaemeron's anchored heading
  // is the exception in Vol V, not the rule. Division titles added one at a
  // time, each verified against the in-place printed subtitle.
  // See manual-review/decem-praeceptis-pilot-scouting.md.
  "decem-praeceptis": {
    book: 13,
    tome: 5,
    title: "Collationes de decem praeceptis",
    initial: "P",
    divisionLabel: "Collationes",
    divisions: {
      1: "Collatio I: De quatuor motivis ad observantiam divinorum praeceptorum inducentibus et de decalogo in genere",
      2: "Collatio II: De primo praecepto decalogi in specie",
      3: "Collatio III: De secundo praecepto decalogi",
      4: "Collatio IV: De tertio praecepto decalogi",
      5: "Collatio V: De quarto praecepto",
      6: "Collatio VI: De quinto, sexto et septimo praecepto",
      7: "Collatio VII: De octavo, nono et decimo praecepto",
    },
  },
  // See manual-review/scientia-christi-pilot-scouting.md.
  "scientia-christi": {
    book: 8,
    tome: 5,
    title: "Quaestiones disputatae de scientia Christi",
    initial: "Q",
    divisionLabel: "Quaestiones",
    divisions: {
      1: "Quaestio I: Utrum scientia Christi, secundum quod est Verbum, actu se extendat ad infinita",
      2: "Quaestio II: Utrum Deus res cognoscat per similitudines rerum, an per earum essentiam",
      3: "Quaestio III: Utrum Deus res cognoscat per similitudines realiter differentes",
      4: "Quaestio IV: Utrum quidquid a nobis certitudinaliter cognoscitur cognoscatur in ipsis rationibus aeternis",
      5: "Quaestio V: Utrum anima Christi fuerit sapiens tantum sapientia increata, an etiam sapientia creata cum increata",
      6: "Quaestio VI: Utrum anima Christi comprehendat ipsam sapientiam increatam",
      7: "Quaestio VII: Utrum anima Christi comprehendat omnia, quae comprehendit sapientia increata",
    },
  },
  // See manual-review/mysterio-trinitatis-pilot-scouting.md.
  // ⚠ The chunk here is finer than the division: divisions are the eight
  // quaestiones, and fourteen of the fifteen chunks are articuli within them.
  "mysterio-trinitatis": {
    book: 9,
    tome: 5,
    title: "Quaestiones disputatae de mysterio Trinitatis",
    initial: "Q",
    divisionLabel: "Quaestiones",
    divisions: {
      1: "Quaestio I: De certitudine, qua existentia Dei cognoscitur, et de fide, qua eiusdem Trinitas creditur",
      2: "Quaestio II: Utrum possit simul stare trinitas personarum cum naturae unitate",
      3: "Quaestio III: Utrum simul stent trinitas et summa simplicitas",
      4: "Quaestio IV: Utrum trinitas stet cum summa infinitate",
      5: "Quaestio V: Utrum personarum trinitas simul stet cum summa aeternitate",
      6: "Quaestio VI: Utrum trinitas possit stare cum summa immutabilitate",
      7: "Quaestio VII: Utrum possit stare trinitas cum summa necessitate",
      8: "Quaestio VIII: Utrum possit simul stare trinitas cum summa primitate",
    },
  },
  // See manual-review/perfectione-evangelica-pilot-scouting.md.
  // Mixed division shape: Quaestio I is undivided (one chunk, no `articulus`);
  // Quaestiones II-IV divide into three articuli each.
  "perfectione-evangelica": {
    book: 10,
    tome: 5,
    title: "Quaestiones disputatae de perfectione evangelica",
    initial: "Q",
    divisionLabel: "Quaestiones",
    divisions: {
      1: "Quaestio I: De humilitate quoad actum ipsius, utrum scilicet christianae perfectionis sit se ipsum vilificare pro Christo",
      2: "Quaestio II: De paupertate",
      3: "Quaestio III: De continentia",
      4: "Quaestio IV: De obedientia",
    },
  },
  // See manual-review/sermones-selecti-pilot-scouting.md.
  // The LAST work in Tome V. English title: "Selected Sermons on Theological
  // Matters." FOUR sermons plus one annexed Tractatus de plantatione Paradisi
  // = FIVE divisions, not "dozens of short pieces" (the work map was wrong;
  // corrected at the mini-pilot, 2026-09-18). Division 5 is the Tractatus and
  // carries `type: tractatus`, which buildWorkChunkTitle handles type-first;
  // divisions 1-4 carry `type: sermo`. Divisions are added one at a time, each
  // subtitle verified in place on the plate.
  "sermones-selecti": {
    book: 14,
    tome: 5,
    title: "Sermones selecti de rebus theologicis",
    initial: "S",
    divisionLabel: "Sermones",
    divisions: {
      1: "Sermo I: De triplici testimonio sanctissimae Trinitatis",
      2: "Sermo II: De regno Dei descripto in parabolis evangelicis",
      3: "Sermo III: De sanctissimo corpore Christi",
      4: "Sermo IV: Christus unus omnium magister",
      5: "Tractatus de plantatione Paradisi",
    },
  },
  // ---- Tome VI ----------------------------------------------------------
  // The first Scripture commentary. Its chunk is FINER than its division:
  // division is the capitulum, the chunk is the verse-pericope the volume
  // index itself lists (`Vers. 2-7`), which is also Quaracchi's citation unit
  // (`Comment. in Eccle. 1, 1`). Pericopes carry `verses:` in frontmatter and
  // buildWorkChunkTitle renders "Cap. N, Vers. a-b". Divisions go in one at a
  // time; a capitulum heading is a bare `CAPITULUM N.` with no subtitle, so
  // there is no in-place subtitle to verify against the index.
  ecclesiasten: {
    book: 15,
    tome: 6,
    title: "Commentarius in Ecclesiasten",
    initial: "E",
    divisionLabel: "Capitula",
    divisions: {
      0: "Prooemium",
      1: "Capitulum I",
      // ⚠ 2 was never added when Capitulum II landed, so its four chunks have
      // been rendering the arabic FALLBACK (`Capitulum 2`) beside division 1's
      // roman. Both are supplied here; each display heading was read in place
      // on the plate (`CAPITULUM II.` at bon-eccl-c2-v1-3 p. 20, `CAPITULUM
      // III.` at bon-eccl-c3-v1 p. 28) and neither carries a subtitle.
      2: "Capitulum II",
      3: "Capitulum III",
      // `CAPITULUM IV.` read in place on the plate at bon-eccl-c3-v16-22's last
      // leaf (p. 37, full measure, ~39 % down the leaf, no subtitle — the next
      // line is the divisio heading `Secundo, de vanitate malitiae in subditis…`).
      4: "Capitulum IV",
      // `CAPITULUM V.` read in place on the plate at bon-eccl-c5-v1-8 (p. 42,
      // full measure, ~73 % down the leaf, no subtitle). ⚠ The raw OCR DROPS
      // the heading entirely. Per ruling 15 that chunk opens on Eccle. 4:17.
      5: "Capitulum V",
      // `CAPITULUM VI.` read in place on the plate at bon-eccl-c6-v1-7 (p. 50,
      // full measure, centred at the HEAD of the leaf under the running head,
      // no subtitle and no anchor — the next line is the class-3 heading
      // `Tertio detestatur avaritiam…`). ⚠ The raw OCR DROPS the heading, as
      // it dropped CAPITULUM V.
      6: "Capitulum VI",
      // `CAPITULUM VII.` read in place on the plate at bon-eccl-c7-v1 (p. 53,
      // full measure, centred, ~44 % down the leaf below c6-v8-11's close, no
      // subtitle and no anchor — read at 2.5x; the next line is `(Vers. 1.)`).
      // The raw keeps it this time, garbled `Capitulum  VH.` (L11446).
      7: "Capitulum VII",
      // `CAPITULUM VIII.` read in place on the plate at bon-eccl-c8-v1-8 (p. 64,
      // full measure, centred, ~47 % down the leaf below c7-v24-30's close, no
      // subtitle and no anchor — read at 2.5x; the next line is the class-3
      // heading `Secundo, contra inventam concupiscentiam datur remedium
      // sapientiae…`). The raw keeps it (`Capitulum  VIII.`, L13113). Per
      // ruling 16 the chunk's first exposition is Eccle. 7:30b.
      8: "Capitulum VIII",
      // `CAPITULUM IX.` read in place on the plate at bon-eccl-c9-v1-3 (p. 71,
      // full measure, centred, ~35 % down the leaf below c8-v16-17's close, no
      // subtitle and no anchor). The raw OMITS it (L14157-14158 blank). The
      // chunk's first exposition is the second member of c8-v16-17's p. 71
      // subdivisio (ruling-16 shape).
      9: "Capitulum IX",
      // `CAPITULUM X.` read in place on the plate at bon-eccl-c10-v1-3 (p. 79,
      // full measure, centred, ~51 % down the leaf below c9-v13-18's close, no
      // subtitle and no anchor). The raw OMITS it (L15344-15345 blank). The
      // chunk's first expositions complete c9-v13-18's second part (ruling-16
      // shape).
      10: "Capitulum X",
      // `CAPITULUM XI.` read in place on the plate at bon-eccl-c11-v1-10 (p. 87,
      // full measure, centred, ~0.61 of the leaf below c10-v12-20's close, no
      // subtitle and no anchor; the raw KEEPS it, L16562). Below it the
      // small-bold `Secundo datur remedium contra vanitatem securitatis ortam
      // ex defectu retributionis iustitiae.` (the chunk's title_la).
      11: "Capitulum XI",
      // `CAPITULUM XII.` read in place on the plate at bon-eccl-c12-v1-14 (p. 92,
      // full measure, centred, ~0.11 of the leaf below two lines of Cap. XI,
      // no subtitle and no anchor; the raw keeps it, L17198). Below it the
      // italic in-column `Partis tertiae membrum II.` and `Art. 1. Poena, quae
      // est pura afflictio, describitur generaliter.` (the chunk's title_la).
      12: "Capitulum XII",
      // The work-level `SCHOLION.` read in place on the plate at bon-eccl-scholion
      // (p. 99, full measure, letter-spaced, ~0.41 of the leaf below the
      // `EXPLICIT ECCLESIASTES` colophon; no anchor). The next division after the
      // last capitulum, on the bon-itin-scholion (8) / bon-hex-scholion (24)
      // precedent; the chunk title is caught type-first ("Scholion").
      13: "Scholion",
      // The four `SCHEMA I.`–`IV.` read in place on the plates at
      // bon-eccl-schemata (pp. 100–103; Schema I upright, II–IV each under a
      // part-title set rotated up the left margin). Ruling 19: ONE chunk, the
      // next division after the Scholion; caught type-first ("Schemata").
      14: "Schemata",
    },
  },
  // The second Scripture commentary (Sapientiae mini-pilot, rulings 27–35,
  // manual-review/vol6-pilot-setup.md; evidence sapientiae-pilot-scouting.md).
  // English title "Commentary on the Book of Wisdom" (ruling 32). Unlike
  // Ecclesiastes, the volume index gives each capitulum ONE line (`Vers. 1-N`)
  // and lists no Quaestiones, so the chunk IS the capitulum (ruling 27):
  // `bon-sap-c{1..19}`, `verses: "1-N"`, rendered "Cap. N, Vers. 1-N" by the
  // ecclesiasten branch of buildWorkChunkTitle. Division 0 holds two chunks
  // (ruling 28): `bon-sap-prooem` (section 1, type prooemium) and
  // `bon-sap-prol` (section 2, type expositio). The printed `PARS I.` (p. 110)
  // and `PARS II.` (p. 144) are headings inside c1 and c6, with NO `pars:`
  // field (ruling 29). Planned: 20 Scholion, 21 Schemata (ruling 30). Each
  // capitulum adds its own line after its heading is read in place.
  sapientiam: {
    book: 16,
    tome: 6,
    title: "Commentarius in librum Sapientiae",
    initial: "S",
    divisionLabel: "Capitula",
    divisions: {
      // `PROOEMIUM / COMMENTARII IN SAPIENTIAM` read in place on p. 107 (full
      // measure, unanchored) at bon-sap-prooem.
      0: "Prooemium",
      // `CAPITULUM I.` read in place on the plate at bon-sap-c1 (p. 110, full
      // measure, centred, ~0.61 of the leaf, no subtitle and no anchor; the
      // raw keeps it, L19411). Above it on the same leaf stand the
      // COMMENTARIUS stack, DIVISIO GENERALIS and `PARS I. EXHORTATIO AD
      // IUSTITIAM.` with its subdivisiones — headings inside c1, no `pars:`
      // field (ruling 29). The chunk runs to Vers. 16, before `CAPITULUM II.`
      // on p. 118, though its `verses` keeps the index label "1-15".
      1: "Capitulum I",
      // `CAPITULUM II.` read in place at bon-sap-c2 (p. 118, full measure,
      // centred small capitals, ~0.28 of the leaf, no subtitle and no anchor;
      // the raw DROPS it). The chunk runs to Vers. 25, above `CAPITULUM III.`
      // on p. 125.
      2: "Capitulum II",
      // `CAPITULUM III.` read in place at bon-sap-c3 (p. 125, full measure,
      // centred small capitals, ~0.23 of the leaf, no subtitle and no anchor;
      // the raw DROPS it). The chunk runs to Vers. 19, above `CAPITULUM IV.`
      // on p. 131.
      3: "Capitulum III",
      // `CAPITULUM IV.` read in place at bon-sap-c4 (p. 131, full measure,
      // centred small capitals, ~0.39 of the leaf, no subtitle and no anchor;
      // the raw DROPS it). The chunk runs to Vers. 20, above `CAPITULUM V.`
      // on p. 137.
      4: "Capitulum IV",
      // `CAPITULUM V.` read in place at bon-sap-c5 (p. 137, full measure,
      // centred small capitals, ~0.10 of the leaf, no subtitle and no anchor;
      // the raw keeps it here). The chunk runs to Vers. 24, above
      // `CAPITULUM VI.` on p. 144.
      5: "Capitulum V",
      // `CAPITULUM VI.` read in place at bon-sap-c6 (p. 144, full measure,
      // centred small capitals, ~0.37 of the leaf, no subtitle and no anchor;
      // the raw DROPS it). Below it stand Sap. 6:1 (Melior est sapientia) and
      // then the `PARS II. EXHORTATIO AD SAPIENTIAM.` heading: Part II opens
      // INSIDE this chapter, transcribed as a heading, no `pars:` field
      // (ruling 29). The chunk runs to Vers. 27, above `CAPITULUM VII.` on
      // p. 151.
      6: "Capitulum VI",
      // Capitulum VII — read in place on p. 151 (full measure, centred small
      // capitals, ~0.17 of the leaf, no subtitle, no anchor). Below it the
      // roman `Secundo sumit rationem exhortandi ad sapientiam a suo exemplo.`
      // (Part II's second ratio, governing cc. VII-IX) and the italic
      // `Primo ostendit, qualiter sapientiam acceperit.` (this chapter, the
      // title_la, ruling 36). The chunk runs to Vers. 30, above `CAPITULUM
      // VIII.` on p. 159.
      7: "Capitulum VII",
      // `CAPITULUM VIII.` read in place on the plate at bon-sap-c8 (p. 159,
      // full measure, centred small capitals, ~0.65 of the leaf below Cap.
      // VII's close, no subtitle, no anchor). Below it the centred italic
      // `Secundo ostendit tripliciter, quantum amaverit sapientiam` (no final
      // point, read at 3x) — the second member of c7's ratio, governing exactly
      // this chapter (the title_la, ruling 36). The chunk runs to Vers. 21,
      // above `CAPITULUM IX.` on p. 166 (~0.48 of the leaf).
      8: "Capitulum VIII",
      // `CAPITULUM IX.` read in place on the plate at bon-sap-c9 (p. 166, full
      // measure, centred small capitals, ~0.43 of the leaf below Cap. VIII's
      // close, no subtitle, no anchor; the raw DROPS it). Below it the centred
      // italic `Tertio ostendit, quam devote sapientiam a Deo petierit.` — the
      // third member of c7's ratio, governing exactly this chapter (title_la,
      // ruling 36). The chunk runs to Vers. 19, above `CAPITULUM X.` on p. 171
      // (~0.25 of the leaf). The index's "174" for Cap. X is a pilot misreading
      // of a printed 171 (the 1/4 class); see the chunk's Notes.
      9: "Capitulum IX",
      // `CAPITULUM X.` read in place on the plate at bon-sap-c10 (p. 171, full
      // measure, centred small capitals, ~0.25 of the leaf below Cap. IX's
      // close, no subtitle, no anchor). Below it the divisio *Haec illam etc.*
      // and then the centred italic `Tertio hortatur ad sapientiam acquirendam
      // per rationes sumtas ab eius effectibus, et primo a beneficiis
      // pertinentibus ad amicorum Dei promotionem.` — the third ratio of Part II
      // (cc. X–XIX) fused in ONE heading with its first member, which governs
      // exactly this chapter; no lower heading does (title_la, ruling 36, taken
      // whole — see the chunk's Notes). The chunk runs to Vers. 21, above
      // `CAPITULUM XI.` on p. 177 (~0.40 of the leaf); the index's 177 for
      // Cap. XI re-read on the plate and right.
      10: "Capitulum X",
      // `CAPITULUM XI.` read in place on the plate at bon-sap-c11 (p. 177, full
      // measure, centred small capitals, ~0.40 of the leaf below Cap. X's
      // close, no subtitle, no anchor). Below it three headings descend: the
      // roman `De beneficiis pertinentibus principaliter ad adversariorum
      // punitionem.` (cc. XI–XIX), the italic `Primo, de punitione per poenas
      // leviores agitur dupliciter.` (cc. XI–XII), and the small bold `Primo, de
      // punitione Aegyptiorum propter duplex peccatum, primo propter
      // depressionem iniustam.` — whose first clause covers exactly this chapter
      // (its sibling `Secundo, de punitione Chananaeorum…` heads Cap. XII) and
      // whose second names Vers. 1-15 (sibling `Secundo, … propter
      // idololatriam.` on p. 180): the title_la, ruling 36, taken whole. The
      // chunk runs to Vers. 27 (index label 1-26), above `CAPITULUM XII.` on
      // p. 184 (~0.36 of the leaf); the index's 184 read on the plate and right.
      11: "Capitulum XI",
      // `CAPITULUM XII.` read in place on the plate at bon-sap-c12 (p. 184, full
      // measure, centred small capitals, ~0.36 of the leaf below Cap. XI's
      // close, no subtitle, no anchor). Below it the small bold `Secundo, de
      // punitione Chananaeorum et Amorrhaeorum.` — the second member of c11's
      // italic `Primo, de punitione per poenas leviores agitur dupliciter.` (cc.
      // XI–XII), covering exactly this chapter: the title_la, ruling 36, no
      // descent, not fused. The chunk runs to Vers. 26 (index label 1-26, last
      // address on the plate `(Vers. 26.)`), above `CAPITULUM XIII.` on p. 191
      // (~0.58 of the leaf) — the index prints 192 for Cap. XIII, the page on
      // which its `(Vers. 1.)` first stands; the heading is on 191.
      12: "Capitulum XII",
      // `CAPITULUM XIII.` read in place on the plate at bon-sap-c13 (p. 191, full
      // measure, centred small capitals, ~0.58 of the leaf below Cap. XII's
      // close, no subtitle, no anchor). Below it, descended twice under ruling
      // 36: the italic `Secundo, de punitione per poenas graviores…` (cc.
      // XIII–XIX) and the small bold `Primo determinatur de demerito culpae
      // tripliciter.` (cc. XIII–XV) both govern runs; the small bold `Primo
      // agitur de errore idololatrantium.` covers exactly this chapter (sibling
      // `Secundo agitur de detestatione idolorum quadrupliciter.` heads Cap. XIV),
      // plain, not fused: the title_la. The chunk runs to Vers. 19 (= index
      // label), above `CAPITULUM XIV.` on p. 196 (~0.21) — the index's 196 is
      // the page of XIV's heading AND its `(Vers. 1.)` (ruling 55 confirmed).
      13: "Capitulum XIII",
      // bon-sap-c14 (2026-10-16): CAPITULUM XIV. read in place on p. 196
      // (~0.21, full measure, no subtitle, no anchor); title_la = the small
      // bold `Secundo agitur de detestatione idolorum quadrupliciter.` directly
      // below it (covers exactly Cap. XIV; plain, no descent). Runs to Vers. 31
      // (= index label) on p. 203; CAPITULUM XV. heads p. 204.
      14: "Capitulum XIV",
      // bon-sap-c15 (2026-10-16): CAPITULUM XV. read in place at the head of
      // p. 204 (full measure, no subtitle, no anchor); title_la = the small
      // bold `Tertio agitur de commendatione veri Dei.` directly below it
      // (covers exactly Cap. XV; plain, no descent). Runs to Vers. 19 (= index
      // label) at the head of p. 209's right column; CAPITULUM XVI. stands
      // mid-leaf on p. 209 (the index's 209: heading and Vers. 1 both there).
      15: "Capitulum XV",
      // Capitulum XVI (bon-sap-c16): heading read in place mid-leaf on p. 209
      // (~0.37, full measure, no subtitle, no anchor). title_la descends TWICE
      // (ruling 36): past the italic run `Secundo determinatur de supplicio
      // poenae culpabilium.` (XVI-XIX) and the bold `Primo agitur de duabus
      // poenis antecedentibus mortem.` (XVI-XVII) to `De poena sensus duplici.`
      // (exactly XVI; plain). Runs to Vers. 29 (= index label) at the head of
      // p. 217; CAPITULUM XVII. stands mid-leaf on p. 217 (the index's 217:
      // heading and Vers. 1 both there).
      16: "Capitulum XVI",
      // bon-sap-c17: CAPITULUM XVII. read in place mid-leaf on p. 217 (full measure,
      // no subtitle); the chapter runs to p. 221, where CAPITULUM XVIII. stands
      // mid-leaf with its Vers. 1 on p. 222 (ruling 55: the index's 222).
      17: "Capitulum XVII",
      // bon-sap-c18: CAPITULUM XVIII. read in place mid-leaf on p. 221 (full measure,
      // no subtitle); its Vers. 1 is on p. 222 (ruling 55: the index's 222). The
      // chapter runs to p. 228, where CAPITULUM XIX. stands mid-leaf with its
      // Vers. 1 on the same leaf (the index's 228).
      18: "Capitulum XVIII",
      // bon-sap-c19: CAPITULUM XIX. read in place mid-leaf on p. 228 (full measure,
      // no subtitle, no anchor), its Vers. 1 on the same leaf. The work's last
      // chapter runs to p. 233, closing on the unanchored EXPLICIT POSTILLA IN
      // LIBRUM SAPIENTIAE., above the Scholion (division 20).
      19: "Capitulum XIX",
      // bon-sap-scholion (ruling 30): the full-measure display heading SCHOLION.
      // read in place on p. 233 (~0.46 of the leaf), below the Explicit; six
      // lines in two columns, unanchored. Its own chunk; the chunk title is
      // caught type-first ("Scholion"). Schema I. opens p. 234 (division 21).
      20: "Scholion",
      // bon-sap-schemata (ruling 30): Schema I. read in place at the head of
      // p. 234 and Schema II. at the head of p. 235 — two upright bracket-trees
      // under part-titles rotated up the left margin. ONE chunk, two sections;
      // the chunk title is caught type-first ("Schemata"). The work ends here:
      // p. 236 blank, p. 237 the Commentarius in Evangelium S. Ioannis half-title.
      21: "Schemata",
    },
  },
  // The third Scripture commentary (Ioannem mini-pilot, rulings 69–77,
  // manual-review/vol6-pilot-setup.md; evidence ioannem-pilot-scouting.md).
  // English title "Commentary on the Gospel of John" (ruling 74); the registry
  // title is the half-title form (index: in Evangelium Ioannis; running head:
  // in Ioannem). The index shape is Ecclesiastes' (verse-pericopes, each with
  // its Quaestiones), so the chunk is the pericope (ruling 69):
  // `bon-ioan-c{N}-v{a}-{b}`, `verses: "a-b"`, `type: pericope`, rendered
  // "Cap. N, Vers. a-b" by the ecclesiasten branch of buildWorkChunkTitle.
  // Each chunk also records `paragraphs: "a-b"` (ruling 73) — Quaracchi cites
  // this work by per-chapter paragraph number. Division 0 holds two chunks
  // (ruling 70): `bon-ioan-prooem` (section 1, type prooemium, pp. 239–244)
  // and `bon-ioan-prol` (section 2, type expositio, pp. 244–246). The printed
  // `PARS I.` (p. 246) and `PARS II.` (p. 250) are headings inside c1-v1-2 and
  // c1-v6-8, NO `pars:` field (ruling 71). Planned: 1–21 Capitula, 22 Scholion,
  // 23 Schemata (ruling 72). Each capitulum adds its own line after its
  // heading is read in place.
  ioannem: {
    book: 17,
    tome: 6,
    title: "Commentarius in Evangelium S. Ioannis",
    initial: "I",
    divisionLabel: "Capitula",
    divisions: {
      // `PROOEMIUM / COMMENTARII IN IOANNEM¹` read in place on p. 239 (full
      // measure, ornament below) at bon-ioan-prooem — ANCHORED: n. 1 carries
      // the whole reportatio Sermo ... quando incepit Ioannem (ruling 70).
      0: "Prooemium",
      // `CAPITULUM I.` read in place on p. 246 at bon-ioan-c1-v1-2: full-measure
      // centred small capitals under the COMMENTARIUS / IN EVANGELIUM IOANNIS.
      // stack, above ¶ 1 (the raw drops the heading). `PARS. I.` (printed with a
      // point after PARS) stands inside that chunk (ruling 71).
      1: "Capitulum I",
      // `CAPITULUM II.` read in place on p. 269 at bon-ioan-c2-v1-11: centred
      // small capitals at ~0.12 of the leaf, below Cap. I's last four lines,
      // with NO heading beneath it (ruling 79: the chunk is titled from the
      // divisio's first sentence). Unanchored.
      2: "Capitulum II",
      // `CAPITULUM III.` read in place on p. 278 at bon-ioan-c3-v1-2: centred
      // small capitals at the head of the leaf, under the running head, with
      // NO heading beneath it (ruling 79(a)). The raw has NO line for it --
      // only the running head `COMMENT. IN lOANNEM C. III.`. Unanchored.
      3: "Capitulum III",
      // `CAPITULUM IV.` read in place on p. 289 at bon-ioan-c4-v1-6: full-measure
      // centred small capitals MID-LEAF at ~0.38, below Cap. III's last Quaestio,
      // with the small bold heading `Tertia manifestatio, quae facta est
      // Samaritanis.` set in the LEFT column beneath it (ruling 79(b): the chunk
      // is titled from that heading). Both unanchored.
      4: "Capitulum IV",
      // `CAPITULUM V.` read in place on p. 303 at bon-ioan-c5-v1-9: full-measure
      // centred small capitals MID-LEAF at ~0.34, below Cap. IV's last Quaestio,
      // with TWO stacked small bold headings in the LEFT column: `Secundo, de
      // manifestatione Verbi quoad conditiones a parte ipsius Verbi manifestati.`
      // over ¶ 1 and `Primo, Filius Dei se manifestat curatorem.` over ¶ 2
      // (ruling 79(b): the chunk is titled from the lowest). All unanchored.
      5: "Capitulum V",
      // `CAPITULUM VI.` read in place on p. 318 at bon-ioan-c6-v1-9: full-measure
      // centred small capitals MID-LEAF at ~0.36, below Cap. V's last Quaestio,
      // with TWO stacked small bold headings in the LEFT column: `Secundo, Filius
      // Dei se manifestat conservatorem.` over ¶ 1 and `Primo se manifestat
      // conservatorem corporum.` inside ¶ 1, after its first paragraph (ruling
      // 79(b): the chunk is titled from the lowest). All unanchored.
      6: "Capitulum VI",
      // `CAPITULUM VII.` read in place on p. 338 at bon-ioan-c7-v1-13: full-measure
      // centred small capitals MID-LEAF at ~0.53, below Cap. VI's last Quaestio
      // (the index's `Capitulum VII … 339` is the page of `(Vers. 1.)`, one leaf
      // late, ruling 82(d)), with THREE stacked small bold headings in the LEFT
      // column: `Tertio, Filius Dei se manifestat directorem et illustratorem
      // tripliciter.` over ¶ 1 (p. 338), and inside ¶ 1 on p. 339 `Primo se
      // ostendit lucem et directorem verbo doctrinae.` and `Pars prima de
      // Doctoris propalatione agit dupliciter.` (ruling 79(b): the chunk is
      // titled from the lowest). All unanchored.
      7: "Capitulum VII",
      // `CAPITULUM VIII.` read in place on p. 353 at bon-ioan-c8-v1-11: full-measure
      // centred small capitals MID-LEAF at ~0.32, below Cap. VII's Quaest. IV
      // (…ideo erraverunt.), with NO heading beneath it (ruling 79(a): the chunk
      // is titled from ¶ 1's first sentence after the lemma). Unanchored. The
      // index (*Capitulum VIII … Vers. 1-11 … 353*) agrees.
      8: "Capitulum VIII",
      // `CAPITULUM IX.` read in place on p. 372 at bon-ioan-c9-v1-11: full-measure
      // centred small capitals MID-LEAF at ~0.22, below Cap. VIII's Quaest. IV
      // (LEFT) and Quaest. V (RIGHT, …de secundo habetur hic.), with TWO stacked
      // small bold headings in the LEFT column: `Secundo, Filius Dei se ostendit
      // lucem et directorem miraculo potentiae.` over ¶ 1, and inside ¶ 1 `In
      // parte prima insinuatur mirabilis caeci illuminatio.` (ruling 79(b): the
      // chunk is titled from the lowest). All unanchored. The raw drops the
      // capitulum heading. The index (*Capitulum IX … Vers. 1-11 … 372*) agrees.
      9: "Capitulum IX",
      // `CAPITULUM X.` read in place on p. 382 at bon-ioan-c10-v1-10: full-measure
      // centred small capitals MID-LEAF at ~0.45, below Cap. IX's Quaest. III
      // (…ita dicit Augustinus.), with the small bold capitulum subtitle `Tertio
      // Filius Dei se ostendit lucem et directorem exemplo bonae vitae.` over ¶ 1
      // in the LEFT column and, lower in the RIGHT column below ¶ 1's tail, `Pars
      // prima demonstrat bonum pastorem in parabola.` (ruling 79(b): the chunk is
      // titled from the lowest). All unanchored. The raw drops the capitulum
      // heading. The index (*Capitulum X … Vers. 1-10 … 382*) agrees.
      10: "Capitulum X",
      // `CAPITULUM XI.` read in place on p. 394 at bon-ioan-c11-v1-6: full-measure
      // centred small capitals MID-LEAF at ~0.355, below Cap. X's Quaest. IV
      // (…nec eius discipulus.), with the small bold capitulum subtitle `Quarto,
      // Filius Dei se manifestat perfectum reparatorem.` over ¶ 1 in the LEFT
      // column and, lower in the same column below ¶ 1, `Pars prima, de
      // antecedentibus ad miraculum.` (ruling 79(b): the chunk is titled from the
      // lowest). All unanchored. The raw drops the capitulum heading (only
      // `CAPrruLUM XI.` survives, garbled). The index (*Capitulum XI … Vers. 1-6
      // … 394*) agrees.
      11: "Capitulum XI",
      // `CAPITULUM XII.` read in place on p. 410 at bon-ioan-c12-v1-8: full-measure
      // centred small capitals MID-LEAF at ~0.20, below Cap. XI's Quaest. II
      // (…quando suam pervertit intentionem.), directly over ¶ 1 with no heading
      // beneath it (ruling 17 / 79(a): the chunk is titled from ¶ 1's first
      // sentence). Unanchored. The index (*Capitulum XII … Vers. 1-8 … 410*) agrees.
      12: "Capitulum XII",
      // `CAPITULUM XIII.` read in place on p. 424 at bon-ioan-c13-v1-11: full-measure
      // centred small capitals at ~0.44 of the leaf, below Cap. XII's Quaest. II
      // (…cum dicit: Qui credit in me etc.). Under it, `Tertio, de discipulorum
      // confirmatione ponuntur tria.` heads the LEFT column over ¶ 1, and ¶ 1 ends
      // at the foot of that column; `Primo confirmantur discipuli humilitatis exemplo
      // quadrupliciter.` heads the RIGHT column over the unnumbered *Praesens igitur*
      // (the chunk's title_la, the lower heading in reading order: rulings 79(b) / 92).
      // Unanchored. The index gives 425 for *Vers. 1-11*, the page of `(Vers. 1.)`.
      13: "Capitulum XIII",
      // `CAPITULUM XIV.` read in place on p. 435 at bon-ioan-c14-v1-14: full-measure
      // centred small capitals at ~0.33, a shared recto. `Secundo confirmantur discipuli
      // eruditionis et consolationis verbo tripliciter.` heads the LEFT column over ¶ 1;
      // `Primo, circa constantiam in fide tria ponuntur.` stands lower in that column over
      // the unnumbered *Prima pars* (the chunk's title_la, the lowest heading: rulings
      // 79(b) / 92). Unanchored. The index gives 435 for *Vers. 1-14*.
      14: "Capitulum XIV",
      // `CAPITULUM XV.` read in place on p. 446 at bon-ioan-c15-v1-11: full-measure
      // centred small capitals at ~0.43, a shared verso, below Cap. XIV's Quaest. IV
      // (…quia diligo Patrem.). Under it, `Secundo, circa constantiam in vera dilectione
      // tria ponuntur.` heads the LEFT column over ¶ 1, and ¶ 1 ends at the foot of that
      // column; `Primo hortatur discipulos ad dilectionem Dei.` heads the RIGHT column over
      // the unnumbered *Hortatur eos primo* (the chunk's title_la, the lower heading in
      // reading order: rulings 79(b) / 92). Unanchored. The index gives 446 for *Vers. 1-11*.
      15: "Capitulum XV",
      // `CAPITULUM XVI.` read in place on p. 454 at bon-ioan-c16-v1-4: full-measure
      // centred small capitals at ~0.65, a shared verso, below Cap. XV's ¶ 40 (…quam
      // hominibus ».). NO bold heading stands under it: `1. (Vers. 1.). Haec locutus sum
      // vobis etc.` follows across both columns' two-line tails, so title_la is ruling
      // 17 / 79(a)'s first sentence after the lemma, to the full stop (ruling 92).
      // Unanchored. The index gives 454 for *Vers. 1-4*.
      16: "Capitulum XVI",
      // `CAPITULUM XVII.` read in place on p. 467 at bon-ioan-c17-v1-5: full-measure
      // centred small capitals at ~0.25, a shared recto, below Cap. XVI's ¶ 50 (…Nunc
      // scimus etc.). Under it, `Tertio confirmantur discipuli orationis subsidio
      // quadrupliciter.` heads the LEFT column over ¶ 1, and inside ¶ 1, at ~0.50, `In
      // prima capituli parte Christus petit sibi claritatis suae manifestationem.` (the
      // chunk's title_la, the lowest heading: rulings 79(b) / 92). Unanchored. The index
      // gives 467 for *Vers. 1-5*.
      17: "Capitulum XVII",
      // `CAPITULUM XVIII.` read in place on p. 477 at bon-ioan-c18-v1-3: full-measure
      // centred small capitals at ~0.37, a shared recto, below Cap. XVII's ¶ 49 (…et ideo
      // cognoscendo nihil meruerunt.). Under it, `Secundo agitur de his quae passionem
      // concomitantur, quadrupliciter.` heads the LEFT column over ¶ 1, and in the RIGHT
      // column `Primo, de Christi comprehensione.` (the chunk's title_la, the lowest
      // heading: rulings 79(b) / 92). Unanchored. The index gives 478 for *Vers. 1-3*, the
      // page of ¶ 2's (Vers. 1.) (ruling 82(d)).
      18: "Capitulum XVIII",
      // bon-ioan-c19-v1-16: CAPITULUM XIX. read in place on p. 490 — full-measure centred
      // small capitals at ~0.24, a shared verso, below Cap. XVIII's ¶ 73 (…auctorem vero
      // vitae interfecistis ».), unanchored, with NO stacked heading under it (¶ 1 Tunc
      // apprehendit eum etc. follows directly in the LEFT column). The index's 490 is right
      // (ruling 82(d) not engaged).
      19: "Capitulum XIX",
      // bon-ioan-c20-v1-9: CAPITULUM XX. read in place on p. 504 — full-measure centred
      // small capitals at ~0.37, a shared verso, below Cap. XIX's ¶ 69 (…de vilitate corporis
      // exanimis.), unanchored. Under it the centred italic `Tertio tractatur de Christi
      // resurrectione tripliciter.` heads the LEFT column over ¶ 1, and below ¶ 1 in the same
      // column `Primo, de sollicitudine discipulorum et mulierum.` (the chunk's title_la, the
      // lowest heading: rulings 79(b) / 92, the bon-ioan-c18-v1-3 shape). The index's 504 is
      // right (ruling 82(d) not engaged).
      20: "Capitulum XX",
      // bon-ioan-c21-v1-8: CAPITULUM XXI. read in place on p. 519 — full-measure centred
      // small capitals at the HEAD of a recto (no shared top: Cap. XX closed on p. 518 with
      // ¶ 68), unanchored. Under it the centred bold `De tertia manifestatione notantur duo.`
      // heads the LEFT column over ¶ 1 (the chunk's title_la, the lower heading: rulings
      // 79(b) / 92). John's last chapter. The index's 519 is right (ruling 82(d) not engaged).
      21: "Capitulum XXI",
      // The work-level `SCHOLION.` read in place on the plate at bon-ioan-scholion
      // (p. 530, full measure, letter-spaced, ~0.52 of the leaf below p. 530's
      // register and the unanchored `Explicit.` above it; no anchor). ONE line;
      // `Schema I.` stands directly below (division 23). Ruling 72: its own
      // chunk, the next division after the last capitulum, on the
      // bon-eccl-scholion (13) / bon-sap-scholion (20) precedent; the chunk
      // title is caught type-first ("Scholion").
      22: "Scholion",
      // bon-ioan-schemata (ruling 72): `Schema I.` read in place at ~0.56 of
      // p. 530 directly below the Scholion, `Schema II.` at the head of p. 531,
      // `Schema III.` at the head of p. 532 — three upright bracket-trees, each
      // under a title set rotated up the left margin. ONE chunk, three sections
      // (ruling 19); caught type-first ("Schemata"). The work ends here: p. 533
      // is the Collationes in Evangelium S. Ioannis half-title.
      23: "Schemata",
    },
  },
  // The Collationes in Evangelium S. Ioannis (mini-pilot rulings 115–123,
  // manual-review/vol6-pilot-setup.md; evidence
  // collationes-ioannem-pilot-scouting.md). English title "Collations on the
  // Gospel of John" (ruling 121). Ruling 115: the chunk is the CAPITULUM —
  // `bon-cioan-c{N}`, `type: capitulum` — with its collationes and
  // annotationes as `### Collatio N.` / `### Annotatio N.` sections, listed in
  // frontmatter `collationes:` / `annotationes:` for the ruling-116 resolver.
  // Planned divisions (ruling 122): 1–18 Capitula, 19 the joint Capitulum
  // XVIII. et XIX. (c18-19), 20, 21, 22 Appendix. Rendered "Cap. N" by the
  // collationes-ioannem branch of buildWorkChunkTitle. Each capitulum adds its
  // own line after its heading is read in place (ruling 119).
  "collationes-ioannem": {
    book: 18,
    tome: 6,
    title: "Collationes in Evangelium S. Ioannis",
    initial: "C",
    divisionLabel: "Capitula",
    divisions: {
      // `Cᴀᴘɪᴛᴜʟᴜᴍ I. In principio erat Verbum.` read in place on p. 535 at
      // bon-cioan-c1: full-measure small capitals with the italic subtitle,
      // directly under the ANCHORED display stack COLLATIONES¹ / IN EVANGELIUM
      // S. IOANNIS (n. 1, the editors' dissertation, in the chunk whole:
      // ruling 117); the heading itself unanchored. The chapter runs to the
      // head of p. 545's right column, where Cᴀᴘɪᴛᴜʟᴜᴍ II. stands full measure.
      1: "Capitulum I: In principio erat Verbum",
      // `Cᴀᴘɪᴛᴜʟᴜᴍ II. Nuptiae factae sunt.` read in place on p. 545 at
      // bon-cioan-c2: full measure, unanchored, below Annot. 3's close; the
      // chapter runs to p. 550, where Cᴀᴘɪᴛᴜʟᴜᴍ III. stands full measure.
      2: "Capitulum II: Nuptiae factae sunt",
      // `Cᴀᴘɪᴛᴜʟᴜᴍ III. Erat autem homo ex Pharisaeis.` read in place on p. 550 at
      // bon-cioan-c3: full measure, unanchored, below Annot. 6's close; the
      // chapter runs to p. 554, where Cᴀᴘɪᴛᴜʟᴜᴍ IV. Ut autem cognovit. stands
      // full measure below Annot. 11.
      3: "Capitulum III: Erat autem homo ex Pharisaeis",
      // `Cᴀᴘɪᴛᴜʟᴜᴍ IV. Ut autem cognovit.` read in place on p. 554 at
      // bon-cioan-c4: full measure, unanchored, below Annot. 11's close; the
      // chapter runs to p. 559 (a leaf edge), and Cᴀᴘɪᴛᴜʟᴜᴍ V. Post haec erat
      // dies festus. opens at the head of p. 560. It includes Coll. XVI, whose
      // address is (Cap. VI, 27.) (p. 556 n. 8: an anticipated exposition).
      4: "Capitulum IV: Ut autem cognovit",
      // `Cᴀᴘɪᴛᴜʟᴜᴍ V. Post haec erat dies festus.` read in place on p. 560 at
      // bon-cioan-c5: full measure at the head of the leaf, unanchored; the
      // chapter runs to the top band of p. 565, where Cᴀᴘɪᴛᴜʟᴜᴍ VI. Post haec
      // abiit Iesus. stands full measure below Annot. 21's close.
      5: "Capitulum V: Post haec erat dies festus",
      // `Cᴀᴘɪᴛᴜʟᴜᴍ VI. Post haec abiit Iesus.` read in place on p. 565 at
      // bon-cioan-c6: full measure, unanchored, below Annot. 21's close; the
      // chapter runs to p. 569 (a leaf edge), and Cᴀᴘɪᴛᴜʟᴜᴍ VII. Post haec autem
      // ambulavit. opens at the head of p. 570.
      6: "Capitulum VI: Post haec abiit Iesus",
      // `Cᴀᴘɪᴛᴜʟᴜᴍ VII. Post haec autem ambulavit.` read in place on p. 570 at
      // bon-cioan-c7: full measure at the head of the leaf, unanchored; the
      // chapter runs to p. 573, where Annot. 32 closes above the full-measure
      // Cᴀᴘɪᴛᴜʟᴜᴍ VIII. Iesus perrexit in montem.
      7: "Capitulum VII: Post haec autem ambulavit",
      // `Cᴀᴘɪᴛᴜʟᴜᴍ VIII. Iesus perrexit in montem.` read in place on p. 573 at
      // bon-cioan-c8: full measure mid-leaf, unanchored, below Annot. 32's close;
      // the chapter runs to p. 578, where Coll. XXXVI closes above the
      // full-measure Cᴀᴘɪᴛᴜʟᴜᴍ IX. Et praeteriens Iesus.
      8: "Capitulum VIII: Iesus perrexit in montem",
      // `Cᴀᴘɪᴛᴜʟᴜᴍ IX. Et praeteriens Iesus.` read in place on p. 578 at
      // bon-cioan-c9: full measure mid-leaf, unanchored, below Coll. XXXVI's
      // close; the chapter runs to the top band of p. 581, where Cᴀᴘɪᴛᴜʟᴜᴍ X.
      // Amen, amen dico vobis. stands full measure below Coll. XXXVIII's close.
      9: "Capitulum IX: Et praeteriens Iesus",
      10: "Capitulum X: Amen, amen dico vobis",
      // Capitulum XI: the full-measure Cᴀᴘɪᴛᴜʟᴜᴍ XI. Erat autem quidam languens.
      // stands mid-leaf on p. 585 (verified in place); the chapter runs to p. 593.
      11: "Capitulum XI: Erat autem quidam languens",
      // Capitulum XII: the full-measure Cᴀᴘɪᴛᴜʟᴜᴍ XII. Iesus ergo ante sex dies Paschae.
      // stands mid-leaf on p. 593 (verified in place); the chapter runs to p. 597.
      12: "Capitulum XII: Iesus ergo ante sex dies Paschae",
      // Capitulum XIII: the full-measure Cᴀᴘɪᴛᴜʟᴜᴍ XIII. Ante diem festum Paschae.
      // stands mid-leaf on p. 597 (verified in place); the chapter runs to p. 601.
      13: "Capitulum XIII: Ante diem festum Paschae",
      // Capitulum XIV: the full-measure Cᴀᴘɪᴛᴜʟᴜᴍ XIV. Non turbetur cor vestrum.
      // stands mid-leaf on p. 601 (verified in place); the chapter runs to p. 604.
      14: "Capitulum XIV: Non turbetur cor vestrum",
      // Capitulum XV: the full-measure Cᴀᴘɪᴛᴜʟᴜᴍ XV. Surgite, eamus hinc.³ (anchored)
      // stands mid-leaf on p. 604 (verified in place); the chapter runs to p. 605.
      15: "Capitulum XV: Surgite, eamus hinc",
      16: "Capitulum XVI: Haec locutus sum vobis",
      // Capitulum XVII: the full-measure Cᴀᴘɪᴛᴜʟᴜᴍ XVII. Haec locutus est Iesus.² (anchored)
      // stands mid-leaf on p. 609 (verified in place); the chapter runs to p. 611.
      17: "Capitulum XVII: Haec locutus est Iesus",
      // Capitulum XVIII: the full-measure Cᴀᴘɪᴛᴜʟᴜᴍ XVIII. Haec cum dixisset Iesus. (unanchored)
      // stands mid-leaf on p. 611 (verified in place); the chapter runs to p. 615.
      18: "Capitulum XVIII: Haec cum dixisset Iesus",
      // The joint Capitulum XVIII. et XIX. (bon-cioan-c18-19, rulings 115 / 119 / 122): the
      // full-measure Cᴀᴘɪᴛᴜʟᴜᴍ XVIII. et XIX. Tunc ergo apprehendit Pilatus Iesum.⁵ (anchored)
      // stands mid-leaf on p. 615 (verified in place, word for word); the unit runs to p. 619,
      // where Cᴀᴘɪᴛᴜʟᴜᴍ XX. stands full measure. The index's separate "Capitulum XIX." line
      // is recorded, not followed (ruling 119).
      19: "Capitulum XVIII et XIX: Tunc ergo apprehendit Pilatus Iesum",
      // `Cᴀᴘɪᴛᴜʟᴜᴍ XX. Una autem Sabbati.` read in place on p. 619 at bon-cioan-c20:
      // full measure, unanchored, below Coll. LXXI's close; the chapter runs to p. 622,
      // where Cᴀᴘɪᴛᴜʟᴜᴍ XXI. Postea manifestavit se iterum. stands full measure below
      // Annot. 72.
      20: "Capitulum XX: Una autem Sabbati",
      // `Cᴀᴘɪᴛᴜʟᴜᴍ XXI. Postea manifestavit se iterum.` read in place on p. 622 at
      // bon-cioan-c21: full measure, unanchored, below Annot. 72's close; the chapter
      // runs to p. 632, where the anchored APPENDIX.⁴ stands full measure below Annot. 79.
      21: "Capitulum XXI: Postea manifestavit se iterum",
      // `APPENDIX.⁴` read in place on p. 632 at bon-cioan-app: full measure,
      // letter-spaced, ANCHORED (n. 4, the editors' doubted authorship), below
      // Annot. 79's close; no subtitle. Annot. 1, Coll. I–II, Annot. 2 (ruling
      // 118); the work ends on p. 634, the volume index following. Ruling 119:
      // the in-place heading titles the division. The breadcrumb renders
      // "Appendix" by the type-first branch in buildWorkChunkTitle (ruling 137).
      22: "Appendix",
    },
  },
  // The fourth Scripture commentary, Tome VII (Lucam pilot, rulings 1–16 of
  // manual-review/vol7-pilot-setup.md; evidence lucam-pilot-scouting.md).
  // English title "Commentary on the Gospel of Luke" (ruling 12). The volume
  // index gives no pericopes, so the chunk is Bonaventure's own pericope as
  // drawn in manual-review/lucam-chunk-manifest.tsv (rulings 1–2):
  // `bon-luc-c{N}-v{a}-{b}`, `verses: "a-b"`, `type: pericope`,
  // `paragraphs: "a-b"`, rendered "Cap. N, Vers. a-b" by the ioannem branch of
  // buildWorkChunkTitle (ruling 13). Division 0 holds two chunks (ruling 3):
  // `bon-luc-prooem` (section 1, type prooemium, pp. 3–7) and `bon-luc-prol`
  // (section 2, type expositio, pp. 7–11). No `pars:` field (ruling 4).
  // Divisions 1–24 are the Capitula; each adds its own line after its heading
  // is read in place.
  lucam: {
    book: 19,
    tome: 7,
    title: "Commentarius in Evangelium S. Lucae",
    initial: "L",
    divisionLabel: "Capitula",
    divisions: {
      // `PROOEMIUM / COMMENTARII IN LUCAM` read in place on p. 3 at
      // bon-luc-prooem: full measure, ornament below, NO period and
      // UNANCHORED (p. 3's seven notes all anchor in the body). Division 0
      // also holds bon-luc-prol (section 2), whose in-column PROLOGUS SANCTI
      // HIERONYMI heading on p. 7L carries anchor 2.
      0: "Prooemium",
      // `CAPITULUM I.` read in place on p. 11 at bon-luc-c1-v1-4: centred
      // small capitals under the full-measure COMMENTARIUS / IN EVANGELIUM
      // S. LUCAE stack (no period after LUCAE), UNANCHORED, with NO subtitle;
      // the in-column `PROLOGUS EVANGELISTAE.` (tier 0, unanchored) stands at
      // the head of 11L below it and titles that chunk.
      1: "Capitulum I",
      // `CAPITULUM II.` read in place on p. 43 at bon-luc-c2-v1-7: full-measure
      // centred small capitals, WITH its period, UNANCHORED (p. 43's n. 8
      // anchors in para 1's body), with NO subtitle; it stands at ~0.61 of the
      // leaf below Cap. I's close, and the italic t2 `Secundo, de nativitate ex
      // utero dupliciter.` (unanchored) opens 43L beneath it.
      2: "Capitulum II",
      // `CAPITULUM III.` read in place on p. 69 at bon-luc-c3-v1-9: full-measure
      // centred small capitals, WITH its period, UNANCHORED (p. 69's nn. 8-11
      // anchor in para 1's body and after), with NO subtitle; it stands at
      // ~0.47 of the leaf (row profile: the only ink crossing the gutter
      // between 0.40 and 0.62) below Cap. II's close, and the italic t2
      // `Tertio, de nativitate extra uterum tripliciter.` (unanchored) opens
      // 69L beneath it.
      3: "Capitulum III",
      // `CAPITULUM IV.` read in place on p. 88 at bon-luc-c4-v1-13: full-measure
      // letter-spaced small capitals, WITH its period, UNANCHORED (p. 88's
      // nn. 10-12 anchor in para 1's body and the divisio after it), with NO
      // subtitle; it stands at ~0.52 of the leaf below Cap. III's close, and
      // the larger-roman t1 `Pars II. De praedicationis magisterio agitur
      // dupliciter.` (unanchored; Tabula Pars II, no `pars:` field, rulings
      // 4/6) opens 88L beneath it.
      4: "Capitulum IV",
      // `CAPITULUM V.` read in place on p. 112 at bon-luc-c5-v1-11: full-measure
      // small capitals, WITH its period, UNANCHORED (p. 112's nn. 10-11 anchor
      // in para 1's body), with NO subtitle; it stands at ~0.58 of the leaf
      // below Cap. IV's close (para 98), and the centred larger-roman t3
      // `Secundo determinatur discipulorum vocatio per duo.` (unanchored) opens
      // 112L beneath it, the small-bold t4 `Primo, quomodo vocentur discipuli
      // de statu iustitiae.` (unanchored) standing in 112R after para 1.
      5: "Capitulum V",
      // `CAPITULUM VI.` read in place on p. 134 at bon-luc-c6-v1-11: full-measure
      // centred small capitals, WITH its period, UNANCHORED (p. 134's nn. 8-12
      // anchor in para 1's body and after), with NO subtitle; it stands at
      // ~0.5 of the leaf below Cap. V's close (para 85 + epilogue), and NO
      // heading stands beneath it: para 1 `Factum est autem in Sabbato.` opens
      // 134L directly (marginale `Pars II. habet duo membra.`), so the chunk
      // takes a sentence title (rulings 33, 40).
      6: "Capitulum VI",
      // `CAPITULUM VII.` read in place on p. 165 at bon-luc-c7-v1-16: full-measure
      // centred small capitals, WITH its period, UNANCHORED (p. 165's nn. 10-12
      // anchor in para 1's body and after), with NO subtitle; it stands at
      // ~0.55 of the leaf below Cap. VI's close (para 111 + epilogue), and the
      // small-bold t4 `Secundo declaratur sublimitas in Doctore tripliciter.`
      // (unanchored) opens 165L beneath it, the two-line t4 `Primo propter
      // excellentiam potestatis probatam per duo miracula.` (unanchored)
      // standing at the head of 165R inside para 1, which titles the chunk.
      7: "Capitulum VII",
      // `CAPITULUM VIII.` read in place on p. 188 at bon-luc-c8-v1-10: full-measure
      // centred small capitals at ~0.47, directly below Cap. VII's last para 84
      // (…et multos avertit ab iniquitate ».), no subtitle, unanchored. Below it
      // the 188L t4 `In secunda parte Apostoli instruuntur specialiter in doctrina
      // mystica Scripturarum.` over para 1 and the 188R t4 `Primo ponitur
      // instructio parabolica in occultis mysteriis per tria.` (title_la, ruling 22).
      8: "Capitulum VIII",
      // `CAPITULUM IX.` read in place on p. 216 at bon-luc-c9-v1-9: full-measure
      // centred small capitals at ~0.39, directly below Cap. VIII's last para 99
      // (…Et sic intelligitur illud praeceptum.), no subtitle, unanchored. Below it
      // the 216L t3 (larger roman, hanging indent) `Quarto determinatur instructorum
      // discipulorum delegatio, primo quoad Apostolos, deinde quoad septuaginta.`
      // over para 1, and in 216R the t4 `Primo agitur de missione Apostolorum quoad
      // tria.` and the t4 `Forma praedicandi dupliciter explicatur.` (title_la,
      // ruling 22), both inside para 1 (ruling 1d).
      9: "Capitulum IX",
      // `CAPITULUM X.` read in place on p. 252 at bon-luc-c10-v1-3: full-measure
      // centred small capitals at ~0.25, directly below Cap. IX's last para 111
      // (…a Domino in deserto interfecti fuerunt.), no subtitle, unanchored. Below
      // it in 252L the t4 `Secundo agitur de missione septuaginta duorum
      // discipulorum quoad tria.` over para 1, then the second t4, printed `Prima
      // pars agit de missione discipulorum comitantium tripliciter.` and carried
      // in the Corrigenda's reformed wording (p. 858; title_la, rulings 4/8/22).
      10: "Capitulum X",
      // `CAPITULUM XI.` read in place on p. 277 at bon-luc-c11-v1-4: full-measure
      // centred small capitals at ~0.31, directly below Cap. X's last para 80
      // (…« nec primam similem visa est nec habere sequentem ».), no subtitle,
      // unanchored. Below it in 277L the t4 `Tertia pars agit de forma orandi
      // tripliciter.` over para 1 (title_la, ruling 22). The running head of p. 277
      // already reads C. XI. above Cap. X's paras 79-80.
      11: "Capitulum XI",
      // `CAPITULUM XII.` read in place on p. 309 at bon-luc-c12-v1-7: full-measure
      // centred small capitals at ~0.59, directly below Cap. XI's last para 102
      // (…« ut Iesum caperent in sermone ».), no subtitle, unanchored. Below it in
      // 309L the t4 `Secundo informat ad fallaciam confutatam vitandam duplici
      // modo.` over para 1, which runs on across the two 310L t4s; the second,
      // `Informatio duplex ad cavendam dolositatem.`, is the title_la (ruling 22).
      // The running head of p. 309 already reads C. XII. above Cap. XI's paras.
      12: "Capitulum XII",
      // `CAPITULUM XIII.` read in place on p. 336 at bon-luc-c13-v1-9: full-measure
      // centred small capitals at ~0.17 of the leaf, directly below Cap. XII's last para 88
      // (…« si tantam neglexerimus salutem »?), no subtitle, unanchored, and NO heading
      // beneath it: para 1 *Aderant autem quidam in ipso tempore.* opens 336L directly
      // under it, so title_la is the sentence title (rulings 33, 40). The running head of
      // p. 336 already reads C. XIII. above Cap. XII's para 88.
      13: "Capitulum XIII",
      // `CAPITULUM XIV.` read in place on p. 358 at bon-luc-c14-v1-6: full-measure
      // centred small capitals at ~0.29-0.32 of the leaf, below Cap. XIII's last para 76
      // (…« investigabiles viae eius »!), no subtitle, unanchored (p. 358's n. 6 anchors
      // in para 1's *intraret*). Below it in 358L the t4 `Confutatio calumniantium
      // miracula, quae fit in convivio, de qua tria.` over para 1, which runs on across
      // the second 358L t4 `Primo confutantur Pharisaei observantes, de quo tria.`, the
      // title_la (ruling 22; the c12-v1-7 shape). The running head of p. 358 already
      // reads C. XIV. above Cap. XIII's para 76.
      14: "Capitulum XIV",
      // `CAPITULUM XV.` read in place on p. 381 at bon-luc-c15-v1-7: full-measure
      // centred small capitals at ~0.555 of the leaf, below Cap. XIV's last para 69
      // (…« Qui elucidant me vitam aeternam habebunt ».), no subtitle, unanchored. Below
      // it in 381L the t4 `Impietas Iudaeorum confutatur tripliciter.` over para 1, which
      // runs on to the t4 at the head of 382L, `Expressio Iudaicae impietatis describitur
      // tripliciter.`, the title_la (ruling 22). The running head of p. 381 already reads
      // C. XV. above Cap. XIV's close.
      15: "Capitulum XV",
      // `CAPITULUM XVI.` read in place on p. 402 at bon-luc-c16-v1-8: full-measure
      // centred small capitals at ~0.46 of the leaf, below Cap. XV's last para 52
      // (…et patri de filio reinvento.), no subtitle, unanchored. Below it in 402L the
      // t4 `Commendatio et persuasio pietatis humanae describitur per documenta et
      // exempla parabolica quoad duo.` over para 1, which runs on across two 402R t4s
      // (`Primo, de pietate humana quoad opera corporalia tripliciter.` and, below the
      // un-numbered subdivisio, `Exemplum parabolicum pietatis providae.`, the title_la:
      // ruling 22, the c12-v1-7 shape). The running head of p. 402 already reads
      // C. XVI. above Cap. XV's close.
      16: "Capitulum XVI",
      // `CAPITULUM XVII.` read in place on p. 425 at bon-luc-c17-v1-4: full-measure
      // centred small capitals at ~0.53 of the leaf, below Cap. XVI's last para 61
      // (…qui praeparatus est diabolo et angelis eius ».), no subtitle, unanchored. Below
      // it in 425L the t4 `De pietate humana quoad opera spiritualia tripliciter.` over
      // para 1, which runs on to the t4 at the head of 426L, `Informatio per documentum
      // rationabile.`, the title_la (ruling 22; the c15-v1-7 shape). The running head of
      // p. 425 already reads C. XVII. above Cap. XVI's close.
      17: "Capitulum XVII",
      // `CAPITULUM XVIII.` read in place on p. 448 at bon-luc-c18-v1-8: full-measure
      // letter-spaced small capitals, WITH its period, at ~0.19 of the leaf, below Cap.
      // XVII's last para 62 (...et sic semper cum Domino erimus ».), which runs across the
      // top band of both columns; no subtitle, unanchored (p. 448's nn. 3-11 anchor in
      // para 1's body and after). Below it in 448L the t4 `De persuasione studiositatis
      // exhibentur duo.` (unanchored), the only heading of the stack and the title_la
      // (ruling 22), over para 1 `Dicebat autem et parabolam ad illos etc.`
      18: "Capitulum XVIII",
      // `CAPITULUM XIX.` read in place on p. 472 at bon-luc-c19-v1-10 (THE p. 472 GATE):
      // full-measure letter-spaced small capitals, WITH its period, at ~0.43 of the leaf,
      // below Cap. XVIII's last para 66 (...maior enim est omni laude ».), which closes
      // 472R ~0.40; no subtitle, unanchored (p. 472's nn. 8-12 anchor in para 1's body and
      // after). Below it in 472L the t4 `Secundo confutat curiositatem in possidendo
      // approbando liberalitatem duplicem.` (small bold, two lines, unanchored), the only
      // heading of the stack and the title_la (ruling 22), over para 1 `Et ingressus
      // perambulabat Iericho etc.` The running head of p. 472 already reads C. XIX.
      19: "Capitulum XIX",
      // `CAPITULUM XX.` read in place on p. 501 at bon-luc-c20-v1-9: full-measure
      // letter-spaced small capitals, WITH its period, at ~0.16 of the leaf, below Cap.
      // XIX's last para 75 (...vitam aeternam habebunt ».), which runs across the top
      // band of both columns; no subtitle, unanchored (p. 501's eleven notes all anchor in
      // para 1's body and after). Below it in 501L TWO t4s stacked around para 1 (small
      // bold, unanchored): `Secundo confutat Iudaeorum incredulitatem per verba et
      // documenta et hoc in tribus partibus.` over para 1 `Et factum est in una dierum
      // etc.`, then `Confutatio Pharisaeorum errantium ex malitia per tria.`, the lowest
      // of the stack and the title_la (ruling 22). Running head of p. 501: C. XX.
      20: "Capitulum XX",
      // `CAPITULUM XXI.` read in place on p. 520 at bon-luc-c21-v1-4: full-measure
      // letter-spaced small capitals, WITH its period, at ~0.24 of the leaf, below Cap.
      // XX's last para 56 (...saturatae sunt carnibus eorum ».), which runs across the top
      // band of both columns; no subtitle, unanchored (p. 520's nn. 3-11 anchor in para 1's
      // body and after). Below it in 520L ONE t4 (small bold, unanchored): `Informatio ad
      // eligentiam meliorum per exemplum viduae.`, the title_la (ruling 22), over para 1
      // `Respiciens autem vidit etc.` Running head of p. 520: C. XXI.
      21: "Capitulum XXI",
      // `CAPITULUM XXII.` read in place on p. 540 at bon-luc-c22-v1-13: full-measure
      // letter-spaced small capitals, WITH its period, at ~0.155 of the leaf, below Cap. XXI's
      // last para 60 (...hauriet salutem a Domino ».), which runs across the top band of both
      // columns; no subtitle, unanchored (p. 540's nn. 2-10 anchor in para 1's body and after).
      // Below it in 540L the stack: the t1 `Pars III. De passionis medicamento agitur
      // dupliciter.` (large roman, centred), para 1, the italic t2 `Primo, de passione quoad
      // quatuor antecedentia.`, un-numbered text, the t3 `Primo, de machinatione proditoris
      // dicuntur quatuor.` (the title_la, ruling 22), un-numbered text, para 2. Running head
      // of p. 540: C. XXII.
      22: "Capitulum XXII",
      // `CAPITULUM XXIII.` read in place on p. 565 at bon-luc-c23-v1-12: full-measure
      // letter-spaced small capitals, WITH its period, at ~0.585 of the leaf, below Cap.
      // XXII's last para 84 (...perdidit prolem et hereditatem.), which closes 565R ~0.57;
      // no subtitle, unanchored (p. 565's nn. 13-14 anchor in para 1's body, *ter-|tio* and
      // *Gali-|laeae*, 565R). Below it in 565L ONE t3 (centred, unanchored): `De accusatione
      // Christi dicuntur duo.`, the title_la (ruling 22), over para 1 `Et surgens omnis
      // multitudo eorum etc.` (no (Vers.) tag). Running head of p. 565: C. XXIII. (already the
      // incoming capitulum, above Cap. XXII's close).
      23: "Capitulum XXIII",
      // Verified in place by bon-luc-c24-v1-12 (2026-11-21): p. 587, below para 72 of Cap. XXIII
      // (across the top band of both columns), the full-measure small-cap `CAPITULUM XXIV.`,
      // unanchored, no subtitle. Below it in 587L the large roman t1 `Pars IV. De resurrectionis
      // tropaeo agitur quadrupliciter.` (centred, the fourth Pars heading), para 1 `Una autem
      // Sabbati valde diluculo etc.` (no (Vers.) tag; the Pars divisio), the italic t2 `Primo, de
      // revelatione resurrectionis tripliciter.`, the un-numbered subdivisio, and the t3 `Occasio
      // revelationis describitur quoad duo.`, the title_la (ruling 22). Running head of p. 587:
      // C. XXIV. (already the incoming capitulum, above Cap. XXIII's close).
      24: "Capitulum XXIV",
    },
  },
  // THE APPENDIX OF TOME VII, work 1 (Appendix pilot, rulings 160-171 of
  // manual-review/vol7-pilot-setup.md; evidence and ruling text in
  // manual-review/appendix-threni-pilot-scouting.md). The editors print it
  // under the half-title (p. 605) APPENDIX / DUORUM OPUSCULORUM SALTEM DUBIORUM,
  // so the work is flagged `attribution: "dubium"` and `appendix: true`
  // (ruling 162): the site prints the status line wherever the work title is
  // printed and groups the Appendix works under an "Appendix" heading in the
  // tome, and the landing page quotes the half-title and the editors' verdict
  // (Prolegomena p. XIII) and says no more (ruling 163). English title
  // "Exposition of the Lamentations of Jeremias the Prophet" (ruling 161).
  // Chunks `bon-thren-prooem` (division 0, type prooemium) and
  // `bon-thren-c{N}-v{a}-{b}` (`verses`, `paragraphs`, `type: pericope`, as
  // Luke), rendered "Cap. N, Vers. a-b" by the commentary branch of
  // buildWorkChunkTitle (ruling 160). Ten chunks per ruling 165's table; each
  // capitulum adds its own line after its heading is read in place.
  threnos: {
    book: 20,
    tome: 7,
    title: "Expositio Threnorum Ieremiae Prophetae",
    initial: "T",
    divisionLabel: "Capitula",
    attribution: "dubium",
    appendix: true,
    landing: {
      halfTitleLa: "Appendix duorum opusculorum saltem dubiorum quae sunt Expositio Threnorum et Orationis Dominicae",
      halfTitleEn: "Appendix of two little works at the least doubtful, which are the Exposition of Lamentations and of the Lord\u2019s Prayer",
      verdictLa: "Cum igitur criteria extrinseca valde faveant Ioanni Pecchamo, nec intrinseca dubium tollant, sed potius augeant, libellum illum saltem ad incerta reiiciendum esse et in appendice ponendum putavimus.",
      verdictEn: "Since therefore the external criteria strongly favour John Peckham, and the internal ones do not remove the doubt but rather increase it, we have judged that this little book is at the least to be put back among the uncertain works and placed in an appendix.",
      verdictSource: "Prolegomena, c. II, p. XIII",
      note: "The Quaracchi editors print it in an appendix as at the least doubtful and think it more probably the work of Bonaventure\u2019s disciple John Peckham, O.F.M. (\u2020 1292).",
    },
    divisions: {
      // `EXPOSITIO THRENORUM IEREMIAE PROPHETAE.` (large display, full
      // measure, with its period) and `PROOEMIUM.` (smaller display) read in
      // place on p. 607 at bon-thren-prooem: both UNANCHORED (p. 607's nine
      // notes all anchor in the body; n. 1 at the lemma *saltandi*).
      0: "Prooemium",
      // `INCIPIT EXPOSITIO THRENORUM.` (full-measure display, ~0.39 of the
      // leaf) and `Capitulum I.` (centred small capitals, ~0.44) read in
      // place on p. 610 at bon-thren-c1-v1-7: both UNANCHORED (p. 610's
      // nn. 5-7 anchor in the body at captivationem, Aleph, Isaias). The
      // in-place heading prints no subtitle, so the line is the bare form.
      1: "Capitulum I",
      // `Capitulum II.` (centred small capitals, full measure, ~0.39 of the
      // leaf, below Cap. I para 60) read in place on p. 625 at
      // bon-thren-c2-v1-10: UNANCHORED (p. 625's n. 5, the `Monitum ad
      // lectores.`, anchors at *obtexit* in Cap. II para 1). No subtitle.
      2: "Capitulum II",
      // `Capitulum III.` (centred small capitals, full measure, at the HEAD
      // of p. 637, ~0.04 of the leaf, under the running head) read in place
      // at bon-thren-c3-v1-18: UNANCHORED (p. 637's n. 1 anchors at *ibi*
      // in Cap. III para 1; no note on codex A's *Alphabetum tertium*, as
      // the Monitum predicts). No subtitle.
      3: "Capitulum III",
      // `Capitulum IV.` (centred small capitals, full measure, ~0.29 of
      // p. 647, under Cap. III para 68's close in 647R) read in place at
      // bon-thren-c4-v1-22: UNANCHORED (p. 647's n. 4, the first note of
      // Cap. IV, anchors at *Rabanum* in para 1). No subtitle. The work ends
      // on p. 651 at `EXPLICIT.` (unanchored) under para 22.
      4: "Capitulum IV",
    },
  },
  // THE APPENDIX OF TOME VII, work 2 (rulings 172-176 of
  // manual-review/vol7-pilot-setup.md; evidence and ruling text in
  // manual-review/appendix-oratio-dominica-pilot-scouting.md). Under the same
  // half-title as the Threni (p. 605), so the same `attribution: "dubium"` and
  // `appendix: true` and the same status line (ruling 173); the landing
  // sentence says what the editors found: Innocent III's exposition of the
  // Lord's Prayer (De sacro altaris mysterio V, cc. 16-20), enlarged with
  // Scripture (Prolegomena c. II, p. XIV, Section 6). ONE chunk, `bon-orat`
  // (division 1, `type: expositio`, `verses: "9-13"`, `paragraphs: "1-13"`),
  // pp. 652-655, the De reductione's shape (ruling 172).
  "oratio-dominica": {
    book: 21,
    tome: 7,
    title: "Expositio Orationis Dominicae",
    initial: "E",
    divisionLabel: "Expositio",
    attribution: "dubium",
    appendix: true,
    landing: {
      halfTitleLa: "Appendix duorum opusculorum saltem dubiorum quae sunt Expositio Threnorum et Orationis Dominicae",
      halfTitleEn: "Appendix of two little works at the least doubtful, which are the Exposition of Lamentations and of the Lord\u2019s Prayer",
      verdictLa: "Ab hac tamen opinione nobis recedendum erat, postquam deprehendimus, hunc libellum, quoad substantiam acceptum, restituendum esse celeberrimo Papae Innocentio III, qui in libro V. de Sacro altaris Mysterio, c. 16-20. expositionem eiusdem orationis habet ita similem, ut haec nostra iure possit vocari eadem, sed interpositis locis Scripturae aucta et hinc inde parum mutata. Quod autem S. Bonaventura ipse auctor sit horum insertorum et mutationum, minime est probabile; omnino autem est incredibile, quod vir humillimus libellum alienum tanquam suum evulgaverit.",
      verdictEn: "From this opinion, however, we had to withdraw, after we found that this little book, taken in its substance, must be restored to the most celebrated Pope Innocent III, who in book V of On the Sacred Mystery of the Altar, cc. 16\u201320, has an exposition of the same prayer so alike that this of ours can rightly be called the same, but enlarged with passages of Scripture set in and here and there a little changed. But that St. Bonaventure himself is the author of these insertions and changes is not at all probable; and it is wholly incredible that a most humble man should have put out another\u2019s little book as his own.",
      verdictSource: "Prolegomena, c. II, p. XIV",
      note: "The Quaracchi editors print it in an appendix as at the least doubtful: they found it to be, in substance, the exposition of the Lord\u2019s Prayer in Innocent III\u2019s De sacro altaris mysterio (V, 16\u201320), enlarged with Scripture by a hand they did not think Bonaventure\u2019s.",
    },
    divisions: {
      // `EXPOSITIO ORATIONIS DOMINICAE.` (large display, full measure, with
      // its period, ~0.16 of p. 652; nothing above it, no running head) read
      // in place at bon-orat: UNANCHORED (p. 652's n. 1 anchors at
      // *complectitur* in para 1). No subtitle, no other heading in the work.
      1: "Expositio Orationis Dominicae",
    },
  },
  // TOME VIII, Opusculum I (Vol VIII rulings 2, 6, 13, 15 of
  // manual-review/vol8-pilot-setup.md; evidence in
  // manual-review/triplici-via-pilot-scouting.md). The volume's first work and
  // its first-work pilot (ruling 2); one WORKS entry per opusculum, book ids
  // 22-45 for Opusc. I-XXIV (ruling 6). English title "On the Threefold Way",
  // subtitle "The Fire of Love" for the printed alias Incendium amoris (ruling
  // 15). Flat capitulum work, rendered "Cap. N" on the Itinerarium's branch of
  // buildWorkChunkTitle. Manifest (ruling 13): bon-trip-c1 (pp. 3-7, the
  // Prologus FOLDED into Cap. I, paras 1-19), c2 (8-11), c3 (11-18), then four
  // additamenta (18-27), whose spurious / compiled labels (ruling 14) need a
  // chunk-level field built with the first additamentum chunk, not here.
  // ⚠ p. 3 n. 1: every capitulum and § title in this work is the EDITORS'
  // (*a nobis aliae aptiores textui additae sunt*); the division lines below
  // are their wording. Each later capitulum adds its own line after its
  // heading is read in place.
  "triplici-via": {
    book: 22,
    tome: 8,
    title: "De triplici via",
    initial: "E",
    classis: VOL8_CLASSIS_I,
    // Vol VIII ruling 21a: the division list holds the three capitula and
    // the four additamenta printed after them.
    divisionLabel: "Capitula and Additamenta",
    countLabel: "3 capitula and 4 additamenta",
    divisions: {
      // `Capitulum I.` (centred small capitals, full measure, ~0.45 of p. 3,
      // under the Prologus) and its italic subtitle read in place at
      // bon-trip-c1: both UNANCHORED (p. 3's n. 1 is anchored on the
      // `PROLOGUS` heading above; nn. 2-6 anchor in the body).
      1: "Capitulum I: De meditatione, qua anima purgatur, illuminatur et perficitur",
      // `Capitulum II.` (centred small capitals, full measure, head of p. 8
      // under the running head) and its italic subtitle read in place at
      // bon-trip-c2, word for word: both UNANCHORED (p. 8's n. 1 anchors in
      // the body at *legendo et*¹). Editors' wording, per p. 3 n. 1.
      2: "Capitulum II: De oratione, qua deploratur miseria, imploratur misericordia, exhibetur latria",
      // `Capitulum III.` (centred small capitals, full measure, ~0.41 of p. 11
      // under Cap. II's ¶ 12) and its italic subtitle read in place at
      // bon-trip-c3, word for word: both UNANCHORED, as are the in-column
      // `§ 1.` / *Praeambulum.* below them (p. 11's n. 8 anchors in the body
      // at *Exodi*⁸). Editors' wording, per p. 3 n. 1. The work ends in this
      // capitulum, on p. 18 above `ADDITAMENTUM I.`
      3: "Capitulum III: De contemplatione, qua pervenitur ad veram sapientiam",
      // Additamenta I-IV = divisions 4-7, after the three capitula (Vol VIII
      // rulings 13-14). Each chunk is `type: additamentum` with `additamentum:
      // N` and a chunk-level `attribution` (I-II "spurium", III-IV
      // "compilatio"), which the chunk page prints as a status line.
      // `ADDITAMENTUM I.` (centred, full measure, unanchored) and `PROLOGUS¹.`
      // (centred in the left column) read in place on p. 18 at bon-trip-add1:
      // the spurious prologue *Evigilans vero animam meam…* (p. 3 n. 1,
      // *certissime spurius*).
      4: "Additamentum I: Prologus",
      // `ADDITAMENTUM II.` (centred, full measure, ~0.54 of p. 18 under the
      // prologue) read in place at bon-trip-add2: UNANCHORED and with NO
      // subtitle; p. 18 *Notae ad additamenta* n. 2 (*Hoc additamentum certo
      // spurium habetur…*) anchors in the body at ¶ 1's *Nota*².
      5: "Additamentum II",
      // `ADDITAMENTUM III.` (centred, full measure, ~0.57 of p. 19 under
      // Additamentum II's close; UNANCHORED) and its italic subtitle read in
      // place at bon-trip-add3, word for word: the subtitle carries p. 19
      // n. 13 (*…ex variis locis operum S. Bonaventurae sumtum est, modo
      // contractum, modo adauctum*), which runs over onto p. 20.
      6: "Additamentum III: De speculatione Dei per vestigia eius in universo",
      // `ADDITAMENTUM IV.` (centred, full measure, ~0.53 of p. 23 under
      // Additamentum III's close; UNANCHORED, NO subtitle) read in place at
      // bon-trip-add4; ¶ 16's first word *Septem* carries p. 23 n. 6 (*Quartum
      // additamentum in codd. S T sequitur in fine capituli III. n. 14…*,
      // *numeros progressivos pro additamentis III. et IV. retinuimus*).
      7: "Additamentum IV",
    },
  },
  // TOME VIII, Opusculum II (Vol VIII rulings 46-56 of
  // manual-review/vol8-pilot-setup.md; evidence in
  // manual-review/soliloquium-pilot-scouting.md). Slug, English title and
  // book id 23 per ruling 50. Flat capitulum work: the Prologus is its OWN
  // chunk at division 0 (ruling 47; its paragraph run, prol. nn. 1-4, is its
  // own), Capitula I-IV are divisions 1-4, rendered "Prologus" / "Cap. N" on
  // the Itinerarium's branch of buildWorkChunkTitle. Manifest (ruling 48):
  // bon-sol-prol, then nine ¶-range chunks c1-n1-9 ... c4-n20-27. Initial
  // `F` for the Prologus's first word *Flecto* (p. 28). No note in this work
  // claims or disowns the headings (ruling 51). Each capitulum adds its own
  // division line after its heading is read in place, word for word.
  soliloquium: {
    book: 23,
    tome: 8,
    title: "Soliloquium de quatuor mentalibus exercitiis",
    initial: "F",
    classis: VOL8_CLASSIS_I,
    divisionLabel: "Capitula",
    divisions: {
      // `PROLOGUS.` (centred capitals, full measure, under the ornamental
      // rule of the `OPUSCULUM II.` / `SOLILOQUIUM` / `DE QUATUOR MENTALIBUS
      // EXERCITIIS` display stack) read in place at bon-sol-prol on p. 28:
      // UNANCHORED, as is every line of the stack (p. 28 n. 1 anchors in the
      // body at ¶ 1's *tertio*¹).
      0: "Prologus",
      // `Capitulum I.` (centred small capitals, full measure, ~0.55 of p. 29
      // under the Prologus's close) and its two-line italic subtitle read in
      // place at bon-sol-c1-n1-9, word for word: both UNANCHORED, as are the
      // in-column `§ 1.` / *Praeambulum.* below them (p. 29 nn. 8-9 anchor in
      // the body at *Ambrosium* and *Papam*). The plate sets *pernaturam*
      // without a space; printed here as two words. Shared by the three
      // Cap. I chunks (c1-n1-9, c1-n10-28, c1-n29-46).
      1: "Capitulum I: Quomodo anima per mentale exercitium debeat radium contemplationis reflectere ad interiora sua, ut videat, qualiter sit formata per naturam, deformata per culpam et reformata per gratiam",
      // `Capitulum II.` (centred small capitals, full measure, ~0.47 of p. 44
      // under Cap. I's close) and its three-line italic subtitle read in place
      // at bon-sol-c2-n1-12, word for word: both UNANCHORED (p. 44 nn. 6-7
      // anchor in the body at ¶ 1's *diligas* and *Augustinus*). The plate
      // prints *debet*, where Cap. I's title has *debeat*. Shared by the two
      // Cap. II chunks (c2-n1-12, c2-n13-20).
      2: "Capitulum II: Quomodo anima per mentale exercitium debet radium contemplationis convertere ad exteriora, ut cognoscat, quam instabilis sit mundana opulentia, quam mutabilis mundana excellentia, et quam miserabilis mundana magnificentia",
      // `Capitulum III.` (centred small capitals, full measure, ~0.28 of
      // p. 52 under Cap. II's close) and its three-line italic subtitle read
      // in place at bon-sol-c3 from a full-width crop, word for word: both
      // UNANCHORED (p. 52 nn. 3-9 anchor in the body, n. 3 at ¶ 1's
      // *Domini*). The plate prints *debeat*, as Cap. I's title (Cap. II's
      // has *debet*). One chunk (bon-sol-c3) holds the whole capitulum.
      3: "Capitulum III: Quomodo anima per mentale exercitium debeat radium contemplationis convertere ad inferiora, ut intelligat humanae mortis inevitabilem necessitatem, iudicii finalis formidabilem aequitatem, poenae infernalis intolerabilem asperitatem",
      // `Capitulum IV.` (centred small capitals, full measure, ~0.57 of
      // p. 56 under Cap. III's close) and its three-line italic subtitle read
      // in place at bon-sol-c4-n1-8 from a full-width crop, word for word:
      // both UNANCHORED (p. 56 n. 9 anchors in the body at ¶ 1's *Domini*).
      // The plate prints *debeat* (as Cap. I and III; Cap. II has *debet*)
      // and *reflectere*, as Cap. I. Several italic e's in the subtitle print
      // without their crossbar (*caeli*, *ex*, *vel*); read as e. Shared by
      // the three Cap. IV chunks (c4-n1-8, c4-n9-19, c4-n20-27).
      4: "Capitulum IV: Quomodo anima per mentale exercitium debeat radium contemplationis reflectere ad superiora, ut videat duodecim gaudia caeli orta ex contemplatione vel inferiorum, vel exteriorum, vel interiorum, vel superiorum",
    },
  },
  // TOME VIII, Opusculum III (Vol VIII rulings 76-88 of
  // manual-review/vol8-pilot-setup.md; evidence in
  // manual-review/lignum-vitae-pilot-scouting.md). Slug, English title and
  // book id 24 per ruling 80. Five chunks by mysterium (ruling 77):
  // bon-lv-prol (division 0: Prologus ¶¶ 1-6 + the capitula table of the 48
  // verses + the tree plate's text), bon-lv-m1..m3 (divisions 1-3, the three
  // mysteria, rendered "Myst. N"), bon-lv-add (division 4, the Additamentum,
  // named type-first). Initial `C` for the Prologus's first word *Christo*
  // (p. 68). Each later chunk adds its own division line after its heading is
  // read in place, word for word.
  "lignum-vitae": {
    book: 24,
    tome: 8,
    title: "Lignum vitae",
    initial: "C",
    classis: VOL8_CLASSIS_I,
    divisionLabel: "Mysteria and Additamentum",
    countLabel: "3 mysteria and an additamentum",
    divisions: {
      // `PROLOGUS.` (centred capitals, full measure, under the ornamental rule
      // of the `OPUSCULUM III.` / `LIGNUM VITAE` display stack) read in place
      // at bon-lv-prol on p. 68: UNANCHORED, as is every line of the stack
      // (p. 68 n. 1 anchors in the body at ¶ 1's *secundo*¹).
      0: "Prologus",
      // `DE MYSTERIO ORIGINIS.` (centred capitals, IN-COLUMN at the head of
      // p. 71's left column, not full measure) read in place at bon-lv-m1,
      // word for word: UNANCHORED (p. 71 n. 1 anchors on the Fructus I
      // heading below it). One chunk (bon-lv-m1, ¶¶ 1-16) holds the whole
      // mysterium.
      1: "De mysterio originis",
      // `DE MYSTERIO PASSIONIS.` (centred capitals, IN-COLUMN in p. 75's
      // left column below para 16, not full measure) read in place at
      // bon-lv-m2, word for word: UNANCHORED, as are Fructus V and its
      // versicle. One chunk (bon-lv-m2, paras 17-32) holds the whole mysterium.
      2: "De mysterio passionis",
      // `DE MYSTERIO GLORIFICATIONIS.` (centred capitals, IN-COLUMN in p. 80's
      // right column below para 32, not full measure) read in place at
      // bon-lv-m3, word for word: UNANCHORED, as are Fructus IX and its
      // versicle (p. 80's ten notes are all bon-lv-m2's). One chunk
      // (bon-lv-m3, paras 33-49, to EXPLICIT LIGNUM VITAE on p. 86) holds the
      // whole mysterium.
      3: "De mysterio glorificationis",
      // `ADDITAMENTUM¹.` (centred capitals, full measure, below EXPLICIT
      // LIGNUM VITAE. on p. 86) read in place at bon-lv-add: ANCHORED
      // (p. 86 *Notae ad additamentum* n. 1, *Genuinus rhythmus S.
      // Bonaventurae … a subsequentibus auctoribus multipliciter mutatus et
      // adauctus est*), with NO numeral and NO subtitle: the work's only
      // additamentum. Chunk-level attribution "adauctum" (ruling 83).
      4: "Additamentum",
    },
    // The tree plate (ruling 78): the edition's only illustration so far,
    // bound between pp. 68 and 69 (PDF 199). Rendered at the head of `chunk`
    // and on the work's landing page. The image is a crop of
    // raw/vision/vol8/plate-lignum-vitae.png (300 dpi, gitignored) written to
    // site/public/images/ at 1600 and 800 px wide. The transcription and
    // translation are NOT kept here: they are read at build from the two
    // tables under "THE TREE PLATE" in the chunk's `## Notes`, so the chunk
    // stays their single source (see parsePlateTranscription).
    plate: {
      chunk: "bon-lv-prol",
      src: "/images/lignum-vitae-plate.webp",
      width: 1600,
      height: 2404,
      srcSmall: "/images/lignum-vitae-plate-800.webp",
      widthSmall: 800,
      alt:
        "Engraved tree of life. The crucified Christ hangs on the trunk, which is lettered LIGNUM VITAE " +
        "and carries banderoles reading ORIGO at its foot, PASSIO at mid-trunk and GLORIFICATIO above his " +
        "head; over him a pelican feeds her young on a nest, under a banderole reading SIMILIS FACTUS SUM " +
        "PELLICANO. Twelve branches, six on each side in three tiers, each end in a round fruit lettered " +
        "with one of the twelve fruit titles and bear four heart-shaped leaves lettered with that fruit's " +
        "verses on Jesus. The strophe O crux, frutex salvificus is lettered either side of the trunk above " +
        "the roots, and the verse from Apocalypse 22 runs in an arc beneath them.",
      title: "The tree of life: the plate bound between pp. 68 and 69",
      origin:
        "The 1898 editors had this sketch drawn and prefixed to the work as a faithful interpretation of the " +
        "Prologue’s description (Prolegomena c. I § 3 b); the pelican and its banderole are the " +
        "draughtsman’s addition, named neither in the text nor in the Prologue.",
    },
  },

  // TOME VIII, Opusculum IV (Vol VIII rulings 106-115 of
  // manual-review/vol8-pilot-setup.md; evidence in
  // manual-review/quinque-festivitatibus-pilot-scouting.md). Slug, English
  // title and book id 25 per ruling 110. Three chunks (ruling 107):
  // bon-fest-c1 (division 1: the body, Prologus + Festivitates I-V, pp. 88-95,
  // named "Festivitates I–V"; five paragraph runs restarting at 1 in each
  // Festivitas, so no `paragraphs:` field, ruling 112), then bon-fest-add1 and
  // bon-fest-add2 (division 2, the Additamenta, `type: additamentum`,
  // `additamentum: 1 | 2`, named type-first; attribution "interpolatio",
  // ruling 109, built with add1). Initial `C` for the Prologus's first word
  // *Cum* (p. 88). `Festivitas N.` → "Feast N." in English (ruling 111).
  "quinque-festivitatibus": {
    book: 25,
    tome: 8,
    title: "De quinque festivitatibus pueri Iesu",
    initial: "C",
    classis: VOL8_CLASSIS_I,
    divisionLabel: "Feasts and Additamenta",
    countLabel: "5 feasts and 2 additamenta",
    divisions: {
      // The body, read in place at bon-fest-c1: the `OPUSCULUM IV.` / `DE
      // QUINQUE FESTIVITATIBUS` / `PUERI IESU` display stack and `PROLOGUS.`
      // (p. 88), then five full-measure small-capital `Festivitas N.` headings
      // with italic subtitles (pp. 88, 91, 92, 93, 94), every one UNANCHORED:
      // I *Quomodo Filius Dei, Christus Iesus a mente devota spiritualiter
      // concipiatur*; II *Quomodo Filius Dei in mente devota spiritualiter
      // nascatur*; III *Quomodo infans Iesus a devota anima spiritualiter sit
      // nominandus*; IV *Quomodo Filius Dei a devota anima cum Magis sit
      // spiritualiter quaerendus et adorandus*; V *Quomodo Filius Dei a devota
      // anima spiritualiter praesentetur in templo*. Ends on `Explicit.` at the
      // foot of p. 95's right column, above `ADDITAMENTUM I.`
      1: "De quinque festivitatibus",
      // The Additamenta, read in place at bon-fest-add1: `ADDITAMENTUM I.`
      // (capitals, full measure, UNANCHORED, no subtitle) below Fest. V's
      // `Explicit.` on p. 95, to *… continebas corporaliter.* on p. 96, then
      // `ADDITAMENTUM II.` (full measure, unanchored) mid-p. 96. Both share
      // division 2 (ruling 107) and name themselves type-first ("Additamentum
      // I" / "II"); the division sort orders them by `additamentum`. Chunk
      // attribution "interpolatio" (ruling 109): I is the Vatican's
      // continuation of Festivitas II (p. 92 n. 1), II of Festivitas IV
      // (p. 94 n. 4).
      2: "Additamenta",
    },
  },

  // TOME VIII, Opusculum V (Vol VIII rulings 133-144 of
  // manual-review/vol8-pilot-setup.md; evidence in
  // manual-review/praeparatione-missam-pilot-scouting.md). ONE chunk with a
  // suffix-less id, bon-praep (rulings 134-135, the bon-red precedent:
  // `type: opusculum`, division 1, named "Opusculum" type-first, no title
  // branch). Slug, English title, book id 26 and countLabel per ruling 136
  // (with one division the default would read "1 capitula"). Genuine, no
  // attribution label (ruling 137). Initial `A` for the Prologus's first
  // word *Ad honorem* (p. 99). Three paragraph runs (Cap. I's opener
  // unnumbered, Cap. I 1-19 through §§ 1-4, Cap. II 1-5), so no
  // `paragraphs:` field (ruling 112's form; J-18 generalised, ruling 144).
  "praeparatione-missam": {
    book: 26,
    tome: 8,
    title: "Tractatus de praeparatione ad Missam",
    initial: "A",
    classis: VOL8_CLASSIS_I,
    divisionLabel: "Capitula",
    countLabel: "a prologue and 2 capitula",
    divisions: {
      // The whole work, read in place at bon-praep: the `OPUSCULUM V.` /
      // `TRACTATUS` / `DE PRAEPARATIONE AD MISSAM` display stack, the
      // ANCHORED `PROLOGUS¹.` (p. 99 n. 1: title, the editors' two chapters,
      // their variant policy), `Capitulum I.` *De praemittenda quadruplici
      // sui ipsius probatione* (p. 99, §§ 1-4, the `Oratio.` of ¶ 11 on
      // p. 103) and `Capitulum II.` *De contritione et confessione, de
      // praeparatione immediata et de ipsa celebratione* (p. 105, the
      // `Oratio.` of ¶ 4 on p. 106), to `Explicit.` in p. 106's right column.
      // The chapter division and all titles are the editors' (tr-headings).
      1: "De praeparatione ad Missam",
    },
  },

  // TOME VIII, Opusculum VI (Vol VIII rulings 158-170 of
  // manual-review/vol8-pilot-setup.md; evidence in
  // manual-review/perfectione-vitae-pilot-scouting.md). Slug, English title,
  // book id 27 and countLabel per ruling 161 (four divisions would otherwise
  // read "4 capitula"). Genuine, no attribution label (ruling 162). Four
  // chunks of two whole capitula (ruling 159): bon-pvs-c1-2 (division 1, with
  // the Prologus folded in, ruling 160) · c3-4 (2) · c5-6 (3) · c7-8 (4),
  // `type: capitulum`, `capitulum:` the first of the pair, named "Capp. I–II"
  // ... "Capp. VII–VIII" by buildWorkChunkTitle. Every capitulum restarts its
  // paragraph numbering, so no `paragraphs:` field (ruling 112's form; J-18,
  // ruling 170). Initial `B` for the Prologus's first word *Beatus* (p. 107).
  // The chapter titles are the author's (Prologus: *singulorum capitulorum
  // praemisi titulos*), so no tr-headings (ruling 163). Each later chunk adds
  // its own division line after its two headings are read in place.
  "perfectione-vitae-sorores": {
    book: 27,
    tome: 8,
    title: "De perfectione vitae ad Sorores",
    initial: "B",
    classis: VOL8_CLASSIS_I,
    divisionLabel: "Capitula",
    countLabel: "a prologue and 8 capitula",
    divisions: {
      // Read in place at bon-pvs-c1-2: the `OPUSCULUM VI.` / `DE PERFECTIONE
      // VITAE` / `AD SORORES` display stack and the ANCHORED `PROLOGUS¹.`
      // (p. 107 n. 1: the codices' prologue rubrics), Prologus paras 1-2 and
      // the author's table of the eight capitula (p. 108 R), then
      // `Capitulum I.` *De vera sui ipsius cognitione.* (full measure, p. 108)
      // and `Capitulum II.` *De vera humilitate.* (head of p. 110), both
      // unanchored and agreeing word for word with the table; to Cap. II
      // para 8 at ~0.52 of p. 112, above `Capitulum III.`
      1: "Prologus, Capitula I–II: De vera sui ipsius cognitione; De vera humilitate",
      // Read in place at bon-pvs-c3-4: `Capitulum III.` *De perfecta
      // paupertate.* (full measure, ~0.55 of p. 112) and `Capitulum IV.`
      // *De silentio et taciturnitate.* (full measure, ~0.35 of p. 115), both
      // unanchored and agreeing word for word with the table; to Cap. IV
      // para 5 at ~0.14 of p. 117, above `Capitulum V.`
      2: "Capitula III–IV: De perfecta paupertate; De silentio et taciturnitate",
      // Read in place at bon-pvs-c5-6: `Capitulum V.` *De studio orationis.*
      // (full measure, ~0.17 of p. 117) and `Capitulum VI.` *De passionis
      // Christi memoria.* (full measure, ~0.41 of p. 120), both unanchored and
      // agreeing word for word with the table; to Cap. VI para 11 at ~0.14 of
      // p. 124, above `Capitulum VII.`
      3: "Capitula V–VI: De studio orationis; De passionis Christi memoria",
      // Read in place at bon-pvs-c7-8: `Capitulum VII.` *De perfecta Dei
      // caritate.* (full measure, ~0.17 of p. 124) and `Capitulum VIII.` *De
      // finali perseverantia.* (full measure, ~0.29 of p. 125), both
      // unanchored and agreeing word for word with the table; to Cap. VIII
      // para 8's doxology *... saecula saeculorum. Amen.* at ~0.17 of p. 127,
      // the work's END (ornament ~0.58, no Explicit in the text; p. 128 opens
      // Opusc. VII).
      4: "Capitula VII–VIII: De perfecta Dei caritate; De finali perseverantia",
    },
  },

  // TOME VIII, Opusculum VII (Vol VIII rulings 187-199 of
  // manual-review/vol8-pilot-setup.md; evidence in
  // manual-review/regimine-animae-pilot-scouting.md). ONE chunk with a
  // suffix-less id, bon-regim (ruling 188; NOT bon-reg, which the Regula works
  // XVI / XVII / XX will want as a prefix): `type: opusculum`, division 1,
  // `paragraphs: "1-10"` (one run). Slug, English title and book id 28 per
  // ruling 189; NO countLabel, so the /tome/8 card reads "One text", true of
  // an undivided work. Genuine, no attribution label, and no addressee in the
  // title (ruling 190: the editors leave Blanche / a religious man
  // undecided, Prolegomena c. I § 7 b). Initial `P` for para 1's *Primum*.
  "regimine-animae": {
    book: 28,
    tome: 8,
    title: "De regimine animae",
    initial: "P",
    classis: VOL8_CLASSIS_I,
    divisionLabel: "Opusculum",
    divisions: {
      // The whole work, read in place at bon-regim: the `OPUSCULUM VII.` /
      // `DE REGIMINE ANIMAE` display stack with the anchor on the title line
      // (p. 128 n. 1), no prologue and no headings, paras 1-10 to *Amen* and
      // `Explicit.` at ~0.62 of p. 130's right column; p. 131 opens
      // Opusc. VIII.
      1: "De regimine animae",
    },
  },

  // TOME VIII, Opusculum VIII (Vol VIII rulings 218-232 of
  // manual-review/vol8-pilot-setup.md; evidence in
  // manual-review/sex-alis-pilot-scouting.md). Slug, English title, book id
  // 29 and countLabel per ruling 223. Genuine, no attribution label on the
  // work (ruling 224). Five chunks (ruling 219): bon-alis-c1-2 (division 1,
  // with the unnumbered, unanchored Prologus folded in, ruling 220) · c3-4 (2)
  // · c5-6 (3) · c7 (4), `type: capitulum`, `capitulum:` the first of the
  // chunk, named "Capp. I–II" / "Capp. III–IV" / "Capp. V–VI" / "Cap. VII"
  // by buildWorkChunkTitle; and bon-alis-add (division 5, `type:
  // additamentum`, no `additamentum: N`, the tabula; rulings 221-222 are that
  // chunk's: UNNUMBERED_ADDITAMENTUM and the `tabula` attribution value go in
  // with it). Every capitulum restarts its paragraph numbering, so no
  // `paragraphs:` field on the pair chunks (ruling 112's form; J-18, J-27).
  // Initial `D` for the Prologus's first word *Da* (p. 131). The chapter
  // division and titles are the editions', not the author's (p. 147 n. 6,
  // p. 151 n. 1), so `tr-headings` on "Chapter I." (ruling 225). Each later
  // chunk adds its own division line after its headings are read in place.
  "sex-alis-seraphim": {
    book: 29,
    tome: 8,
    title: "De sex alis Seraphim",
    initial: "D",
    classis: VOL8_CLASSIS_I,
    divisionLabel: "Capitula",
    countLabel: "a prologue, 7 capitula and an additamentum",
    divisions: {
      // Read in place at bon-alis-c1-2: the `OPUSCULUM VIII.` / `DE SEX ALIS
      // SERAPHIM` display stack and the full-measure `PROLOGUS.` (p. 131),
      // none of them anchored, then `Capitulum I.` *Seligendi apti superiores
      // inter multos; incipientes indigent magistro; magistro non indigentes
      // debent habere quatuor perfectiones.* (full measure, p. 131) and
      // `Capitulum II.` *De prima ala praelatorum, quae est zelus iustitiae.*
      // (full measure, mid-leaf p. 133), both unanchored; to Cap. II para 17
      // at ~0.24 of p. 136's right column, above `Capitulum III.`
      1: "Prologus, Capitula I–II: Seligendi apti superiores inter multos …; De prima ala praelatorum, quae est zelus iustitiae",
      // Read in place at bon-alis-c3-4: `Capitulum III.` *De secunda ala
      // praelatorum, quae est pietas.* (full measure, ~0.28 of p. 136, below
      // Cap. II para 17) and `Capitulum IV.` *De tertia praelatorum ala, quae
      // est patientia.* (full measure, ~0.10 of p. 138, below Cap. III para
      // 9's unanchored tail; the word order differs from Cap. III's, as
      // printed), both unanchored; to Cap. IV para 10 at ~0.49 of p. 140's
      // right column, above `Capitulum V.`
      2: "Capitula III–IV: De secunda ala praelatorum, quae est pietas; De tertia praelatorum ala, quae est patientia",
      // Read in place at bon-alis-c5-6: `Capitulum V.` *De quarta praelatorum
      // ala, quae est exemplaritas vitae.* (full measure, ~0.52 of p. 140, below
      // Cap. IV para 10) and `Capitulum VI.` *De quinta ala praelatorum, quae est
      // circumspecta discretio.* (full measure, ~0.46 of p. 142, below Cap. V
      // para 9; the word order differs between the two, as printed), both
      // unanchored; to Cap. VI para 20 at ~0.50 of p. 147's right column, above
      // `Capitulum VII.`
      3: "Capitula V–VI: De quarta praelatorum ala, quae est exemplaritas vitae; De quinta ala praelatorum, quae est circumspecta discretio",
      // Read in place at bon-alis-c7: `Capitulum VII.` *De sexta ala
      // praelatorum, quae est devotio ad Deum.* (full measure, ~0.53 of p. 147,
      // below Cap. VI para 20), unanchored; to Cap. VII para 15's *... quod nobis
      // praestare dignetur Iesus Christus. Amen.* at ~0.14 of p. 151, above
      // `ADDITAMENTUM¹.` (running head ADDITAMENTUM over the tail).
      4: "Capitulum VII: De sexta ala praelatorum, quae est devotio ad Deum",
      // `ADDITAMENTUM¹.` (centred capitals, full measure, ~0.15 of p. 151,
      // below Cap. VII para 15's unanchored tail) read in place at
      // bon-alis-add: ANCHORED (p. 151 n. 1, *Haec tabula, quae refert
      // principales sententias praecedentis opusculi …*), with NO numeral and
      // NO subtitle: the work's only additamentum, the tabula of 42 unnumbered
      // rubrics, closed by `EXPLICIT OPUSCULUM CUM TABULA.` Chunk-level
      // attribution "tabula" (ruling 222). The work ends here (p. 152 opens
      // Opusc. IX).
      5: "Additamentum",
    },
  },

  // TOME VIII, Opusculum IX (Vol VIII rulings 256-269 of
  // manual-review/vol8-pilot-setup.md; evidence in
  // manual-review/officium-passione-pilot-scouting.md). The first liturgical
  // office in the corpus. ONE chunk with a suffix-less id, bon-offpass (ruling
  // 257; NOT bon-off, which Opusc. XIX Epistolae officiales may want as a
  // prefix): `type: opusculum`, division 1, no `paragraphs:` (no paragraph
  // numbers are printed; the eight hour headings are the only interior
  // address). Slug, English title, book id 30, countLabel "8 hours" and the
  // new genre "Liturgical office" per ruling 258. Genuine, no attribution
  // label (ruling 259). Initial `D` for the opening *Domine, labia mea*.
  "officium-passione": {
    book: 30,
    tome: 8,
    title: "Officium de passione Domini",
    initial: "D",
    classis: VOL8_CLASSIS_I,
    divisionLabel: "Opusculum",
    countLabel: "8 hours",
    divisions: {
      // The whole work, read in place at bon-offpass: the `OPUSCULUM IX.` /
      // `OFFICIUM DE PASSIONE DOMINI` display stack with the anchor on the
      // title line (p. 152 n. 1), the eight hours (Matins with its Nocturn,
      // Lauds, Prime, Terce, Sext, None, Vespers, Compline), to the Compline
      // prayer's *Qui vivis et regnas etc.* in p. 158's right column and an
      // ornamental tailpiece (no Explicit); p. 159 opens Opusc. X.
      1: "Officium de passione Domini",
    },
  },

  // TOME VIII, Opusculum X (Vol VIII rulings 287-305 of
  // manual-review/vol8-pilot-setup.md; evidence in
  // manual-review/vitis-mystica-pilot-scouting.md). Slug, English title, book
  // id 31, initial `E` (*Ego sum vitis vera*) and countLabel per ruling 294.
  // The body (the genuine short form, Prolegomena c. I § 10 a, c) takes no
  // attribution label (ruling 295); the six Additamenta (the long recension's
  // insertions, § 10 b, d) take `interpolatio` chunk by chunk (ruling 292).
  // FIFTEEN divisions planned (rulings 289-290), each added here only when its
  // chunk lands and its headings are read in place:
  //   1 bon-vit-c1-2 (Prologus folded in, unnumbered, ruling 296; Capp. I-II)
  //   2 bon-vit-c3-4 · 3 bon-vit-c5-6 · 4 bon-vit-c7-13 · 5 bon-vit-c14-17 ·
  //   6 bon-vit-c18-24 (body: `type: capitulum`, `capitulum:` the first of
  //   the group, named "Capp. I–II" ... by buildWorkChunkTitle; every
  //   capitulum restarts its paragraph numbering, so no `paragraphs:` on body
  //   chunks, ruling 299; J-18)
  //   7 bon-vit-add1-3 · 8 bon-vit-add4-n50-63 · 9 bon-vit-add4-n64-79 ·
  //   10 bon-vit-add4-n80-92 · 11 bon-vit-add4-n93-107 ·
  //   12 bon-vit-add4-n108-120 · 13 bon-vit-add5 · 14 bon-vit-add6-n153-159 ·
  //   15 bon-vit-add6-n160-177 (`type: additamentum`, Bonelli's progressive
  //   paragraph numbers, `paragraphs:` on the single-run chunks; their names
  //   and the attribution line are those chunks' own code, not built yet).
  "vitis-mystica": {
    book: 31,
    tome: 8,
    title: "Vitis mystica seu Tractatus de passione Domini",
    initial: "E",
    classis: VOL8_CLASSIS_I,
    divisionLabel: "Capitula",
    countLabel: "a prologue, 24 capitula and 6 additamenta",
    divisions: {
      // Read in place at bon-vit-c1-2: the `OPUSCULUM X.` / `VITIS MYSTICA` /
      // `SEU` / `TRACTATUS DE PASSIONE DOMINI` display stack (unanchored) and
      // the full-measure `PROLOGUS¹.` (anchored, p. 159 n. 1), then
      // `Capitulum I.` *De proprietatibus vitis⁵.* (p. 159) and `Capitulum
      // II.` *De praecisione vitis⁶.* (mid-leaf p. 160), the subtitles
      // anchored, the `Capitulum` lines not; to Cap. II para 4 *... subsecutus⁹.*
      // at the foot of p. 161's right column (p. 162 opens Cap. III).
      1: "Prologus, Capitula I–II: De proprietatibus vitis; De praecisione vitis",
      // Read in place at bon-vit-c3-4: `Capitulum III.` *De circumfossione
      // vitis¹.* heads p. 162 and `Capitulum IV.` *De ligatura vitis³.* stands
      // full measure at ~0.17 of p. 165 (subtitles anchored, the `Capitulum`
      // lines not); to Cap. IV para 5 *... efficiamur⁴.* at ~0.20 of p. 168,
      // where Capitulum V begins (p. 168 split 4/3 by anchor).
      2: "Capitula III–IV: De circumfossione vitis; De ligatura vitis",
      // Read in place at bon-vit-c5-6: `Capitulum V.` *De similitudine ipsius
      // vitis et primo quoad eius corpus⁵.* stands full measure at ~0.24 of
      // p. 168 and `Capitulum VI.` *De secunda similitudine sive de foliis
      // vitis, et primo in generali⁸.* at ~0.36 of p. 171 (subtitles anchored,
      // the `Capitulum` lines not); to Cap. VI para 3 *... a voluntaria Christi
      // sponsa.* at ~0.30 of p. 172, where Capitulum VII begins (~0.33) (p. 172 split
      // 6/3 by anchor).
      3: "Capitula V–VI: De similitudine ipsius vitis et primo quoad eius corpus; De secunda similitudine sive de foliis vitis, et primo in generali",
      // Read in place at bon-vit-c7-13: `Capitulum VII.` *De foliis vitis in
      // speciali et de primo verbo Christi in cruce⁷.* at ~0.33 of p. 172, then
      // `Capitulum VIII.`-`XIII.` *De secundo ... septimo folio vitis sive verbo
      // Christi in cruce* (p. 173 ~0.29, p. 174 ~0.27, p. 175 ~0.38, p. 176
      // ~0.27, heading p. 178 and p. 179); every subtitle anchored, the
      // `Capitulum` lines not; to Cap. XIII para 1 *... Patris sui manibus
      // commendaret.* at ~0.31 of p. 179, where Capitulum XIV begins (~0.36)
      // (p. 179 split 6/2 by anchor).
      4: "Capitula VII–XIII: De foliis vitis in speciali et de primo verbo Christi in cruce; De secundo … septimo folio vitis sive verbo Christi in cruce",
      // Read in place at bon-vit-c14-17: `Capitulum XIV.` *De tertia
      // similitudine vitis quoad flores⁷.* at ~0.36 of p. 179, `Capitulum XV.`
      // *De flore rosae rubentis et ardentis in genere³.* at ~0.17 of p. 180,
      // `Capitulum XVI.` *De rosa caritatis.* and `Capitulum XVII.` *De rosa
      // passionis.* at ~0.20 and ~0.44 of p. 182 (XIV and XV subtitles anchored,
      // XVI and XVII NOT, read at 2x; the `Capitulum` lines not); to Cap. XVII
      // para 1 *... memoriae arctius imprimantur.* at ~0.14 of p. 183, where
      // Capitulum XVIII begins (~0.18) (p. 183 split 2/7 by anchor).
      5: "Capitula XIV–XVII: De tertia similitudine vitis quoad flores; De flore rosae rubentis et ardentis in genere; De rosa caritatis; De rosa passionis",
      // Read in place at bon-vit-c18-24: `Capitulum XVIII.` *De prima effusione
      // sanguinis Iesu Christi³.* at ~0.18 of p. 183 (subtitle anchored);
      // XIX *De secunda effusione sanguinis.* (p. 184 ~0.13), XX *De tertia …*
      // (p. 184 ~0.51), XXI *De quarta …* (p. 185 ~0.21), XXII *De quinta …*
      // (p. 185 ~0.45), XXIII *De sexta et septima effusione sanguinis.*
      // (p. 186 ~0.24), all five subtitles UNANCHORED; XXIV *Hortatio ad
      // contemplandam passionem et caritatem Christi⁹.* (p. 187 ~0.37,
      // anchored; the rubric only in F per its note). To Cap. XXIV para 4
      // *... Amen.* at ~0.29 of p. 189 -- the genuine end -- above the
      // full-measure ADDITAMENTUM I (p. 189 carries two registers).
      6: "Capitula XVIII–XXIV: De prima effusione sanguinis Iesu Christi; De secunda … septima effusione sanguinis; Hortatio ad contemplandam passionem et caritatem Christi",
      // Read in place at bon-vit-add1-3: full-measure `ADDITAMENTUM I¹` at
      // ~0.33 of p. 189 (below Cap. XXIV's Amen; anchored, second register
      // *Notae ad additamenta* n. 1), `ADDITAMENTUM II⁴` mid-p. 190 and
      // `ADDITAMENTUM III⁴` at ~0.22 of p. 191 (both anchored), no subtitles;
      // Add. III carries the long recension's `Caput XI.` (unanchored; subtitle
      // *De tribus caritatis speciebus, per tria priora verba commendatis¹³*).
      // Ends at ~0.55 of p. 191; ADDITAMENTUM IV heads p. 192 (leaf edge).
      // Attribution interpolatio (ruling 292).
      7: "Additamenta I–III",
      // Read in place at bon-vit-add4-n50-63: full-measure `ADDITAMENTUM IV¹`
      // heads p. 192 (anchored, n. 1; leaf edge), an unnumbered opening and
      // Bonelli paras 50-63: the long recension's `Caput XVI.` (*De iucunditate
      // florum vitis, id est de virtutibus Christi¹¹*), `Caput XVII.` (*De flore
      // humilitatis, quae est viola¹⁶*), `Caput XVIII.` (*De flore castitatis,
      // quae est lilium¹⁹*, p. 195), each Caput unanchored, each subtitle
      // anchored. Ends at ~0.60 of p. 196's left column above `Caput XIX.`
      // (p. 196 splits 6 / 8 by anchor). Attribution interpolatio (ruling 292).
      8: "Additamentum IV: Capita XVI–XVIII (¶¶ 50–63)",
      // Read in place at bon-vit-add4-n64-79: opens mid-column at ~0.62 of
      // p. 196's left column with `Caput XIX.` (*De radice lilii, id est
      // cogitationibus in corde latentibus⁷*), then `Caput XX.` (*De trunco
      // lilii seu proposito bono, quod e radice bonae cogitationis exsurgit¹*,
      // p. 198), `Caput XXI.` (*De rectitudine trunci⁴, id est recta
      // intentione*), `Caput XXII.` (*De fortitudine trunci seu de constantia
      // boni propositi¹*, p. 199), `Caput XXIII.` (*De vermibus, qui
      // corrodunt¹⁵ truncum, id est malis suggestionibus bonum propositum
      // corrumpentibus*), Bonelli paras 64-79, each Caput unanchored, each
      // subtitle anchored. Ends at ~0.50 of p. 201's left column above
      // `Caput XXIV.` (p. 201 splits 6 / 12 by anchor). Attribution
      // interpolatio (ruling 292).
      9: "Additamentum IV: Capita XIX–XXIII (¶¶ 64–79)",
      // Read in place at bon-vit-add4-n80-92: opens mid-column at ~0.51 of
      // p. 201's left column with `Caput XXIV.` (*De longitudine trunci, seu
      // de virtute longanimitatis et perseverantia in bono proposito⁷*), then
      // `Caput XXV.` (*De foliis lilii circa truncum¹⁵, id est de verbis piis
      // et fructuosis virginum*, p. 201 right), `Caput XXVI.` (*De novo
      // cantico virginibus cantando²*, p. 203), `Caput XXVII.` (*De foliis
      // lilii inferioribus et superioribus, seu de frequentia et parcitate
      // verborum⁹*, p. 204), Bonelli paras 80-92, each Caput unanchored, each
      // subtitle anchored. Ends at ~0.39 of p. 206's left column above
      // `Caput XXVIII.` (p. 206 splits 3 / 13 by anchor). Attribution
      // interpolatio (ruling 292).
      10: "Additamentum IV: Capita XXIV–XXVII (¶¶ 80–92)",
      // Read in place at bon-vit-add4-n93-107: opens mid-column at ~0.41 of
      // p. 206's left column with `Caput XXVIII.` (*De contemplandis in ipso
      // lilio, id est de decore et excellentia verae virginitatis⁴*), then
      // `Caput XXIX.` (*Quod flos lilii inclinatus ad terram doceat
      // humilitatem¹⁴*, p. 207 right), `Caput XXX.` (*De numero foliorum
      // nostri¹⁴ lilii, seu de tribus incommodis vitae praesentis, quae evadunt
      // virgines; et de totidem commodis vitae futurae, quae exspectant*,
      // p. 209 right, anchored inside the subtitle), Bonelli paras 93-107, each
      // Caput unanchored. Ends at ~0.52 of p. 211's left column above
      // `Caput XXXI.` (p. 211 splits 6 / 11 by anchor). Attribution
      // interpolatio (ruling 292).
      11: "Additamentum IV: Capita XXVIII–XXX (¶¶ 93–107)",
      // Read in place at bon-vit-add4-n108-120: opens mid-column at ~0.53 of
      // p. 211's left column with `Caput XXXI.` (*De tribus commodis futurae
      // vitae, quae obtinebunt virgines⁷*), then `Caput XXXII.` (*De sex
      // flosculis flavis in medio lilii, id est de dilectione proximi et sex
      // operibus misericordiae¹⁰*, p. 214 right), Bonelli paras 108-120 (para 120
      // the Epilogus), each Caput unanchored. Ends at ~0.43 of p. 216's right
      // column above the full-measure `ADDITAMENTUM V⁷` heading (p. 216 splits
      // 6 / 5 by anchor). Attribution interpolatio (ruling 292).
      12: "Additamentum IV: Capita XXXI–XXXII (¶¶ 108–120)",
      // Read in place at bon-vit-add5: opens mid-leaf at ~0.46 of p. 216 on the
      // full-measure `ADDITAMENTUM V⁷` heading (p. 216 splits 6 / 5 by anchor),
      // then `Caput XLII.` (*De croco abstinentiae vitis nostrae⁸*), `Caput
      // XLIII.` (*De odore florum vitis¹³*, p. 218 right), `Caput XLIV.` (*Quod
      // flores inveniendi sunt in vite nostra⁹*, p. 221 right), Bonelli paras
      // 134-149, each Caput unanchored. Ends at ~0.52 of p. 221's right column
      // on *capite inclinato¹⁴* (paras 150-152 = body Cap. XXIV paras 1-4, not
      // reprinted, p. 221 n. 14), above the full-measure `ADDITAMENTUM VI¹⁵`
      // heading (p. 221 splits 14 / 3 by anchor). Attribution interpolatio
      // (ruling 292).
      13: "Additamentum V: Capita XLII–XLIV (¶¶ 134–149)",
      // Read in place at bon-vit-add6-n153-159: opens mid-leaf at ~0.58 of
      // p. 221 on the full-measure `ADDITAMENTUM VI¹⁵` heading (p. 221 splits
      // 14 / 3 by anchor), para 153 unheaded, then `Caput XLV.` (unanchored;
      // *De odore florum vitis¹²*, p. 222 right) and paras 154-159. Ends at
      // ~0.61 of p. 223's right column on *petamus et obtinebimus liberari.*,
      // above the centred `Caput XLVI.` (subtitle n. 17; p. 223 splits 16 / 1
      // by anchor). Attribution interpolatio (ruling 292).
      14: "Additamentum VI: ¶ 153 and Caput XLV (¶¶ 153–159)",
      // Read in place at bon-vit-add6-n160-177: opens at ~0.63 of p. 223's
      // right column on the centred `Caput XLVI.` (unanchored; *De fructu
      // vitis nostrae seu Christi pro nobis passi et crucifixi¹⁷*, p. 223
      // splits 16 / 1 by anchor), paras 160-177. Ends on p. 229 at ~0.21 of
      // the right column on *optimo et dulcissimo Iesu. Amen.* and cod. A's
      // `EXPLICIT LIBER, QUI DICITUR VITIS⁵.` (n. 5 *Ut additur in A.*); p. 230
      // blank. The work's printed end. Attribution interpolatio (ruling 292).
      15: "Additamentum VI: Caput XLVI (¶¶ 160–177)",
    },
  },

  // TOME VIII, Opusculum XI (Vol VIII rulings 357-361 of
  // manual-review/vol8-pilot-setup.md; evidence in
  // manual-review/apologia-pauperum-pilot-scouting.md). The first work of
  // Classis II (Opuscula ad Ordinem spectantia). Slug, book id 32, initial `S`
  // (*Summi legislatoris*), countLabel "a prologue and 12 capitula". Genuine
  // (Prolegomena c. I § 1): no attribution label. FIFTEEN chunks (ruling 357),
  // each division added here only when its chunk lands and its headings are
  // read in place: 0 bon-apol-prol (Prologus + the capitula list) · 1 c1 ...
  // 6 c6 · 7 c7-a, c7-b (one division, two chunks) · 8 c8 · 9 c9 · 10 c10 ·
  // 11 c11 · 12 c12-a, c12-b (one division, two chunks).
  "apologia-pauperum": {
    book: 32,
    tome: 8,
    title: "Apologia pauperum contra calumniatorem",
    initial: "S",
    classis: VOL8_CLASSIS_II,
    divisionLabel: "Capitula",
    countLabel: "a prologue and 12 capitula",
    divisions: {
      // Read in place at bon-apol-prol: the `OPUSCULUM XI.` / `APOLOGIA
      // PAUPERUM` / `CONTRA CALUMNIATOREM` display stack (unanchored) and the
      // full-measure `PROLOGUS¹.` (anchored, p. 233 n. 1, the editors' long
      // scholion), ¶¶ 1-3 (pp. 233-234), then `CAPITULA HUIUS OPUSCULI.`
      // (unanchored heading; the table's placement is the editors', p. 234
      // n. 6) and `EXPLICIUNT CAPITULA. INCIPIT TRACTATUS.`; p. 235 opens Cap. I.
      0: "Prologus; Capitula huius opusculi",
      // Read in place at bon-apol-c1: `Capitulum I.` heads p. 235 (full measure,
      // unanchored) with its italic two-line subtitle *Primae responsionis
      // prima particula primumque capitulum, in quo calumniatoris intentio
      // perversa detegitur, et verae condescensionis Christi sublimis perfectio
      // declaratur.* (unanchored); to Cap. I para 11 *... quam subiecti.* at
      // ~0.52 of p. 239, where `Capitulum II.` stands full measure (p. 239
      // split 5/4 by anchor).
      1: "Cap. I: Primae responsionis prima particula; calumniatoris intentio perversa detegitur, et verae condescensionis Christi sublimis perfectio declaratur",
      // Read in place at bon-apol-c2: `Capitulum II.` stands full measure at
      // ~0.40 of p. 239 (unanchored) with its italic three-line subtitle
      // *Primae responsionis secunda particula secundumque capitulum, in quo
      // capitalis error circa notificationem perfectionis et imperfectionis
      // eliditur, et verae perfectionis exemplaritas et differentia ipsius ad
      // imperfectionem reseratur.* (unanchored); to Cap. II para 15 *... nulla
      // tamen est infectus labe peccati.* at ~0.475 of p. 244, where `Capitulum
      // III.` stands full measure (p. 244 split 8/2 by anchor).
      2: "Cap. II: Primae responsionis secunda particula; capitalis error circa notificationem perfectionis et imperfectionis eliditur, et verae perfectionis exemplaritas et differentia ipsius ad imperfectionem reseratur",
      // Read in place at bon-apol-c3: `Capitulum III.` stands full measure at
      // ~0.51 of p. 244 (unanchored) with its italic two-line subtitle
      // *Primae responsionis tertia particula tertiumque capitulum, in quo
      // evangelicae perfectionis integritas panditur, eiusque status sublimis
      // et gradus multiformis aperitur.* (unanchored); to Cap. III para 26
      // *... vel ex protervitate contempsit.* at ~0.18 of p. 252, where
      // `Capitulum IV.` stands full measure (all ten of p. 252's notes are
      // Cap. IV's by body anchor).
      3: "Cap. III: Primae responsionis tertia particula; evangelicae perfectionis integritas panditur, eiusque status sublimis et gradus multiformis aperitur",
      // Read in place at bon-apol-c4: `Capitulum IV.` stands full measure at
      // ~0.18 of p. 252 (unanchored) with its italic two-line subtitle
      // *Secundae responsionis prima particula quartumque capitulum, in quo
      // appetitus martyrii de se perfectus ostenditur, et e contrario fuga
      // martyrii de se imperfecta monstratur.* (unanchored); to Cap. IV para 20
      // *... a virtutum culmine revocat et inclinat ad ima.* at ~0.53 of
      // p. 257, where `Capitulum V.` stands full measure (p. 257's eight notes
      // split 6/2 by anchor: nn. 7-8 are Cap. V's).
      4: "Cap. IV: Secundae responsionis prima particula; appetitus martyrii de se perfectus ostenditur, et e contrario fuga martyrii de se imperfecta monstratur",
      // Read in place at bon-apol-c5: `Capitulum V.` stands full measure at
      // ~0.53 of p. 257 (unanchored) with its italic two-line subtitle
      // *Secundae responsionis secunda particula quintumque capitulum, in quo
      // abstinentiae laus et perfectio declaratur, et eiusdem impugnatio
      // calumniosa refellitur.* (unanchored); to Cap. V para 31 *... iusto Dei
      // iudicio semetipsum prius ipse configit.* at ~0.40 of p. 266, where
      // `Capitulum VI.` stands full measure (p. 266's eight notes split 4/4 by
      // anchor: nn. 5-8 are Cap. VI's).
      5: "Cap. V: Secundae responsionis secunda particula; abstinentiae laus et perfectio declaratur, et eiusdem impugnatio calumniosa refellitur",
      // Read in place at bon-apol-c6: `Capitulum VI.` stands full measure at
      // ~0.42 of p. 266 (unanchored) with its italic two-line subtitle
      // *Secundae responsionis tertia particula sextumque capitulum, in quo
      // ieiunii arctitudo ut consona perfectioni defenditur, et eius multiplex
      // commendatio subinfertur.* (unanchored); to Cap. VI para 20 (*Epilogus*)
      // *... ita de conversione in posterum gaudeamus.* at the foot of p. 271's
      // right column; `Capitulum VII.` opens p. 272 (wholly Cap. VII's).
      6: "Cap. VI: Secundae responsionis tertia particula; ieiunii arctitudo ut consona perfectioni defenditur, et eius multiplex commendatio subinfertur",
      // Read in place at bon-apol-c7-a: `Capitulum VII.` stands full measure at
      // the HEAD of p. 272 (unanchored) with its italic two-line subtitle
      // *Tertiae responsionis prima particula septimumque capitulum, in quo
      // voluntaria et penuriosa paupertas fundamentum evangelicae perfectionis
      // adstruitur, et quae huic videri possunt contraria dissolvuntur.*
      // (unanchored). ONE division, TWO chunks (ruling 357): c7-a (`section: 1`,
      // paras 1-20, pp. 272-279) cut at the para 20/21 boundary mid-leaf of
      // p. 279 (the right column: para 20 ends *... intelligentia sane
      // capiatur.* and para 21 begins directly beneath it); c7-b (`section: 2`,
      // paras 21-40 to the top of p. 286) reuses this entry. p. 279's nine notes
      // split 4/5 by anchor (nn. 5-9 are c7-b's). The two chunks sort by
      // `section:` (the ordering key after `capitulum`'s peers) and their
      // breadcrumbs name their paragraph runs ("Cap. 7 (¶¶ 1-20)").
      7: "Cap. VII: Tertiae responsionis prima particula; voluntaria et penuriosa paupertas fundamentum evangelicae perfectionis adstruitur, et quae huic videri possunt contraria dissolvuntur",
      // Read in place at bon-apol-c8: `Capitulum VIII.` stands full measure at
      // ~0.17 of p. 286 (unanchored), below the three-line strip that closes
      // Cap. VII, with its italic three-line subtitle *Tertiae responsionis
      // secunda particula octavumque capitulum, in quo possessionum
      // leviticarum et ecclesiasticarum affluentia monstratur perfectioni
      // paupertatis non esse contraria, sed et commendatio divitiarum
      // ostenditur non esse secura.* (unanchored); to Cap. VIII para 23
      // *... sed illicitum rapere aliena.* in p. 294's left column;
      // `Capitulum IX.` stands full measure at ~0.46 of p. 294.
      8: "Cap. VIII: Tertiae responsionis secunda particula; possessionum leviticarum et ecclesiasticarum affluentia monstratur perfectioni paupertatis non esse contraria, sed et commendatio divitiarum ostenditur non esse secura",
      // Read in place at bon-apol-c9: `Capitulum IX.` stands full measure at
      // ~0.46 of p. 294 (unanchored), below the last line of Cap. VIII, with
      // its italic two-line subtitle *Tertiae responsionis tertia particula
      // nonumque capitulum, in quo abrenuntiationis ratio falsa eliditur, et
      // penuriosae paupertatis duodenaria praerogativa monstratur.*
      // (unanchored); to Cap. IX para 29 *... novae responsionis cum
      // adiutorio Christi assumamus armaturam.* at ~0.12 of p. 304;
      // `Capitulum X.` stands full measure at ~0.21 of p. 304.
      9: "Cap. IX: Tertiae responsionis tertia particula; abrenuntiationis ratio falsa eliditur, et penuriosae paupertatis duodenaria praerogativa monstratur",
      // Read in place at bon-apol-c10: `Capitulum X.` stands full measure at
      // ~0.21 of p. 304 (unanchored) with its italic two-line subtitle
      // *Quartae responsionis prima particula decimumque capitulum, in quo
      // Religio carentium loculis ab errore defenditur, et verum ius
      // possessionis ecclesiasticae declaratur.* (unanchored); to Cap. X para
      // 19 *... ab erroris devio revocare.* at ~0.60 of p. 310;
      // `Capitulum XI.` stands full measure at ~0.68 of p. 310.
      10: "Cap. X: Quartae responsionis prima particula; Religio carentium loculis ab errore defenditur, et verum ius possessionis ecclesiasticae declaratur",
      // Read in place at bon-apol-c11: `Capitulum XI.` stands full measure at
      // ~0.68 of p. 310 (unanchored) with its italic three-line subtitle
      // *Quartae responsionis secunda particula undecimumque capitulum, in quo
      // professio Fratrum Minorum veraciter carere ostenditur et
      // appropriatione rerum immobilium sive mobilium et proprietate
      // pecuniarum tam in proprio quam in communi.* (unanchored); to Cap. XI
      // para 17 *... et spiritus salvus fiat* at ~0.27 of p. 316;
      // `Capitulum XII.` stands full measure at ~0.30 of p. 316.
      11: "Cap. XI: Quartae responsionis secunda particula; professio Fratrum Minorum veraciter carere ostenditur et appropriatione rerum immobilium sive mobilium et proprietate pecuniarum tam in proprio quam in communi",
      // Read in place at bon-apol-c12-a: `Capitulum XII.` stands full measure at
      // ~0.30 of p. 316 (unanchored) with its italic two-line subtitle
      // *Quartae responsionis tertia particula duodecimumque capitulum, in quo
      // evangelizantium pauperum fructificatio multiformis ostenditur,
      // eorumque status a multiplicibus cavillationum versutiis defensatur.*
      // (unanchored). ONE division, TWO chunks (ruling 357): c12-a (`section: 1`,
      // paras 1-20, pp. 316-323) cut at the para 20/21 boundary mid-leaf of
      // p. 323 (para 20 ends *... de excessu vitioso culpare.* in the left
      // column, para 21 begins directly beneath it); c12-b (`section: 2`,
      // paras 21-41 to the end of the work on p. 330) reuses this entry. p. 323's
      // thirteen notes split 6/7 by anchor (nn. 7-13 are c12-b's).
      12: "Cap. XII: Quartae responsionis tertia particula; evangelizantium pauperum fructificatio multiformis ostenditur, eorumque status a multiplicibus cavillationum versutiis defensatur",
    },
  },

  // TOME VIII, Opusculum XII (Vol VIII rulings 388-398 of
  // manual-review/vol8-pilot-setup.md; evidence in
  // manual-review/tribus-quaestionibus-pilot-scouting.md). ONE chunk with a
  // suffix-less id, bon-trib (ruling 389): `type: opusculum`, division 1,
  // `paragraphs: "1-13"` (one run). Slug, English title and book id 33 per
  // ruling 390; NO countLabel, so the /tome/8 card reads "One text". Genuine,
  // no attribution label, the master unnamed everywhere (ruling 391). Initial
  // `I` for para 1's *Innominato*. Second work of Classis II.
  "tribus-quaestionibus": {
    book: 33,
    tome: 8,
    title: "Epistola de tribus quaestionibus ad magistrum innominatum",
    initial: "I",
    classis: VOL8_CLASSIS_II,
    divisionLabel: "Opusculum",
    divisions: {
      // The whole work, read in place at bon-trib: the `OPUSCULUM XII.` /
      // `EPISTOLA DE TRIBUS QUAESTIONIBUS` / `AD MAGISTRUM INNOMINATUM` display
      // stack with the anchor on the third line (p. 331 n. 1), no prologue and
      // no headings, paras 1-13 to *Amen* and the centred `Explicit Epistola de
      // tribus quaestionibus.` at ~0.34 of p. 336; p. 337 opens Opusc. XIII.
      1: "Epistola de tribus quaestionibus ad magistrum innominatum",
    },
  },

  // TOME VIII, Opusculum XIII (Vol VIII rulings 414-425 of
  // manual-review/vol8-pilot-setup.md; evidence in
  // manual-review/determinationes-quaestionum-pilot-scouting.md). Two partes
  // (Pars I: Prologus + Quaest. I-XXVII, pp. 337-356 top; Pars II: Quaest.
  // I-XXII, pp. 356-374), 49 quaestiones, NO paragraph numbers: the citation
  // unit is `p. I. q. N` / `p. II. q. N`. EIGHT chunks of whole consecutive
  // quaestiones, never across the part boundary (ruling 415), ids
  // `bon-det-p{1,2}-q{a}-{b}`; `division` = the pars (1, 2), a new
  // `quaestiones: "a-b"` frontmatter field instead of `paragraphs:` (ruling
  // 416), `type: quaestiones`. Slug, English title and book id 34 per ruling
  // 417. Initial `C` for the Prologus's *Cum inter alios*. Third work of
  // Classis II. The Pars II chunks carry the chunk-level attribution
  // "minus-certum" (ruling 418), added to CHUNK_ATTRIBUTIONS with
  // bon-det-p2-q1-3.
  "determinationes-quaestionum": {
    book: 34,
    tome: 8,
    title: "Determinationes quaestionum circa Regulam Fratrum Minorum",
    initial: "C",
    classis: VOL8_CLASSIS_II,
    divisionLabel: "Partes",
    countLabel: "two parts, 49 questions",
    divisions: {
      // Pars I, read in place at p. 337: the `OPUSCULUM XIII.` /
      // `DETERMINATIONES QUAESTIONUM` / `CIRCA REGULAM FRATRUM MINORUM` /
      // `PARS I.` stack (anchor n. 1 on PARS I), then the unanchored centred
      // `PROLOGUS.`; Quaest. I-XXVII to the top of p. 356.
      1: "Pars I",
      // Pars II: the centred full-measure `PARS II.` on p. 356 (unanchored);
      // Quaest. I-XXII to p. 374. Added with its first chunk (bon-det-p2-q1-3).
      // (Title entered when that chunk lands, after verifying it in place.)
      2: "Pars II",
    },
  },

  // TOME VIII, Opusculum XIV (Vol VIII rulings 441-451 of
  // manual-review/vol8-pilot-setup.md; evidence in
  // manual-review/quare-fratres-pilot-scouting.md). Pp. 375-385: the body
  // (division 1, `bon-quare`, pp. 375-381, paras 1-20, to the bare
  // `Explicit.` mid-p. 381; the genuine part, cod. A's, Prolegomena C. II
  // § 4) and the Additamentum (division 2, `bon-quare-add`, pp. 381-385, the
  // editors' *manifeste spurium*; added with its chunk). Slug, English title
  // and book id 35 per ruling 443; the body carries no attribution label
  // (ruling 444). Initial `Q` for ¶ 1's *Quia plerique*. Fourth work of
  // Classis II (after Opusc. XIII).
  "quare-fratres-minores": {
    book: 35,
    tome: 8,
    title: "Quare Fratres Minores praedicent et confessiones audiant",
    initial: "Q",
    classis: VOL8_CLASSIS_II,
    divisionLabel: "Treatise and Additamentum",
    countLabel: "the treatise and an additamentum",
    divisions: {
      // The body, read in place at bon-quare: the `OPUSCULUM XIV.` / `QUARE
      // FRATRES MINORES PRAEDICENT` / `ET CONFESSIONES AUDIANT` display stack
      // with the anchor on the last word (p. 375 n. 1), no prologue and no
      // headings, paras 1-20 (¶ 19's seventeen cases run in) to *Amen* and
      // the centred `Explicit.` at ~0.54 of p. 381.
      1: "Quare Fratres Minores praedicent et confessiones audiant",
      // The Additamentum (`bon-quare-add`, pp. 381-385): the full-measure
      // `ADDITAMENTUM.` (no numeral, so the work is in UNNUMBERED_ADDITAMENTUM)
      // at ~0.58 of p. 381, the unnumbered proem *Sicut medicina...* and its own
      // paras 1-13, to `Explicit Additamentum.` at ~0.45 of p. 385; the editors'
      // *manifeste spurium* (p. 381 n. 9; Prolegomena C. II § 4), chunk-level
      // attribution `spurium` (ruling 445).
      2: "Sicut medicina, non, sicut expedit, aegro porrecta",
    },
  },
  // Opusc. XV, pp. 386-390 (rulings 468-476). ONE chunk with a suffix-less id,
  // bon-sand: `type: opusculum`, division 1, `paragraphs: "1-16"`; no
  // countLabel; no attribution label (ruling 472). Fifth work of Classis II.
  "sandaliis-apostolorum": {
    book: 36,
    tome: 8,
    title: "Epistola de sandaliis Apostolorum",
    initial: "T",
    classis: VOL8_CLASSIS_II,
    divisionLabel: "Opusculum",
    divisions: {
      1: "Epistola de sandaliis Apostolorum",
    },
  },
  // Opusc. XVI, pp. 391-437 (rulings 489-500). TEN chunks, prefix `bon-exreg-`,
  // `work: expositio-regulae`, `type: capitulum`, division = chapter, `paragraphs:`
  // = the printed `n.` run of the chapter in the chunk (numbers restart per
  // chapter). Chunk 1 (bon-exreg-c1, pp. 391-396) holds the display stack, the
  // Honorius bull `CONFIRMATIO REGULAE` (its own `###` unit, no division) and
  // Cap. I. Sixth work of Classis II. Division 1 only for now; each later chunk
  // adds its own line after verifying the in-place heading.
  "expositio-regulae": {
    book: 37,
    tome: 8,
    title: "Expositio super Regulam Fratrum Minorum",
    initial: "H",
    classis: VOL8_CLASSIS_II,
    divisionLabel: "Chapters",
    countLabel: "twelve chapters",
    divisions: {
      1: "Chapter I",
      2: "Chapter II",
      3: "Chapter III",
      4: "Chapter IV",
      5: "Chapters V–VI",
      7: "Chapters VII–IX",
      10: "Chapter X",
      11: "Chapters XI–XII, Conclusion, Confirmation",
    },
  },
  // Opusc. XVII, pp. 438-448 (rulings 517-527). TWO chunks, prefix `bon-sermo-`,
  // `work: sermo-super-regulam`, `type: opusculum`, division 1, `paragraphs:` = the
  // printed `n.` run in the chunk. Chunk 1 (bon-sermo-n1-22, pp. 438-443) holds the
  // display stack, the theme and nn. 1-22; chunk 2 (bon-sermo-n23-41, pp. 443-448)
  // nn. 23-41. No attribution label (ruling 520). Seventh work of Classis II.
  "sermo-super-regulam": {
    book: 38,
    tome: 8,
    title: "Sermo super Regulam Fratrum Minorum",
    initial: "I",
    classis: VOL8_CLASSIS_II,
    divisionLabel: "Opusculum",
    divisions: {
      1: "Nn. 1–22",
      2: "Nn. 23–41",
    },
  },
  // Opusc. XVIII, pp. 449-467 (rulings 542-553). SIX chunks, prefix `bon-narb-`,
  // `work: constitutiones-narbonenses`, `type: capitulum`, division = the first
  // rubric of the group; a grouped chunk carries `rubrics: "1-3"` ("Rubr. 1-3").
  // Division 1 = Prologue + Rubrics I-III. Eighth work of Classis II.
  "constitutiones-narbonenses": {
    book: 39,
    tome: 8,
    title: "Constitutiones generales Narbonenses",
    initial: "I",
    classis: VOL8_CLASSIS_II,
    divisionLabel: "Rubrics",
    countLabel: "twelve rubrics, the Definitions and an additamentum",
    divisions: {
      1: "Prologue and Rubrics I–III",
      4: "Rubrics IV–VI",
      7: "Rubrics VII–IX",
      10: "Rubrics X–XII",
      13: "Definitions and Rubrics of the Breviary",
      14: "Additamentum",
    },
  },
  // Opusc. XIX, pp. 468-474 (rulings 572-580). ONE chunk with a suffix-less id,
  // bon-epoff: `type: opusculum`, division 1, no `paragraphs:` (Letters I-II carry
  // the printed paragraphs 1-5, III-VII are unnumbered; each letter has its own
  // `###` heading); no countLabel; no attribution label (ruling 576). Ninth work
  // of Classis II.
  "epistolae-officiales": {
    book: 40,
    tome: 8,
    title: "Epistolae officiales",
    initial: "E",
    classis: VOL8_CLASSIS_II,
    divisionLabel: "Opusculum",
    divisions: {
      1: "Epistolae officiales",
    },
  },
  // Opusc. XX, pp. 475-490 (rulings 597-605). FOUR chunks, prefix `bon-regnov-`,
  // `work: regula-novitiorum`, `type: capitulum`, division = the first chapter of
  // the group; a grouped chunk carries `chapters: "1-2"` ("Cap. 1-2"). Division 1 =
  // Preface + Chapters I-II. Tenth work of Classis II.
  "regula-novitiorum": {
    book: 41,
    tome: 8,
    title: "Regula novitiorum",
    initial: "R",
    classis: VOL8_CLASSIS_II,
    divisionLabel: "Chapters",
    countLabel: "a preface and 16 chapters",
    divisions: {
      1: "Preface and Chapters I–II",
      3: "Chapters III–VI",
      7: "Chapters VII–XII",
      13: "Chapters XIII–XVI",
    },
  },
  // Opusc. XXI, pp. 491-499 (rulings 618-627). TWO chunks, prefix `bon-memor-`,
  // `work: viginti-quinque-memorialia`. Division 0 = Prologus + Memorialia generalia
  // (`bon-memor-prol`, type prologus); division 1 = the 25 special memorials.
  // Eleventh work of Classis II.
  "viginti-quinque-memorialia": {
    book: 42,
    tome: 8,
    title: "Epistola continens viginti quinque memorialia",
    initial: "E",
    classis: VOL8_CLASSIS_II,
    divisionLabel: "Parts",
    countLabel: "a prologue and 25 memorials",
    divisions: {
      0: "Prologue and General Memorials",
      1: "Special Memorials",
    },
  },
  // Opusc. XXII, pp. 499-503 (rulings 639-648). ONE chunk, `bon-imit` (suffix-less),
  // `work: imitatione-christi`, `type: opusculum`, division 1, chunk-level
  // `attribution: "minus-certum"` (ruling 643); no `paragraphs:` (ruling 575 precedent
  // for a one-chunk letter work). Twelfth work of Classis II. Not Thomas a Kempis.
  "imitatione-christi": {
    book: 43,
    tome: 8,
    title: "Epistle on the Imitation of Christ",
    initial: "F",
    classis: VOL8_CLASSIS_II,
    divisionLabel: "Opusculum",
    countLabel: "a letter in 16 paragraphs",
    divisions: {
      1: "Epistle on the Imitation of Christ",
    },
  },
  // Opusc. XXIII, pp. 504-564 (rulings 659-669). ELEVEN chunks, prefix `bon-leg-`,
  // `work: legenda-maior`, `type: capitulum`, division = the chunk's ordinal (1-11);
  // a chunk carries `chapters:` ("Prologus, 1", "2-3", ...). Division 1 = Prologus +
  // Cap. I (`bon-leg-prol-c1`, pp. 504-507). Thirteenth work of Classis II. The
  // Legenda MAIOR (the Minor one is Opusc. XXIV, prefix `bon-legm-`).
  "legenda-maior": {
    book: 44,
    tome: 8,
    title: "Legenda sancti Francisci",
    initial: "A",
    classis: VOL8_CLASSIS_II,
    divisionLabel: "Parts",
    countLabel: "a life in 15 chapters, with ten sections of miracles",
    divisions: {
      1: "Prologue and Chapter I",
      2: "Chapters II and III",
      3: "Chapters IV and V",
      4: "Chapters VI and VII",
      5: "Chapters VIII and IX",
      6: "Chapters X and XI",
      7: "Chapters XII and XIII",
      8: "Chapters XIV and XV",
      9: "Miracles, Sections I–III",
      10: "Miracles, Sections IV–VIII",
      11: "Miracles, Sections IX–X",
    },
  },
  // Opusc. XXIV, pp. 565-579 (rulings 680-693). FOUR chunks, prefix `bon-legm-`
  // (NOT a prefix match of `bon-leg-`), `work: legenda-minor`, `type: capitulum`,
  // division = the chunk's ordinal (1-4); a chunk carries `sections: "1-2"` etc. (the
  // sections are unnumbered in print; the pair stands where XXIII has `chapters:`).
  // Division 1 = sections 1-2 (`bon-legm-t1-2`, pp. 565-569). Fourteenth work of
  // Classis II; the Minor Life of Saint Francis, excerpted from the Major (XXIII).
  "legenda-minor": {
    book: 45,
    tome: 8,
    title: "Legenda minor S. Francisci",
    initial: "A",
    classis: VOL8_CLASSIS_II,
    divisionLabel: "Parts",
    countLabel: "a life in seven sections of nine lessons",
    divisions: {
      1: "Sections 1 and 2",
      2: "Sections 3 and 4",
      3: "Sections 5 and 6",
      4: "Section 7",
    },
  },
  // TOME VIII APPENDIX, Opusculum I, pp. 583-622 (chunk 1 = Prologus + Pars I Cap. I-II, `bon-spd-prol-c1-2`,
  // book 46), `attribution: "dubium"`, `appendix: true`. The editors say it was certainly not written by
  // Bonaventure but very probably by Fr. Bernard of Bessa, his companion and secretary (Prolegomena c. III,
  // art. 1, § 1; p. 583 n. 1). Twelve chunks planned (scouting sheet); the divisions go in one at a time as each
  // printed title is verified in place on the plate. The chunk is filed under division 0 (a file takes one division).
  "speculum-disciplinae": {
    book: 46,
    tome: 8,
    title: "Speculum disciplinae",
    initial: "S",
    divisionLabel: "Opusculum",
    attribution: "dubium",
    appendix: true,
    divisions: {
      // Read in place on p. 583: `PROLOGUS` (with anchor 2).
      0: "Prologus",
      // Read in place on p. 584: `Capitulum I.` / `De vetustatis depositione.` (the printed sub-head
      // `Primo de praeparatoriis ad disciplinam` above it is a sub-head line, not a chapter).
      1: "Cap. I: De vetustatis depositione",
      // Read in place on p. 584 (foot of the left column): `Capitulum II.` / `De constantia mentis et
      // cautela contra tentationes diabolicas.` (anchor 8 after *mentis*).
      2: "Cap. II: De constantia mentis et cautela contra tentationes diabolicas",
      // Read in place on p. 585 (left column): `Capitulum III.` / `Quomodo necessaria sit ad disciplinae
      // susceptionem humilitas.` (the print has `susceptioncm`; the registry carries the sound word) and
      // `Capitulum IV.` / `De captivatione propriae voluntatis.`; chunk 2 `bon-spd-c3-4` is filed under 3.
      3: "Cap. III: Quomodo necessaria sit ad disciplinae susceptionem humilitas",
      4: "Cap. IV: De captivatione propriae voluntatis",
      // Read in place on p. 587 (right column): `Capitulum V.` / `De praesumtione tam in re quam in signo
      // vitanda` (the print has `pracsumtione`, the registry carries the sound word; anchor n. 11 on the title)
      // and on p. 589: `Capitulum VI.` / `De vitio irreverentiae fugiendo` (the print has `irrevcrentiae`); chunk 3
      // `bon-spd-c5-6` is filed under 5.
      5: "Cap. V: De praesumtione tam in re quam in signo vitanda",
      6: "Cap. VI: De vitio irreverentiae fugiendo",
      // Read in place on p. 591 (the print has `Dc` for `De` in the Cap. VII and VIII titles, and `Fratrcs`, `respcctu`
      // in Cap. VIII; the registry carries the sound words) and on p. 592 (Cap. IX, Cap. X); chunk 4 `bon-spd-c7-10`
      // is filed under 7. The sub-head `Secundo, de ipsa disciplina` (anchor n. 7) opens the chunk.
      7: "Cap. VII: De disciplina in generali",
      8: "Cap. VIII: De disciplina in speciali circa spiritualia inter Fratres et primo, respectu amotionis mali",
      9: "Cap. IX: De disciplina circa confessionem privatam",
      10: "Cap. X: De disciplina circa confessionem publicam",
      // Read in place on p. 593 (left column, `Capitulum XI.`; the print has `diseiplina`; anchor n. 6), p. 593 (right
      // column, `Capitulum XII.`; the print has `diseiplina eirea eordis informationcm ct`), p. 594 (`Capitulum XIII.`;
      // the print has `diseiplina`) and p. 595 (`Capitulum XIV.`, sound); the registry carries the sound words. Chunk 5
      // `bon-spd-c11-14` is filed under 11.
      11: "Cap. XI: De disciplina quoad positionem boni",
      12: "Cap. XII: De disciplina circa cordis informationem et primo de oratione",
      13: "Cap. XIII: De disciplina in lectione",
      14: "Cap. XIV: De disciplina circa divinum officium addiscendum",
      // Read in place on p. 595 (left column, `Capitulum XV.`; the print has `diseiplina`; anchor n. 4), p. 597 (left
      // column, `Capitulum XVI.`; anchor n. 3) and p. 598 (left column, `Capitulum XVII.`; anchor n. 3); the registry
      // carries the sound words. Chunk 6 `bon-spd-c15-17` is filed under 15.
      15: "Cap. XV: De disciplina circa divinum officium in choro",
      16: "Cap. XVI: De disciplina circa divinum officium extra chorum",
      17: "Cap. XVII: De disciplina circa altaris ministerium",
      // Chunk 7 `bon-spd-c18-21` is filed under 18. Read in place: p. 600 (left column, `Capitulum XVIII.`; anchor n. 7), p. 600
      // (right column, `Capitulum XIX.`; anchor n. 11), p. 601 (left column, `Capitulum XX.`; anchor n. 3) and p. 602 (right
      // column, `Capitulum XXI.`; anchor n. 12); all four titles print sound.
      18: "Cap. XVIII: De disciplina circa ea quae ad corpus sunt",
      19: "Cap. XIX: De disciplina in gestu",
      20: "Cap. XX: De disciplina in locutione servanda",
      21: "Cap. XXI: De disciplina in comestione",
      // Chunk 8 `bon-spd-c22-24` is filed under 22. Read in place: p. 604 (left column, `Capitulum XXII.`; anchor n. 7), p. 606
      // (left column, `Capitulum XXIII.`; anchor n. 1) and p. 606 (right column, `Capitulum XXIV.`; anchor n. 12); all three
      // titles print sound.
      22: "Cap. XXII: De disciplina in opere manuali",
      23: "Cap. XXIII: De disciplina in incessu",
      24: "Cap. XXIV: De disciplina in gestu membrorum",
      // Chunk 9 `bon-spd-c25-29` is filed under 25. Read in place: p. 607 (left column, `Capitulum XXV.`; anchor n. 6), p. 608
      // (right column, `Capitulum XXVI.`; n. 11), p. 609 (left column, `Capitulum XXVII.`; n. 4), p. 609 (right column,
      // `Capitulum XXVIII.`; n. 9) and p. 610 (right column, `Capitulum XXIX.`; n. 8); all five titles print sound.
      25: "Cap. XXV: De disciplina circa habitum",
      26: "Cap. XXVI: De disciplina in officinis",
      27: "Cap. XXVII: De disciplina inter extraneos, et primo de disciplina in villa",
      28: "Cap. XXVIII: De disciplina in itinere",
      29: "Cap. XXIX: De disciplina in ecclesiis",
      // Chunk 10 `bon-spd-c30-32` is filed under 30. Read in place: p. 611 (left column, `Capitulum XXX.`; anchor n. 3), p. 612
      // (`Capitulum XXXI.`; n. 12) and p. 613 (right column, `Capitulum XXXII.`; n. 14); all three titles print sound.
      30: "Cap. XXX: De disciplina in hospitio",
      31: "Cap. XXXI: De disciplina locutionis",
      32: "Cap. XXXII: De disciplina in comestione",
      // Chunk 11 `bon-spd-p2-c1-3` (Pars II, whose chapters restart at I on the plate) is filed under 33; the registry
      // continues the integer divisions and prefixes the label `Pars II, `. Read in place: p. 615 (left column,
      // `Capitulum I.`; anchor n. 3; the print has `ordinationc respcctu`), p. 616 (right column, `Capitulum II.`; n. 10; sound)
      // and p. 617 (right column, `Capitulum III.`; n. 14; the print has `Dc`); the registry carries the sound words.
      33: "Pars II, Cap. I: De ordinatione respectu Dei",
      34: "Pars II, Cap. II: De ordinatione respectu sui",
      35: "Pars II, Cap. III: De ordinatione respectu proximi",
      // Chunk 12 `bon-spd-p2-c4-6` (the last; Pars II Cap. IV-VI to the Explicit) is filed under 36. Read in place: p. 619 (left
      // column, `Capitulum IV.`; no anchor; the print has `eustodia`), p. 619 (right column, `Capitulum V.`; anchor n. 8; the italic
      // title prints `convcrsorum`) and p. 620 (right column, `Capitulum VI.`; n. 12; sound); the registry carries the sound words.
      36: "Pars II, Cap. IV: De custodia rerum",
      37: "Pars II, Cap. V: De differentia conversorum",
      38: "Pars II, Cap. VI: De novis professis",
    },
  },
  // TOME VIII APPENDIX, Opusculum II, pp. 623-645 (chunk 1 = Prooemium, `bon-scon-prooem`, book 47),
  // `attribution: "dubium"`, `appendix: true`. The editors judge it very doubtful in its present form
  // (Prolegomena c. III, art. 1, § 2; p. 623 n. 1). Further chunks (Cap. I-III, Epilogus) to follow.
  "speculum-conscientiae": {
    book: 47,
    tome: 8,
    title: "Speculum conscientiae alias Speculum animae",
    initial: "S",
    divisionLabel: "Opusculum",
    attribution: "dubium",
    appendix: true,
    divisions: {
      0: "Prooemium",
      // Read in place at bon-scon-c1-a/-b: `Capitulum I.` / `De superbia.` (two
      // unanchored lines, p. 625 from ~0.45 down) to `Capitulum II. / De radice
      // concupiscentiae.` in the lower left of p. 631. Cut in two files at the
      // start of para 20 (head of p. 628); both are division 1, section 1 / 2.
      1: "Cap. I: De superbia",
      // Read in place at bon-scon-c2: `Capitulum II.` / `De radice concupiscentiae.`
      // (lower left of p. 631, second line worn) to the foot of the Cap. II text in
      // the left column of p. 635, above `CAPITULUM III.`. One file, division 2.
      2: "Cap. II: De radice concupiscentiae",
      // Read in place at bon-scon-c3-a/-b: `CAPITULUM III.` (small caps, lower left of
      // p. 635) / italic `Tertius ramus principalis est concupiscentia carnis.`, to the
      // foot of p. 642 (the Epilogus heading opens p. 643). Cut in two files at the
      // start of para 31 (`Tertius ramus carnalis concupiscentiae`, p. 639); both are
      // division 3, section 1 / 2.
      3: "Cap. III: Tertius ramus principalis est concupiscentia carnis",
      // Read in place at bon-scon-epilogus: `EPILOGUS PRAEDICTORUM.` (small capitals,
      // centered, top of p. 643) to the Explicit on p. 645. One file, division 4.
      4: "Epilogus Praedictorum",
    },
  },
  // TOME VIII APPENDIX, Opusculum III, pp. 646-654 (three chunks, `bon-sgv-*`, book 48),
  // `attribution: "dubium"`, `appendix: true`. The editors reject it among the doubtful
  // works (Prolegomena c. III, art. 1, § 3; p. 646 n. 1). Chunk 1 = pp. 646-648 + head of 649 (to end of Cap. VIII); chunk 2 = Cap. IX-XIX, pp. 649-651; chunk 3 = Cap. XX-XXX, pp. 651-654 (to the Explicit).
  "summa-gradibus-virtutum": {
    book: 48,
    tome: 8,
    title: "Summa de gradibus virtutum",
    initial: "S",
    divisionLabel: "Opusculum",
    attribution: "dubium",
    appendix: true,
    divisions: {
      1: "Summa de gradibus virtutum",
      2: "Summa de gradibus virtutum",
      3: "Summa de gradibus virtutum",
    },
  },
  // TOME VIII APPENDIX, Opusculum IV, pp. 655-657 (Vol VIII Appendix pilot, rulings
  // 708-720). ONE chunk, `bon-ccs`, book 49 (ruling 713), `attribution: "dubium"`
  // (ruling 711) and `appendix: true`, as the Vol VII Appendix works. The editors
  // decline to judge the author (Prolegomena c. III, art. 1, § 4; p. 655 n. 1).
  // The Appendix half-title is p. 581 (`APPENDIX / PLURIUM OPUSCULORUM QUAE SUNT
  // DUBIA`); Vol VIII had no Appendix landing before this chunk, so the minimal
  // half-title pair is added here.
  "collatio-contemptu-saeculi": {
    book: 49,
    tome: 8,
    title: "Collatio de contemptu saeculi",
    initial: "C",
    divisionLabel: "Opusculum",
    attribution: "dubium",
    appendix: true,
    landing: {
      halfTitleLa: "Appendix plurium opusculorum quae sunt dubia",
      halfTitleEn: "Appendix of several little works that are doubtful",
      verdictLa: "nihil certi de auctore opusculi iudicari posse censemus",
      verdictEn: "we judge that nothing certain can be decided about the author of the little work",
      verdictSource: "Prolegomena, c. III, art. 1, § 4",
      note: "The Quaracchi editors print it in the Appendix and decline to judge its author: the codices that name Bonaventure are of the sixteenth century, after the Strasbourg print of 1495, and the text is woven almost wholly from passages of other authors (Gregory, Augustine, Bernard, Peter of Blois), a mere fragment of a collation.",
    },
    divisions: {
      1: "Collatio de contemptu saeculi",
    },
  },
  // TOME VIII APPENDIX, Opusculum V, pp. 658-662. ONE chunk, `bon-cvh`, book 50,
  // `attribution: "dubium"` (ruling 711), `appendix: true`. The editors judge it
  // very probably a sermon of the Doctor recast by another author (Prolegomena
  // c. III, art. 1, § 5). The Appendix landing is carried by `bon-ccs`.
  "compendium-virtute-humilitatis": {
    book: 50,
    tome: 8,
    title: "Compendium de virtute humilitatis",
    initial: "C",
    divisionLabel: "Opusculum",
    attribution: "dubium",
    appendix: true,
    divisions: {
      1: "Compendium de virtute humilitatis",
    },
  },
  // TOME VIII APPENDIX, Opusculum VI, pp. 663-666. ONE chunk, `bon-enov`, book 51,
  // `attribution: "dubium"` (ruling 711), `appendix: true`. The editors suspect the
  // same author as the *Speculum disciplinae*, the codices naming Fr. Bernardus de
  // Bessa (Prolegomena c. III, art. 1, § 6). The Appendix landing is carried by `bon-ccs`.
  "epistola-novitium": {
    book: 51,
    tome: 8,
    title: "Epistola ad quendam novitium insolentem et instabilem",
    initial: "E",
    divisionLabel: "Opusculum",
    attribution: "dubium",
    appendix: true,
    divisions: {
      1: "Epistola ad quendam novitium insolentem et instabilem",
    },
  },
  // TOME VIII APPENDIX, Opusculum VII, Rhythmica, pp. 667-678 (five pieces). Piece I,
  // the Laudismus de sancta cruce (pp. 667-669), is `bon-rhy-laudismus`, division 1.
  "rhythmica": {
    book: 52,
    tome: 8,
    title: "Rhythmica",
    initial: "R",
    divisionLabel: "Opusculum",
    attribution: "dubium",
    appendix: true,
    divisions: {
      1: "Laudismus de sancta cruce",
      2: "Philomena",
      3: "De septem verbis Domini in cruce",
      4: "Meditatio de passione Iesu Christi",
      5: "Corona B. Mariae Virginis",
    },
  },
  // ---- Tome IX ----------------------------------------------------------
  // manual-review/vol9-pilot-setup.md, rulings 4-7. Division = liturgical day,
  // numbered in the edition's order; every day of the tome is already in
  // lib/sermon-days.json, so no division line is added here as chunks land.
  "sermones-de-tempore": {
    book: 53,
    tome: 9,
    title: "Sermones de tempore",
    initial: "T",
    divisionLabel: "Liturgical days",
    divisions: sermonDivisions("sermones-de-tempore"),
  },
  "sermones-de-sanctis": {
    book: 54,
    tome: 9,
    title: "Sermones de sanctis",
    initial: "S",
    divisionLabel: "Feasts",
    divisions: sermonDivisions("sermones-de-sanctis"),
  },
  "sermones-de-beata-virgine": {
    book: 55,
    tome: 9,
    title: "Sermones de B. Virgine Maria",
    initial: "V",
    divisionLabel: "Feasts",
    divisions: sermonDivisions("sermones-de-beata-virgine"),
  },
  "sermones-de-diversis": {
    book: 56,
    tome: 9,
    title: "Sermones de diversis",
    initial: "D",
    divisionLabel: "Occasions",
    divisions: sermonDivisions("sermones-de-diversis"),
  },
  // Printed first in the tome, inside the editors' Introductio, because they
  // would not count it among the genuine works (p. 7: *inter legitima eiusdem
  // opera libellum assumere ausi non sumus*): hence `attribution: "dubium"`.
  // Only the Assisi codex names Bonaventure. The editors' preface (pp. 3-8 top)
  // is not translated, like the prolegomena of the other tomes.
  "ars-concionandi": {
    book: 57,
    tome: 9,
    title: "Ars concionandi",
    initial: "A",
    divisionLabel: "Parts",
    attribution: "dubium",
    divisions: {
      1: "Prooemium. Pars prima",
      2: "Pars secunda",
      3: "Pars tertia",
    },
  },
};

// Read the tree plate's transcription from the `## Notes` of its chunk: the
// two Markdown tables that follow the "**THE TREE PLATE" paragraph (labels and
// banderoles: place | Latin | English; fruits: fruit | its four leaves |
// English), stopping at "Plate notes:". Throws if the shape changes, so the
// figure can never ship half a transcription.
function parsePlateTranscription(notes, chunkId) {
  const start = notes.indexOf("**THE TREE PLATE");
  const end = notes.indexOf("Plate notes:", start);
  if (start < 0 || end < 0)
    throw new Error(`build-content: no THE TREE PLATE block in ${chunkId} Notes`);
  const tables = [];
  let cur = null;
  for (const line of notes.slice(start, end).split("\n")) {
    if (!line.startsWith("|")) { cur = null; continue; }
    if (/^\|[-|:\s]+\|\s*$/.test(line)) continue; // header separator
    const cells = line.trim().replace(/^\||\|$/g, "").split(" | ").map((c) => c.trim());
    if (!cur) { cur = { header: cells, rows: [] }; tables.push(cur); continue; }
    if (cells.length !== 3)
      throw new Error(`build-content: plate row in ${chunkId} has ${cells.length} cells: ${line}`);
    cur.rows.push(cells);
  }
  if (tables.length !== 2 || tables[1].rows.length !== 12)
    throw new Error(`build-content: ${chunkId} plate tables malformed (${tables.map((t) => t.rows.length)})`);
  return tables.map((t) => ({ header: t.header, rows: t.rows }));
}

// Chunk-level attribution (Vol VIII ruling 14): an additamentum printed after
// a genuine work carries the editors' verdict on ITSELF, not on the work, so
// the label cannot live on the WORKS entry (that is the Vol VII work-level
// `attribution: "dubium"`). Allowed values, checked at build:
//   "spurium"    — the editors judge it spurious (De triplici via add. I-II)
//   "compilatio" — a later compilation from passages of Bonaventure's own
//                  works (De triplici via add. III-IV)
//   "adauctum"   — the genuine verses as reworked and expanded by later hands
//                  (Lignum vitae's Additamentum, ruling 83; p. 86 add. n. 1,
//                  *a subsequentibus auctoribus multipliciter mutatus et
//                  adauctus*)
//   "interpolatio" — a later interpolation into the text, cut out of the
//                  genuine work by the editors and printed after it (De
//                  quinque festivitatibus add. I-II, ruling 109; Prolegomena
//                  c. I § 4 a, *primitivo textui esse posterius inserta*;
//                  Vitis mystica add. I-VI, ruling 292, which made the status
//                  line witness-neutral: witnesses in each chunk's Notes)
//   "tabula"     — a table of the work's principal sentences, transmitted
//                  after the Prologus in the collated codex and ed. 1 and
//                  printed by the editors after the work, its author not
//                  named (De sex alis Seraphim's Additamentum, ruling 222;
//                  p. 151 n. 1, *Haec tabula, quae refert principales
//                  sententias praecedentis opusculi*)
//   "minus-certum" — Pars II of the Determinationes quaestionum (the old
//                  *Liber apologeticus*): kept among the genuine works but
//                  judged less certain (ruling 418; Prolegomena c. II § 3 c,
//                  *nos tamen hoc minus certum esse putamus, saltem quoad
//                  integrum opusculum*); the single lost codex and the
//                  editors' suspicion of added passages go in each chunk's Notes
//                  Opusc. XXII, *Epistola de imitatione Christi* (ruling 643, one whole
//                  chunk `bon-imit`): the editors keep it but with a stated reserve
//                  (Prolegomena p. LXXXV, *ausi non sumus ... expungere*; *ab aliena
//                  manu ... mutata et transformata*); the four codices, Bonelli and
//                  the Kempis non-connection go in the Notes
//   "alius-capituli" — the Additamentum of the Constitutiones generales
//                  Narbonenses (ruling 550; p. 467 n. 2, *attribuenda videntur
//                  non Narbonensi, sed posteriori alicui Capitulo ... utpote
//                  probabiliter alius auctoris*): decrees the editors attribute,
//                  probably, to a later chapter (Ehrle: Lyons 1274) and another author
const CHUNK_ATTRIBUTIONS = new Set(["spurium", "compilatio", "adauctum", "interpolatio", "tabula", "minus-certum", "alius-capituli"]);

// Works whose single additamentum is printed with NO numeral
// (`ADDITAMENTUM¹.`, Lignum vitae p. 86; De sex alis Seraphim p. 151, ruling
// 221; Quare Fratres Minores p. 381, `ADDITAMENTUM.`, ruling 445's chunk): the chunk carries no `additamentum: N` and names itself
// "Additamentum".
const UNNUMBERED_ADDITAMENTUM = new Set(["lignum-vitae", "sex-alis-seraphim", "quare-fratres-minores", "constitutiones-narbonenses"]);

const ROMAN = [[10, "X"], [9, "IX"], [5, "V"], [4, "IV"], [1, "I"]];
function toRoman(n) {
  let out = "";
  for (const [v, s] of ROMAN) while (n >= v) { out += s; n -= v; }
  return out;
}

function buildWorkChunkTitle(meta) {
  // Type-first: standalone transmitted capitula tables and work-level scholia
  // (Itinerarium shape) name themselves regardless of division.
  if (meta.type === "capitula") return "Capitula";
  if (meta.type === "scholion") return "Scholion";
  // The Ecclesiastes Schemata (Vol VI ruling 19: one chunk, four sections).
  if (meta.type === "schemata") return "Schemata";
  // The Collationes in Ioannem Appendix (division 22, the corpus's only
  // `type: appendix` chunk) names itself, not "Cap. 22" (ruling 137).
  if (meta.type === "appendix") return "Appendix";
  // Sermo super Regulam (Vol VIII Opusc. XVII, rulings 517-527): ONE division,
  // two `type: opusculum` chunks (so BEFORE the type-first opusculum line) named by their id suffix (`-n1-22`, `-n23-41`) as "nn. 1-22".
  // The Ars concionandi (Vol IX, pp. 8-21) is named the same way ("n. 29" for its one-paragraph Pars II).
  if (meta.workSlug === "sermo-super-regulam" || meta.workSlug === "ars-concionandi") {
    const nn = String(meta.id ?? "").match(/-n(\d+)-(\d+)$/);
    const one = String(meta.id ?? "").match(/-n(\d+)$/);
    if (one) return `n. ${one[1]}`;
    return nn ? `nn. ${nn[1]}–${nn[2]}` : `Sermo`;
  }
  // An undivided work is one chunk and names itself (De reductione).
  if (meta.type === "opusculum") return "Opusculum";
  // The Sermones selecti's fifth division is an annexed tractatulus, not a
  // sermon; it names itself by type, like the capitula/scholion/opusculum
  // cases above, so the Sermo branch below never has to special-case it.
  if (meta.type === "tractatus") return "Tractatus";
  // An additamentum printed after its work (Vol VIII rulings 13-14) names
  // itself with Quaracchi's roman numeral ("Additamentum I"), never by its
  // division number ("Cap. 4").
  if (meta.type === "additamentum") {
    // Vitis mystica (ruling 290): the nine Additamenta chunks group or split
    // the six Additamenta, so each division names its own span; one line per
    // division as its chunk lands (7 = bon-vit-add1-3, 8 = bon-vit-add4-n50-63,
    // 9 = bon-vit-add4-n64-79, 10 = bon-vit-add4-n80-92,
    // 11 = bon-vit-add4-n93-107, 12 = bon-vit-add4-n108-120, 13 = bon-vit-add5).
    if (meta.workSlug === "vitis-mystica") {
      const VIT_ADD = { 7: "Add. I–III", 8: "Add. IV (¶¶ 50–63)", 9: "Add. IV (¶¶ 64–79)", 10: "Add. IV (¶¶ 80–92)", 11: "Add. IV (¶¶ 93–107)", 12: "Add. IV (¶¶ 108–120)", 13: "Add. V", 14: "Add. VI (¶¶ 153–159)", 15: "Add. VI (¶¶ 160–177)" };
      if (VIT_ADD[meta.division]) return VIT_ADD[meta.division];
    }
    if (!meta.additamentum && UNNUMBERED_ADDITAMENTUM.has(meta.workSlug)) return "Additamentum";
    if (!meta.additamentum) throw new Error(`build-content: ${meta.id} is type additamentum but has no additamentum: N`);
    return `Additamentum ${toRoman(meta.additamentum)}`;
  }
  // The Ecclesiastes Prooemium is a division-0 chunk that is NOT a prologue:
  // the `division === 0` branch below would name it "Prologus", so it names
  // itself by type first, like the cases above. (Jerome's Prologus + its
  // Expositio, the work's other division-0 chunk, is a separate decision.)
  if (meta.type === "prooemium") return "Prooemium";
  // Jerome's Prologus + Bonaventure's Expositio of it, the work's other
  // division-0 chunk. It cannot take `type: prologus`: eight Vol V chunks
  // already carry that value and six of them (bon-brev-prol-s1..s6) depend on
  // the `division === 0` branch below rendering "Prologus, §N", which a
  // type-first prologus branch would flatten. The type names Bonaventure's own
  // unit, an expositio, as the other type values name his (capitulum, collatio,
  // quaestio, sermo, tractatus, prooemium); Jerome's prologue is the
  // transmitted text expounded, carried with it.
  // The Expositio Orationis Dominicae (Vol VII Appendix, ruling 172) is a
  // one-chunk work whose `type: expositio` is the whole exposition, not
  // Jerome's prologue; it names itself before the Ecclesiastes branch below.
  if (meta.workSlug === "oratio-dominica") return "Expositio";
  if (meta.type === "expositio") return "Expositio prologi";
  if (meta.division === 0) {
    return meta.section ? `Prologus, §${meta.section}` : "Prologus";
  }
  // Flat works (no partes): division IS the capitulum (Itinerarium).
  // De triplici via (Vol VIII Opusc. I) has the same flat capitulum shape, and
  // so has the Soliloquium (Opusc. II; its Prologus, division 0, is named by
  // the branch above).
  if (
    meta.workSlug === "itinerarium" ||
    meta.workSlug === "triplici-via" ||
    meta.workSlug === "soliloquium"
  )
    return `Cap. ${meta.division}`;
  // The Collationes in Evangelium S. Ioannis (ruling 122): the chunk is the
  // whole capitulum, its collationes and annotationes being sections inside it,
  // so the division alone names it ("Cap. 1"). The joint XVIII–XIX unit
  // (division 19) renders "Cap. 18–19" (ruling 136, Arabic per ruling 129, en
  // dash). The Appendix (22) names itself by type above (ruling 137).
  if (meta.workSlug === "collationes-ioannem") {
    if (meta.division === 19) return "Cap. 18–19";
    return `Cap. ${meta.division}`;
  }
  // Flat works whose division is the collatio (Hexaemeron, and the two
  // Collationes sets when they land).
  if (
    meta.workSlug === "hexaemeron" ||
    meta.workSlug === "septem-donis" ||
    meta.workSlug === "decem-praeceptis"
  )
    return `Coll. ${meta.division}`;
  // Flat works whose division is the quaestio (the three quaestiones disputatae).
  if (meta.workSlug === "scientia-christi") return `Quaest. ${meta.division}`;
  // Lignum vitae (Vol VIII Opusc. III, ruling 77): divisions 1-3 are the three
  // mysteria; the Prologus (0) is named by the division-0 branch above and the
  // Additamentum (4) type-first.
  if (meta.workSlug === "lignum-vitae") return `Myst. ${meta.division}`;
  // De quinque festivitatibus (Vol VIII Opusc. IV, ruling 107): division 1 is
  // the whole body (Prologus + Festivitates I-V, one chunk); the Additamenta
  // (division 2) are named type-first above.
  if (meta.workSlug === "quinque-festivitatibus") return "Festivitates I–V";
  // De perfectione vitae ad Sorores (Vol VIII Opusc. VI, ruling 159): each
  // division holds two whole capitula, 2d-1 and 2d ("Capp. I–II" for division
  // 1), so the breadcrumb never says "Cap. 2" for Chapters III-IV.
  if (meta.workSlug === "perfectione-vitae-sorores")
    return `Capp. ${toRoman(2 * meta.division - 1)}–${toRoman(2 * meta.division)}`;
  // De sex alis Seraphim (Vol VIII Opusc. VIII, ruling 219): divisions 1-3
  // hold two whole capitula each ("Capp. I–II" ... "Capp. V–VI"); division 4
  // is Cap. VII alone; the Additamentum (5) is named type-first above.
  if (meta.workSlug === "sex-alis-seraphim")
    return meta.division === 4
      ? "Cap. VII"
      : `Capp. ${toRoman(2 * meta.division - 1)}–${toRoman(2 * meta.division)}`;
  // Vitis mystica (Vol VIII Opusc. X, ruling 289): the six body divisions are
  // thematic groups of whole capitula, so the breadcrumb names the group
  // ("Capp. I–II" ... "Capp. XVIII–XXIV"); the Additamenta (7-15, `type:
  // additamentum`) are named type-first above until their own chunks add
  // their lines.
  // Apologia pauperum (Vol VIII Opusc. XI, ruling 357): division N is Capitulum
  // N; Cap. VII and Cap. XII are each two chunks (-a, -b) of one division, so
  // their builders refine this line ("Cap. 7 (a)").
  if (meta.workSlug === "apologia-pauperum") {
    // Cap. VII (and XII) are two chunks of one division (-a, -b): the
    // breadcrumb names the paragraph run, as the Vitis Additamentum IV chunks do.
    const pm = Array.isArray(meta.paragraphs) ? meta.paragraphs : null;
    if ((meta.division === 7 || meta.division === 12) && pm) return `Cap. ${meta.division} (¶¶ ${pm[0]}–${pm[1]})`;
    return `Cap. ${meta.division}`;
  }
  if (meta.workSlug === "vitis-mystica") {
    const VIT_BODY = { 1: [1, 2], 2: [3, 4], 3: [5, 6], 4: [7, 13], 5: [14, 17], 6: [18, 24] };
    const g = VIT_BODY[meta.division];
    if (g) return `Capp. ${toRoman(g[0])}–${toRoman(g[1])}`;
  }
  // Determinationes quaestionum (Vol VIII Opusc. XIII, ruling 416): division is
  // the pars, the chunk a run of whole quaestiones ("P. I, Qq. 1–6"; a single
  // quaestio "P. I, Q. 7").
  if (meta.workSlug === "determinationes-quaestionum") {
    const q = meta.quaestiones;
    if (!q) return `P. ${toRoman(meta.division)}`;
    return q[0] === q[1]
      ? `P. ${toRoman(meta.division)}, Q. ${q[0]}`
      : `P. ${toRoman(meta.division)}, Qq. ${q[0]}–${q[1]}`;
  }
  // Expositio super Regulam (Vol VIII Opusc. XVI, rulings 489-500): division is
  // the chapter. A chunk of whole chapters carries `chapters: "5-6"` ("Capp. 5-6");
  // a chapter split across chunks is named by its id suffix (`-n1-12`) as
  // "Cap. 2, nn. 1-12".
  if (meta.workSlug === "expositio-regulae") {
    if (meta.chapters) return `Capp. ${meta.chapters[0]}–${meta.chapters[1]}`;
    const nn = String(meta.id ?? "").match(/-n(\d+)-(\d+)$/);
    return nn ? `Cap. ${meta.division}, nn. ${nn[1]}–${nn[2]}` : `Cap. ${meta.division}`;
  }
  // Constitutiones Narbonenses (Vol VIII Opusc. XVIII, rulings 542-553): division
  // is the first rubric; a chunk of whole rubrics carries `rubrics: "1-3"` ("Rubr. 1-3").
  if (meta.workSlug === "constitutiones-narbonenses") {
    // Definitions + Rubrics of the Breviary (division 13, no `rubrics:`; ruling 549) names itself.
    if (Number(meta.division) === 13) return "Definitions and Rubrics of the Breviary";
    if (meta.rubrics) return `Rubr. ${meta.rubrics[0]}–${meta.rubrics[1]}`;
    return `Rubr. ${meta.division}`;
  }
  // Epistola continens viginti quinque memorialia (Vol VIII Opusc. XXI, rulings
  // 618-627): division 0 (the Prologus with the general memorials) is caught by the generic
  // Prologus branch above; later chunks
  // of the special memorials carry `memorials: "1-20"` ("Mem. 1-20").
  if (meta.workSlug === "viginti-quinque-memorialia") {
    if (meta.memorials) return `Mem. ${meta.memorials[0]}–${meta.memorials[1]}`;
    return `Mem. ${meta.division}`;
  }
  // Legenda maior (Vol VIII Opusc. XXIII, rulings 659-669): a chunk carries
  // `chapters:` as "N-M" (whole chapters: "Cap. N" / "Capp. N-M"), or "Prologus, N"
  // for the opening chunk (Prologus + Cap. N: "Prologus, Cap. N"). The Miracula
  // chunks are named by their `sections:` when they land.
  if (meta.workSlug === "legenda-maior") {
    const pm = String(meta.chaptersLabel ?? "").match(/^Prologus,\s*(\d+)/);
    if (pm) return `Prologus, Cap. ${pm[1]}`;
    // The Miracula chunks carry `sections: "I-III"` (Roman numerals, a section range):
    // "Miracles, Sections I–III", or "Miracles, Section I" for a single section.
    if (meta.sectionsLabel) {
      const sm = String(meta.sectionsLabel).split(/\s*-\s*/);
      return sm.length > 1 && sm[0] !== sm[1]
        ? `Miracles, Sections ${sm[0]}–${sm[1]}`
        : `Miracles, Section ${sm[0]}`;
    }
    if (meta.chapters)
      return meta.chapters[0] === meta.chapters[1]
        ? `Cap. ${meta.chapters[0]}`
        : `Capp. ${meta.chapters[0]}–${meta.chapters[1]}`;
    return `Cap. ${meta.division}`;
  }
  // Legenda minor (Vol VIII Opusc. XXIV, rulings 680-693): the seven titled sections are
  // unnumbered in print; a chunk carries `sections: "1-2"` (a range of section ordinals):
  // "Sections 1–2", or "Section 7" for a single section.
  if (meta.workSlug === "legenda-minor") {
    if (meta.sectionsLabel) {
      const sm = String(meta.sectionsLabel).split(/\s*-\s*/);
      return sm.length > 1 && sm[0] !== sm[1] ? `Sections ${sm[0]}–${sm[1]}` : `Section ${sm[0]}`;
    }
    return `Section ${meta.division}`;
  }
  // Regula novitiorum (Vol VIII Opusc. XX, rulings 597-605): division is the first
  // chapter; a chunk of whole chapters carries `chapters: "1-2"` ("Cap. 1-2").
  if (meta.workSlug === "regula-novitiorum") {
    if (meta.chapters)
      return meta.chapters[0] === meta.chapters[1]
        ? `Cap. ${meta.chapters[0]}`
        : `Cap. ${meta.chapters[0]}–${meta.chapters[1]}`;
    return `Cap. ${meta.division}`;
  }
  // Flat work whose division is the sermon (Sermones selecti). Division 5, the
  // annexed Tractatus, is caught type-first above and never reaches here.
  if (meta.workSlug === "sermones-selecti") return `Sermo ${meta.division}`;
  // Vol IX: the edition numbers its sermons inside each liturgical day
  // ("Sermo V"); a day with one unnumbered sermon prints just "Sermo". The id,
  // the division and the day named in the frontmatter must all agree.
  if (SERMON_DAYS[meta.workSlug]) {
    const day = SERMON_DAYS[meta.workSlug].find((d) => d.division === meta.division);
    if (!day || day.la !== meta.liturgicalDay || !new RegExp(`^bon-[a-z]+-${day.slug}(-s\\d+)?(-[ab])?$`).test(meta.id))
      throw new Error(`build-content: ${meta.id} disagrees with its liturgical day (division ${meta.division}, "${meta.liturgicalDay}")`);
    if (meta.type === "prothemata") return "Prothemata";
    return meta.sermo ? `Sermo ${toRoman(meta.sermo)}` : "Sermo";
  }
  // The de mysterio Trinitatis divides its quaestiones into articuli, so its
  // chunk is finer than its division: "Quaest. 1, Art. 1". Quaestio VIII is
  // undivided and carries no `articulus`, so it names itself "Quaest. 8".
  // De perfectione evangelica has the same shape (its undivided Quaestio I
  // is "Quaest. 1").
  if (
    meta.workSlug === "mysterio-trinitatis" ||
    meta.workSlug === "perfectione-evangelica"
  )
    return meta.articulus
      ? `Quaest. ${meta.division}, Art. ${meta.articulus}`
      : `Quaest. ${meta.division}`;
  // The Scripture commentaries: division is the capitulum and the chunk is the
  // verse-pericope inside it, so the chunk title needs both. `verses` is the
  // index's own form ("1", "2-7"); a pericope always has one, so its absence
  // means a non-pericope chunk (Scholion, Schemata) caught type-first above.
  // The Commentarius in librum Sapientiae has the same shape (ruling 33), its
  // pericope being the whole chapter ("Cap. 3, Vers. 1-19").
  if (
    meta.workSlug === "ecclesiasten" ||
    meta.workSlug === "sapientiam" ||
    meta.workSlug === "ioannem" ||
    meta.workSlug === "lucam" ||
    meta.workSlug === "threnos"
  ) {
    return meta.verses
      ? `Cap. ${meta.division}, Vers. ${meta.verses}`
      : `Cap. ${meta.division}`;
  }
  // Breviloquium-style: "Pars 3, Cap. 4".
  const parts = [`Pars ${meta.division}`];
  if (meta.capitulum) parts.push(`Cap. ${meta.capitulum}`);
  return parts.join(", ");
}

// Main
const latinFiles = VOL_DIRS.flatMap((dir) =>
  fs
    .readdirSync(dir)
    .filter((f) => f.endsWith(".md"))
    .map((f) => ({ file: f, dir }))
);
const chunks = [];

for (const { file, dir } of latinFiles) {
  const content = fs.readFileSync(path.join(dir, file), "utf-8");
  const { meta, body } = parseFrontmatter(content);
  if (!meta.id) continue;

  const latinBlock = extractLanguageBlock(body, "Latin");
  const latin = latinBlock.body;
  const latinScholion = latinBlock.scholion;

  // English lookup:
  // 1. New unified format — Latin and English live in the same file at h2.
  //    Extract the English section directly; accept only if it's meaningful
  //    content (> 100 chars), not the "[Translation pending]" placeholder.
  // 2. Legacy split format — English lives in a parallel file under
  //    translations/vol1/ with ### English / ### Notes headers.
  let english = "";
  let englishScholion = "";
  let notes = "";
  const englishBlock = extractLanguageBlock(body, "English");
  if (
    englishBlock.body.length > 100 &&
    !/^\[translation pending/i.test(englishBlock.body)
  ) {
    english = englishBlock.body;
    englishScholion = englishBlock.scholion;
    notes = extractSection(body, "Notes");
  } else {
    const transFile = path.join(TRANS_DIR, file);
    if (fs.existsSync(transFile)) {
      const parsed = parseTranslationFile(fs.readFileSync(transFile, "utf-8"));
      if (parsed.english.length > 100) {
        english = parsed.english;
        notes = parsed.notes;
      }
    }
  }

  const apparatus = parseApparatus(body);

  const work = meta.work ? WORKS[meta.work] : undefined;
  if (meta.work && !work) {
    console.warn(`SKIP ${meta.id}: unknown work slug "${meta.work}" (not in WORKS registry)`);
    continue;
  }

  const chunkMeta = {
    id: meta.id,
    volume: parseInt(meta.volume) || 1,
    // Work chunks derive their book id from the registry — the frontmatter
    // carries `work:`, not `book:`, so there is a single source of truth.
    book: work ? work.book : parseInt(meta.book) || 1,
    workSlug: meta.work,
    // For work chunks the grouping key is `division:`; for the Sentences it
    // stays `distinctio:`.
    distinctio: work
      ? parseInt(meta.division) || 0
      : parseInt(meta.distinctio) || 0,
    pars: meta.pars ? parseInt(meta.pars) : undefined,
    articulus: meta.articulus ? parseInt(meta.articulus) : undefined,
    quaestio: meta.quaestio ? parseInt(meta.quaestio) : undefined,
    capitulum: meta.capitulum ? parseInt(meta.capitulum) : undefined,
    section: meta.section ? parseInt(meta.section) : undefined,
    // Vol IX: number within the day, and the day as the frontmatter names it.
    sermo: meta.sermo ? parseInt(meta.sermo) : undefined,
    liturgicalDay: meta.liturgical_day || undefined,
    additamentum: meta.additamentum ? parseInt(meta.additamentum) : undefined,
    // A chunk with no printed subtitle whose title_la / title_en are its
    // incipit (Vol VIII ruling 21b): the listing shows it as an incipit.
    titleIsIncipit: meta.title_is_incipit === true || meta.title_is_incipit === "true",
    attribution: (() => {
      if (!meta.attribution) return undefined;
      // The Tome VII Appendix chunks restate their WORK's verdict in their own
      // frontmatter (`attribution: dubium`); the work-level flag already
      // carries it, so it is accepted there and not passed down.
      if (meta.attribution === "dubium" && work?.attribution === "dubium") return undefined;
      if (!CHUNK_ATTRIBUTIONS.has(meta.attribution))
        throw new Error(`build-content: ${meta.id} has unknown attribution "${meta.attribution}"`);
      return meta.attribution;
    })(),
    // Scripture-commentary pericopes: the verse range as the volume index
    // prints it ("1", "2-7"). DISPLAY ONLY — the ordering key inside a
    // capitulum is `section:`, the pericope's ordinal, so a chunk is never
    // sorted by parsing this string.
    verses: meta.verses || undefined,
    division: work ? parseInt(meta.division) || 0 : undefined,
    // The RAW frontmatter type, `undefined` when the file declares none. The
    // front-matter guard tests this and never `type` below, which defaults —
    // see the trap documented at SENTENCES_FRONT_TYPES.
    declaredType: meta.type,
    type: meta.type || "quaestio",
    // First printed page, used to order a book's front matter (a linear run of
    // leaves) by what the plate says rather than by a hand-kept type rank.
    firstPage: meta.printed_pages
      ? parseInt(String(meta.printed_pages).match(/\d+/)?.[0]) || undefined
      : undefined,
    // Printed span [first, last] from `printed_pages`, for "cite this" and the
    // work header. Absent when the frontmatter gives none.
    pages: (() => {
      const nums = String(meta.printed_pages ?? "").match(/\d+/g)?.map(Number) ?? [];
      return nums.length ? [Math.min(...nums), Math.max(...nums)] : undefined;
    })(),
    // Quaracchi paragraph range [first, last] (`paragraphs: "58-75"`, ruling 73:
    // the John commentary numbers its paragraphs per chapter). Drives the reader's
    // `#n-N` anchors, which Comment. in Ioan. c. N. n. M citations land on.
    paragraphs: (() => {
      const m = String(meta.paragraphs ?? "").match(/^\s*"?(\d+)\s*-\s*(\d+)/);
      return m ? [Number(m[1]), Number(m[2])] : undefined;
    })(),
    // Quaestiones range [first, last] (`quaestiones: "1-6"`, Vol VIII ruling
    // 416): the Determinationes quaestionum has no paragraph numbers, so a chunk
    // of whole consecutive quaestiones records the group instead. Title only.
    quaestiones: (() => {
      const m = String(meta.quaestiones ?? "").match(/^\s*"?(\d+)\s*-\s*(\d+)/);
      return m ? [Number(m[1]), Number(m[2])] : undefined;
    })(),
    // Chapters range [first, last] (`chapters: "5-6"`, Vol VIII ruling 491): a
    // chunk of whole consecutive chapters of the Expositio super Regulam. Title only.
    chapters: (() => {
      const m = String(meta.chapters ?? "").match(/^\s*"?(\d+)\s*-\s*(\d+)/);
      return m ? [Number(m[1]), Number(m[2])] : undefined;
    })(),
    // The raw `chapters:` string, for the one value the range parser above cannot
    // hold: Legenda maior chunk 1 is "Prologus, 1" (Vol VIII ruling 662). Title only.
    chaptersLabel: meta.chapters ? String(meta.chapters).replace(/^"|"$/g, "") : undefined,
    // The raw `sections:` string of a Legenda maior Miracula chunk, Roman numerals
    // ("I-III", Vol VIII ruling 662). Title only.
    sectionsLabel: meta.sections ? String(meta.sections).replace(/^"|"$/g, "") : undefined,
    // Memorials range [first, last] (`memorials: "1-20"`, Vol VIII ruling 618): a chunk
    // of the special memorials of the Epistola viginti quinque memorialia. Title only.
    memorials: (() => {
      const m = String(meta.memorials ?? "").match(/^\s*"?(\d+)\s*-\s*(\d+)/);
      return m ? [Number(m[1]), Number(m[2])] : undefined;
    })(),
    // Rubrics range [first, last] (`rubrics: "1-3"`, Vol VIII ruling 546): a chunk of
    // whole consecutive rubrics of the Constitutiones Narbonenses. Title only.
    rubrics: (() => {
      const m = String(meta.rubrics ?? "").match(/^\s*"?(\d+)\s*-\s*(\d+)/);
      return m ? [Number(m[1]), Number(m[2])] : undefined;
    })(),
    title: meta.title || "",
    titleLa: meta.title_la || "",
    titleEn: meta.title_en || "",
    wordCount: parseInt(meta.word_count_latin) || 0,
  };

  // Skip prolegomena (distinctio 0) — Sentences volumes only; work chunks
  // legitimately use division 0 for a prologue, and so do the Sentences books'
  // own front-matter chunks (Proemium / Textus Magistri / Capitula), which are
  // exempted by type. Anything else at distinctio 0 is editors' front matter.
  if (!work && chunkMeta.distinctio === 0 && !isSentencesFront(chunkMeta)) continue;

  chunks.push({
    id: chunkMeta.id,
    title: work ? buildWorkChunkTitle(chunkMeta) : buildQuestionTitle(chunkMeta),
    titleLa: chunkMeta.titleLa,
    titleEn: chunkMeta.titleEn,
    type: chunkMeta.type,
    latin,
    english,
    latinScholion,
    englishScholion,
    apparatus,
    notes,
    hasTranslation: english.length > 0,
    book: chunkMeta.book,
    workSlug: chunkMeta.workSlug,
    distinctio: chunkMeta.distinctio,
    pars: chunkMeta.pars,
    articulus: chunkMeta.articulus,
    quaestio: chunkMeta.quaestio,
    capitulum: chunkMeta.capitulum,
    section: chunkMeta.section,
    // Chunk-level additamentum number and editors' verdict (Vol VIII ruling 14).
    ...(chunkMeta.additamentum ? { additamentum: chunkMeta.additamentum } : {}),
    ...(chunkMeta.attribution ? { attribution: chunkMeta.attribution } : {}),
    ...(chunkMeta.titleIsIncipit ? { titleIsIncipit: true } : {}),
    ...(meta.thema_ref ? { themaRef: checkThemaRef(meta) } : {}),
    // Sort-only: the sermon's number within its liturgical day (Vol IX).
    sermo: chunkMeta.sermo,
    // Sort-only, stripped before output.
    isFront: isSentencesFront(chunkMeta),
    firstPage: chunkMeta.firstPage,
    pages: chunkMeta.pages,
    paragraphs: chunkMeta.paragraphs,
    // Sort-only: first quaestio of a `quaestiones: "a-b"` chunk (Vol VIII
    // ruling 429, D2), so p1-q7-14 sorts before p1-q15-19. Stripped below.
    quaestioFirst: chunkMeta.quaestiones?.[0],
  });
}

// Group into books -> distinctions
const bookMap = new Map();
for (const chunk of chunks) {
  if (!bookMap.has(chunk.book)) bookMap.set(chunk.book, new Map());
  const distMap = bookMap.get(chunk.book);
  if (!distMap.has(chunk.distinctio)) distMap.set(chunk.distinctio, []);
  distMap.get(chunk.distinctio).push(chunk);
}

const books = [];
for (const [bookId, distMap] of [...bookMap.entries()].sort((a, b) => a[0] - b[0])) {
  const distinctions = [];
  for (const [distId, questions] of [...distMap.entries()].sort((a, b) => a[0] - b[0])) {
    // Type-based primary ordering: littera (Lombard's text) first, then
    // divisio textus, then quaestiones, then dubia last. Within a given type,
    // sort by pars → articulus → quaestio. This keeps dubia (which have no
    // articulus) from colliding with articulus=0 placeholders.
    const typeOrder = (q) => {
      // Front matter prints in this order: Bonaventure's Proemium, then the
      // Master's own opening, then his Capitula. Only the proemium needs a rank
      // of its own — littera and capitula already fall in printed order below.
      if (q.type === "praelocutio") return -2; // Book II only; prints before its Proemium
      if (q.type === "proemium") return -1;
      if (q.type === "littera-magistri" || q.type === "littera") return 0;
      if (q.type === "divisio") return 1;
      if (q.type === "dubia") return 3;
      if (q.type === "prothemata") return 3; // the two loose Prothemata after the last Sermo de diversis (Vol IX p. 731)
      return 2; // quaestio, prologus, capitulum, and anything else
    };
    questions.sort((a, b) => {
      // ★★ FRONT MATTER SORTS ON THE PLATE, NOT ON A TYPE RANK (2026-08-20).
      // A book's front matter is a strictly linear run of printed leaves, and
      // every front chunk's `printed_pages` is fixed against the plate before
      // it is written — so page order IS printed order, derived rather than
      // hand-kept. The type rank below cannot express Book I: its Master's
      // littera stands at pp. 16–17, i.e. AFTER the four prooemial questions
      // (pp. 6–15), where in Books II–IV the littera immediately follows the
      // proemium. Ranking littera ahead of quaestio is right there and wrong
      // here; the leaf number is right in all four. Ties (two units opening on
      // one leaf — Book IV's littera and capitula both open on p. 4) fall
      // through to the rank, which orders them correctly.
      if (a.isFront && b.isFront && a.firstPage && b.firstPage &&
          a.firstPage !== b.firstPage) {
        return a.firstPage - b.firstPage;
      }
      const ta = typeOrder(a), tb = typeOrder(b);
      if (ta !== tb) return ta - tb;
      const pa = a.pars ?? 0, pb = b.pars ?? 0;
      if (pa !== pb) return pa - pb;
      const aa = a.articulus ?? 0, ab = b.articulus ?? 0;
      if (aa !== ab) return aa - ab;
      const na = a.sermo ?? 0, nb = b.sermo ?? 0;
      if (na !== nb) return na - nb;
      const qa = a.quaestio ?? 0, qb = b.quaestio ?? 0;
      if (qa !== qb) return qa - qb;
      // Vol V+ ordering keys: prologue sections, then capitula.
      const sa = a.section ?? 0, sb = b.section ?? 0;
      if (sa !== sb) return sa - sb;
      const ca = a.capitulum ?? 0, cb = b.capitulum ?? 0;
      if (ca !== cb) return ca - cb;
      // Two numbered additamenta in one division (De quinque festivitatibus
      // division 2, Vol VIII ruling 107): Additamentum I before II.
      const da = a.additamentum ?? 0, db = b.additamentum ?? 0;
      if (da !== db) return da - db;
      // Runs of whole quaestiones (Determinationes quaestionum, ruling 429).
      return (a.quaestioFirst ?? 0) - (b.quaestioFirst ?? 0);
    });

    // A division's work registry entry (all chunks in a division share one work)
    const work = questions[0]?.workSlug ? WORKS[questions[0].workSlug] : undefined;
    // Division 0 of a Sentences book is its front matter. Quaracchi's own
    // citation idiom for it is "Prooemii" (the vol I prolegomena cite the
    // prooemial questions as `I. Sent. q. 4. Prooemii`), so the group takes the
    // edition's name rather than a "Distinction 0" that appears nowhere in
    // print. The chunk titles inside it disambiguate Proemium vs Textus
    // Magistri vs Capitula.
    const divTitle = work
      ? (work.divisions[distId] ?? `${work.divisionLabel.replace(/s$/, "")} ${distId}`)
      : distId === 0
        ? "Proemium"
        : `Distinction ${distId}`;

    // Strip grouping fields from output
    const cleaned = questions.map(
      ({ book, distinctio, workSlug, isFront, firstPage, quaestioFirst, sermo, ...rest }) => rest
    );
    distinctions.push({ id: distId, title: divTitle, questions: cleaned });
  }
  const bookWork = Object.values(WORKS).find((w) => w.book === bookId);
  const workSlug = Object.entries(WORKS).find(([, w]) => w.book === bookId)?.[0];
  const facts = bookWork ? WORK_FACTS[workSlug] : SENTENCES_FACTS;
  if (!facts) throw new Error(`build-content: no WORK_FACTS entry for ${workSlug}`);
  const allPages = distinctions.flatMap((d) => d.questions.flatMap((q) => q.pages ?? []));
  books.push({
    id: bookId,
    title: bookWork ? bookWork.title : BOOK_TITLES[bookId] || `Book ${bookId}`,
    titleLa: bookWork ? bookWork.title : SENTENCES_LA(bookId),
    titleEn: bookWork ? facts.titleEn : BOOK_TITLES[bookId],
    genre: facts.genre,
    unitLabel: facts.unit,
    pages: allPages.length ? [Math.min(...allPages), Math.max(...allPages)] : undefined,
    ...(bookWork
      ? {
          tome: bookWork.tome,
          initial: bookWork.initial,
          divisionLabel: bookWork.divisionLabel,
          // A work whose divisions do not count its own parts (one chunk holding
          // five feasts; additamenta beside capitula) states the count itself.
          ...(bookWork.countLabel ? { countLabel: bookWork.countLabel } : {}),
          // Appendix works (Vol VII ruling 162): the attribution flag travels
          // with the work, and the landing text is the registry's.
          ...(bookWork.attribution ? { attribution: bookWork.attribution } : {}),
          ...(bookWork.appendix ? { appendix: true } : {}),
          // The edition's class heading over a run of works (Vol VIII ruling 6).
          ...(bookWork.classis ? { classis: bookWork.classis } : {}),
          ...(bookWork.landing ? { landing: bookWork.landing } : {}),
          // An edition plate (ruling 78): registry fields plus the
          // transcription tables read from its chunk's Notes.
          ...(bookWork.plate
            ? (() => {
                const host = distinctions
                  .flatMap((d) => d.questions)
                  .find((q) => q.id === bookWork.plate.chunk);
                if (!host) throw new Error(`build-content: plate chunk ${bookWork.plate.chunk} not built`);
                return {
                  plate: {
                    ...bookWork.plate,
                    transcription: parsePlateTranscription(host.notes || "", host.id),
                  },
                };
              })()
            : {}),
          ...(TOMES[bookWork.tome]
            ? {
                tomeTitle: TOMES[bookWork.tome].title,
                tomeInitial: TOMES[bookWork.tome].initial,
              }
            : {}),
        }
      : {}),
    distinctions,
  });
}

// Readable addresses (SITE-PLAN Phase 2), derived from the frozen ids.
assignAddresses(books, (bookId) => Object.entries(WORKS).find(([, w]) => w.book === bookId)?.[0]);

// Write output
fs.mkdirSync(path.dirname(OUT_FILE), { recursive: true });
fs.writeFileSync(OUT_FILE, JSON.stringify(books, null, 0));

const totalQ = books.reduce((s, b) => s + b.distinctions.reduce((s2, d) => s2 + d.questions.length, 0), 0);
const translated = books.reduce(
  (s, b) => s + b.distinctions.reduce((s2, d) => s2 + d.questions.filter((q) => q.hasTranslation).length, 0),
  0
);
console.log(`Built content.json: ${books.length} book(s), ${totalQ} questions, ${translated} translated`);
