# Vol VIII — Opusc. X *Vitis mystica* GATE A (the body gate; rulings 287, 291) — CLOSED under ruling 329 (rulings 306–330 applied; Go 2 approved)

**STATUS: CLOSED 2026-12-01 under ruling 329 — Wilson "Approve all, opus go"; rulings 306–330 applied, Go 2 approved (ruling 330) (§ RULINGS APPLIED at the end).** Gate record: the gate changed nothing: no chunk text, no Notes, no tool, no site file, no scouting sheet, no derived ledger. It re-ran the three-step ledger (ruling 282: `build-citations.py` → `build-authorities.py` → `build-index-json.py`), and `index/citations.tsv` and `index/authorities.tsv` are **byte-identical** (`cmp`). It found **three mechanical defects**, which are listed and not fixed: a same-sentence *dulce … suave* pair rendered "suave" with no `tr-suavitas` (`bon-vit-c7-13`, item 317); three *vacare* sites with no `tr-vacare` (`bon-vit-c3-4`, `bon-vit-c18-24`, item 318); and **the Mone false bind** (`bon-pvs-c5-6` p. 123 n. 6 → `bon-vit-c5-6+bon-vit-c7-13`, item 322: cause found, a one-condition fix tested in a scratch copy, before/after measured). Gate A is **not** a work close: no `VOL8_WORKS`, no deploy. Nothing pushed, nothing deployed, no plate deleted, no `git stash`.

**Scope: the six genuine body chunks of pp. 159–189.** `bon-vit-c1-2` (159–161, display stack, `PROLOGUS¹.`, Capp. I–II; `c2a6c6b`) · `bon-vit-c3-4` (162–168, Capp. III–IV; `68080e7`) · `bon-vit-c5-6` (168–172, Capp. V–VI; `d02a2de`) · `bon-vit-c7-13` (172–179, Capp. VII–XIII; `87fda8d`) · `bon-vit-c14-17` (179–183, Capp. XIV–XVII; `6d9ec76`) · `bon-vit-c18-24` (183–189, Capp. XVIII–XXIV; `184cd25`); last resume `7367d86`. That is **296 numbered apparatus entries (24 + 67 + 43 + 60 + 36 + 66) + 2 translator's notes** (`tr-headings` in c1-2, `tr-corrigenda-p185` in c18-24), zero `[?]`. Also in scope: the registry wiring (`WORKS["vitis-mystica"]` divisions 1–6, `KNOWN_TOTALS_VOL8` 159–189 with `"189a"` owed by Go 2, the runover ledger). The Additamenta (pp. 189–229) are Gate B's.

**How to answer.** "Approve all" takes every ⭐ (item 330, Go 2, is a hard stop and is answered on its own: "go" or not). Otherwise give the item number and the option. Vol VIII rulings run 1–305 (`vol8-pilot-setup.md`), so this docket is numbered **306–330**. The J-list runs to J-35 (J-33–J-35 queued by ruling 305), so new resolver cases are numbered from **J-36**.

---

## PASS 1 — build and structure: **CLEAN**

| check | result |
|---|---|
| `check-vol5-apparatus.py --volume vol8` | **43 chunks, 1,754 entries, all checks passed**. This work: c1-2 24 · c3-4 67 · c5-6 43 · c7-13 60 · c14-17 36 · c18-24 66 = **296**, matching `KNOWN_TOTALS_VOL8` 159–189 (189 = 6, the first register) and the scouting's plate count exactly |
| `check-vol5-census.py` | vol8 **43 / 43 in ledger; 137 runovers (115 gutter, 22 page); 40 positive / 3 negative; "Rosters agree"**. This work's share: **26 gutter + 8 page**; the eight page runovers are 161→162, 168→169, 174→175, 175→176, 176→177, 177→178, 178→179, 188→189 (the scouting listed six; item 321) |
| `validate-chunk.py vol8/bon-vit-*.md` (each) | **6 checked, 0 failed** |
| `check-live-flags.py vol8` | 43 chunks, **LIVE [?] FLAGS: none** |
| `polish-style-scan.py --volume 8` | **CLEAN** (43 files) |
| `cd site && npx tsc --noEmit` | **clean** (exit 0) |

### Marker pairing, ¶ sequences, display lines (gate script, every chunk)

- **Each numbered def has exactly one Latin marker and one English marker, and the order is the same in both languages and the same as the defs: 24 = 24, 67 = 67, 43 = 43, 60 = 60, 36 = 36, 66 = 66 (296 / 296).** No duplicate, orphan or undefined marker; no id in two chunks. Every def carries `**La.**` and `**En.**`. The two `tr-` notes stand in the English only, one marker and one def each (`tr-headings` on "Chapter I.", `tr-corrigenda-p185` at "judged", Cap. XXI).
- **¶ numerals, Latin = English:** Prologus unnumbered · I 1–2 · II 1–4 (c1-2) · III 1–6 · IV 1–5 (c3-4) · V 1–7 · VI 1–3 (c5-6) · VII 1–3 · VIII–X 1–2 · XI 1–3 · XII 1–2 · XIII 1 (c7-13) · XIV 1 · XV 1–4 · XVI 1 · XVII 1 (c14-17) · XVIII 1–2 · XIX 1–2 · XX 1 · XXI 1 · XXII 1–2 · XXIII 1–2 · XXIV 1–4 (c18-24). No `paragraphs:` field anywhere, correctly (ruling 299; every body chunk has two or more runs).
- **Paragraph blocks Latin = English** (8 · 12 · 11 · 16 · 8 · 15 = 70 / 70). **Headings Latin = English** (6 · 2 · 2 · 7 · 4 · 7 = 28 / 28): the display stack (3), `Prologus` (anchored, n. 1), 24 `Capitulum N. *subtitle*` → "Chapter N. *subtitle*". Anchored subtitles: I, II, III, IV, V, VI, VII–XIII, XIV, XV, XVIII, XXIV; unanchored: XVI, XVII, XIX–XXIII (each builder read them so on the plate).
- **Page comments identical in both languages and equal to `printed_pages:`** in every chunk.

### Per-page note runs (built files): every run contiguous

c1-2: 159 1–7 · 160 1–8 · 161 1–9 · c3-4: **162 1–7** · 163 1–11 · 164 1–12 · 165 1–10 · 166 1–12 · 167 1–11 · **168 1–4** · c5-6: **168 5–7** · 169 1–10 · 170 1–14 · 171 1–10 · **172 1–6** · c7-13: **172 7–9** · 173 1–7 · 174 1–9 · 175 1–9 · 176 1–7 · 177 1–11 · 178 1–8 · **179 1–6** · c14-17: **179 7–8** · 180 1–11 · 181 1–11 · 182 1–10 · **183 1–2** · c18-24: **183 3–9** · 184 1–10 · 185 1–9 · 186 1–12 · 187 1–11 · 188 1–11 · **189 1–6**.

### The seams, re-derived from the built files

| seam | outgoing / incoming | finding |
|---|---|---|
| **p. 161 / 162** (Cap. II → III; c1-2 → c3-4) | leaf edge; p. 161 n. 9's seven-line tail heads p. 162's left register | ✓ the tail is in c1-2's n. 9 (both languages), ledgered `p.161 n.9:page`; c3-4 opens p. 162 at n. 1 below it and does not count it (162 = 7) |
| **p. 168** (IV → V; c3-4 → c5-6) | c3-4 nn. 1–4 / c5-6 nn. 5–7 (n. 5 the subtitle) | ✓ **4 / 3**; n. 7 is c5-6's own and runs onto p. 169 (`p.168 n.7:page`, c5-6's ledger line) |
| **p. 172** (VI → VII; c5-6 → c7-13) | c5-6 nn. 1–6 / c7-13 nn. 7–9 (n. 7 the subtitle) | ✓ **6 / 3** |
| **p. 179** (XIII → XIV; c7-13 → c14-17) | c7-13 nn. 1–6 (+ p. 178 n. 8's tail at the head) / c14-17 nn. 7–8 | ✓ **6 / 2**; the p. 178 n. 8 tail is c7-13's (`p.178 n.8:page`) |
| **p. 183** (XVII → XVIII; c14-17 → c18-24) | c14-17 nn. 1–2 / c18-24 nn. 3–9 (n. 3 the subtitle) | ✓ **2 / 7**; no runover on the leaf |
| **p. 189** (body → Additamenta) | first register: p. 188 n. 11's tail + nn. 1–6, all c18-24's / second register *Notae ad additamenta* nn. 1–8 | ✓ the body register is wholly c18-24's; `KNOWN_TOTALS_VOL8[189] = 6`, and `"189a": 8` is owed by `bon-vit-add1-3` (Go 2), the ruling-26 / p. 86 / p. 95 form. The genuine end (Cap. XXIV ¶ 4 *… Amen⁶.*) stands above the full-measure `ADDITAMENTUM I¹` |
| inside chunks (159, 160, 165, 171, 173–176, 180, 182, 184–187) | as each builder recorded | ✓ |

## PASS 2 — register census across all six chunks: **COUNTED, NOT SAMPLED** (items 306–316)

Method: a session script (not committed) counted each row over the Latin body plus each def's **La.** against the English body plus each **En.**, line-end hyphens joined; mismatches were then located segment by segment (between markers) and read. Figures are body + apparatus, c1-2 · c3-4 · c5-6 · c7-13 · c14-17 · c18-24.

| row | Latin | English | finding |
|---|---|---|---|
| *praecisio / praecidere* → prune (r. 300) | 19 · 0 · 0 · 0 · 0 · 0 | prun- 18 | conform; the per-segment differences are marker-split offsets inside c1-2 Cap. II (the English places a clause on the other side of a marker), and the one short is a *praeci-* form the English renders by the noun already standing (read) |
| *circumfossio / circumfodere* → dig about (r. 300) | 0 · 14 · … | dig/dug/digging about 14 (segment-read) | conform; *perfodere* "dig through", *pungere* "pierce" kept apart |
| *ligatura / vinculum* → binding / bond | c3-4 | conform (the seven bonds) |
| *cithara / chorda* → harp / string | 39 (c7-13) | 36 | conform: the three extra Latin are *citharizans* "harping" (×2) and a variant lemma quoted in italics (p. 172 n. 8, read) |
| *effusio sanguinis* → shedding of blood | 0 · 1 · 0 · 2 · 6 · 25 | 0 · 1 · 0 · 2 · 6 · 26 | conform: paragraph by paragraph equal (the chapter titles' capital "Shedding" counted); the one extra English is Cap. XIX ¶ 2 *effusio generalis* … "shedding his blood" |
| rose / lily / violet / saffron; *flos* flower | c14-17 | conform |
| *vulnus / vulnerare* → wound (r. 270) | 4 · 57 · 5 · 3 · 0 · 5 = 74 | 74 | conform at every site |
| *plaga* → stripe (r. 270) | 1 (c18-24 p. 186 n. 10) | "Stripes" (the feast name) | **item 313** |
| *passio* lowercase "passion" (r. 270) | 83 | 80 lowercase + "Passion" in titles only | conform: the capitals are the work's title, two chapter titles in title case, and Leo's *Sermon 6 on the Passion* (a title) |
| ***dolor / doleo / condoleo*** → sorrow | 15 · 8 · 8 · 16 · 0 · 5 = 52 | sorrow- 63 (+ *tristis / contristari* "sorrowful / grieve") | **item 307**; no *dol-* site takes "grief" or "pain"; c3-4's "pains" is *poenas* |
| ***statua*** → post · ***columna*** → pillar | 4 (c3-4) · 3 (c3-4) | post 4 (+ unrelated "post" elsewhere) · pillar 3 | **item 308** |
| *dilectio* → dilection (r. 27) | 0 · 4 · 0 · 3 · 0 · 0 | 7 | conform, incl. Cant. 8:6 (item 309) |
| *sponsa* → bride · *sponsus* → Bridegroom (r. 63) | 30 · 32 | bride(s) 30 · Bridegroom 34 (two English pronoun expansions) | conform, incl. Cant. 4:9 (item 309) |
| ***species*** fairness / species · *decor* comeliness · *speciosus* comely · *formosus* beauteous | species 7 · decor 15 · specios- 9 · formos- 8 | fairness 4 + species 2 + *in specie* "in particular" 1 · comeliness 17 · comely 22 (*speciosissime*, superlatives) · beauteous 2 / beautiful 3 (Cant. 1:4, 2:10 and its variant) / *formose* "beautifully" 1 | conform to the builders' rows; **item 310** |
| ***traditor*** → betrayer · ***proditor*** → traitor | 5 (c5-6 4, c7-13 1) · 1 | betrayer 4 + one noun turned to the verb · traitor 1 | **item 311** |
| ***dilector / amator*** → lover | 1 · 6 (c14-17) | lover 7 | conform (item 311) |
| *suavis* | 0 · 0 · 0 · 6 · 0 · 2 | "suave" 1 (Cap. IX ¶ 1, ruling 302); lone sites "sweet" | conform; **items 312, 317** |
| *lux* → light · *lumen* (r. 86 / 303) | 5 · 2 | light 9 · lumen 0 | conform: the two *lumen* are Ps. 103:2 *amictus lumine* (c5-6, ruling 303, Douay "light") and Jas. 1:17 *Pater luminum* "Father of lights" (c18-24), each a verse quoted as a verse with nothing leaning (ruling 86's test passes); no `tr-lumen` is owed (no "lumen" stands in the English) |
| *vacare* | 0 · 1 · 0 · 0 · 0 · 2 | "be still and see" (Ps. 45:11) · "Nor is … without mystery" · "free for him alone" | renderings conform to the PE ruling; **no `tr-vacare`: item 318** |
| *excessus* (r. 301) | 0 | — | not reached in the body (both sites are the Additamenta's) |
| *pietas* piety (r. 10) · *mens* mind · *intellectus* understanding · *caritas* charity | | | conform |

**Builder-carried choices, read at each site:** *Verbum bonum et suave* (p. 174 n. 7, ed. 1 / A B's variant of Cap. IX ¶ 1) → "a good word and a sweet" (lone *suavis*, ruling 34) beside the body's "a sweet word and a suave" (ruling 302); Cap. XXIII ¶ 2 *O suavissime* "O most sweet" (lone; *dulcissimo* two sentences on, not the same sentence). Three Douay readings adjusted to the printed Latin (c18-24): Cant. 6:12 *Sunamitis*, Ps. 68:8 *confusio*, Ps. 63:7 *cor altum* "a high heart". c5-6 Cap. V ¶ 6 *O quanti traditores tui! Tradidit te Pater caelestis …* → "O how many have delivered thee up! The heavenly Father delivered thee up …" (the noun turned into the verb because the Father heads the list; disclosed in c5-6's Notes).

**Rulings 289, 294–299, 301–304 as applied:** manifest and spans as ruled (289); slug, prefix, book 31, title, initial, `countLabel` (294); no attribution label on the body (295); Prologus folded, unnumbered (296); headings + one `tr-headings` (297); note-borne interpolations in full, unlabelled, named in Notes (298: c1-2 2 long + shorter, c3-4 6 + 4, c5-6 5 + 3, c7-13 8 + several, c14-17 5, c18-24 8); ¶ numbers as printed, no `paragraphs:` (299); *excessus* not reached (301); Cap. IX ¶ 1 "a sweet word and a suave" (302); Ps. 103:2 Douay "light" (303); Corrigenda p. 185 *iudicarent* applied with `tr-corrigenda-p185` (304). All as ruled.

**The `tr-` notes (item 316).** `tr-headings` (c1-2, on "Chapter I.") states ruling 297 exactly: the inscriptions are transmitted unevenly and printed by the editors without claiming them for the author; it quotes p. 160 n. 6, p. 172 n. 7 and **p. 187 n. 9 as the plate gives it** (A C D E and the editions omit Cap. XXIV's rubric, F has a different one in its place; item 321 corrects the scouting's "only in F"). It stands once and no other chunk repeats it. `tr-corrigenda-p185` (c18-24) is the `bon-regim` `tr-corrigenda-p128` form: printed *indicarent*, the Corrigenda line quoted, the Latin carries *iudicarent*. **No `tr-suavitas` and no `tr-vacare` exist** (items 317, 318); no `tr-lumen` is owed (above).

## PASS 3 — plate re-reads: **THE FOUR POINTER / DIGIT SLIPS CONFIRMED**

Read on `raw/vision/vol8/p-NNN.png` (300 dpi), located through the PDF text layer's word boxes (`pdftotext -bbox`, PDF page = printed + 132, scale 2130 / 511), cropped at 1.25–1.5× in the session scratchpad. No full leaf was sent.

| site | plate | chunk |
|---|---|---|
| p. 163 n. 5 | ***Mortui enim estis,* ait [Apo]stolus [Col. 3, 7.]** ✓ (the words are Col. 3:3) | as printed, "Col. 3:7, so printed; the words are Col. 3:3" ✓ → item 319 |
| p. 166 n. 5 | **⁵ Cfr. Matth. 27, 25; Marc. 15, 15. et Ioan. 19, 1** ✓ (the scourging is v. 26) | as printed ✓ → item 319 |
| p. 167 n. 3 | **³ Psalm. 18, 6. — Sequuntur Ps. 18, 6. et [Matth. 27, 28]** ✓ (the anchor's words are Ps. 44:3; the second *18, 6* is the right locus for what follows) | as printed ✓ → item 319 |
| p. 186 n. 2 | **Cfr. supra Opusc. VII. de Perfectione** ✓ (it is Opusc. VI) | as printed ✓ → item 320 |

The other printed sites (p. 168 n. 7 *signifificare*; p. 178 n. 8's tail *donec. ipso*; p. 183 n. 1 *codd* without point; p. 170 n. 7 *Eph. 5, 2* for a Gal. 2:20 wording; p. 176 n. 7 *Ioan. 19, 29* for a Mark-like wording; p. 180 n. 10 Gregory of Tours *in pedibus*; p. 182 n. 9 *Iudith 11, 6*; the type debris omitted at p. 182 *gratuita·* and p. 180 n. 2 *-et*) were each read by their builder at 1.5–3× and are recorded in the chunk Notes; the gate did not re-crop them (none changes a digit the ledger binds).

## PASS 4 — ledger: the three-step ledger (ruling 282), **BYTE-IDENTICAL**

| | result |
|---|---|
| ledger | **51,997 records**, of which **402 are this work's** (c1-2 47 · c3-4 106 · c5-6 77 · c7-13 70 · c14-17 34 · c18-24 68): scripture 381 (380 verse, 1 chapter: p. 173 n. 3 *Ps. 145*, Jerome's Hebrew numbering), crossref 16 (15 `chunk`, 1 the body *ibidem*), authority 5 (excluded). Re-run output **byte-identical** to the committed `index/citations.tsv` |
| `build-authorities.py` | **89 authors / 444 works / 20,888 citations**, 52 rows this work's; `index/authorities.tsv` **byte-identical**; **no `bernard` row from any *inter opera Bernardi*** (p. 159 n. 1, p. 163 n. 7, p. 188 n. 6), the scouting's trap holding |
| `build-index-json.py` | crossref **1,974 chunks cited / 11,823 backlinks**; authorities 89 / 444 / 20,888; goto 2,503 chunks. `git status` clean after the run |
| QA flags | **219**, none this work's except the anaphora line `bon-vit-c18-24 latin_body ibid` (the body adverb *ibidem*, Cap. XXIV ¶ 3; item 326) |
| printed slips (r. 57 C2) | 25 annotated, 0 stale; anaphora unresolved 487; coordinate ibid. 541 / 429 / 112 |

**Crossrefs read (15 `chunk` rows):** p. 163 n. 7 and p. 186 n. 10 *supra pag. 159, nota 1* → `bon-vit-c1-2` `fn-p159-1` · p. 170 n. 10 *infra pag. 176, nota 7* → `bon-vit-c7-13` `fn-p176-7` · p. 177 n. 1 *supra pag. 170, nota 4* → `bon-vit-c5-6` `fn-p170-4` · p. 188 n. 7 *supra pag. 167, nota 8* → `bon-vit-c3-4` `fn-p167-8` · p. 183 n. 4 *supra pag. 92, nota 7* → `bon-fest-c1` `fn-p92-7` · p. 188 n. 11 *supra pag. 123, nota 3* → `bon-pvs-c5-6` `fn-p123-3` · p. 167 n. 8 → `bon-praep` `fn-p104-2` · p. 168 n. 2 → `bon-pvs-c1-2` `fn-p111-4` · p. 163 n. 10 → `bon-sap-c5`, `bon-luc-c9-v1-9` · p. 165 n. 6 → `bon-luc-c11-v27-32` · p. 177 n. 6, p. 183 n. 2 → `bon-luc-c22-v39-46` · p. 188 n. 3 → `bon-brev-p2-c11`. **All right.** The *supra Opusc. N* pointers (incl. p. 186 n. 2's *VII*) make no record, as at the earlier Opuscula.

**Inbound to this work: exactly one record, and it is false** (item 322):

```
bon-pvs-c5-6  apparatus:p123-6  crossref page  "pag. 172"  → bon-vit-c5-6+bon-vit-c7-13  page-multi
```

p. 123 n. 6 reads *Fr. Mone, Hymni latini medii aevi, **p. I. pag. 172**, inter hymnos Bernardo tributos …*: Mone's part I, page 172. **Cause:** `scan_page` (`tools/build-citations.py`) takes a bare `pag. N` with no `tom.`, no `supra / infra`, no `ibid.` as a page of the CITING volume. Before the *Vitis* was built the record already existed, filed `tom8:p172` `forward` (measured at `c2a6c6b~1`); the build of p. 172 (shared by c5-6 and c7-13) turned a harmless forward into a false `page-multi` bind and an inbound backlink on two *Vitis* pages. **The shape `p. <roman>. pag. N` occurs at exactly one site in the corpus** (this one; the other two hits are Notes quoting it). **Tested fix** (scratch copy of the tool, `--out` / `--qa` to the scratchpad): in `scan_page`, before the T9 branch,

```python
if tom is None and not d["rel"] and not d["ibid"] and re.search(
        r"\bp\.\s*[IVX]+\.,?\s*$", text[max(0, m.start() - 12): m.start()]):
    # `Mone, Hymni latini …, p. I. pag. 172` — the page of an outside book's part (Gate A, item 322)
    continue
```

**Before/after:** `diff` of the two ledgers = **exactly one line removed** (the record above); 51,997 → 51,996; every other record byte-identical; QA 219, slips 25, the QA report's only change its record count. Inbound to `bon-vit-*` after: zero.

**J-34 inbound sites (the long recension cited "inter opera Bernardi"):** `bon-sent-III-d3-p1-a2-q3`, `bon-sent-IV-d9-a1-q2` / `q3`, `bon-luc-c22-v39-46`, `bon-luc-c23-v32-43` make **no** `vitis` record and **no** `bernard` row (measured). Nothing is mis-bound; nothing binds.

---

## THE DOCKET: items 306–330 (each answerable in one word; ⭐ = recommendation)

### A. Register and translation (306–318)

**306. Ruling 300's provisional rows, as exercised in the body** (Pass 2: *vitis* vine / *vitis mystica* the mystical vine / *vinea* vineyard / *palmes* branch; *praecisio / praecidere* pruning / prune (kept apart from *amputare* cut away, *concidere* cut back, *abscindere* cut off); *circumfossio / circumfodere* digging about / dig about (*perfodere* dig through); *ligatura / ligare / vinculum* binding / bind / bond, "the seven bonds"; *plantare* plant / *cultura* tending; *cithara / chorda* harp / string; *effusio sanguinis* shedding of blood, "the first … seventh shedding"; rose / lily / violet / saffron; *corona spinea / clavi*; the 24 chapter titles as built). Every row conforms at every site in all six chunks. ⭐ **Ratify as the Opusc. X body rows, binding the later Classis I works** (the ruling-89 / 116 / 145 / 171 / 200 / 233 / 270 form), with items 307–315 folded in as ruled. The Additamenta-only rows (*aureola*, *trabea*, *lychnus*, *botrus / granum*, *virgines Christi*, the abuses of Add. V, the *Explicit*) stay provisional for **Gate B**.

**307. *dolor / doleo / condoleo* → "sorrow"** at every site (52 Latin, all six chunks except c14-17): Lam. 1:12 *si est dolor sicut dolor meus* and Isa. 53:4 *dolores nostros* (Douay "sorrow(s)") set the word in Cap. II, and the body keeps it; *Doleo super te* (II Kings 1:26) "I sorrow for thee" (Douay "I grieve"), *condolete mihi* "sorrow with me", Job's *dolens* "sorrowing", *condoleat*; at c18-24 three new sites, two of them bodily pain in English idiom ("more sorrow than the hands"). Not tabled at the scouting (its prose said "grief"). *For:* one Latin root, one English root across a passion meditation whose sorrow is the Virgin's and Christ's at once; the Douay supplies the word. *Against:* bodily pain reads oddly as "sorrow" at two c18-24 sites. ⭐ **Ratify "sorrow" for the *dol-* family, every site**, with *tristitia / contristari* "sadness / grieve" kept apart.

**308. *statua* → "post" / *columna* → "pillar"** (c3-4 Cap. IV, the bond of the scourging: *ad statuam* the scourging-post, *ad columnam* the editions' reading in p. 166 n. 5). Two Latin words, two English words; "post" is the instrument, "pillar" the received *columna flagellationis*. ⭐ **Ratify.**

**309. *dilectio* "dilection" inside Cant. 8:6 and *sponsa* "bride" inside Cant. 4:9** (c3-4; Douay "love", "spouse"). Ruling 86's test: the verses are quoted as verses, but the body leans on both words (Cap. III's argument is the Bridegroom's wound of *dilectio*; *sponsa* runs through the chapter, 22 sites), so the exemption fails and the rows hold (rulings 27, 63). ⭐ **Ratify both.**

**310. *species / decor / speciosus / formosus / pulcritudo*.** Built: *species* "fairness" where it means beauty (c5-6, Isa. 53:2 *non erat ei species neque decor* "no fairness … nor comeliness"; *decor speciei* "comeliness of fairness") and "species" where it means kind (c14-17 Cap. XIV ¶ 1, set against *genus*); *decor* "comeliness", *speciosus* "comely" (Ps. 44:3, Opusc. III rows); *formosus* "beauteous" in body prose (*cum formoso Iesu* "with the beauteous Jesus", *formositas* "beauteousness") and the Douay "beautiful" inside quoted Cant. 1:4 *Nigra sum, sed formosa* and Cant. 2:10 / 6:8 (c3-4's note); *pulcritudo* "beauty" (no body site; c3-4 *pulcritudine speciosissime* "most comely in beauty"). Five Latin words, five English roots; the one Douay concession is *formosa* inside the Canticle, where nothing leans on the word against *speciosus*. ⭐ **Ratify all as built** (the *formosa* Canticle sites pass ruling 86's test).

**311. *traditor* "betrayer" / *proditor* "traitor"; *dilector / amator* "lover".** Two Latin agent nouns, two English (c5-6 ×4, c7-13 *proditor* ×1). One disclosed turn: c5-6 Cap. V ¶ 6 *O quanti traditores tui! Tradidit te Pater caelestis …* → "O how many have delivered thee up! The heavenly Father delivered thee up …", because the list that follows begins with the Father and "betrayer" would name him so; the next sentences keep "betrayer" for Judas and the Jews. *dilector* (1) and *amator* (6) share "lover" (c14-17); no sentence sets them against each other. ⭐ **Ratify all as built**, the ¶ 6 turn included.

**312. *suavis*.** p. 174 n. 7, ed. 1 / A B *Verbum bonum et suave* → "a good word and a sweet" (lone *suavis*: no *dulcis* in that sentence; ruling 34), beside the body's Cap. IX ¶ 1 *Dulce verbum et suave* → "a sweet word and a suave" (ruling 302); Cap. XXIII ¶ 2 *O suavissime* "O most sweet" (lone). ⭐ **Ratify as built** (the two renderings of one *suave* side by side are what rulings 34 and 58 produce; item 317 discloses them).

**313. *plaga* "stripe" in a feast name: p. 186 n. 10 *in festo Ss. quinque plagarum* → "the Five Holy Stripes".** Ruling 270 set *plaga* "stripe" / *vulnus* "wound" to keep two words apart in prose. Here the word is the received name of a Breviary feast (the Five Wounds), in a note, and nothing in the note leans on *plaga* against *vulnus*; the English name a reader would recognise is "the Five Wounds". *Options:* (a) **a received-name exception**: "on the feast of the Five Holy Wounds (*quinque plagarum*)", English only, the Latin kept in italics so the word is visible; the exception scoped to a feast's proper name (the ruling-233 "Common of Pontiffs" form: a liturgical title takes its received English); (b) keep "the Five Holy Stripes" as applied. ⭐ **(a)**: one English phrase in `bon-vit-c18-24` p. 186 n. 10; *plaga* "stripe" stands everywhere else.

**314. Three Douay readings adjusted to the printed Latin** (c18-24): Cant. 6:12 *Sunamitis* (the Douay's "Sulamitess" follows the Vulgate's *Sulamitis*; Quaracchi prints *Sunamitis*), Ps. 68:8 *confusio*, Ps. 63:7 *cor altum* "a high heart". The standing rule ("Douay adjusted to Quaracchi's actual Latin"). ⭐ **Ratify.**

**315. The governed rows, ratified corpus rules and rulings 289, 294–299, 301–304 as applied** (Pass 2 table and paragraph: vulnus 74 / 74, passio lowercase, lux / lumen with the two exempt verses, *pietas*, *caritas / dilectio*, *mens*; Ps. 103:2 Douay "light" (303); Cap. IX ¶ 1 (302); Corrigenda p. 185 (304)). ⭐ **Record as checked; no edit.**

**316. The two `tr-` notes** (`tr-headings` on c1-2's Chapter I, ruling 297, once only, quoting p. 187 n. 9 as the plate gives it; `tr-corrigenda-p185`, ruling 304, the `bon-regim` form). ⭐ **Ratify both as built.**

**317. ⚠ Mechanical defect: `bon-vit-c7-13` renders a same-sentence pair "suave" with no `tr-suavitas`.** Cap. IX ¶ 1 *Dulce verbum et suave* → "a sweet word and a suave" (ruling 302 / 58). Every other Vol VIII chunk that renders a pair "suave" carries a `tr-suavitas` naming its own sites (the convention ratified at ruling 173; ruling 243 applied it to `bon-alis-c5-6` on exactly this defect). *Options:* (a) **add `tr-suavitas` to `bon-vit-c7-13`** at "a suave" (English only, on the `bon-alis-c5-6` model): one pair, *Dulce … suave*; and say that p. 174 n. 7's variant *Verbum bonum et suave* takes "sweet" because *suave* stands there without *dulce*; (b) record the absence. ⭐ **(a).**

**318. ⚠ Mechanical defect: three *vacare* sites and no `tr-vacare`.** The scouting's governed row (adopted by ruling 300) is "contextual, `tr-vacare` (English only)"; the six other Vol VIII chunks with *vacare* carry one (`bon-sol-prol`, `-c2-n1-12`, `-c4-n20-27`, `bon-trip-c2`, `bon-pvs-c5-6`, `bon-alis-c5-6`). Here: `bon-vit-c3-4` Cap. IV ¶ 4 *vacate et videte* (Ps. 45:11 in body prose) → "be still and see"; `bon-vit-c18-24` Cap. XIX ¶ 2 *Nec vacat a mysterio* → "Nor is … without mystery" and Cap. XXIV ¶ 2 *soli ei … vacans* → "free for him alone". The renderings are right (the PE ruling: contextual, never "rest"). *Options:* (a) **add one `tr-vacare` to each chunk** (English only, on the `bon-alis-c5-6` model, each naming only its own sites: c3-4 at "be still", c18-24 at "free for him alone", naming XIX ¶ 2's idiom); (b) record the absence. ⭐ **(a).**

### B. Printed text and the scouting sheet (319–321)

**319. The three "(so printed)" register digits, all confirmed on the plate** (Pass 3): p. 163 n. 5 *Col. 3, 7* (3:3), p. 166 n. 5 *Matth. 27, 25* (v. 26), p. 167 n. 3 *Psalm. 18, 6* (44:3). Each binds silently to the printed verse today (A, no QA line, no slip annotation). *Options:* (a) **two `PRINTED_SLIPS` rows** in `tools/build-citations.py` (ruling 245's form): `("bon-vit-c3-4", "apparatus:p163-5", "p163-5", "Col 3:7", "Col 3:3", "ruling 319 — p. 163 n. 5 prints `Col. 3, 7`")` and `("bon-vit-c3-4", "apparatus:p166-5", "p166-5", "Matth 27:25", "Matth 27:26", "ruling 319 — p. 166 n. 5 prints `Matth. 27, 25`")`; ledger re-run: slips 25 → 27, `index/citations.tsv` byte-identical (the index never emends), the two listed in `citation-qa-report.md`'s printed-slips table. **p. 167 n. 3 cannot take a row today:** its note carries *two* `Ps 18:6` records (*Psalm. 18, 6* the slip, *Ps. 18, 6* the right locus for what follows), and `apply_printed_slips` matches on chunk / section / label / target and requires exactly one hit, so a row would report "matched 2 … stale". **Queue J-36:** extend the `PRINTED_SLIPS` key with an optional `raw_text` (`"Psalm. 18, 6"`), then add the third row (`Ps 18:6` → `Ps 44:3`); before/after byte comparison. (b) Leave all three unannotated. ⭐ **(a)**, with J-36.

**320. The other printed sites, recorded as built:** p. 168 n. 7 *signifificare* (Bonelli's reading, a doubled syllable); p. 170 n. 7 *Sequitur Eph. 5, 2* for the body's Gal. 2:20 wording (the editors' locus); p. 178 n. 8's tail *donec. ipso*; p. 183 n. 1 *codd* without point; p. 186 n. 2 *Opusc. VII.* for VI (confirmed, Pass 3; title and locus right); p. 176 n. 7 *Ioan. 19, 29* for a Mark-like wording (the interpolation's own citation); p. 180 n. 10 Gregory of Tours *in pedibus*; p. 182 n. 9 *Iudith 11, 6*; type debris omitted (p. 182 *gratuita·*, p. 180 n. 2 *-et*). None binds a wrong verse the index would carry except the Eph. 5:2 site, which is the editors' citation and not a slip. **p. 186 n. 2 makes no record today; J-watch folded into J-36's job:** whenever a resolver for *supra Opusc. N. <title>* lands, *Opusc. VII. de Perfectione vitae ad sorores* must bind by the title (→ `bon-pvs-c5-6`, c. 6 n. 5), never by the numeral (Opusc. VII = *De regimine animae*), with a printed-slip annotation. ⭐ **Record all as built.**

**321. Scouting-sheet corrections by bracket (the ruling 205 / 275 form), `manual-review/vitis-mystica-pilot-scouting.md`:**
- l. 147 "Page-crossing runovers (6, all in the body)" and l. 382 "Six page-crossing runovers in the body": add **"[8, measured at the build: also p. 168 n. 7 → 169 (`bon-vit-c5-6`) and p. 174 n. 9 → 175 (`bon-vit-c7-13`); corrected at Gate A, ruling 321]"**.
- l. 34–35 *from c. 17. n. 53.*: add **"[Bonelli's numbering, inside Add. IV (p. 192), not Quaracchi Cap. XVII, which prints nothing of the long text; Bonelli's own footnote p. 181 n. 7 puts the sheddings at *c. 17. seqq.*; ruling 321]"**.
- l. 118 "(Cap. XXIV's rubric only in F)": add **"[on the plate: codd. A C D E and the editions omit it, F has a different rubric in its place (*Concludit, sermonem convertens ad animas*); ruling 321]"**.
⭐ **(a) apply the three brackets**, nothing deleted from the sheet.

### C. Records, tools and code (322–327)

**322. ⚠ The Mone false bind** (Pass 4): `bon-pvs-c5-6` p. 123 n. 6 *Mone, … p. I. pag. 172* → `bon-vit-c5-6+bon-vit-c7-13` (`page-multi`), a false inbound backlink on two *Vitis* pages; before the build it was a false `tom8:p172` `forward`. Cause: a bare `pag. N` is read as the citing volume's page. *Options:* (a) **the tested one-condition barrier in `scan_page`** (Pass 4's code: a bare `pag. N` immediately preceded by `p. <roman>.` is an outside book's part and page, and makes no record), committed alone with the ledger re-run: measured **−1 record (51,997 → 51,996), every other record byte-identical, QA 219 and slips 25 unchanged**; `build-index-json.py` then drops the false backlink; one site in the corpus has the shape; (b) **queue as J-37** in the J-list job and leave the false bind live until then. ⭐ **(a)**: it is the smallest fix, measured, and the false backlink would otherwise ship at ruling 11's deploy.

**323. J-18 / J-33 test cases (ruling 305).** **J-18 live intra-chunk case: p. 164 n. 6 *Supra n. 2*** (c3-4, Cap. III ¶ 2 in the same run; once-per-chunk `#n-2` would collide with Cap. IV ¶ 2). **J-33** (*c. N. n. M*, Quaracchi numbering, → the group chunk): p. 168 n. 5 *c. 1. n. 2* → c1-2; p. 172 n. 3 *[c. 3.]* → c3-4; p. 178 n. 3 *c. 11. n. 1* → c7-13; p. 179 n. 8 *c. 1. n. 2*; p. 181 n. 10 *c. 3. n. 4*; p. 183 n. 1 *supra c. 5. n. 2* → c5-6; p. 183 n. 4 *supra c. 2. n. 1* → c1-2; p. 187 n. 8 *c. 3. n. 2. seqq.* → c3-4. All make no record today (measured). ⭐ **Record in the J-list job; nothing owed.**

**324. J-34 (watch), measured.** The long recension's numbering against Quaracchi's: *c. 2 n. 4* → p. 161 n. 9 (a NOTE in `bon-vit-c1-2`; tome III's `bon-sent-III-d3-p1-a2-q3` n. 15, a mutual pair); ***c. 36-41* → Capp. XVIII–XXIII, offset 18** (p. 183 n. 3's Bonelli title *De septem effusionibus sanguinis* is the wording the Luke citation quotes; p. 187 n. 8's *c. 42* continues it); and a **third** numbering, **Bonelli's own *c. 17. seqq.* at p. 181 n. 7** for the same sheddings, recorded, not resolved. The long text inserts all of Add. IV after Cap. XIV ¶ 1 (p. 180 n. 2 *a c. 16. n. 51 … usque ad c. 33. n. 121*). Inbound sites make **no record and no `bernard` row** (measured: tomes III, IV, VII). ⭐ **Record these as J-34's test cases; nothing owed.**

**325. J-35 (the intra-work `pag. N nota M` pointers), measured.** Five of the twelve stand in the body and **already bind at note level**: p. 163 n. 7 and p. 186 n. 10 → `fn-p159-1`; p. 170 n. 10 → `fn-p176-7`; p. 177 n. 1 → `fn-p170-4`; p. 188 n. 7 → `fn-p167-8` (plus the intra-volume p. 183 n. 4 → `bon-fest-c1` `fn-p92-7` and p. 188 n. 11 → `bon-pvs-c5-6` `fn-p123-3`). The body → Additamenta pointers (p. 169 n. 2, p. 171 n. 9, p. 175 n. 5, p. 179 n. 6, p. 180 n. 2, p. 187 n. 8, p. 189 n. 6) wait for Go 2's chunks; the reverse pointers (p. 189a n. 1 *Vide supra pag. 169, notam 2* …) are Gate B's to measure. ⭐ **Record; nothing owed at Gate A.**

**326. The body's *ibidem* as an `ibid` anaphor** (`bon-vit-c18-24 latin_body`, Cap. XXIV ¶ 3 *ibidem devotio invenitur*, a place adverb; anaphora unresolved 486 → 487; listed in the QA report beside `bon-trip-add4` and `bon-thren-prooem`, the same class). It binds nothing. ⭐ **Record; no change** (the class, if ever fixed, is a J-list job).

**327. Derived data and registry at Gate A.** The three-step ledger is byte-identical, so no derived-data commit is owed. `VOL8_WORKS` gets **no** `vitis-mystica` row at Gate A (the work closes at Gate B; `build-progress` warns, as expected). `KNOWN_TOTALS_VOL8["189a"] = 8` is owed by `bon-vit-add1-3`. ⭐ **Record.**

### D. Plates, close and Go 2 (328–330)

**328. Plates.** `raw/vision/vol8/` holds **94 files**. **pp. 160–188 = 29 files, 59 MB**, are the body's build plates; no Additamenta chunk reads them (Add. I–VI stand on pp. 189–229; the body → Additamenta pointers are verified from the built body chunks, and p. 189's two registers stay on p. 189), and they are gitignored and regenerable (`python3.11 tools/extract-pages.py --volume vol8 --pages N --dpi 300`). No `/tmp/colcrop/vol8-p16*…p18*` files exist; this gate's crops are in the session scratchpad. **Keep p. 159** (the work's first leaf: the p. 68 / 88 / 99 / 107 / 128 / 131 / 152 precedent), **pp. 189–230** (Go 2's plates; p. 189 is shared), pp. 68, 88, 99, 107, 128, 131, 152, the reference set (pp. 1, 2, 28, 231–233, 579–583, 678, 679, 758) and `plate-lignum-vitae.png`. ⭐ **Delete pp. 160–188 after Wilson rules** (65 files kept). The command is Wilson's to OK; list first, then delete by an explicit loop:
```
ls raw/vision/vol8/p-1{60..88}.png | wc -l   # expect 29
for n in {160..188}; do rm raw/vision/vol8/p-$n.png; done
```

**329. Gate A's close.** ⭐ **Close Gate A on the record once 306–328 are ruled and applied.** Text: item 313 (one English phrase, c18-24 p. 186 n. 10), item 317 (one `tr-suavitas`, c7-13), item 318 (one `tr-vacare` each in c3-4 and c18-24). Sheet: item 321 (three brackets). Tool data: item 319 (two `PRINTED_SLIPS` rows + ledger re-run), item 322 (one condition in `scan_page` + ledger re-run, `build-index-json.py`). Plates: item 328. Everything else records or ratifies as built, and J-36 (with item 320's watch) is queued with the J-18 / J-33 / J-34 / J-35 test cases. Estimated apply ≈ 0.15–0.2M. **No deploy:** ruling 11's boundary is **after Gate B's docket is applied** (the Opusc. X close). Push and deploy stay Wilson's separate OKs.

**330. ⛔ GO 2 (a hard stop: Wilson's own answer, not covered by "Approve all").** Build the Additamenta, **9 chunks** under rulings 290, 292, 293, 299 (`bon-vit-add1-3` · `add4-n50-63` · `add4-n64-79` · `add4-n80-92` · `add4-n93-107` · `add4-n108-120` · `add5` · `add6-n153-159` · `add6-n160-177`, divisions 7–15, pp. 189–229, **641 notes**, ≈ 45.7K words), then the work-close **Gate B** (the Additamenta's rows ratified, ruling 300's remainder, the three-step ledger, `VOL8_WORKS` `vitis-mystica` 159–229 `complete: true`, plates 189–228), then apply. One Opus agent per chunk, sequential. **The first chunk, `bon-vit-add1-3`, carries the `interpolatio` status-line rewording (ruling 292)**, witness-neutral, *"a later interpolation into the text, removed by the editors from the genuine work"*, which **also re-words Opusc. IV's line** (today `attribution-status.tsx` l. 36 and l. 75 name *codd. F G and the Vatican edition*, Opusc. IV's witnesses), the JSON-LD / Cite / export paths with it; and enters `KNOWN_TOTALS_VOL8["189a"] = 8`.
- **Re-priced from Phase 1's measured burn.** The six body chunks ran **0.33–0.40M each** (≈ 2.2M for 296 notes at ~10 notes / page, against the scouting's 2.2M: the per-chunk model held). The Additamenta chunks carry about the same words per chunk (≈ 5.1K vs 5.2K) but **≈ 1.45× the notes per chunk (71 vs 49) at ~16 notes / page**, though lighter per entry (short variants). Scaling the measured per-chunk cost by the note load: **chunks ≈ 0.42M each (0.37–0.48) → ≈ 3.8M (3.3–4.3M)**; **Gate B ≈ 0.5M** (0.45–0.6: 9 chunks, 641 notes, the ledger and `VOL8_WORKS` build); **apply B ≈ 0.25M** (0.2–0.3).
- **Go 2 ≈ 4.5M tokens (range 3.9–5.2M)**, against the scouting's 3.95M (3.4–4.6M); the rise is the note density, which the body did not test.
⭐ **go.**

---

## MECHANICAL FIXES MADE BY THIS GATE

None. Three mechanical defects were found and listed, not fixed (items 317, 318, 322). Nothing in any chunk, tool, site file or the scouting sheet was changed; the Mone fix was tested only in a scratch copy of the tool writing to the session scratchpad. The three-step ledger was re-run and its output is byte-identical.

## SUITE AT THE GATE (2026-12-01)

| check | result |
|---|---|
| marker pairing, ¶ sequences, display lines, per-page runs | clean (Pass 1): 296 = 296 in order (24 · 67 · 43 · 60 · 36 · 66), ¶ runs equal in both languages, 28 / 28 headings, 70 / 70 blocks; seams 161/162 leaf edge + page-runover tail, 4 / 3, 6 / 3, 6 / 2, 2 / 7, p. 189 body register 6 / Additamenta register 8 |
| `validate-chunk.py vol8/bon-vit-*.md` | 6 checked, 0 failed |
| `check-live-flags.py vol8` | none |
| `polish-style-scan.py --volume 8` | CLEAN (43 files) |
| `check-vol5-apparatus.py --volume vol8` | 43 chunks, 1,754 entries, all pass |
| `check-vol5-census.py` | vol8 43 / 43, 137 runovers (115 gutter / 22 page; 40 positive / 3 negative), rosters agree |
| `build-citations.py` → `build-authorities.py` → `build-index-json.py` | 51,997 records (byte-identical; 402 ours); QA 219; slips 25; authorities 89 / 444 / 20,888 (byte-identical; 52 ours); crossref 1,974 / 11,823 |
| `tsc --noEmit` | clean |

Nothing pushed; nothing deployed; no plate deleted; no `git stash`. Unpushed: 110 commits before this record.

## RULINGS APPLIED — CLOSED (2026-12-01)

Wilson approved docket 306–329 as recommended and answered Go 2 ("Approve all, opus go"); recorded as Vol VIII rulings 306–330 (`2e96675`). Applied:

- **Ruling 313 (a)** (`281448b`): `vol8/bon-vit-c18-24.md` p. 186 n. 10 **En.** "the feast of the Five Holy Stripes of Our Lord Jesus Christ" → "the feast of the Five Holy Wounds (*quinque plagarum*) of Our Lord Jesus Christ"; English only, the Latin untouched; a resolution line added to the chunk's Notes (the build-time line kept). Rendered in `site/out/vitis-mystica/c18-24.html`. *plaga* "stripe" stands everywhere else.
- **Ruling 317 (a)** (`281448b`): `tr-suavitas` added to `bon-vit-c7-13` at "A sweet word and a suave[^tr-suavitas]" (Cap. IX ¶ 1), English only, the `bon-alis-c5-6` model: one pair, *Dulce verbum et suave*, and p. 174 n. 7's *Verbum bonum et suave* "sweet" because *suave* stands there without *dulce*; def placed last in `## Apparatus`; Notes line updated.
- **Ruling 318 (a)** (`281448b`): one `tr-vacare` each, English only, the `bon-alis-c5-6` model, each naming only its own sites: `bon-vit-c3-4` at "*be still[^tr-vacare] and see*" (Cap. IV ¶ 4, Ps. 45:11); `bon-vit-c18-24` at "free for him alone[^tr-vacare]" (Cap. XXIV ¶ 2), naming Cap. XIX ¶ 2's *Nec vacat a mysterio* idiom too. Each def placed last in `## Apparatus` (c18-24's after `tr-corrigenda-p185`, matching the English marker order); Notes lines updated. Apparatus 296 numbered entries unchanged.
- **Ruling 319 (a)** (`b1671d1`): two `PRINTED_SLIPS` rows in `tools/build-citations.py` (ruling 245's form): `bon-vit-c3-4` `apparatus:p163-5` `Col 3:7` → `Col 3:3`; `apparatus:p166-5` `Matth 27:25` → `Matth 27:26`. Slips **25 → 27 annotated, 0 stale**; both listed in `manual-review/citation-qa-report.md`'s printed-slips table; the index never emends (both records still filed as printed). **J-36 queued** (ruling 319): the `raw_text` key, then p. 167 n. 3's row (`Ps 18:6` → `Ps 44:3`), with item 320's *supra Opusc. N. <title>* watch folded into its job.
- **Ruling 322 (a)** (`b1671d1`): the Mone barrier in `scan_page` (a bare `pag. N` immediately preceded by `p. <roman>.` makes no record), committed with the ledger re-run. **Ledger before/after (with 319's rows): `diff` = exactly one line removed** (`bon-pvs-c5-6 apparatus:p123-6 crossref page "pag. 172" → bon-vit-c5-6+bon-vit-c7-13 page-multi`); **51,997 → 51,996**, every other record byte-identical; QA 219 unchanged; the QA report's only other change its record count. `bon-vit-*` records 402 (unchanged); **inbound records to `bon-vit-*` from other chunks: 0**. `build-authorities.py`: `index/authorities.tsv` **byte-identical** (89 / 444 / 20,888). `build-index-json.py`: crossref **1,974 cited / 11,821 backlinks** (11,823 → 11,821: the false bind's two backlinks gone).
- **Ruling 321 (a)** (`f105ec2`): three brackets in `manual-review/vitis-mystica-pilot-scouting.md` (the ruling 205 / 275 form), nothing deleted: l. 147 and l. 382 "[8, measured at the build: also p. 168 n. 7 → 169 (`bon-vit-c5-6`) and p. 174 n. 9 → 175 (`bon-vit-c7-13`); corrected at Gate A, ruling 321]"; l. 34–35 *c. 17. n. 53.* "[Bonelli's numbering, inside Add. IV (p. 192), …; ruling 321]"; l. 118 "[on the plate: codd. A C D E and the editions omit it, F has a different rubric in its place (*Concludit, sermonem convertens ad animas*); ruling 321]".
- **Ruling 328:** `raw/vision/vol8/p-160.png` … `p-188.png` deleted by the explicit loop (listed first: 29; directory **94 → 65**). Kept: p. 159, pp. 189–230 (Go 2's), pp. 1, 2, 28, 68, 88, 99, 107, 128, 131, 152, 231–233, 579–583, 678, 679, 758, `plate-lignum-vitae.png`.
- **Rulings 323–327:** J-18 / J-33 / J-34 / J-35 test cases, the body *ibidem*, and the derived-data / registry position recorded in the rulings record (`vol8-pilot-setup.md`, where J-23–J-35 stand). No `VOL8_WORKS` row (the work closes at Gate B; `build-progress` warns, as expected). `KNOWN_TOTALS_VOL8["189a"] = 8` owed by `bon-vit-add1-3`.
- Rulings 306–312, 314–316, 320: record / ratify as built; no edit.
- **Ruling 330:** Go 2 approved (≈ 4.5M, range 3.9–5.2M; 9 Additamenta chunks + Gate B + apply; one Opus agent per chunk, sequential; `bon-vit-add1-3` first, carrying ruling 292's `interpolatio` rewording and `"189a": 8`). Not built here.

Suite after the edits: apparatus vol8 **43 chunks / 1,754 entries, all pass** · census vol8 **43 / 43**, 137 runovers (115 gutter / 22 page; 40 positive / 3 negative), rosters agree · style **CLEAN (43 files)** · `validate-chunk.py vol8/bon-vit-*.md` **6 / 6** · live flags **none** (43 chunks) · citations **51,996** (−1 exactly; 402 ours) / QA **219** / slips **27 annotated, 0 stale** · authorities **89 / 444 / 20,888** (byte-identical) · crossref **1,974 cited / 11,821 backlinks** · goto 2,503 · content **2,503 / 2,503 translated, 31 books** · `npm run build` passes (first run; `next build` **3,339** static pages; pagefind 2,503 pages; the expected `build-progress` warning for `vitis-mystica`) · `tsc` clean.

**Gate A is closed** (ruling 329). No deploy (ruling 11's boundary is after Gate B's docket is applied, the Opusc. X close). Push and deploy stay Wilson's separate OKs. **NEXT: Go 2, `bon-vit-add1-3`.**
