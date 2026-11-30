# 2018_Diez-Cuado — ambiguity log

## Record reader

- **A screen is thousands of group-level rows.** The paper's results are four screen tables (Table S1: 127 miRNA
  mimics; Table S2: 160 kinase inhibitors; Table S4A: 52 LNA anti-miRs; Table S4B: 83 AgoIP peaks). The brief says to
  record every table row, and the schema has no "screen" form, so each row became one group (the agent tested) and one
  evidence item against the screen's control group. That gives 368 groups and 441 items in one record. If a screen
  should instead be one item with the rows left to the figures-and-data reader as `data.yaml` rows, the structure here
  is wrong — but then the per-row P values and FDRs would be lost from the record.
- **Anchoring a group whose name is only in a spreadsheet.** A per-row treatment value ("hsa-miR-520d-3p mimic") has no
  sentence in the paper. `context_anchors` would fail its words-in-the-quote check, so each such value carries its own
  `anchor` of kind `dataset cell` (the cell the name is printed in), which the schema allows and which takes it out of
  the `context_anchors` list. That seemed better than leaving the identity of the tested agent out of the context.
- **A combined treatment stated in two sentences.** "miRNA mimic + nocodazole" and "miRNA mimic + siRNA against YAP"
  are each stated across neighbouring sentences, so no single quote holds all the words. Those three values carry their
  own anchor (the sentence naming the added agent) with a note; I did not paraphrase a quote to make the check pass.
- **No field for an adjusted P.** `Stats` has `p` and `p_values` (several printed P for the same test). The Benjamini
  FDR q printed beside every raw p in Tables S1, S2, S4A and S4B is a different quantity, and putting it in `p_values`
  would make code report a disagreement between a raw and an adjusted P. I wrote the raw p in `stats.p`, the q as a
  value with unit "Benjamini FDR q", and the paper-wide FDR cutoffs inside the `stats.test` wording
  ("... (Benjamini FDR < 0.13)"). A field for an adjusted P or an FDR threshold would be better.
- **Computational outputs left out, as the spec asks.** Fig. 3A (DAVID/KEGG enrichment of miRSystem-predicted targets,
  with Tables S3A and S3B, i.e. the whole of supplement-4.xlsx) and Fig. 4B (predicted recognition sites per
  transcript) are analyses of predicted targets, not measurements of groups, so they are not units or items and
  supplement-4.xlsx is in `source.not_used`. The counts those analyses produce (15,776 / 12,953 / 4,776 genes;
  32 → 8 pathways; 114 / 54 / 71 / 43 proteins) are therefore not recorded anywhere, including the conflict below.
- **A conflict I could not record.** The text says 114 proteins were removed from 4,776; the Fig. 3A legend says the
  total fell "from 4,776 to 4,662" while the panel itself prints "4608 proteins". With Fig. 3A left out as a
  computational output there is no item to hang the `suspected_error` on.
- **One unit per table-plus-figure.** Table S1 is the data behind Fig. 1D, Table S2 behind Fig. S2, Table S4A behind
  Fig. 4A and Table S4B behind Fig. 4C. Making the table and the figure separate units would have duplicated every
  group; each is one unit with `where: "Fig. 1D; Table S1"`.
- **Counts of miRNAs as values.** Most of this paper's printed numbers are counts of miRNAs passing a threshold (128,
  127, 96, 84, 70, 67, 53, 30, 22 of 25), not measurements of a sample. They are recorded as `kind: count` values on
  the treated group, which is the closest the schema offers.
- **`day_of_measurement` for the kinase screen** is written as "15 days after plating" because the Methods say the
  screen followed "the same protocol than the primary screen", whose fixation day is stated. The quote that holds the
  words comes from the primary screen's paragraph. For the siRNA units (Fig. 3C, S3) the day would have had to be
  computed from "one week after plating" + 4 + 4 days, so it is *not stated* there.
- **Fields I judged not to fill.** `substrate` is *not stated* (the plate material is not given; the gelatin is in
  `replating_coating`, and filling both from one fact would be filling a field from another field's words).
  `temperature` is *not stated* (37 °C is the incubator, not a measurement temperature; the measurement is imaging of
  fixed cells). `measurement_medium`, `measurement_calcium_mM` and `mechanical_load` are *not applicable* for fixed
  monolayers. `preparation` for the AgoIP unit is written as "immunoprecipitated", the paper's own word, rather than
  forced into "lysate".
- **An un-listed citation.** The AgoIP cells were "differentiated (Burridge et al. 2014)" — recorded as a
  `by_reference` for `differentiation_factors` — but neither reference list has an entry for it, so the citation's
  `text` says so and it has no DOI.
- **Not recorded, deliberately.** Fig. 1B/1E and Fig. 3D images (no numbers); the Fig. 3F Venn numbers 17 and 3 are
  recorded with an anchor of kind `unit` because they appear only inside the image; the Discussion's "it is not
  technically feasible to simultaneously attenuate all predicted Hippo-targeting miRNAs" is a statement about
  feasibility, not an assertion resting on evidence, so it is not a claim; Table S4B's genomic coordinates and
  distance-to-TSS are annotations, not measurements, and appear only in each item's `finding` text.
- **Two suspected errors recorded.** Table S4A lists 52 anti-miRNAs where the text says 53 (on `ST4A_none`); the
  Results say "67 of the 96" where the Discussion says "67/84" (on `F3F_both`).
- **Two cross-references recorded.** The sentence about the one anti-miR that raised EdU cites "(Figure 1D; Table S1)",
  which is the mimic screen, not the anti-miR screen (Fig. 4A, Table S4A); the Fig. 4C legend points at "Table S4A for
  the RNA-seq dataset", which the Results text gives as Table S4B.
- **"an 23 increase".** The text's "~2× increase" extracts as "an 23 increase" (× dropped, superscript mangled); the
  anchor quotes the extracted form so it can be found, and the value is recorded as 2 fold.

## Figures and data reader

- **F3E read (vector, `figures/f3e.py`).** Released data hold no Fig. 3E values (supplements 2, 3, 5 are Tables S1, S2,
  S4A/B: screen AUCs, inhibitor fold changes, anti-miR AUCs, ChIP enrichment), so the panel was read from the PDF
  (nihms-971032.pdf p. 5). One line per miRNA mimic from its siControl end to its siYAP end; green = p<0.05 (blocked),
  grey = p>0.05. Four labels (`siControl`/`siYAP` × `p<0.05`/`p>0.05`) map to groups `mimic_sictrl` / `mimic_siyap` of
  item `F3E_blocked`; point i of the siControl and siYAP labels of one colour are the two ends of one line (one miRNA).
  Y axis calibrated on the tick lines at 100, 60, 20 (% Edu+, α-actinin+ cells).
- **Counts vs printed.** The file draws 71 green lines (142 markers) and 22 grey lines (44 markers): 93 miRNAs, against
  "70 of the 96 miRNAs" blocked (Results; the panel's caption in Fig. 3F also says 70). No segment is drawn twice;
  whether lines are hidden by exact overlap or omitted cannot be told from the vector file. Recorded as read, not
  adjusted.
- **What each point is.** Presumably the mean of triplicate wells per miRNA (item n: "in triplicate"); the figure does
  not say. No error bars are drawn, so per-miRNA spread and the per-miRNA test behind p<0.05 cannot be rebuilt.

## Vocabulary agent

- **One generic mimic term, not 124 terms.** The screen states 124 individually named mimics, 52 LNA anti-miRNAs and
  160 compounds: 314 treatment values. Rather than a term per microRNA, I added `treatment:microRNA mimic` and
  `treatment:LNA anti-miRNA`, each with the qualifier `mirna` carrying the printed name, as the vocabulary already does
  for `transgene:sirna_knockdown` (qualifier `target`). Three per-microRNA mimic terms already exist
  (miR-199a-3p, miR-590-3p, miR-302d), so the vocabulary now holds both shapes; a later checkpoint should decide which
  one wins. hsa-miR-590-3p, the paper's positive control, maps to the existing term, not to the generic one.
- **122 kinase inhibitors have no ChEBI entry.** They are EMD Millipore InhibitorSelect catalogue names ("Akt Inhibitor
  IV", "JNK Inhibitor IX"). Each maps to the nearest broader id, CHEBI:37699 *protein kinase inhibitor*, with
  `no_ontology_term`. 30 of the 160 were found in ChEBI and adopted. Two are adopted one level up with
  `no_ontology_term`: "Herbimycin A" (ChEBI has only the class *herbimycin*) and "Aminopurvalanol A" (only
  *aminopurvalanol*). "Staurosporine, N-benzoyl-" is mapped to CHEBI:63452 *midostaurin*, whose ChEBI definition is the
  N-benzoyl derivative of staurosporine; that identification is mine, not the paper's.
- **Four screen controls are not kinase inhibitors.** "LY 303511- Negative control", "PKR Inhibitor, Negative Control",
  "SB 202474" and "PP3" are inactive analogues included as controls, so mapping them to *protein kinase inhibitor*
  would be wrong; they map to a new own term `treatment:inactive control compound` with the qualifier `compound`.
- **Three mimic names collide under normalization.** "hsa-miR-30d mimic"/"hsa-miR-30d* mimic",
  "hsa-miR-302a"/"hsa-miR-302a*" and "hsa-miR-130a"/"hsa-miR-130a*" differ only by the star, which normalization drops,
  so code sees one value. Each pair has one mapping whose `note` names the other spelling; the star strand and the
  guide strand are different microRNAs, so this is a real loss of distinction, not a wording duplicate.
- **Two measures bundle several criteria, and were mapped rather than flagged.** "number of kinase inhibitors by effect
  on EdU incorporation" prints three values (103 inactive, 36 inhibitory, 21 inducing) and "number of
  pro-proliferative miRNAs in each part of the Venn diagram" prints two, so each could be flagged *several measures*.
  I mapped both to a screen-hit count whose `criterion` names the partition, because the measure itself (a count of
  screened items by effect) is one measure and the categories are its values. If the record reader disagrees, these
  two are the ones to revisit.
- **"nuclear localized YAP" is two things in two figures.** Fig. S3 states the average pixel intensity of YAP in the
  nuclear mask; Fig. S4 states the nucleus-to-whole-cell ratio. One wording, so one mapping: the broader
  `measure:protein fluorescence intensity` with `protein: YAP` and no `region`, rather than the nuclear-to-cytoplasmic
  ratio term, which fits only Fig. S4.
- **`AgoIP/RNA-seq peak fold enrichment`** needed a new measure: the existing enrichment terms are for annotations in
  gene sets or for chromatin immunoprecipitation at a locus. The new term keeps `gene` out of the mapping, because each
  item names its own gene.
- **The NRVC group was not split.** "neonatal rat ventricular cardiomyocytes" also names the species and the age, but
  the record already fills `species: rat` and `donor_age: neonatal` for that group from the same sentence, so there was
  nothing to request; the phrase is a synonym of CL:2000046 for `cell_types`.
- **No flags.** Every stated value this paper holds was one context.

## Formula agent

- **Almost nothing can be rebuilt.** The paper releases only summary columns (AUC, fold change, P, Benjamini q) in
  Tables S1, S2, S4A and S4B; no per-dose, per-well or control values. The 127 ST1 AUCs, 52 ST4A AUCs (each a sum of
  three doses, then normalised), 160 ST2 fold changes and the ST4A "one anti-miR" fold are written as ratio_def (and
  sum_of_three_parts for ST4A) with not-stated inputs: all *cannot check*.
- **ST1 AUC rule.** "AUC that summarizes the values obtained for the individual doses" does not say trapezoid or sum,
  over dose or log dose, nor whether each dose is normalised before or after. Left as labelled alternatives; for ST4A
  the sum is stated ("the sum of all doses"), and per-dose normalisation is the alternative.
- **ST4B fold enrichment** is MACS2's own computation (local background lambda); no formula and no MACS2 citation in the
  paper, so 83 derivations are `no_formula` (completeness list).
- **Venn sums check.** 67 + 17 = 84 (F3D) and 67 + 3 = 70 (F3E) are consistent with sum_of_parts. The figure F3E
  vector draws 71 green lines against the printed 70 (figures reader's note); not a derivation, left to the audit.
- **"one anti-miR caused a 2× increase … at the threshold (Benjamini FDR < 0.05)":** no ST4A row has q < 0.05 (lowest
  0.061; largest AUC 2.09 has q 0.115). Which anti-miR is meant is not stated; not inferred. Observation for code /
  the record reader: the text's threshold and Table S4A's q values do not agree.
- **Counts not written as derivations.** ST2_counts 103 + 36 + 21 = 160 (the 160 is printed only in the Fig. S2 legend
  and is not a record value, so there is no output to judge); F2 cell division index and the nocodazole and siRNA items
  carry no values.
- **No bound for P and q values.** `fraction_bounds` covers fractions of a whole, not probabilities; the ~400 Benjamini
  q values could be checked by a cited probability bound (0 ≤ p ≤ 1) and, more usefully, by BH's q ≥ p, which needs a
  two-value bound the Bound schema (one value) cannot express. Not proposed; a spec question.
