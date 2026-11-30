## Record reader

- **Bulk RNA-seq tables (S4, S5, S8–S11).** Each sheet prints 20–60 gene rows with a log2 fold change and a
  −log10 p. Writing one evidence item per row would add ~250 items whose measure is a different gene each time. I
  recorded one item per gene the Results name for that table (5 + 10 + 1 + 4 + 3 + 7 = 30 items), anchored to the
  table cell; the remaining rows of each table are not in the record. Unclear whether the spec's "record every
  table row" is meant to cover genome-wide screening tables.
- **GO/pathway tables (S6, S7) and Fig. 5D,E.** Enrichment families with adjusted p values are an analysis output
  over gene lists, not a measurement of the unit's groups, so I left them out (02-audit, *Model and simulation
  outputs*). Fig. S5 (sample correlation) is left out for the same reason; only the cross-reference about it is
  recorded.
- **Cell line and protocol of the RNA-seq unit.** The paper never restates the line or the differentiation
  protocol for the RNA-seq samples (Fig. 5, Tables S4–S11, the GATA6-target counts). Section 3.4 sits in the
  NKX2-5-eGFP hESC story, but both a growth-factor and a small-molecule protocol exist in this paper, so I wrote
  `cell_line: not stated` and `not stated` for the differentiation fields rather than carrying a default into a
  unit the paper does not place there.
- **`number_of_lines`.** Each unit names one line, but the paper never states a count; writing "1" would be a
  computed value, so every unit has `not stated` (and `not applicable` for the HeLa unit).
- **Asterisk thresholds.** Figures 1–4 legends give a key for four marks (*, **, ***, ****) and I cannot see which
  mark sits on which bar, so wherever the text says "significantly" I wrote `significant, threshold not stated`,
  and `not stated` where the text claims no significance (Fig. 3C and 3D, Fig. 2E,F). The Fig. S2 and Fig. S3
  legends give a single key each (***, P<0.001; **, P<0.01) and the extracted panel text shows the marks, so those
  items carry the legend's P. Fig. S2A day 5 shows **** , which the S2 legend does not key: recorded as
  `significant, threshold not stated`.
- **"No significant difference" wording.** Fig. S3B day 2 and Fig. S3C are stated in words, not printed as "n.s.";
  I wrote `p: n.s.` because the meaning (P ≥ 0.05) is stated, with the wording in the anchor.
- **The NKX2-5-eGFP reporter.** I treated the reporter as part of the cell line (`cell_line: NKX2-5-eGFP hESCs`)
  and kept `transgene` for the shRNA constructs, because no single sentence states both, so a combined
  `transgene` value could not be anchored.
- **The HeLa promoter assay (Fig. 6B).** Not an hiPSC experiment: `cell_line: not applicable`, the construct in
  `transgene` with `insert` and `orientation` qualifiers, HeLa in `cell_types`. Vectors 1, 2 and 5 of Table S2
  differ only in which adjacent sequence they carry; the paper's words give no anchorable distinction, so their
  group contexts are identical and the vector number is in each group's `note`. The schema has no place for a
  construct map, and Table S2's cell text cannot anchor a context value (a dataset-cell anchor's quote is a cell
  address, which the "quote holds the value" check rejects).
- **Fold values of Fig. S1A.** ">9000-" and ">20 000-fold higher ... as compared to day 0" are printed for a peak
  the paper words as "day 5 and day 6" without saying which gene peaks when, so each value carries
  `over: [d5, d6]` rather than a day I would have to pick.
- **Purity as context.** `purity` and `purity_method` are `not stated` in every unit even where the same unit
  measures purity (Fig. 1D, 2E,F, 3C, S1B, S2E,F), to avoid writing a measured value into context.
- **Time courses as groups.** Fig. 1C, S1A and Fig. 6A have one group per level (day, tissue) and items that name
  all of them with no test printed; directions are only recorded where the text states one.
- **Possible check artefact.** The "reported twice" check calls `~70%` (text) against `72.4 %` (Fig. S2E panel)
  *inconsistent*; 02-audit says a "~" value is consistent within 10 %. The same pair in Fig. S1B (`~80%` against
  `79.3%`) comes back *close*. Both are approximations of the same measurement, not a disagreement in the paper.
- **Typos recorded as printed, not flagged.** "GTAT6" (Results 3.2), "NNX2-5" (Fig. 3C legend), "prostrate"
  (Results 3.5), "CHIR990021" (Fig. 3 legend) and "similar to from those" (Results 3.4) are quoted as printed; only
  the CHIR spelling carries a context `note`. Conflicts that change a number or a marker are
  `suspected_error` (the day 2 RNA-seq threshold, the Fig. 2E marker) or a cross-reference (Tables S4 and S5,
  Fig. S5).
- **Puromycin.** Selection of the shRNA lines is recorded as `treatment: puromycin` for every transduced unit,
  although it is a selection step both groups share rather than an experimental exposure. Polybrene, Y-27632 and
  Lipofectamine have no field and are `other_conditions`.

## Vocabulary agent

- **Flags.** `hipsc_medium` "MEF-CM supplemented with bFGF or mTeSR1" is flagged *alternatives*: the paper does not say which line used which medium. `confluency` "compact colonies covered the wells" is flagged *not a context*: it describes when the cells were ready and gives no number or declared state. `preparation` "transfected" (F6b) is flagged *not a context*: transfection belongs in `transgene`, and the luciferase read-out's preparation is not stated.
- **Split request.** `cell_types` "HeLa cells" is mapped to CL:0000066 *epithelial cell* with `no_ontology_term`, because CL has no cell-line classes. The word "HeLa" goes to `cell_line` (Cellosaurus CVCL_0030).
- **Normalisation differs by figure.** For "relative RNA level of X" the legends normalise to day 0 (Fig. 1C), to the nuclear or cytoplasmic fraction (Fig. 1F) and to control shRNA (Fig. 2–4). So `normalised_to` is left out of the mapping and only `expressed_as: fold` is set. The record's values do not carry `normalised_to` per figure; the reader may want to add it.
- **RNA-seq gene measures** ("X expression (RNA-seq)") are mapped to gene expression with `expressed_as: fold` and `scale: log2`, from the printed log2 fold change.
- **47S rRNA** is a ribosomal RNA, but gene expression (defined as an mRNA level) is the nearest term.
- **Beating read-outs.** The qualitative ones ("eGFP+ contractile areas", "abundance of beating cardiomyocytes", "beating cardiomyocyte patches") are mapped to the broad *presence of beating*. The eGFP part is left to the context (NKX2-5-eGFP line).
- **Germ-layer kit media** (S4a) were stated in `cm_medium`, whose scope is cardiomyocyte medium. No better field exists, so three terms were added under a new *germ-layer differentiation base medium*. The paper prints the endoderm medium as "differentiation base medium I/II", so it got no synonym.
- **Misprint.** "CHIR990021" is the paper's misprint of CHIR99021. It was added as a synonym because it is the paper's exact words.
- **Platforms without synonyms.** "24-well plate" and "48-well plate" are not printed verbatim (the paper says "24-well tissue-culture plate" and "48-well Cultrex® … coated"), so they are mapped without a synonym. The reader may have shortened the wording.
- **New measure.** *RNA subcellular localisation* (FISH) was added with a standing key. No existing measure covers where an RNA sits in the cell.

## Formula agent

- **Nothing to rebuild.** The paper prints no per-sample or group values for any qRT-PCR, luciferase, MFI or cell-count
  panel, no Ct values, no RNA-seq counts and no flow gate counts; there are no data.yaml or readings.yaml. All 149
  derivations therefore record how each value was built and come back *cannot check*; only the 14 `fraction_bounds`
  checks on printed percentages can be judged.
- **qRT-PCR formula.** The paper never names the ΔΔCt method. I wrote the stated operation (target / GAPDH, relative
  to the panel's reference group: `ratio_of_products`) and put 2^-ΔΔCt (`fold_change_from_ct`, a model) as a labelled
  alternative. No assumption report is written, since the model is only an alternative.
- **Reference group not stated** for Fig. 3A, 3D, 4 and S4B: only the Methods' GAPDH normalisation is stated, so those
  map to `ratio_def` (x/g) with "also relative to control shRNA" as an alternative. The y-axes say "Relative RNA
  level", which suggests a reference the legends do not name.
- **Fig. 1F GAPDH.** The legend normalises GAPDH "to the level of nuclear fraction" while the Methods normalise every
  sample to GAPDH, which would make GAPDH 1 everywhere. I wrote GAPDH as x/x0 (fraction over nuclear fraction) with
  no GAPDH division; how GAPDH was scaled between fractions is not stated.
- **Aggregation.** "Mean fold difference … calculated using three replicates" (Figs 1C, 1F, 2A,B, 3A, 6A, S1A, S2) read
  as *mean of per-sample*; elsewhere *not stated*.
- **RNA-seq log2 fold change** is a DESeq2 estimate (by citation c26), so `no_formula`. For "−log10 (p value)" I
  proposed `negative_log10_p` (derived from `log10_fold_change` with a = 1). The tables do not say whether p is raw
  or BH-adjusted (labelled alternative). The day 2 threshold also differs between Methods/Fig. 5 (2.173) and Results
  (1.996), which the record reader already flagged.
- **Percentages** (`ratio_def`, positive / analysed cells): the gating denominator (live, single cells, or
  Hoechst-positive nuclei) is not stated. F2g viability has no stated calculation or value: `no_formula`.
- **S1A ">9000-fold"** is a lower bound over the day 5–6 peak. I set the derivation's output to it, but code cannot
  rebuild an inequality from absent inputs either way.
