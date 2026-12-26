// Bonaventure's Sunday and feast-day sermons set against the Roman Lectionary.
// Two kinds of match, always shown apart:
//   text     the sermon's preaching text (thema) falls inside one of the day's readings
//   occasion Bonaventure preached it for the same Sunday or feast
import fs from "node:fs";
import path from "node:path";
import { books, divisionName, splitTitle, hrefOfUnit } from "./data.mjs";

const rows = JSON.parse(fs.readFileSync(path.resolve(process.cwd(), "src/data/roman-lectionary.json"), "utf8"));

// --- Celebrations ----------------------------------------------------------------
const ORD = (n) => `${n}${[11, 12, 13].includes(n % 100) ? "th" : { 1: "st", 2: "nd", 3: "rd" }[n % 10] ?? "th"}`;
const FIXED = {
  13: ["christmas-vigil", "Christmas: Vigil Mass"], 14: ["christmas-night", "Christmas: Mass during the Night"],
  15: ["christmas-dawn", "Christmas: Mass at Dawn"], 16: ["christmas-day", "Christmas: Mass during the Day"],
  17: ["holy-family", "The Holy Family"], 18: ["mary-mother-of-god", "Mary, the Mother of God (1 January)"],
  19: ["christmas-2", "Second Sunday after Christmas"], 20: ["epiphany", "The Epiphany of the Lord"],
  21: ["baptism", "The Baptism of the Lord"],
  37: ["palm-procession", "Palm Sunday: the procession"], 38: ["palm-sunday", "Palm Sunday: the Mass"],
  39: ["holy-thursday", "Holy Thursday: the Lord’s Supper"], 40: ["good-friday", "Good Friday"],
  41: ["easter-vigil", "The Easter Vigil"], 42: ["easter-sunday", "Easter Sunday"],
  58: ["ascension", "The Ascension of the Lord"],
  62: ["pentecost-vigil", "Pentecost: Vigil Mass"], 63: ["pentecost", "Pentecost Sunday"],
  164: ["trinity", "The Most Holy Trinity"], 165: ["trinity", "The Most Holy Trinity"], 166: ["trinity", "The Most Holy Trinity"],
  167: ["corpus-christi", "The Body and Blood of Christ"], 168: ["corpus-christi", "The Body and Blood of Christ"], 169: ["corpus-christi", "The Body and Blood of Christ"],
  170: ["sacred-heart", "The Sacred Heart"], 171: ["sacred-heart", "The Sacred Heart"], 172: ["sacred-heart", "The Sacred Heart"],
  524: ["presentation", "2 February: The Presentation of the Lord"], 543: ["joseph", "19 March: Saint Joseph"],
  545: ["annunciation", "25 March: The Annunciation"],
  586: ["john-baptist-vigil", "24 June: Birth of John the Baptist (vigil)"], 587: ["john-baptist", "24 June: Birth of John the Baptist"],
  590: ["peter-paul-vigil", "29 June: Peter and Paul (vigil)"], 591: ["peter-paul", "29 June: Peter and Paul"],
  614: ["transfiguration", "6 August: The Transfiguration"],
  621: ["assumption-vigil", "15 August: The Assumption (vigil)"], 622: ["assumption", "15 August: The Assumption"],
  638: ["cross", "14 September: The Exaltation of the Cross"], 667: ["all-saints", "1 November: All Saints"],
  668: ["all-souls", "2 November: All Souls"], 671: ["lateran", "9 November: The Lateran Basilica"],
  689: ["immaculate-conception", "8 December: The Immaculate Conception"],
};
const SEASONS = { Advent: "Advent", Lent: "Lent", Easter: "Easter", "Ordinary Time": "Ordinary Time" };

function identify(r) {
  let m = r.name.match(/(\d+)(?:st|nd|rd|th) Sunday of (Advent|Lent|Easter)\s*[-–]\s*([ABC])/);
  if (m) return { slug: `${m[2].toLowerCase()}-${m[1]}`, name: `${ORD(+m[1])} Sunday of ${SEASONS[m[2]]}`, cycles: m[3] };
  m = r.name.match(/(\d+)(?:st|nd|rd|th)(?: or Last)? Sunday in Ordinary Time\s*[-–]\s*([ABC])/);
  if (m) return { slug: `ordinary-${m[1]}`, name: +m[1] === 34 ? "Christ the King (34th Sunday in Ordinary Time)" : `${ORD(+m[1])} Sunday in Ordinary Time`, cycles: m[2] };
  const f = FIXED[r.num];
  if (!f) return null; // the Easter octave weekdays
  const c = r.name.match(/[-–]\s*(?:Years )?(ABC|A|B|C)\b/)?.[1];
  // Trinity, Corpus Christi and the Sacred Heart are numbered by year.
  const byNum = r.num >= 164 && r.num <= 172 ? "ABC"[(r.num - 164) % 3] : null;
  // The Year A Mass of Pentecost may be used in any year.
  return { slug: f[0], name: f[1], cycles: byNum ?? (r.num === 63 && c === "A" ? "ABC" : c ?? "ABC") };
}

// --- Citations -------------------------------------------------------------------
const BOOK = /\b((?:[123]\s)?(?:Gen|Exod|Lev|Num|Deut|Josh|Sam|Kgs|Chr|Neh|Macc|Job|Ps|Prov|Wis|Sir|Isa|Jer|Bar|Ezek|Dan|Hos|Joel|Amos|Jon|Mic|Hab|Zeph|Hag|Zech|Mal|Matt|Mark|Luke|John|Acts|Rom|Cor|Gal|Eph|Phil|Col|Thess|Tim|Titus|Phlm|Heb|Jas|Pet|Rev|Eccl|Song|Lam|Tob|Esth|Ezra|Nah|Obad|Ruth|Judg))\b\.?/;

/** "Isa 63:16b-17, 19b; 64:2-7" -> [book, chapter, verse, chapter, verse][] */
export function parseRef(text) {
  const clean = text.replace(/\u00a0/g, " ")
    .replace(/=\s*Sir [^|]*?- Gk/g, "") // the Greek numbering given beside the Vulgate one
    .replace(/- Vg|\([^)]*\)|\[[^\]]*\]/g, "")
    .replace(/\s–\s[A-Z][^|]*/g, "") // titles: "– Temptation"
    .replace(/(\d)[a-d]+\b/g, "$1");
  const out = [];
  let book = null;
  for (let part of clean.split(/\||;|\bor\b|\b\d\)|\b[ABC]\)/)) {
    const m = part.match(BOOK);
    if (m) { book = m[1]; part = part.slice(m.index + m[0].length); }
    if (!book) continue;
    let chapter = null;
    for (const seg of part.split(",")) {
      const s = seg.match(/^\s*(?:(\d+):)?(\d+)(?:\s*[-—–]\s*(?:(\d+):)?(\d+))?((?:\s*\+\s*\d+)*)/);
      if (!s) continue;
      if (s[1]) chapter = +s[1];
      if (chapter === null) continue;
      const from = +s[2];
      const toCh = s[3] ? +s[3] : chapter;
      out.push([book, chapter, from, toCh, s[4] ? +s[4] : from]);
      for (const extra of s[5].match(/\d+/g) ?? []) out.push([book, chapter, +extra, chapter, +extra]);
      chapter = toCh;
    }
  }
  return out;
}

// --- Bonaventure's numbering -> the lectionary's ---------------------------------
const VG = { Gen: "Gen", Exod: "Exod", Num: "Num", Deut: "Deut", Ios: "Josh", Tob: "Tob", Esth: "Esth", Iob: "Job", Ps: "Ps", Prov: "Prov", Cant: "Song", Eccli: "Sir", Isai: "Isa", Thren: "Lam", Ezech: "Ezek", Ioel: "Joel", Amos: "Amos", Mich: "Mic", Agg: "Hag", Zach: "Zech", Malach: "Mal", Matth: "Matt", Marc: "Mark", Luc: "Luke", Ioan: "John", Act: "Acts", Rom: "Rom", "1Cor": "1 Cor", "2Cor": "2 Cor", Gal: "Gal", Eph: "Eph", Phil: "Phil", Col: "Col", Tit: "Titus", Hebr: "Heb", Iac: "Jas", "1Petr": "1 Pet", "1Ioan": "1 John", Apoc: "Rev", Osee: "Hos", Eccle: "Eccl", Sap: "Wis", Lev: "Lev", Dan: "Dan", "1Mach": "1 Macc", "1Par": "1 Chr", "1Reg": "1 Sam", "3Reg": "1 Kgs" };

export function lectionaryVerse(thema) {
  const m = thema?.match(/^(\w+) (\d+):(\d+)$/); // 4 Esdras is in no lectionary
  if (!m || !VG[m[1]]) return null;
  const book = VG[m[1]];
  let c = +m[2], v = +m[3];
  if (book === "Ps") {
    if (c >= 10 && c <= 112) c += 1;
    else if (c === 113) c = v <= 8 ? 114 : ((v -= 8), 115);
    else if (c === 114) c = 116;
    else if (c === 115) c = 116; // its verses are numbered on from 10, as ours are
    else if (c >= 116 && c <= 145) c += 1;
    else if (c === 146) c = 147;
    else if (c === 147) { c = 147; v += 11; }
  } else if (book === "Isa" && c === 9) { v -= 1; if (!v) { c = 8; v = 23; } }
  else if (book === "Joel" && c === 2 && v >= 28) { c = 3; v -= 27; }
  else if (book === "Joel" && c === 3) c = 4;
  else if (book === "Mal" && c === 4) { c = 3; v += 18; }
  return [book, c, v];
}
const within = ([b, c, v], [rb, c1, v1, c2, v2]) => b === rb && c * 1000 + v >= c1 * 1000 + v1 && c * 1000 + v <= c2 * 1000 + v2;

// --- Bonaventure's sermons -------------------------------------------------------
const WORKS = ["sermones-de-tempore", "sermones-de-sanctis", "sermones-de-beata-virgine", "sermones-de-diversis"];
const VOL9 = path.resolve(process.cwd(), "../vol9");
const isOutline = (id) => /^form: schema/m.test(fs.readFileSync(path.join(VOL9, `${id}.md`), "utf8"));

export const sermons = books.filter((b) => WORKS.includes(b.slug)).flatMap((b) => b.distinctions.flatMap((d) =>
  d.questions.filter((q) => q.themaRef).map((q) => ({
    id: q.id, work: b.slug, division: d.id,
    day: splitTitle(divisionName(b, d))[0],
    number: q.title.replace(/^Sermo\s*/, ""),
    text: q.titleEn.replace(/\.$/, ""),
    ref: q.themaRef,
    quoted: q.titleIsIncipit !== false && q.titleIsIncipit !== "False",
    verse: lectionaryVerse(q.themaRef),
    outline: isOutline(q.id),
    href: hrefOfUnit(q.path),
  }))));

const order = (a, b) => a.outline - b.outline; // full sermons first, otherwise printed order

// Which of Bonaventure's days answers to which celebration. His numbered Sundays after Epiphany
// and after Pentecost have no counterpart by number in Ordinary Time, so they match by text only.
const TEMPORE = {
  "advent-1": [1], "advent-2": [2], "advent-3": [3], "advent-4": [4],
  "christmas-vigil": [5], "christmas-night": [6], "christmas-dawn": [6], "christmas-day": [6],
  "holy-family": [7], "mary-mother-of-god": [8], epiphany: [9, 10], baptism: [12],
  "lent-1": [20], "lent-2": [25], "lent-3": [27], "lent-4": [28], "lent-5": [29],
  "palm-procession": [30], "palm-sunday": [30], "holy-thursday": [32], "good-friday": [33], "easter-vigil": [34],
  "easter-sunday": [35], "easter-2": [37], "easter-3": [38], "easter-4": [39], "easter-5": [40], "easter-6": [41],
  ascension: [42], "easter-7": [43], "pentecost-vigil": [44], pentecost: [44], trinity: [46],
};
const BVM = { presentation: 1, annunciation: 2, assumption: 3, "assumption-vigil": 3 };
const SANCTIS = { "john-baptist": 13, "john-baptist-vigil": 13, "peter-paul": 14, "peter-paul-vigil": 14, "all-saints": 20, "all-souls": 21 };
const at = (work, divisions) => sermons.filter((s) => s.work === work && divisions.includes(s.division)).sort(order);
const occasionOf = (slug) => [
  ...at("sermones-de-tempore", TEMPORE[slug] ?? []),
  ...at("sermones-de-beata-virgine", [BVM[slug]]),
  ...at("sermones-de-sanctis", [SANCTIS[slug]]),
];

function textMatches(readings) {
  const parsed = readings.map(([label, list]) => [label, list.flatMap(parseRef)]);
  const groups = [];
  for (const want of ["Gospel", "First reading", "Second reading", "Psalm", "Acclamation"]) {
    const spans = parsed.filter(([l]) => l === want).flatMap(([, s]) => s);
    const taken = new Set(groups.flatMap((g) => g.list.map((s) => s.id)));
    const list = sermons.filter((s) => s.verse && !taken.has(s.id) && spans.some((sp) => within(s.verse, sp))).sort(order);
    if (list.length) groups.push({ label: want, list });
  }
  return groups;
}

// A few cells hold all three years ("A: Matt 21:1-11 | B: …"), and a few hold rubrics.
function tidy(text, year) {
  let t = text.replace(/\u00a0/g, " ");
  const marks = [...t.matchAll(/(?:^|\| )([ABC])[:)] /g)];
  if (year && marks.length > 1) {
    const i = marks.findIndex((m) => m[1] === year);
    if (i >= 0) t = t.slice(marks[i].index + marks[i][0].length, marks[i + 1]?.index);
  }
  return t.replace(/Use at least.*?(?=\b1\))/, "Seven from the Old Testament: ")
    .replace(/Responses after.*?(?=\b1\))/, "")
    .replace(/Gospels for Years A, B, C:/, "")
    .replace(/NT Reading:/, "").replace(/Response after.*$/, "")
    .replace(/SEQUENCE:.*?Alleluia:|Sequence:.*?Alleluia:/i, "")
    .replace(/=\s*Sir [^|;]*?- Gk|- Vg|\((?:new|diff|note|no bibl\. ref\.)\)|\[(?:text|no)[^\]]*\]|\(for afternoon Masses\)|opt\.?:/g, "")
    .replace(/\s–\s[A-Z][^|]*/g, "")
    .replace(/^optional:\s*|\s*\|?\s*or (?:the )?(?:reading|Psalm) from Year A/g, "")
    .replace(/\s*\|\s*/g, " ").replace(/\s+/g, " ").replace(/[;\s]+$/, "").trim();
}

// The readings of one celebration in one year, as [label, [alternative citations]]. A row for
// the year itself displaces the all-years row, except where its reading is only offered ("opt:").
function readingsFor(rs, year) {
  const out = new Map();
  const own = new Set(rs.filter((x) => x.cycles.length === 1).flatMap((x) => x.row.readings.filter(([, t]) => !/^opt/.test(t)).map(([l]) => l)));
  for (const { cycles, row } of rs) for (const [label, raw] of row.readings) {
    if (cycles.length > 1 && year && own.has(label)) continue;
    const t = tidy(raw, year);
    if (t) (out.get(label) ?? out.set(label, new Set()).get(label)).add(t);
  }
  return ["First reading", "Psalm", "Second reading", "Acclamation", "Gospel"].filter((l) => out.has(l)).map((l) => [l, [...out.get(l)]]);
}

const grouped = new Map(); // slug -> { slug, name, num, rows: [{cycles, row}] }
for (const r of rows) {
  const id = identify(r);
  if (!id) continue;
  const g = grouped.get(id.slug) ?? grouped.set(id.slug, { slug: id.slug, name: id.name, num: r.num, rows: [] }).get(id.slug);
  g.rows.push({ cycles: id.cycles, row: r });
}
// Without a year (the feasts page) every year's alternatives are shown.
function celebration(g, year) {
  const rs = g.rows.filter((x) => !year || x.cycles.includes(year));
  if (!rs.length) return null;
  const readings = readingsFor(rs, year);
  return { slug: g.slug, name: g.name, readings: readings.map(([l, list]) => [l, list.join("; or ")]), text: textMatches(readings), occasion: occasionOf(g.slug) };
}

const seq = (p, a, b) => Array.from({ length: b - a + 1 }, (_, i) => `${p}-${a + i}`);
const SECTIONS = [
  ["Advent", seq("advent", 1, 4)],
  ["Christmas", ["christmas-vigil", "christmas-night", "christmas-dawn", "christmas-day", "holy-family", "mary-mother-of-god", "christmas-2", "epiphany", "baptism"]],
  ["Lent and Holy Week", [...seq("lent", 1, 5), "palm-procession", "palm-sunday", "holy-thursday", "good-friday"]],
  ["Easter", ["easter-vigil", "easter-sunday", ...seq("easter", 2, 6), "ascension", "easter-7", "pentecost-vigil", "pentecost"]],
  ["Solemnities after Pentecost", ["trinity", "corpus-christi", "sacred-heart"]],
  ["Ordinary Time", seq("ordinary", 2, 34)],
];
export const YEARS = ["A", "B", "C"];
export const yearSections = (year) => SECTIONS.map(([title, slugs]) => ({
  title, list: slugs.map((s) => grouped.has(s) && celebration(grouped.get(s), year)).filter(Boolean),
}));

// --- Feasts and saints by date ---------------------------------------------------
const SAINTS = [
  ["02-02", "presentation"], ["03-19", "joseph"], ["03-25", "annunciation"],
  ["06-24", "john-baptist-vigil"], ["06-24", "john-baptist"], ["06-29", "peter-paul-vigil"], ["06-29", "peter-paul"],
  ["08-06", "transfiguration"], ["08-15", "assumption-vigil"], ["08-15", "assumption"], ["09-14", "cross"],
  ["11-01", "all-saints"], ["11-02", "all-souls"], ["11-09", "lateran"], ["12-08", "immaculate-conception"],
];
// Days with no Sunday-rank readings of their own: [date, slug, name, work, division].
const MEMORIALS = [
  ["01-21", "agnes", "Saint Agnes", "sermones-de-sanctis", 5], ["01-22", "vincent", "Saint Vincent", "sermones-de-sanctis", 6],
  ["02-05", "agatha", "Saint Agatha", "sermones-de-sanctis", 7], ["04-25", "mark", "Saint Mark", "sermones-de-sanctis", 9],
  ["05-03", "philip-james", "Saints Philip and James", "sermones-de-sanctis", 10], ["05-14", "matthias", "Saint Matthias", "sermones-de-sanctis", 8],
  ["05-25", "francis-translation", "The Translation of Saint Francis (not in the general calendar)", "sermones-de-sanctis", 11],
  ["06-13", "anthony", "Saint Anthony of Padua", "sermones-de-sanctis", 12], ["07-22", "magdalene", "Saint Mary Magdalene", "sermones-de-sanctis", 15],
  ["08-08", "dominic", "Saint Dominic", "sermones-de-sanctis", 16], ["08-10", "lawrence", "Saint Lawrence", "sermones-de-sanctis", 17],
  ["08-24", "bartholomew", "Saint Bartholomew", "sermones-de-sanctis", 18], ["09-08", "nativity-bvm", "The Birth of Mary", "sermones-de-beata-virgine", 4],
  ["09-29", "angels", "The Archangels (and the Guardian Angels, 2 October)", "sermones-de-sanctis", 22],
  ["10-04", "francis", "Saint Francis", "sermones-de-sanctis", 19], ["11-30", "andrew", "Saint Andrew", "sermones-de-sanctis", 1],
  ["12-06", "nicholas", "Saint Nicholas", "sermones-de-sanctis", 2], ["12-26", "stephen", "Saint Stephen", "sermones-de-sanctis", 3],
  ["12-27", "john-evangelist", "Saint John the Evangelist", "sermones-de-sanctis", 4],
];
const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
const dayName = (md) => `${+md.slice(3)} ${MONTHS[+md.slice(0, 2) - 1]}`;

export function feasts() {
  const solemn = SAINTS.map(([md, slug]) => {
    const g = grouped.get(slug);
    return g && { md, ...celebration(g) };
  });
  const memorial = MEMORIALS.map(([md, slug, name, work, division]) =>
    ({ md, slug, name: `${dayName(md)}: ${name}`, readings: [], text: [], occasion: at(work, [division]) }));
  return [...solemn, ...memorial].filter((f) => f && (f.occasion.length || f.text.length)).sort((a, b) => a.md.localeCompare(b.md));
}

// --- Which Sunday is which (United States calendar) ------------------------------
const DAY = 864e5, WEEK = 7 * DAY;
const utc = (y, m, d) => Date.UTC(y, m - 1, d);
const dow = (t) => new Date(t).getUTCDay();
function easter(y) {
  const a = y % 19, b = Math.floor(y / 100), c = y % 100, h = (19 * a + b - Math.floor(b / 4) - Math.floor((b - Math.floor((b + 8) / 25) + 1) / 3) + 15) % 30;
  const l = (32 + 2 * (b % 4) + 2 * Math.floor(c / 4) - h - (c % 4)) % 7, m = Math.floor((a + 11 * h + 22 * l) / 451);
  return utc(y, Math.floor((h + l - 7 * m + 114) / 31), ((h + l - 7 * m + 114) % 31) + 1);
}
const advent1 = (y) => { const t = utc(y, 12, 3); return t - dow(t) * DAY; };
const ON_SUNDAY = { "02-02": "presentation", "06-24": "john-baptist", "06-29": "peter-paul", "08-06": "transfiguration", "08-15": "assumption", "09-14": "cross", "11-01": "all-saints", "11-02": "all-souls", "11-09": "lateran" };

export function sunday(t) {
  const d = new Date(t), y = d.getUTCFullYear(), m = d.getUTCMonth() + 1, day = d.getUTCDate();
  const litYear = t >= advent1(y) ? y + 1 : y;
  const year = "CAB"[litYear % 3];
  const out = (slug) => ({ slug, year });
  const fromAdvent = Math.round((t - advent1(y)) / WEEK);
  if (fromAdvent >= 0 && t < utc(y, 12, 25)) return out(`advent-${fromAdvent + 1}`);
  if (m === 12 && day === 25) return out("christmas-day");
  if (m === 12 && day > 25) return out("holy-family");
  if (m === 1 && day === 1) return out("mary-mother-of-god");
  if (m === 1 && day >= 2 && day <= 8) return out("epiphany");
  const epiphany = [2, 3, 4, 5, 6, 7, 8].map((n) => utc(y, 1, n)).find((x) => dow(x) === 0);
  const baptism = new Date(epiphany).getUTCDate() >= 7 ? epiphany + DAY : epiphany + WEEK;
  if (t === baptism) return out("baptism");
  const md = d.toISOString().slice(5, 10), e = easter(y), fromEaster = Math.round((t - e) / WEEK);
  if (fromEaster >= -6 && fromEaster <= -2) return out(`lent-${fromEaster + 7}`);
  if (fromEaster === -1) return out("palm-sunday");
  if (fromEaster === 0) return out("easter-sunday");
  if (fromEaster >= 1 && fromEaster <= 6) return out(`easter-${fromEaster + 1}`);
  if (fromEaster === 7) return out("pentecost");
  if (fromEaster === 8) return out("trinity");
  if (fromEaster === 9) return out("corpus-christi");
  if (ON_SUNDAY[md]) return out(ON_SUNDAY[md]);
  if (fromEaster < -6) return out(`ordinary-${Math.floor((t - (baptism - (dow(baptism) * DAY))) / WEEK) + 1}`);
  return out(`ordinary-${34 - Math.round((advent1(y) - WEEK - t) / WEEK)}`);
}

/** [ISO date, slug, year, name] for every Sunday from `from` on. */
export function calendar(from, weeks) {
  let t = from + ((7 - dow(from)) % 7) * DAY;
  return Array.from({ length: weeks }, (_, i) => {
    const s = sunday(t + i * WEEK);
    return [new Date(t + i * WEEK).toISOString().slice(0, 10), s.slug, s.year, grouped.get(s.slug)?.name ?? s.slug];
  });
}
