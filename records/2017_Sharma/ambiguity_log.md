## Record reader

- **Patient Cmax is printed but not recorded as evidence.** Fig. 2C and fig. S7A print a "Patient Cmax from
  literature (µM)" column for every drug. It is a literature-reported plasma concentration in patients, not a
  measurement of hiPSC-CMs, and attaching it to an engineered group would send it into measure matching as if it
  were measured here. I left it out of `evidence`, so the formula agent must take it as a `printed` input when it
  rebuilds the cardiac safety index. The same goes for the "Clinically reported cardiotoxicity" column (categorical).
- **fig. S7B's intermediate columns are left out.** S7B prints six columns of normalisations (÷ Cmax, ÷ amplitude of
  effect, normalised to ibrutinib/ponatinib/dasatinib). These are steps the paper computes, not measurements, so I
  recorded only the final SAFETY INDEX column (as a second printing of the Fig. 2C index) and left the intermediates
  to the derivation.
- **Fig. 2C and fig. S7A print the same four parameters twice**, at different precision (2 dp against 4 dp). I wrote
  both, with `_F2C` and `_S7A` suffixes on one item, so code can check they agree. Both tables exist only as images,
  so every one of those values is anchored with `kind: unit`.
- **Significance read off figure panels.** Fig. 3C and Fig. 4D mark significance with asterisks inside the image; the
  legends give the key ("*P < 0.05 and **P < 0.01", "*P < 0.05, compared to DMSO"). I wrote one pair item per starred
  bar, with the legend's threshold as `p` and a `kind: unit` anchor naming the panel. Where a comparison was made but
  no star is printed, I left `p: not stated` rather than writing "n.s.", because the paper prints neither.
- **Which groups the "rescued ponatinib toxicity (P = 0.004)" test compares is not stated.** The legend gives one P
  for "IGF and insulin treatment"; I wrote it as an omnibus item over ponatinib, ponatinib + IGF1 and
  ponatinib + insulin rather than picking a pair.
- **Dose is x, not a group, in the viability curves.** Every cytotoxicity figure is a dose-response curve; I made one
  group per drug (with the 72-hour duration as a qualifier) and left concentration as `x` for the figures reader. In
  Fig. 4 and fig. S15, time is a group field (`time_point`), because the test is along it; in Fig. 5 the TKI
  concentration is a group (0, 0.1, 0.3, 1 µM), because the dose response is what the panel asserts.
- **Reprogramming vectors are not a transgene.** Sendai virus and lentivirus OKSM vectors made the lines; they are not
  a construct introduced for an experiment, so `transgene: none` paper-wide and the vectors sit in `S1.other_conditions`.
- **Protocol fields stated only by citation.** Differentiation factors and the Wnt activation/inhibition days are
  `by_reference` to Burridge 2014 (ref8), which the methods cite for the chemically defined protocol. `insulin_day`,
  `confluency` and the cardiomyocyte seeding density are *not stated* rather than by reference, because the sentence
  that cites ref8 does not mention them.
- **`preparation` for the plate assays is *not stated*.** The paper never says how the cells sat during a viability or
  contractility reading (adherent culture is implied, not stated); calcium imaging is "single-cell", patch clamp
  "single cells", the arrays "lysed", the immunofluorescence "paraformaldehyde fixation" — four different wordings
  because each is quoted from its own sentence.
- **Supplement figures with no numbers.** fig. S5 (raw tracings), fig. S6 (heat maps), fig. S8 (patient-specific
  contractility heat maps), fig. S12 and fig. S13 (array blots) and fig. S16/Fig. 7A (heat maps) print no values.
  I folded fig. S12's directional legend statements into Fig. 5 as `stated_direction` items and fig. S13 into Fig. 6A
  rather than making units with no items; fig. S5, S6 and S8 are recorded nowhere, because Fig. 2B already carries
  the contractility heat-map item and nothing else is printed.
- **Fig. 8 is a model diagram** and fig. S7B's normalisation scheme is arithmetic; neither is a group or an item.
- **Table S1 is a unit with no items.** It holds drug metadata (trade name, release date, inhibitor target, FDA
  indication, reported cardiotoxicity, Cmax source links) and no measured value.
- **Table S2 holds another study's clinical incidences** ("Adapted from (50)"), so its groups are `other study` with
  ref50 and inherit nothing. Ranges are written as two values; "Up to 10" is kept as printed. The "Frequency of Use"
  column (+ to ++++, doses dispensed at one cancer center) fits no field and no value kind, so it is not recorded.
- **Two printings of the GEO accession disagree**: GSE8894 (journal version) against GSE88944 (author manuscript).
  The data are not in the folder, so this sits in `source.missing`, not in a value's `suspected_error`.
- **Nilotinib's safety index is 0.104** yet it is counted among "seven compounds with cardiac safety indices at or
  below 0.10" and boxed in red; recorded as a `suspected_error` on the safety-index item, uncorrected.
- **Cell lines are named only as "line 1…5"** in Fig. 1C and fig. S3, with no identifiers; the line number is the
  group's `cell_line`, anchored to the figure key.
- **The two TKI-patient lines are not a disease model.** The donors had kidney cancer and were receiving sunitinib
  and axitinib; nothing genetic is modelled, so `disease_model: none` paper-wide and those groups carry
  `genotype: not stated` instead of the declared state *healthy control line*.

## Figures and data reader

- **F2C (Fig. 2C; fig. S7, A and B): no script.** Fig. 2C is a table printed as an image (journal_version.pdf p. 4),
  not a plot, so there are no individual points to read. I wrote it as `no_points` in `figures.yaml`. The five groups
  listed for it (`F2C_cessation/dmso`, `pazopanib`, `axitinib`, `cabozantinib`, `erlotinib`) have no value in the
  record because the table's "Cessation of beating (µM)" column prints **N/A** for each of them. Record correction
  for the record reader: these are printed values ("N/A"), not missing ones. I did not check fig. S7A's printing of
  the same column. The folder has no released data file.
- **F5 (Fig. 5; fig. S12): no script.** Fig. 5 (journal_version.pdf p. 7, one raster image) plots means ± SEM with
  fitted dose-response curves for 8 RTKs × 6 TKIs × 4 doses; no per-replicate markers (legend: n = 3 biological
  replicates). Written as `no_points`. fig. S12 (supplement p. 18) shows representative phospho-RTK array blots
  only, nothing plotted. No table or released data gives these values; the items rest on the text's "twofold" and
  the S12 legend directions.
- **F6A (Fig. 6A; fig. S13): no script.** Fig. 6A (journal_version.pdf p. 8, one raster image; also nihms855010.pdf
  p. 24) is a bar chart of means ± SEM for 21 phospho-residues, untreated / IGF1 / insulin, with untreated drawn at 1
  (the normalisation reference, apparently without an error bar). No per-replicate markers (legend: n = 3 biological
  replicate arrays), so `no_points`. fig. S13 (supplement p. 19) shows two of the three replicate blots per condition
  and a spot-code table, nothing plotted. No table or released data gives these values; the items rest on the
  legend's P values and stated directions.


## Vocabulary agent

Vocabulary version seen: 322 (instructions terms_v4).

**Flags (2, both *several measures*)**
- `endothelial marker expression and function` (S9BD_markers): morphology, LDL uptake, tube formation and CD31/CD144/vWF
  staining in one item. Each needs its own item and measure.
- `normalized phosphorylation` (F6A_phospho): the whole phospho-kinase array as one item. The per-kinase F6A items
  already cover it, so this item may be redundant.

**Judgements I was unsure of**
- Unnamed lines: I added ten own terms in `cell_line`. The root is "hiPSC lines of the Sharma 2017 study", with
  healthy-control and TKI-patient children, and numbered lines 1–5, control patient 1 and the six-line PBMC panel under
  the control panel. The paper does not say whether control patient 1 or the six "additional" lines are among the five
  Fig. 1C lines or the 13 individuals, so none are merged. `13 individuals` (cell_line, S1) is a count of donors, not a
  line name; I mapped it to the study root rather than flag it as *not a context*.
- `median lethal dose (LD50)` maps to `measure:ic50` with response "cell viability", because the paper defines it as the
  concentration giving a 50 % loss of viability. I added no LD50 term.
- `normalized viability`: the same wording covers PrestoBlue (resazurin) and CellTiter-Glo (ATP) items, so it maps to the
  parent `cell_viability`, not `metabolic_viability` or `atp_content`.
- `INSR/IGF1R phosphorylation` is kept as one protein qualifier "INSR/IGF1R", as the paper prints it (fig. S12, "INSR/IGF1R
  signaling"). It could be read as two measures.
- RTK-array phosphorylation got site "phosphotyrosine", from the methods (an anti-phosphotyrosine HRP detection antibody).
  Kinase-array items carry the printed residue. New term `measure:phosphoprotein_level` (under protein_level), because
  the array signal is not phospho/total.
- New composite measures from this paper's safety-coefficient methods: `beating_cessation_concentration`,
  `contractility_effective_concentration`, `contractility_effect_amplitude` and `cardiac_safety_index` (code matches
  that label). Their keys are loose. The safety index will rarely meet another paper's.
- TS2 clinical incidences (package inserts and literature, not hiPSC-CM data) map to a new
  `measure:clinical_adverse_event_incidence` with an `outcome` qualifier. The record reader may want to reconsider
  whether TS2 belongs among the evidence items at all.
- `negatively-sorted for CD31 and CD144` maps to immunomagnetic selection with marker "CD31 and CD144, negative
  selection". I added no term for negative selection.
- `calcium transient duration 90`: level "90", as printed in the wording (the figure axis may print "TD90").
- `TNNT2 and PECAM1 expression` (purity_method) comes from the F1C transcriptome data. New term
  `purity_method:marker_gene_expression`.

**Ids not found**: ChEBI has no class for "Wnt signalling modulator" or for an unspecified FGF, so I used own terms
`differentiation_factors:wnt_modulators_not_named` and `differentiation_factors:fgf_member_not_stated`. Cellosaurus has
nothing for the unnamed lines.

**Synonyms I could not add**: "contraction peak-to-peak time" and "peak membrane potential" are not in the PDF text
layer (figure-only), so I mapped them without synonyms. "glucose-starved" collides with an existing synonym after
normalisation, so it was dropped.

**Possible record issues (not fixed)**: `GSK3-a/b-S21/S9 phosphorylation` and `GSK3a/b-S21/S9 phosphorylation` are two
wordings of one readout across F6A items, and they normalise to the same text. `cell viability (calcein-AM staining)`
puts the method in the measure wording.

## Formula agent

Formula library version 116 (instructions formulas_v3). 220 derivations: 183 name a library formula, 37 give `no_formula`.
One proposal: `log2_ratio` (derived from `ratio_def`). It is needed for the author manuscript's amplitude of effect,
AEi = log2(EVi/BVi). Its variables are q, x, y because l, a, b collided with `log10_fold_change`'s test values.

**The cardiac safety index chain (fig. S7B), rebuilt step by step.** For each drug: A = CoB/Cmax, B = EC/Cmax,
C = B/AE, D = LD50/Cmax; An = A/A_ibrutinib, Cn = C/C_ponatinib, Dn = D/D_dasatinib; SI = (An + Cn + Dn)/3
(`ratio_def`, `mean_of_three`). The inputs are the fig. S7A values (4 dp), and the outputs are the `si_<drug>_S7B`
values. Fig. 2C prints the same indices again. Code's verdicts: 21 consistent, regorafenib *close*, dabrafenib
*inconsistent*.
- **Cmax is a printed input anchored to the fig. S7 legend** ("Cmax obtained from FDA literature for each compound"),
  `kind: unit`. The numbers are only in the image tables (fig. S7A, Fig. 2C), and the record leaves Cmax out of
  evidence on purpose. I read them from fig. S7A by eye at full page resolution. Each one was cross-checked against
  the "divided by Cmax" columns of fig. S7B (all agree).
- **"Outliers and N/A were set to 1.000"** is entered as a printed constant 1.000 for these parts: An for trametinib
  (outlier) and for erlotinib, pazopanib, cabozantinib, axitinib and DMSO (cessation N/A); Cn for trametinib and
  axitinib (outliers) and DMSO (Cmax N/A); Dn for trametinib (outlier) and for axitinib, pazopanib, cabozantinib and
  DMSO (LD50 N/A). It is a rule the paper applies, not a formula.
- **Dabrafenib (paper observation):** fig. S7A and Fig. 2C print a cessation of beating of 100 µM. Fig. S7B prints
  N/A for its cessation/Cmax and 1.000 for (A) normalized. The stated rule gives An = 0.27 and SI = 0.216, but 0.459
  is printed. 0.459 is what you get with An set to 1, which is written as a labelled alternative.
- **Regorafenib (likely record error, for the record reader):** the record has amplitude of effect 0.6415 (S7A) and
  0.64 (F2C). The image looks like 0.8415 / 0.84, and fig. S7B's (B)/AE = 0.544 = 0.458/0.8415. With 0.8415 the
  index rebuilds to 0.0103, which matches the printed 0.010. With the recorded 0.6415 it rebuilds to 0.0114
  (*close*).
- The intermediates (A to Dn) have no `output`, because the record holds no S7B intermediate values.

**Unsure / not checkable**
- Effective concentration is an AE-weighted mean of nine ECi. I wrote it as `ratio_def` (weighted sum over sum of
  weights) because the library has no n-term weighted mean. Whether |AEi| is used for AE and for the weights is not
  stated.
- F5 RTK phosphorylation and F7 fold expression are mapped to `ratio_def` with a not-stated reference. The
  INSR/IGF1R/NRP2 "twofold" outputs cannot be rebuilt.
- Normalized viability (16 items), the F6A phospho items, SD of beating intervals and APA are `no_formula`: the
  operation or its reference is named only on figure axes (images) or not at all.
- The F2B heat-map scale (-2 to 2) suggests log2 ratios, but the legend says only "normalized to untreated
  controls". A log2 alternative is labelled.
- Bounds: `fraction_bounds` on all 46 printed safety indices ("a value from 0 to 1").
