// Chunk-level verdicts of the Quaracchi editors, ported verbatim from the live site's attribution-status.tsx.
export const CHUNK_STATUS = {
  spurium: {
    line: "An additamentum: the Quaracchi editors print this after the work and judge it spurious.",
    tag: "spurious",
  },
  compilatio: {
    line: "An additamentum: the Quaracchi editors print this after the work as a later compilation from passages of Bonaventure’s own works.",
    tag: "later compilation",
  },
  adauctum: {
    line: "An additamentum: the Quaracchi editors print this after the work as the genuine verses as reworked and expanded by later hands.",
    tag: "reworked and expanded by later hands",
  },
  interpolatio: {
    line: "An additamentum, printed after the work in the Quaracchi edition: a later interpolation into the text, removed by the editors from the genuine work.",
    tag: "later interpolation",
  },
  tabula: {
    line: "An additamentum: a table of the work’s principal sentences, transmitted after the Prologus in the collated Munich codex and the first edition (Strasbourg 1495) and printed by the Quaracchi editors after the work; they do not name its author.",
    tag: "table of contents",
  },
  "minus-certum": {
    line: "Part II of the work, which earlier editions printed as a separate Liber apologeticus: the Quaracchi editors hold its authenticity less certain (minus certum), at least as to the opusculum as a whole, yet keep it among Bonaventure’s works (Prolegomena, c. II § 3 c).",
    tag: "less certain (minus certum)",
  },
  "alius-capituli": {
    line: "An additamentum: the Quaracchi editors print this after the work; they hold these decrees to belong not to the Narbonne Chapter but, probably, to a later one, and so probably of another author; Ehrle identifies it with the Chapter of Lyons, 1274 (p. 467 n. 2).",
    tag: "later chapter",
  },
};


export const chunkStatus = (q) => (q.attribution ? CHUNK_STATUS[q.attribution] : null);
