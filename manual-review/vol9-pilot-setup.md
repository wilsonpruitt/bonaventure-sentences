# Vol IX (Sermones): brief and rulings

**Building a day? Read Part 1 and nothing else.** Part 2 is reference; search it, do not read it. Do not open the repo `CLAUDE.md` (367 KB), `next-session-resume.md` or earlier volumes' setup files: everything needed is here. **Read every repo file with the shell (`sed -n`, `cat`), never with the Read tool, and write them through the shell too, not with the Write or Edit tool:** those tools inside the repo load `CLAUDE.md` by itself, about 90K tokens. Use Read only for the images in `/tmp/leaves/`. *Coordinator: put this line in the agent's prompt, and start agents outside the repo.*

# Part 1. The brief

## What you make

One Markdown file per sermon in `vol9/`: the full Latin of the Quaracchi edition (Tome IX, 1901), a complete literal English, and every footnote in both languages. Nothing is summarised or left out, schemata included. You are given a liturgical day, or part of one.

## Steps

Run from `/Users/wilsonpruitt/bonaventure-sentences`. Keep your own temporary files in a new subfolder of the scratchpad named for your day: other agents share it.

1. `python3.11 tools/vol9-day.py show <day-slug>` (`show` alone lists the slugs): ids, pages, sermons, corrigenda rows. Check the day's name against the heading on the page.
2. `python3.11 tools/fetch-leaves.py vol9 <first>-<last> --tiles`, then read the tiles `/tmp/leaves/vol9-pNNN-{L0,L1,R0,R1}.png`: L0, L1, R0, R1 is not always the reading order. A full-width day heading cuts the page: read left then right above it, then left then right below. Skip tiles wholly outside your sermons. Transcribe from the tiles; the text layer (`vol9-day.py text <pages>`) is optional help, and leaving it aside keeps it an independent check. Say in `transcription_status` which you did.
3. Enlarge only what is still doubtful: `fetch-leaves.py vol9 <page> --box x0,y0,x1,y1 --scale 3` (page pixels, 2243 x 3348). A tile is about 0.92 of page size.
4. Write a sermon's Latin, English and notes together, on the skeleton below. Save each sermon as it is finished.
5. Add the notes-per-page count, read from the image, to `KNOWN_TOTALS_VOL9` in `tools/check-vol5-apparatus.py`, and one line per file to `manual-review/vol9-runover-ledger.tsv` (id, tab, `-` or `p.31 n.12:gutter`; `page` if a note crosses to the next page; several joined by commas, no spaces). Other agents edit these two files: re-read and change them in one short command, touching only your own pages.
6. `python3.11 tools/vol9-day.py check vol9/<your files>`: expands the notes, compares the Latin, runs every audit and the site data build. Look up each Latin line it prints on the image, and glance down its list of unknown words for typos. If it says a page was not compared, that is a failure, not a pass. Fix and rerun.
7. Commit (small, local; never push, deploy, stash or reset). Commit your own files by path; leave `index/` and the full site build to the coordinator, unless told otherwise (order: `build-citations.py`, `build-index-json.py`, then the site). After your last check, not before, delete only your own pages from `raw/vision/vol9/` and `/tmp/leaves/`.

**Always the archive's page image, never the PDF:** the PDF's compression breaks letters and invents misprints.

## Sermones de sanctis

- Same skeleton with `work: "sermones-de-sanctis"`, ids `bon-ssanct-<day-slug>-s<N>` (as `show` prints them), breadcrumb `# Sermones de sanctis: ...`. Model file: `bon-ssanct-ioannes-baptista-s1.md` (Prothema and Collatio).
- These sermons are long: watch the 6,500-word limit for a sermon with its Collatio.
- Francis in his titles: *Seraphicus* seraphic, *stigmata* stigmata, *Pater noster Franciscus* "our Father Francis". Names of saints in their usual English form (Andrew, Nicholas, Stephen, Agnes, Matthias, Bartholomew).

## Sermones de beata Virgine, de diversis, Ars concionandi

- **On the Virgin:** `work: "sermones-de-beata-virgine"`, ids `bon-sbmv-<day-slug>-s<N>`, breadcrumb `# Sermones de B. Virgine Maria: ...`; a Collatio goes in its sermon's file.
- **De diversis:** `work: "sermones-de-diversis"`, ids `bon-sdiv-varii-s<N>`, breadcrumb `# Sermones de diversis: ...`. The two loose Prothemata on p. 731 are one file, `bon-sdiv-varii`, with `type: prothemata` and no `sermo:`, their printed headings kept as `###`.
- **Words settled for the Virgin:** *thalamus* bridal chamber · *mediatrix* mediatrix · *advocata* advocate · *obumbrare* overshadow · *fecundus, fecunditas* fruitful, fruitfulness · *integritas* integrity · *oblatio* offering · *stella maris* star of the sea · *Dei genitrix, Deipara* Mother of God · *beatissima Virgo* most blessed Virgin · *Domina* Lady · *ave, gratia plena* "hail, full of grace".
- **Doctrine is translated, never corrected or softened.** Where Bonaventure says the Virgin was sanctified after contracting original sin, the English says exactly that, without a note of ours.

- **Ars concionandi, pp. 8-21** (a treatise, not a sermon): `work: "ars-concionandi"`, `type: opusculum`, `attribution: "dubium"`, no `liturgical_day`, `sermo` or `thema_ref`; `paragraphs: "1-14"` as printed; `title_en: "The Art of Preaching: Part I, nn. 1-14"`, `title_la` likewise, no `title_is_incipit`; breadcrumb `# Ars concionandi: ...`. Files: `bon-ars-n<a>-<b>` (Pars II, one paragraph, is `bon-ars-n29`), `division:` 1 Prooemium with Pars prima, 2 Pars secunda, 3 Pars tertia, and `section: 1, 2 ...` for the order inside a division. Start at the title on p. 8, below the editors' codex list; stop at the Explicit. Paragraph numbers stay as printed (`1. Primum itaque ...`). Codex sigla here are the treatise's own (pp. 7-8; A London, Gray's Inn 12 · B Florence, National, class. VIII. D. 1412 · C Colmar 5 · D Fribourg, Cordeliers 21 · E Paris, BnF 16475 · F Florence, National 1780. B. 9 · G Paris, BnF 3640; `ed.` = Bonelli's edition from the Assisi codex; check these against pp. 7-8): explain them in one `tr-codex` note on each file's first heading.
- **Words for the Ars:** *thema* theme · *dividere, divisio* divide, division · *distinguere, distinctio* distinguish, distinction · *dilatare sermonem, dilatatio* enlarge a sermon, enlargement · *auctoritas* authority (a text quoted) · *clavis divisionis* key of the division · *membrum* member · *concordare* agree, *concordantia* concordance · *ratiocinari* reason · *clausula* clause. Grammar terms by their usual English names (oblique cases, participle, noun).

## Working beside other agents

- Two or three agents build neighbouring days in this repo at once. Touch only your own sermon files and your own lines in the shared files. Register a shared page's full note count only if it is not there yet.
- Commit by path. A shared file (page totals, ledger, `build-citations.py`) may carry a neighbour's uncommitted lines into your commit; that is harmless, so do not work around it. If git reports a lock, wait and retry; never delete the lock. No push, deploy, stash, reset, rebase, delegating or browser tools; do not write in `site/.vercel`; leave the rebuilt `index/` and report files uncommitted.
- If the site data build or note ownership fails on a neighbour's unfinished file, say so and rerun later. Old exits that are not yours: 11 style issues in other volumes.
- Fetch about 5 pages at a time; before the last check, refetch any page that has gone.
- Commit messages end with the two attribution lines in the coordinator's prompt.
- **Harsh passages about the Jews** (blame for Christ's death, blindness, rejection, the synagogue cast off) are translated literally, like everything else. Put the marker `[^tr-jews]` once a sermon, in the English, at the first of them, and copy the note's wording from `NOTE` in `tools/vol9-note-jews.py`. Neutral mentions ("king of the Jews") get none. List the sermons in your report.
- **Passages against women as harsh as the one on p. 459** (a string of insults, not every remark of its time) get `[^tr-women]` once a sermon in the same way; copy the wording from `bon-stemp-post-pentecosten-24-s6.md`.
- **A wrong verse number in the print stays in the text**; if the verse quoted is certain, add a row to `PRINTED_SLIPS` in `tools/build-citations.py`, which moves the index to the right one, and say so in Notes.
- Italics that run across a page mark are closed before it and reopened after it. Every rubric completed from a clipped edge is said so in Notes.
- A line of verse printed on its own is a blockquote (`>`). The later neighbour deletes a shared page.
- **Report briefly:** sermons, Latin words, notes; check results, failures and anything not run; live `[?]`; true errors the Latin check caught; new recurring words and questions for Wilson, each with a recommendation; faults in this brief; what is unverified. No samples.

## Skeleton

Leave the `#` comments out: a frontmatter line with one is not read.

```markdown
---
id: "bon-stemp-adventus-2-s1"
volume: 9
work: "sermones-de-tempore"
division: 2
liturgical_day: "Dominica II Adventus"      # Latin, exactly as `show` prints it
type: sermo
sermo: 1                                     # leave out if the day's one sermon is unnumbered; then the id has no -s
thema_ref: "Rom 15:4"                        # Scripture-index keys: Isai Eccli Apoc 1Reg Ioan Matth Phil 1Petr Osee Malach Ps ... (Malachi is `Malach`, whatever `show` prints); as the note prints it
prothema_ref: "Ioan 1:23"                    # only if the prothema has its own verse
title_la: "..."                              # opening words of the thema
title_en: "..."
title_is_incipit: true
parts: "prothema, collatio, schema"          # those present
place: "..."                                 # English; only what the headnote or a note says
audience: "..."
codex: "A (Milan, Ambrosiana), fol. 2 r"     # sigla below
form: schema                                 # every sermon from codex A (p. 29 n. 11 calls them outlines), or where the editors say so
printed_pages: [45, 46]
pdf_pages: [73, 74]                          # printed + 28
source: "S. Bonaventurae, Opera Omnia, Tomus IX (Quaracchi, 1901), pp. 45–46"
has_scholion: false
has_apparatus: true
transcription_status: "Vol IX targeted standard: text layer read once against the archive page images, N notes checked on the image (DATE)"
format_version: 1
---

# Sermones de tempore: Dominica II Adventus, Sermo I

---

## Latin
<!-- page 45 -->

### Sermo I[^p45-3].

> Sermo fratris Bonaventurae ...

*Thema verse,* ad Romanos decimo quinto[^p45-4].

Body ... broken at the page turn

<!-- page 46 -->

and going on.

---

## English
<!-- page 45 -->
(the same paragraphs, page marks and markers)

---

## Apparatus

p45-3 Ex eodem cod. fol. 5 r. || From the same codex, fol. 5 r.
p45-4 Vers. 4; sequitur Isai. 11, 10.
tr-codex || Translator's note: ...

---

## Notes

**Boundaries.** Where it opens and closes; which note numbers of a shared page are its own; any note that runs over.

**Marginal rubrics.** p. 45 `Divisio.` (Division) · `Pars I.` ...

**As printed.** Slips, supplied words, readings that will look wrong.
```

- **Notes are written short; the tool expands them.** A pure reference needs only its Latin; the English is made by rule. Anything else: `Latin || English`. The tool refuses a word it does not know (so far `Ex A fol. ...`, `Phil.`, `Ier.`, `Os.`, `Epist.`, `Bar.`, `Ose.`, `Ion.`, `Mal.`, `Iud.`, `Habac.`, `Esther`, `ac`, `Ruth`, `Osee`, `II. Cor.`): give those their English after `||`. Index keys for the apocryphal books: `3Esdr`, `4Esdr`.
- **Every note has its number and a marker at the printed place in both languages, written in the same edit.** Labels carry the page. `tr-` notes are ours, marked in the English only.
- `### Collatio.` ("Collation") and `### Schema praecedentis sermonis.` ("Outline of the preceding sermon") are headings because the edition prints them as headings. **The Prothema is not: its label is run into the paragraph and stays there** (`Prothema[^p179-3]. Quia sine ...`; `(Prothema). *Ego vox ...*`).
- If a file would pass about 6,500 Latin words, split it at the Collatio: ids `-a`, `-b`, with `section: 1`, `section: 2`.
- Keep the Notes section to a few lines.

## The Latin

- As printed: spelling, punctuation, italics (check where they start and stop), editors' brackets, dots and `(?)`.
- **Worn type.** Correct a letter without comment only when the archive image shows worn, faint or broken type, only one Latin word is possible, and no number, proper name, reference or negation is involved. **One exception: a worn digit of a Scripture reference is read without a flag when the verse quoted beside it settles it.** Anything else: `[?]` in the text and a line in Notes.
- **Slips.** A letter sharply printed but wrong stays; the English gives the intended word; Notes says "(so printed)".
- **An editors' note that corrects the text** ("lege *potenter*", "substituimus *humilitatis*"): the Latin stays as printed, the English follows the note, Notes records it.
- **Corrigenda rows** are applied, with a `tr-corrigenda-p<N>` note giving the printed reading (its marker stands in the English body, beside the note's own marker). Make sure the note belongs to your sermon.

## The English

- Literal, sentence by sentence, in the order of the Latin. British spelling. *Italics match the Latin's.*
- **Address:** `Carissimi` "Dearly beloved"; the hearer, `tu` or `vos`, "you"; God "thou". `Pro Deo!` "For God's sake!", `Propter Deum!` "For the love of God!", `Propter Dominum!` "For the Lord's sake!", `Per Deum!` "In God's name!". Where the preacher is plain and quick, be plain and quick: short clauses, common words.
- **Scripture:** Douay, adjusted to the Latin on the page. **Check tense, person and negation against the Latin, not the Douay**: preachers and codices quote freely. "Holy Spirit", never "Holy Ghost". Douay names (Isaias, Ezechiel, Ecclesiasticus, the Canticle, Machabees). `Psalmus` "the Psalm".
- **References are spoken:** `Isaiae secundo` "in the second chapter of Isaias", never "Isaias, the second chapter"; `primi Regum septimo` "in the seventh chapter of the first book of Kings"; `ad Hebraeos nono` "in the ninth chapter to the Hebrews"; `et de hoc Iob ...` "and of this, in the ... chapter of Job". The note marker stays straight after the reference.
- **Duty is said with "must":** `fugiendus est mundus` "we must flee the world", not "the world is to be fled"; `ascendendum est` "we must go up"; a named agent is the subject ("a man must do the same"). A rubric too: `Notandum` "Note".
- **The word the sermon hangs on keeps one English word** through every verse and division, even against the Douay: *signum* "sign", *fugere* "flee", *praeparare* "prepare".
- **Divisions:** keep the parallel syntax and order. Let English echo the Latin's rhyme when a literal word allows (*spectabile, mirabile, amabile* "to be beheld, to be wondered at, to be loved"), never at the cost of the sense.
- `ibi:` "where he says:" · `nota, quod` "note that" · `id est` "that is" · `scilicet` "namely" · `Item` "Again" in a sermon, "Likewise" in a headnote · `Rogemus etc.` "Let us ask etc."
- Headnotes: "Brother Bonaventure"; `Fratres` "the Friars"; `domus Praedicatorum` "the house of the Preachers".
- **Fixed words:** *lux* light, *lumen* lumen (in a quoted verse "light", unless the prose leans on the word; *Pater luminum* "Father of lights") · *caritas* charity, *dilectio* love · *pietas* piety · *honestas* decency · *munditia* cleanness (but *castitas mundissima* "purest chastity"), *pudicitia* purity, *castitas* chastity · *adventus* advent · *Religio* the religious life · *poenitentia* penance, *poenalis* painful · *potentia, potestas* power · *virtus* virtue · *utilitas* benefit · *insinuare* intimate · *gratuitus* gratuitous (of virtues), gracious (of acts) · *manuductio* guiding hand · *elegantissima* choicest · *dispositio* ordering (but "disposition" where it means preparing or being prepared) · *singulariter* as at no other time (of an event) · *claritas* brightness · *consortium* company · *magister* teacher (master, of a craft) · *altissima paupertas* highest poverty · *dos* dowry · *tentio* holding · *fruitio* fruition · *fomes* tinder · *benignitas* kindness · *speciosus* comely · *conversatio* manner of life · *transitus* passing · *suavitas* sweetness (but "delight" beside *dulcedo*). Rhymed *-bilis* strings keep the rhyme ("incomparable, infallible, laudable").
- **Standard notes.** `tr-lumen || Translator's note: this translation keeps *lux* as "light" and *lumen* as "lumen".` once in each sermon that has *lumen*. `tr-codex` on the sermon heading whenever a note says "the same codex" or cites bare sigla: copy the wording from `bon-stemp-adventus-1-s6.md` (codex A; leave out "for these Sundays" outside Advent) or `bon-stemp-post-epiphaniam-2-s1.md` (sigla).

- **Manuscript sigla** (*Tabula codicum*, pp. XXIII-XXIV, archive leaves 26-27; PLATE). Use the English names in `codex:` and in `tr-codex`. A Milan, Ambrosiana, A. 11 · B Paris, BnF 14595 · C Florence, Laurentian, Plut. XXXIV sin. 2 · D Brunswick (*Brunopolitanus*; the identification is mine), City 54 · E Erlangen, University 566 · F Bamberg, City A. V. 41 · G Todi 104 · H Todi 115 · I Hohenfurth (*Altovadensis*) 71 · K Todi 140 · L Muenster, Paulina 519 · M Todi 64 · N Berlin, theol. lat. 31 · O Zwickau I. XV. IV · P Todi 111 · Q Troyes 951 · S Paris, BnF 16499 · U Florence, National 1017 E. 6 · V Todi 161 · W Munich 7776 · X Munich 16029 · Y Munich 15744 · aa Florence, National 47. I. II. **R** is not in the table: the corrigenda change it to B at pp. 67-68; elsewhere keep R with a translator's note. Forty-two more are cited by library and number, without a siglum.

- **Recurring words** (accepted by Wilson with batches 1-3, 2026-12-22): *medium* middle · *dirigere* direct · *prope* near · *informator* model · *pius* (of a person) as *pietas* · *spiritualis intelligentia* spiritual understanding · *dignatio* condescension · *celsitudo* loftiness · *paranymphus* groomsman · *fulgor* radiance · *praeclaritas* surpassing brightness · *puritas* pureness · *existimare* account · *dispensator* dispenser · *germanitas* kinship · *furor* fury, *ira* wrath · *consternatus* dismayed · *salutare* salvation. *pudicitia* "chastity" where *puritas* stands beside it · *singulariter* "singularly" when no event is meant · *vincula* bonds · *exspectare* expect · *consolari* console · *reatus poenae* debt of punishment. *gaudium* joy, *laetitia* gladness, *tristitia* sadness · *commercium* exchange · *arcus* bow, *iris* rainbow · *sublimitas* loftiness · *temperies* temperateness · *amoenitas* pleasantness · *deiformis* God-formed · *viator* wayfarer, *comprehensor* one who has attained · *magister in Historia* the Master in the History. *copula* union · *importunitas* importunity · *praevenire* (a feast) meet beforehand · *mirabilia* wonders · *germen* bud · *ardor* burning heat, *calor* heat · *effectus* action beside *affectus* affection · *vilitas* lowliness · *virtus* "power" when it is the power of God, of Christ or of the cross (unless the sermon hangs on "virtue"), or where the quoted verse forces it. *influentia* inflowing · *iucunditas* joyfulness · *clementia* clemency · *elegantia* elegance · *venustas* loveliness · *sollicitudo* solicitude · *asperitas* hardship · *ruina* fall · *malignitas* malignity · *viror* verdure · *mane* in the morning · *vas castrorum* vessel of the armies. *inquirere* inquire after, *quaerere* seek · *parvulus* little one · *conversari* live, *habitare* dwell · *aedificatio* edifice · *aemulatio sancta* holy jealousy · *vilitas* "baseness" where it is a reproach. *excessus* transport · *dieta* day's journey · *aversio / conversio / reversio* turning away / conversion / return · *credulitas* belief · *radians* beaming, *fulgens* gleaming, *refulgentia* refulgence · *dolor* sorrow · *mansuetudo* meekness · *obsequium* service · *reatus* (alone) debt of guilt · *mundare* cleanse · *luxuria* lust · *foetor* stench · *tumor* swelling · *virtuositas* mightiness · *impotentia* powerlessness · *defectus* failing · *machina mundialis* fabric of the world · *charismata* charisms · *stola* robe · *zizania* cockle · *novitas* newness, *vetustas* oldness. *merces* reward · *remuneratio* remuneration · *operatio* working · *acerbitas* harshness, *amaritudo* bitterness · *supplicium* punishment · *deiectio* abasement, *vilificatio* debasement · *elatio* self-exaltation · *curialitas* courtesy · *tradere* deliver up · *malignus* malign · *irriguum* watering. *despectabilitas* contemptibleness · *iactantia* boasting, *ostentatio* display · *abiectio* abjection · *sanctimonia* holiness · *versutiae* wiles · *affluentia* abundance · *relinquere* leave · *probatica piscina* the pond Probatica. *assumere* take up · *status* state · *praelatio* prelacy · *candor* whiteness · *splendor* splendour · *proficientes* the proficient · *deformare* disfigure · *deordinare* disorder · *illapsus* entering in · *inclytus* renowned · *concupiscentia* concupiscence (the vice), "desire" beside charity. *despectio* despising · *maceratio* mortification · *diffidentia* distrust · *pusillanimitas* faintness of heart · *cumulatio, aggregatio* hoarding · *exhibitio* bestowing, *ostensio* showing · *illustrare* enlighten, *illuminare* illumine · *speculatio* beholding · *lascivia* wantonness · *pudor* shame · *sopor* slumber. *tradere* of Judas "betray" · *convivium* banquet, *conviva* guest, *coena* supper · *refectio* refreshment · *famulus* attendant, *servus* servant · *congruitas* fittingness · *tolerantia* endurance · *documentum* lesson · *colloquium* discourse · *nexus* tie, *vinculum* bond · *incendium* burning · *mitis* meek. *retributio* recompense · *bravium* prize · *exercitium* exercise · *compunctio* compunction · *opprobrium* reproach · *convicium* reviling · *ludibrium* mockery · *exinanitio* emptying · *carnalitas* carnality · *cupiditas* cupidity · *opulentia* wealth · *libido* lust · *unctio* anointing · *amplexus* embrace · *quies* repose, *requies* rest · *placare* appease · *pugil* champion · *recreatio* re-creation. *religiositas* religiousness · *contristari* be made sad · *temporaneus* temporary · *desolatio* desolation · *congratulatio* rejoicing · *moestitia* grief · *redundantia* overflowing · *diffusio* diffusion · *fastidium* distaste · *xenium* present. *speciositas* comeliness · *levitas* lightness · *sanitas* health · *subtilitas* subtlety · *agilitas* agility · *impassibilitas* impassibility · *poenalitas* painfulness · *privilegium* privilege · *praevaricatio* transgression · *florere* flower · *pudor* "modesty" of the Virgin. *praesidium* guard · *offensa / macula / sequela* offence / stain / consequence · *abdicatio* laying aside · *abnegatio* denial · *confoederatio* covenant · *discernere* discern · *acerbus* harsh · *praeclarus* illustrious · *fontaliter* fontally · *supermentaliter* supermentally · *sufferentia* long-suffering · *anima* "life" where the preacher means bodily life · *vestigium* footstep, but "vestige" for God's or the Trinity's mark in creatures (beside *imago*, *similitudo*). *ascendere* ascend · *fontalis* fontal · *vigorare* invigorate · *nitor* lustre · *hospitium* lodging · *paedagogus* tutor · *fictus* feigned · *rector* ruler. *signaculum* seal · *appropriata* appropriated attributes · *condilectus* co-beloved · *consistentia* steadfastness · *formositas* fairness · *baptismus fluminis / flaminis / sanguinis* of the river / of the breath / of blood · *exemplaritas* exemplarity · *instantia* insistence · *exspectare* "wait for" when God waits for the sinner. *largitas* bounty · *copiositas* copiousness · *satietas* fullness · *sempiternalitas* everlastingness · *diuturnitas* long continuance · *villa* farm · *fastus* haughtiness · *malevolentia* malevolence · *livor* spite · *recompensatio* recompense · *agere poenitentiam* do penance. *exuberantia* exuberance · *longanimitas* longanimity · *strenuitas* strenuousness · *decorare* beautify, *ornare* adorn · *effundere* pour out · *poena* punishment (of hell and tribulation) · *probare* prove, *examinare* try · *exstinguere* quench · *consolidare* make solid · *iracundia* anger · *beneplacitum* good pleasure. *compatientia* compassion · *moeror* mourning, *moestitia* grief · *iracundus* angry · *vituperatio* vituperation · *tepiditas* lukewarmness · *ignavia* sluggishness · *accidia* sloth · *complacentia* complacency · *pravitas* depravity · *sterilitas* barrenness. *citatio* summons · *incusatio* accusation · *villicatio* stewardship · *negotiatio* traffic · *spelunca* den · *cupidi* the covetous · *exsultatio* exultation · *sedulitas* assiduity · *fastigium* pinnacle · *culmen* summit · *decor* beauty · *praesidentia* presidency · *scelus* wickedness · *vinculum linguae* bond of the tongue. *aviditas* eagerness · *timiditas* timidity · *praeconium* proclamation · *gestus* bearing · *damnum* loss · *deificus* deifying · *voluptas* pleasure · *inhabitatio* indwelling · *languor* sickness · *perspicacia* clear-sightedness · *culpa* fault · *praeceptor* master · *honestus* "honourable" in the triad with *conferens* and *delectans*. *deiectio* of an enemy casting down · *apprehendere* take hold of · *dimittere* let go, forgive (sins and debts) · *desidia* idleness · *perfidia* perfidy · *conditio* making · *instaurare* restore · *sollicitus* solicitous. *liberum arbitrium* free choice (as in the whole edition) · *confidere* have confidence · *sapere* savour, where the sermon turns on taste · *propitiari* be propitiated · *caligo* gloom · *moestitudo* mournfulness · *gula* gluttony · *tolerantia, toleratio* endurance · *concupiscibilis / irascibilis / rationalis* the concupiscible / irascible / rational power. *Not yet ruled (batch 4):* *vivificans* life-giving · *pullulatio* sprouting · *notificare* make known · *pigritia* laziness, *accidia* sloth · *studium* zeal · *torpor* torpor · *spectacula* shows · *villa* town, where people walk about it. *fortitudo* "fortitude" for the virtue or the gift of the Spirit, otherwise "strength"; *fortis* strong · *idoneitas* fitness · *magnanimus* great-souled · *mirus, mirabilis* wondrous beside *mirabilia* wonders · *monstra* prodigies · *configuratio* conforming · *supernus* supernal · *contuitus* gaze · *interminabilitas* endlessness · *principatus* princedom · *vernans* spring bloom · *luctus* lamentation. *contubernium* fellowship · *familiaritas* familiarity · *limpiditas* limpidity · *gratiositas* graciousness · *clarificatus* glorified · *perfruitio* full fruition · *perennitas* perpetuity · *cohaerentia* cleaving · *pulcrificare* make beautiful · *pompositas* pomp · *plagae Christi* stripes, *vulnera* wounds. *eligere* choose, *electio* election · *virilitas* manliness · *magnanimitas* greatness of soul · *praeventus* (by grace) met beforehand · *irrigatio* watering. *impetratio* obtaining · *patrocinium* patronage · *motivum* motive · *praecursor* forerunner, *praenuntius* harbinger, *praeco* herald · *derelictio* leaving · *assistere* stand before · *fatuitas* folly · *aestus* burning heat · Antonius of Padua "Anthony", the desert father "Antony". *zelotypus* jealous · *ribaldus* ribald · *studium Parisiense* university · *sustinentia* endurance · *dualitas* duality · *commissum* trust · *unanimis* of one mind. *verecundus* shamefaced · *ubertas* plenty · *lenitas* gentleness · *solatium* comfort · *approbare* approve, *reprobare* reject · *informitas* unformedness · *parsimonia* sparingness. *signaculum* seal · *exspoliare* strip · *complacere* be well pleased · *confusio* confusion · *miseratio* pity · *assistentia* assistance · *arduitas* arduousness · *Frater* Friar, but "Brother" before a name. *existentia* existence · *obtemperantia* submission · *apparatus* array · *situs* position · *praesidere* preside · *pauperculus* poor little man · *vilis* vile · *frater minor* lesser brother, *Frater Minor* Friar Minor. *(batch 5)* *gloriosa Virgo* glorious Virgin · *Proles* Offspring · *amarum mare* bitter sea · *liberatrix* deliverer · *receptaculum* receptacle · *exemplar* exemplar · *triclinium* dining chamber · *ferculum* litter · *reclinatorium* couch · *propitiatorium* propitiatory · *sensualitas* sensuality · *pronitas* proneness · *purgare* purge, *purificare* purify, *colare* refine, *conflare* melt · *sanctitas* holiness, *sanctitudo* sanctity · *hostia* victim · *sagacitas* sagacity · *rectitudo* uprightness, *curvitas* crookedness · *hebetudo* dullness · *segnities* slackness · *consummare* consummate, where the sermon turns on it · *purgatrix, illuminatrix, perfectrix* kept in Latin with the `tr-purgatrix` note of `bon-sbmv-purificatio-s1.md`. *aemulari* (the Law) be jealous for · *exquirere* search out · *exsequi* carry out · *complementum* completion · *dispensatio* dispensation · *Dominator* Ruler · *praecipitium* headlong fall · *consolatrix* consoler · *expugnatrix* vanquisher · *exspoliatio* stripping · *septiformis* sevenfold · *simulatus* simulated · *mulier fortis* valiant woman · *sententia* meaning (of a text), *sensus* sense. *superinfluens, supereffluens* overflowing · *fontalitas* fontality · *cubiculum nuptiale* nuptial bedchamber · *solium* throne · *patibulum* gibbet · *comessatio* revelling · *arctitudo* strictness · *gratia gratis data* grace freely given · *gratia gratum faciens* the grace that makes pleasing. *decus* honour, *honorificentia* honouring · *largifluus* bounteous · *inthronizatio* enthronement · *interpellare* intercede · *affluentia* "affluence" only beside *abundantia* · *adorare* adore (of Solomon and his mother) · *praerogativa* prerogative · *candor* whiteness, *candidatio* whitening · *de congruo / de condigno* by fittingness / by condignity · *pura creatura* pure creature · *aurora* dawn, *diluculum* daybreak · *imputribilis* free from rottenness · *districtio disciplinae* strictness of discipline · *congruentia* suitableness · *mulier bona* good woman where the sermon argues from "woman", otherwise "good wife" · *aedificatio* "edification" where souls are built up. New words that recur: choose, use one English word, and report it.
- **`tr-lumen` when every *lumen* of the sermon is in a verse given as "light":** copy the wording from `bon-stemp-adventus-4-s6.md`.
- **"Idem sermo in forma magis diffusa"** under one number stays in that sermon's file under its own heading (`bon-stemp-adventus-4-s6.md`). So does a *Continuatio* (`-adventus-2-s6.md`). A note the corrigenda move to another sermon goes on that sermon's heading, with a pointer where it was printed (`-4-s3.md`).

## Known traps

- "Vers. N." in a note is read together with the chapter in the body, so `Isaiae secundo[^p31-10]: ` must keep the marker straight after the reference.
- A page number of an outside book (`P. Fidelis ... pag. 308`) is taken for a page of Tome IX: add a row to `CROSSREF_SLIPS` in `tools/build-citations.py`. So is a range (`pag. 308-310`). So are `III. Sent. pag. N` and `In tomo IV ... pag. N`. The row quotes the reference as `index/citations.tsv` has it (`tom. I. pag. 190`).
- An *ibid.* after a verse, or after a canon-law citation, can be read as the wrong book: look at your records in `index/citations.tsv` after the check; a wrong binding is undone with a row in `D1_SITES` in `tools/build-citations.py` (`unbind-all` when one *ibidem* or *loc. cit.* recurs in the same note or paragraph).
- The check prints the running head and the other sermons on a shared page as extra text. Ignore those.

# Part 2. Reference

## Rulings, in brief

**RULED (Wilson, 2026-12-22):** the targeted standard in place of standard A · (3) price the Vol VIII recheck; the coordinator does it, no Vol IX agent touches `vol8/` · (4) one file per sermon, the day is the unit of work · (5) four works: `sermones-de-tempore` *Sermons for the Seasons* (`bon-stemp-`, 53), `sermones-de-sanctis` *Sermons on the Saints* (`bon-ssanct-`, 54), both registered; `sermones-de-beata-virgine` *Sermons on the Blessed Virgin Mary* (`bon-sbmv-`, 55), `sermones-de-diversis` *Sermons on Various Occasions* (`bon-sdiv-`, 56), to be registered in `WORKS` and `WORK_FACTS` of `site/scripts/build-content.mjs` with their first sermon, copying the block of *de Sanctis* · (11) rubrics go in Notes with English · (13) *lumen* stays "lumen" · (14) the *Introductio* (pp. 3-7, the editors' essay) is left out; the *Ars concionandi* (pp. 8-21) comes last as a fifth work, `ars-concionandi`, `bon-ars-`, 57 · (15) schemata are translated in full.

**RULED (Wilson, 2026-12-22), after the chunk A register review; the six pilot files conform:**

- **(16) Gerundives of duty** become "we must ..." or the natural equivalent for the subject. Not touched: adjectives answering *spectabile, mirabile, amabile* ("to be beheld"), purpose (`ad fugiendum` "to flee"), and *debet* ("ought to").
- **(17) Scripture references in the running English** read "in the second chapter of Isaias". **Vol IX only:** this departs from Vol VI ruling 98, which stands for the other volumes. The notes keep the short form ("Vers. 3").
- **(18) Words:** *elegantissima* "choicest" · *dispositio* "ordering" · *castitas mundissima* "purest chastity" · *singulariter* "as at no other time". Each site is judged by its sense. Left as "disposition": s6 rubric `Tria ad dispositionem requisita` (preparing oneself) and Epiphany `nulla dispositione praecedente` (matter not prepared beforehand). *Singularis nobilitas* (s8) stays "singular".
- **(19) Scripture index:** when the body names only the book and its note opens with chapter and verse (`in Ecclesiastico[^3]` + `Cap. 21, 2.`; `Libr. I. c. 2, 28.`), `tools/build-citations.py` now makes the record (subclass `body-book-note`), in every volume. Only when the book's name stands immediately before the marker, with at most a speech verb between.

**Execution choices:** (6) day slugs, division numbers and names are fixed in `site/scripts/lib/sermon-days.json`; the build fails if id, division and `liturgical_day` disagree · (8) frontmatter as in the skeleton · (9) headnotes in the body as a `>` block, because notes hang on them · (10) page-qualified labels.

**Amended by chunks C and B (2026-12-22):**

| Ruling | Was | Now | Why |
|---|---|---|---|
| 4 | Prothema, Collatio, Schema each under its own heading | Only Collatio and Schema; the Prothema label stays run in | The edition prints it inside the paragraph, once with an anchor on it, once in brackets |
| 8 | `codex` one manuscript; `audience` from the headnote | Several sigla allowed; a note may supply place or audience, and the field says so | C has five witnesses and no headnote; B's audience is in p. 538 n. 7 |
| 10 | `tr-codex` explains "the same codex" | Also names bare sigla | C D E F mean nothing on a sermon's own page |
| 10 | Notes typed in full in both languages | Typed short and expanded by `expand-notes.py` | Most notes are formulas |
| 13 | "brothers" for *fratres*; nothing on `tu`, oaths or tense | Address, oaths and "check tense against the Latin" added | B is live preaching; in C the English had slipped to the Douay's perfect where the page has *credimus* |

## Source facts

- PDF page = printed + 28; archive leaf = printed + 27; one value throughout (373 text-layer folios; read on the image at pp. 30-34, 100, 179-182, 402, 538-543, 563, 699, 731).
- p. 29 n. 11 (PLATE): from Sermo III of Advent I on, the editors replace spurious sermons with "schemata of other sermons, for the most part, alas, too brief", from codex A, whose scribe shortened them.
- PDF damage: of Vol VIII's "worn, so printed" forms three were tested (`gloriosnm`, `intellectnm`, `nnctio`, `bon-sand`); the page prints all three soundly.
- **Corrigenda et addenda, p. 753 (archive leaf 780; PLATE, read once at 0.74x: enlarge a row's digits when you apply it).** Applied in the text or note, with a `tr-corrigenda-p<N>` note, as in Vol VIII. `vol9-day.py show <day>` prints the rows for a day.
  - p. 4 col. II l. 10, after *de Corpore Christi* add: *Immo testimonio 4 codicum nunc nobis constat, illos 53 sermones de Tempore, quos genuinos probavimus, ab ipso Bonaventura scriptos et collectos fuisse; cfr. Prolegomena, cap. I. n. 1. et cap. II. n. 1. Alii etiam pauci sermones in hoc tomo contenti ita bene compositi sunt, ut ab ipso auctore saltem correcti esse videantur.*
  - p. 8, before n. 4, text: *in eodem* → *in quarto* · p. 67 n. 12 l. 1: *Parisiensi R* → *Parisiensi B* · p. 68 n. 10 l. 2: *in R* → *in B* · p. 74 col. I l. 6: *viam Domino* → *viam Domini*
  - p. 77 n. 3 l. 2: *in R* → *in B fol. 178*; and the note belongs to Sermo III · p. 79 n. 3 l. 2: *U (n. VI. E. 1017.)* → *aa (47. I. II.)* · p. 85 n. 2: *Vers. 6.* → *Psalm. 20, 6.* · p. 85 n. 4: *Psalm. 20, 6.* → *Vers. 1.* · p. 88: *Pars I.* wrongly set against col. II
  - p. 93 n. 10 l. 3: *25595.* → *23595.* · p. 116 n. 12: read *Vers. 9.* · p. 138 n. 9, replace with: *Libr. I. Homil. in Evang. homil. 7. n. 4.* · p. 151 n. 4 l. 6: *n. 476.* → *n. 14761.*, and delete *Bonaventurae inscribitur in cod. Parisiensi 1650. fol. 226 r.* · p. 174 n. 4: delete *et Parisiensi R* etc.
  - p. 255 n. 2 l. 2: *pag. XXI.* → *pag. XXXI.* · p. 285 n. 8, add: *De philosopho infra citato cfr. Diogen. Laert., de Vitis philosoph., Aristipp. lib. 2.* · p. 336 col. II near the end, rubric: *Divisio* → *Introductio*
  - p. 472 n. 9 l. 1: *n. 1263.* → *n. 1265.* · p. 517 n. 9 l. 1: after *Trecensi* add *n. 1464.* · p. 519 n. 4, add: *Eundem sermonem Echard O. P., Scriptores O. P. pag. 269 c. I., attribuit S. Bonaventurae et exscribit additamenta in fine sermonis.* · p. 525 n. 7 l. 2: « Sequens locus Augustini verbotenus non invenitur » → « Locus Augustini habetur II. Soliloq. c. 1. n. 1. »
  - p. 534 n. 1 l. 1: *n. 16464.* → *n. 1464.* · p. 543 n. 5 l. 5: *438.* → *8438.* (the page prints `B 438`; the note is Sermo II's, not Sermo I's) · p. 578 n. 10: *Epist. 117. (alias 55.)* → *Epist. 118. (alias 56.)* · p. 590 n. 7 l. 3: *n. 22595.* → *n. 23595.*

## The Latin check: what it is worth

`tools/check-sermo-latin.py` compares the finished body with the text layer (A), an independent OCR of the page image (B) and the Clementine Vulgate (C).

| | Latin words | A and B lines | True Latin errors | Other catches |
|---|---|---|---|---|
| Chunk A | 1,901 | 37 | 0 | confirmed one word the text layer drops |
| Chunk C | 1,958 | 33 | 0 | C: one English verb that followed the Douay instead of the page |
| Chunk B | 3,663 | 34 | 0 | C: two free quotations, both as printed |

Seeded test (chunk A): 25 planted real-word errors, 19 caught by the first version, 22 after tuning on the misses. So a clean run means something, though not everything. It does not see italics, punctuation, markers or notes.

## Open points

- **Site, later:** the day listing shows opening words without sermon number or thema reference; `/tome/9` says "One text" for a work with one day built; the calendar page and thema index can be made from `sermon-days.json` and `themaRef`.
- **Chunk A English:** of the eleven register choices below, 1, 4, 5, 6, 9 and 10 are ruled (16-18). The other five (2, 3, 7, 8, 11) are not decided and nothing is changed.

### Chunk A: does it read as preaching?

Only in part, and mostly it cannot: these are a scribe's outlines, chains of heads and proof-texts. The verses carry the voice. The openings of VI and VII read well enough aloud. What I would now reconsider (as written before rulings 16-18):

1. *ascendendum est, fugiendus est* as "is to be ascended", "is to be fled": "we must climb", "we must flee" is as literal and can be spoken. Applies to B even more.
2. *In quibus verbis tria tanguntur* "In which words three things are touched upon": "In these words he touches on three things".
3. *Circa quod nota* "Concerning which note that": "On this, note that".
4. *puritas elegantissima* "most elegant purity": a false friend; "choicest purity".
5. *dispositio* "disposition" (V, VIII): "ordering", which is what the word means here.
6. *singulariter* "singularly" (VIII): "as at no other time".
7. *nullius ingenii perspicacitas potest* "the keenness of no wit can": "no keenness of wit can".
8. *habitus honestatis praeclarae* "the habit of illustrious decency": "a noble decency of bearing".
9. *castitas mundissima* "the cleanest chastity": "the purest chastity", against the rule for *munditia*.
10. "Isaias, the second chapter": correct by Vol VI ruling 98, but it stops the ear twenty times a page. "in the second chapter of Isaias" is as literal.
11. "lumens of spiritual virtues" (V), "a lumen or a light" (B): the cost of the standing rule, now visible in plain preaching.

## Status

- Built, local only: `bon-stemp-adventus-1-s5` to `-s8` (chunk A), `bon-stemp-post-epiphaniam-2-s1` (C), `bon-ssanct-ioannes-baptista-s1` (B).
- Expected gaps in note ownership: p. 30 nn. 1-20, p. 182 nn. 2-12, p. 538 nn. 1-6, all sermons not yet built. p. 543's total is to be added with Sermo II.
- Audits that do not cover Vol IX: `audit-paraphrase`, `audit-headers`, `audit-apparatus-count`, `audit-formatting`, `audit-style-formatting`.

## Rulings 20-25 (Wilson, 2026-12-22, all as recommended after the cold-start test)

20. A worn digit of a Scripture reference is read silently when its own verse settles it.
21. *lumen* in a quoted verse: "lumen" where the prose leans on the word, otherwise "light".
22. *altissima paupertas* "highest poverty".
23. Fixed words: dowry, holding, fruition, tinder, kindness, comely, manner of life, passing (see Part 1).
24. *suavitas* "delight" beside *dulcedo*, "sweetness" elsewhere.
25. Rhymed *-bilis* strings keep the rhyme.

## Rulings 26-27 (Wilson, 2026-12-22)

26. One standard translator's note, once a sermon, at the first passage that repeats medieval teaching against the Jewish people: wording and sites in `tools/vol9-note-jews.py`. The text itself is never softened.
27. *virtus* is "power" when it is the power of God or of the cross. A sermon built on the word "virtue" keeps it (`infra-octavam-nativitatis-s1`).
28. One standard translator's note, once a sermon, at a passage against women as harsh as p. 459 (`tr-women`, wording in `bon-stemp-post-pentecosten-24-s6.md`).
29. A verse number printed wrong stays in the text; the index points to the verse actually quoted (`PRINTED_SLIPS`), once it has been compared with the Vulgate. Vol IX only: Vols I-VIII are filed as printed (ruling 57).

## Batch 5 (2026-12-23): the text of Tome IX is complete in draft

- 33 files, about 79,500 Latin words, 1,116 notes: the sermons on the Virgin (pp. 633-721), *De diversis* (pp. 723-731), *Ars concionandi* (pp. 8-21). Volume: 434 files. Pages with no file: 3-7 (the editors' introduction, by ruling) and 22, 462, 632, 722 (blank, measured).
- Open for Wilson: a translator's note at Augustine's *quam constat nullum habuisse peccatum* (p. 654, and again p. 702; Augustine has *quem*, of Christ); the batch 4 and batch 5 words; work-close.
- Found, not fixed: old files in Vols I and IV with wrong `printed_pages` (`I-d14-a2-q1`, `-a2-q2`, `-dubia`; `IV-d16-p1-a4-q1`, `IV-d17-p3-a1-q1`, `IV-d19-a3-q1`; `IV-d9-a1-q1` has a string, not a list), and about ten single pages in those volumes that no file claims. Page references from other volumes to those pages can link to the wrong text.
