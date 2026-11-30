## Record reader

- **Scope of a materials paper.** Most of the paper characterises the microparticles (size, TNBS amine content, XPS, ToF-SIMS), with no cells. I recorded these as units (F1ac, F1di, F2A–C, T1, TXT1, F3, F4) with every cell-related field `not applicable` and the microparticle as `substrate`. `default_context` is empty because every field differs between the materials, hiMSC and hiPSC-CM units.
- **Where surface chemistry and topography go.** No field holds microparticle surface chemistry. I used `substrate` with the paper's names ("PLA", "aminolyzed-PLA", "pPEGMA-PLA", "pAPMA-PLA", "BiBB-functionalized MPs") and qualifiers `topography`, `aminolysis_solvent` and `aminolysis_time`. Topography as a qualifier, not a separate field, means code sees a smooth/dimpled pair as a difference in one field.
- **Untreated = "PLA".** The figures label the group "Untreated"; I used the paper's list wording "PLA" (from "PLA, aminolyzed-PLA, pPEGMA-PLA, and pAPMA-PLA") so the four chemistries share one wording.
- **cm_day_at_formation.** The Methods sentence is garbled: "at days 13−16 for studies and days 22−25 after initiation of differentiation for contractility and aggregation studies, respectively". From "respectively" I took contractility (F8) = days 13−16 and aggregation (F7) = days 22−25, and noted this on both values. The reverse reading is possible.
- **Pacing in F8.** No pacing is stated. The legends call the aggregates "spontaneously contracting" at 24 h (Fig. 7A) and 4 days (Fig. 8A), but say nothing for the 48 h recordings. I left pacing `not stated` rather than infer "spontaneous".
- **hiMSC line.** The cells are identified only by citation ("Immortalized human mesenchymal stem cells39"), so `cell_line` is by reference to [39]. The cited paper's donor (elderly) and its hTERT/bmi-1 constructs are not carried over (`donor_age` and `transgene` are `not stated`).
- **Differentiation by reference.** "derived, cultured, and differentiated, as previously described.41" I marked the differentiation fields (factors, hiPSC medium and coating, Wnt days, insulin day, confluency) as by reference. I left purification and purity `not stated`, since the sentence does not clearly cover them.
- **Stated nulls without printed tests.** The text says there is no difference between topographies (Fig. 5A, 5B, 6A) and no difference at day 10 (Fig. 5B), but prints no ns mark or P for most of these pairs. I wrote one pair item each, with `stated_direction: none` and `p: not stated`. For Fig. 5B this covers 12 topography pairs (4 chemistries × 3 days) and 6 day-10 chemistry pairs. One item covering all of them would be truer to the text, but the schema has no form for it.
- **Pairs read from brackets.** The significance pairs in Figs. 6–8 are drawn as brackets in raster figures; I read them from the page at 400–500 dpi. P thresholds come from each legend. The Fig. 6C/6D legend names no test (`test: not stated`). The Fig. 6B legend says "Kruskal−Wallis post-hoc test" and Fig. 7 says "One-way ANOVA (Kruskal−Wallis post-hoc)", both printed as-is.
- **Pair orientation.** For pairs between two treated groups I used a fixed reference order: untreated, then pPEGMA, then aminolyzed, then pAPMA (the earlier one is the reference). Dimpled is the condition against smooth, BiBB-coupled against aminolyzed. Claims that mix orientations ("pPEGMA smaller than the other surfaces") have no `asserts_direction`.
- **Fig. 7B per-field n.** The n=36/46/49/50 labels are image text under the bars. The Fig. 7C legend says n = 54/condition, which matches nine fields × 3 wells × 2 batches. The difference is probably ROUT outlier exclusion; I did not flag it.
- **Fig. 2C percentages** appear in the text and as labels above the bars (image text). I wrote both (`_text`, `_figure`) under one item anchored to the text.
- **Fig. 2A, IPA/water versus IPA.** The text's "the sample treated in IPA/water" sits in the dimpled-particle passage, so I recorded only the dimpled pair. The borate buffer 20 min condition ("very little or no modification") is not plotted and is not recorded as a group.
- **Fig. 2B** has time levels only as plotted points (axis 0–120 min; the text speaks of "the first 60 min" but no 60 min point is visible). I wrote one group and one measurement item rather than invent levels.
- **Not recorded.** Fig. S2 (solution polymerization kinetics, "first-order kinetics") is a fitted model in solution with no printed values. XPS peak binding-energy assignments are spectral positions, not measurements, except where a percentage is printed.
- **Suspected errors not attached to an item:**
  - Scheme 1 legend and Conclusions say "PLGA", but the microparticles are PLA throughout the Methods.
  - B27 and Y-27632 carry the same catalogue number (#0080085-SA).
  - The Table 1 row label reads "dmooth" and another reads "pAPMAm-grafted". Labels are kept as printed.
- **Attached suspected errors:**
  - Br 3d binding energy is 70.1 eV in the table header but 70.3 eV in the text.
  - The O 1s shoulder is printed at 231.2 eV (O 1s lies near 531 eV).
  - The text says pPEGMA-grafted MPs show no N or Br signal, but Table 1 prints N 0.5 and 0.1 and Br 0.0 and 0.1.
- **Supplement.** `pdf_am9b04769_si_001` holds only Figs. S1–S3 (spectra, kinetics, pipeline schematics) and no printed values, so it is in `not_used`. The raw data are said to be in the University of Nottingham repository and are listed in `missing`.

## Figures and data reader

- **No released data.** The paper releases no data file (raw data are listed as `missing`), and the SI PDF holds no values. So `data.yaml` is not written.
- **F6 (main.pdf p. 10) is one embedded raster image**, about 600 dpi. Script `figures/F6.py` reads it at 600 dpi.
  - It calibrates the y axes from the tick marks it detects, paired with the printed labels (A: 0–8000; C: 0–250).
  - It finds markers by opening the dark mask with a 9 px disc, which removes the lines.
  - Intervals are 0.6 px at 300 dpi plus the calibration misfit. The misfit is about 26 units on panel A and about 0.8 on panel C.
- **Points read in 3 groups only.** Each group should show 15 markers (5 fields × 3 wells, per the methods). Points are returned only where all 15 are seen, each stands alone, and centres are at least 16 px apart:
  - A SM_A: 15 points
  - C SM_P: 15 points
  - C SM_A: 15 points
- **Bar only in the other 13 groups** (mean and upper SD end; `countable: false`). Their markers touch or overlap, or fewer than 15 are seen. Blobs seen per group:
  - A: SM_U 6, SM_Am 14, SM_P 12, D_U 14, D_Am 14, D_P 7, D_A 12
  - C: SM_U 13, SM_Am 13, D_U 10, D_Am 14, D_P 5, D_A 11
  - For counts below 15, ROUT outlier exclusion (methods) and fully hidden markers cannot be told apart.
- **Point means vs bar tops:**
  - A SM_A: 3879 vs 3849 (about 2 px)
  - C SM_P: 39.2 vs 38.9
  - C SM_A: 138.7 vs 135.6 (about 6.6 px)
  - The C SM_A gap is larger than the reading uncertainty. It is not adjusted; the cause is unknown (perhaps a point excluded from the bar).
  - The SD of the points matches the SD bars (audit ratio 1.0).
- **n mismatch (record).** Every F6 item prints n = 3 (microparticle batches = wells), but each group plots 15 field-of-view points. The audit therefore compares 15 points with a printed n of 3.
- **One label per item and group.** `figures.yaml` links one label to one item, so each group's readings repeat under every item that uses it. Labels are `<item>__<group>`; there are 34 labels.
- **Not read:**
  - Panels B and D are box plots with whiskers and no points. `F6D_SM_P_SM_U` (SM_P, SM_U) therefore stays unread. F6B items are Kruskal–Wallis, so they were not needed.
  - `F6A_topo_Am` and `F6A_topo_P` have no printed P, so they were not needed. Their groups are read under the other A items: bars only, except SM_A.
- **F7 (main.pdf p. 11) is `no_points`.** The page holds one embedded raster image, 1500 × 1177 px over 360 × 282 pt (about 300 dpi). It was looked at, and was probed at 600 dpi.
  - **Right panels of B and C:** box plots per well (+ mean, n = 6 wells) with no points. The well items stay unread (spec: box plots are not read): `F7B_well_SM_Am_SM_P`, `F7B_well_SM_A_SM_P`, `F7C_well_*`.
  - **Left panels of B and C:** bars (mean ± SEM) with per-field dots. The dots do not stand alone, so their raster count is *not readable*. The field items stay unread: `F7B_field_*`, `F7C_field_*`.
    - In B, the dots form overlapping clouds that also hide the bar tops and SEM caps.
    - In C, the counts are integers, so the dots sit in rows of touching markers, and the rows at 2–3 merge with the bar tops.
  - No script was written. The bars were not read either: no check uses a bar mean.
  - Printed n are 36/46/49/50 per field in B, 54/condition in C, and 6 wells. The record already notes that the B labels differ from the 54 the Methods design gives.

## Vocabulary agent

- **Code matches overridden (Fig. 8).** The paper defines "contraction rate" as contraction amplitude/contraction time. The vocabulary has "contraction rate" as a synonym of *contraction frequency*, so code matched it to beat rate. I stored a mapping to *contractile velocity* instead. "Contraction amplitude" matched *contraction amplitude, readout not fixed*, but the readout is stated (MUSCLEMOTION video motion), so I mapped it to *image-based contraction amplitude*. The synonym "contraction rate" on contraction frequency is ambiguous across papers; edits cannot remove it, so the re-map checkpoint should look at it.
- **Relaxation rate** (amplitude/relaxation time) → *relaxation velocity*. MUSCLEMOTION amplitude is on a 0–100 scale, so this is not a velocity in length units. All three F8 measures carry `expressed_as: normalised`, `normalised_to: untreated condition`.
- **Substrate tree.** I added *poly(lactic acid)* with four surface-modified children: aminolysed, BiBB-functionalized, pPEGMA-grafted and pAPMA-grafted. I made them terms rather than a surface-modification qualifier, following glass → methylated glass and fibrin → PEGylated fibrin. Untreated "PLA" maps to the parent, so across papers it reads as *broader than* its modified forms, not *differs*.
- **Flags (several measures):** "N and Br surface signal" (two elements, separate Table 1 rows), "C 1s amide and amine components" (two values, 3 % and 10 %), and "surface spectra" (XPS and ToF-SIMS in one item). I mapped "PLA and α-bromoisobutyramide-related ion intensity" as one ion family because the paper treats it as one, which is a borderline call.
- **Amine content** (TNBS) → *degree of polymer functionalization*, which is dimensionless. The Fig. 2 axis unit is not in the extracted text; if it is nmol/mg, a new measure with an amount-per-mass dimension is needed.
- **Aggregate counts** → *number of spheroids* with a new qualifier `aggregate_kind`. Cell–microparticle aggregates are not spheroids in the strict sense, so a separate *number of cell aggregates* term may be wanted at a checkpoint.
- **Record notes (not fixed):** the materials units (F1–F4, T1) have `platform: not applicable`; *cell-free material sample* (form: microparticles) may fit better. "BiBB-functionalized MPs" puts the particle form in the substrate value; I carried it as the qualifier `form`.
- **Particle form** is the qualifier `form` on PLA, not a child term. This differs from the precedent PLGA → PLGA microparticles.

## Formula agent

- **F2C reductions (53, 80, 48, 39 %)** are the only printed derived values. Their inputs (amine content before and after BiBB, Fig. 2C bars) were not read: Fig. 2 has no figure script and no `no_points` entry. So the four derivations say *cannot check*. A reading of Fig. 2C would let code rebuild them. The `_figure` duplicates are covered by bounds only (a derivation has one output).
- I wrote the percentage as the fraction `s = (x0 - x)/x0` (relative_decrease) and relied on the % convention (×100). I was unsure whether the stated formula should carry the ×100.
- **F8 normalised to untreated:** which untreated value is the denominator (all untreated fields as one constant, or per batch or well) is not stated, so it is written as labelled alternatives. Rates (D, E) are a 2-step chain: amplitude/time, then divided by the untreated value. It is not stated whether times are per peak or averaged per field. Nothing is printed (bars ± SEM only, not read), so these are symbolic checks only.
- **Per-well panels (6B, 6D, 7B/7C well):** I took "per well" / "average numbers" as the mean of the well's per-field values (mean_def). The alternative is pooling all aggregates in the well. For Fig. 7 the n per condition (36–50 fields) is below the 54 of the design, so the "nine fields per well" n is not constant across wells. The n inputs are the printed words "Five" and "nine".
- **Not recorded as derivations (observations for code):** (1) In Table 1, C + O + N + Br sums to 100.0 atom % in every row (XPS atomic composition normalised over detected elements). This is a sum_of_parts check, but the paper never states the normalisation, so I did not write it. (2) The "theoretical values for pure PLA of 60 and 40%" (C3H4O2, H excluded: 3/5 and 2/5) is not a recorded value. (3) "reduced by up to 0.5 (20 CV%)": how span relates to CV is unclear. 14/60 and 15/64 give about 23 %, not 20 %, so I wrote no cv_def derivation. (4) The fitted-component shares (Br 3d 14 %; C 1s 3 and 10 %; O 1s 3 %; N 1s 1:1) come from peak fitting with no printed parts, so they are bounded only.
- **Bounds:** fraction_bounds is applied to every printed % and atom % value (43). All are consistent.
