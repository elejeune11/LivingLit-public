## Record reader

- **Methods paper, mostly not hiPSC-CM.** Units F2–F4 and S3 are CHO cells, F5c is hCS-derived astrocytes and neurons, and F1 has no stated cell type. I read every unit anyway. For CHO units the hiPSC-specific fields are `not applicable`. `species` is `not stated` for CHO because the paper never expands "CHO", so writing "hamster" would be an inference. `cell_line: CHO` is used even though the field's scope says hiPSC lines.
- **hiPSC-CM origin is not stated at all.** There is no differentiation protocol, no line, no citation; only "Fibroblasts for reprogramming were collected and de-identified". Every hiPSC field is `not stated`, not by reference.
- **Paired-measure factors (extracted vs in-cell).** In Fig. 2B/C each two-way ANOVA has a time factor and an "extracted vs fluorescence" factor, which compares two measures of the same samples. I wrote time as an omnibus over the five time groups. I wrote the measure factor as a groups item with its P and a note (F2B_source, F2C_source). The schema has no form for a test between measures.
- **Fig. 2C Tukey pairs** come only from brackets in the figure (16 h vs 0, 4, 8 h `***`; 16 h vs 12 h `**`). The figure doesn't say whether they refer to the extracted series, the cellular series or both. Fig. 5A pairs were also read from brackets (day 3 vs 1 `**`, day 3 vs 2 `*`). The Fig. 5A legend defines only `*P < 0.05`, so `**` is written `significant, threshold not stated`.
- **Fig. 2C P conflict.** The legend says "P < 0.05 between time points" and the text says "P < 0.001; two-way ANOVA". The legend is printed first, so it is `p`; the text P is in `p_values`. Fig. 6B is the same: the text says P < 0.01, the legend says *P < 0.05, and the figure marks `**`.
- **Fig. 6A per-gene t tests.** 48 genes were measured and 44 detected, but only the seven marked genes have a printed significance (gene names read from figure labels). I wrote one pair item for each of the seven, plus count items. I wrote no items for the 37 unmarked genes because no P is printed for them. "SCL2A4" is kept as printed (likely SLC2A4). The text calls phospholamban "FLN" (should be PLN); this is not recorded as a value.
- **Matched-gene count conflict.** The abstract and Discussion say 41/48, the Fig. 6C legend says 40, and 44 detected − 7 different = 37. 41 = 48 − 7 if the 4 undetected genes count as accurate. 40 is recorded as a suspected error (`matched_text` vs `matched_legend`). The Discussion's "(41/48)" is not written a second time.
- **R vs R²**: the text prints R = 0.89 and the legend prints R2 = 0.89. I recorded them as two values with different names (`r_text`, `r2_legend`), so code does not treat them as one value reported twice, and flagged a suspected error.
- **Seeding conflicts** (written as suspected errors on the context value):
  - HSP27 experiment: 100,000 (± 25,000) cells in Results vs 50,000 (±25,000) in Methods.
  - Astrocytes: "approximately 50,000" in Results vs 500,000–750,000 per device in Methods.
- **Sampling days vs culture days.** "Day 1…5" (Fig. 3, 5, 6D) are days of the sampling series, not culture days, so I wrote them as `time_point`. `day_of_measurement` is `not stated` (the CMs beat after 7 d on NS; the offset to sampling day 1 is not given).
- **Heat-shock day-1 group** has `treatment: none` taken from the timeline: the heat shock is applied at day 2 and day 1 is sampled before it. The paper does not state "none" for that group in words.
- **The F6ac negative control** differs from the extraction group only in "without the electroporation step". No field holds that, so it went to `other_conditions`; code will see no contrast between them.
- **F6b and S9 groups are gene sets** (matched/unmatched; plasma-membrane vs other), not sample groups, so their contexts are identical. The S9 reference group is not printed; I labelled it "other mRNAs (not printed)".
- **Sampling-region size** (200 × 200 μm, 100 × 100 μm) is a platform property that differs between units. I kept `platform` in the default and put region sizes in unit `other_conditions`, so that platform is not split per unit.
- **The electroporation pulses** (10–35 V, 20 Hz, 200 μs) are not pacing. `pacing` is `not stated`, and the pulse protocol is in item methods and F5c `other_conditions`.
- **Left out (model or computed, not evidence):**
  - Fig. 4C/D COMSOL model (≈9% extracted with six NS; its geometry is "20 × 20 × 1 μm" in the legend vs "20 μm in diameter" in the text).
  - Discussion's viability arithmetic (80% → 3 samples, 95% → 14 samples).
  - "≈1.1–1.4 cellular equivalents per sample".
  - Fig. S4 calibration linearity, the Fig. 1F single-cell window. (Fig. S6 was added once the SI was in the folder.)
- **Other suspected errors noted in cross_references:**
  - The text says RFP rose "at 3 and 4 d" in Fig. 2C (time points are hours).
  - The Fig. 5 legend says "for 4 d" (five days shown).
  - "7% and 8% GFP measured from the single-cell experiments" (Fig. 3 measured RFP).
  - The Fig. 2B key reads "Extracted RFP" for the GFP panel.
- **Table 1** (preamplification conditions) is a protocol table: I made it a unit with no items.
- **The Fig. 3 yield (7%, 8%) is printed twice in the text** (Results and Spatial Distribution). I wrote it once, because both copies are text and the spec's suffixes are `_text`/`_legend`/`_table`.

### Added file: pnas.201615375si.pdf (SI Appendix, Figs. S1–S9, Table S1)
- **S9 groups replaced.** Fig. S9 compares *matched against unmatched* genes on a "degree of confidence" per subcellular location; the P < 0.05 t test is for the plasma-membrane location. The first read's guessed groups `pm`/`other` are listed under `removed`, and `S9_localization` now compares `unmatched` with `matched`. Its measure now names the axis ("degree of confidence of plasma membrane localization"). This is not a frequency, so the vocabulary mapping of this item needs another look. The legend says 12 locations, but the axis shows 11; this is flagged on the new `S9_degree` item.
- **Calibrations not recorded as units:** Fig. S2 (ITP preconcentration "10,000 times"; GFP/RFP standard curves, n = 3) and Fig. S4 (intensity against concentration 0.25–0.02 pg/mL at 200 ms and 25 ms; n = 3, SD; ImageJ). They measure standards in a microfluidic channel, not cells on the nanostraw platform. As units they would also have to override the paper-wide `platform`/`substrate`/`measurement_medium`. I left them out, like the model outputs. Fig. S1 (fabrication) holds methods only.
- **Table S1 as unit ST1**, with one value per gene (`len_<gene>`). Unmatched/matched comes from boldface, read on the rendered page: CASQ2, HCN4, PPARGC1A, RYR2, SCL2A4, TGFBR2, VCAM1, the same seven as Fig. 6A. RYR2 and SMAD2 are also printed in the text (F6B items). They now appear in two items, so code's same-item suffix check does not pair them.
- **S3 now has time-point groups** like F2 (time_point/transgene moved from the unit to the groups). `S3_sister` was given those five groups so its context resolves. Fig. S3 shows 48 cells; Fig. 2 shows 38 (different cultures, so no flag).
- **S6 `preparation: dehydrated`**, worded from the legend (SEM). S6 now backs the main-text claim that NS did not break under beating (C40, restated by the legend as C41). C14 now also rests on S5, and C14 and C26 `presence` are now `follows`, since the figures are present.
- Fig. S8: the title says ΔCt, the body says "The Ct level", and the colour scale is 10–40. The heat map gene "ACTN" is "ACTN1" in Table S1. Both are left as printed. The heat-map values are image-only.
- The S7 unit reuses F5c's seeding wording "approximately 50,000" without repeating its suspected-error flag.

## Figures and data reader

- **F6ac: no points.** Fig. 6A (p. 7, vector) shows per-gene ΔCt as black/gray bars with SD error bars only; the page's vector objects in panel A hold lines and rectangles, no per-sample markers, so the n = 4 / n = 2 values behind the seven t tests cannot be read. Wrote `no_points: F6ac`, no script.
- Fig. 6C does plot individual points, but one per gene (extraction mean vs lysis mean), not per sample, so it gives no points for the F6A gene groups. It could serve F6C_correlation (R over 40 genes), which is not among the groups `figures-needed` listed.
- F6_negative/neg rests on Fig. S8, which is not in the folder (SI Appendix missing).
- No released data or table file is in the folder; no `data.yaml` rows.

### F6b (figure job)

- **Fig. 6B read (vector, p. 7, `figures/f6b_size.py`).** One circle per gene: 7 open circles ("Statistical Difference" = unmatched), 41 filled ("No Difference" = matched), 48 in all, matching the 48 genes. Open and filled markers each sit at their own category tick; the script fails if the fills do not separate them. The y axis is calibrated from the tick lines at 0–20000 nt (fit exact).
- **Matched count: 41 points vs "40 matched genes" in the Fig. 6C legend.** The 41 agrees with the abstract/Discussion "41/48", which suggests that the 4 undetected genes are plotted with the matched set (their sizes are known even without a ΔCt).
- **Spot checks:** the highest unmatched point reads 16,560 nt (RYR2 printed 16,562); the highest matched point reads 10,430 nt (SMAD2 printed 10,428). The unmatched points average 6,439 and the drawn mean line reads 6,435. The legend does not say what the error bar is; (SD of points / bar)² = 1.0 for both groups, so the bar looks like SD.
- **Audit artefact, not a reading problem:** `against readings` marks F6B_size/unmatched mean *inconsistent* because the record's `ryr2` value (16,562 nt; one gene, `kind: value`, group `unmatched`) is taken as the group's mean and compared with the mean of all 7 points. Either the record or the evidence code should keep a single-gene value out of the group-mean comparison. I did not edit record.yaml.
- **P:** the legend says *P < 0.05 and the text says P < 0.01. Pooled t on the read points gives P ≈ 0.006–0.013 (`points to P`: close).
- No released data or table holds the gene sizes (Table S1 is in the SI, which is not in the folder).

## Figures and data reader (unit S9)
- Fig. S9 (localization of unmatched mRNAs; item S9_localization, groups pm/other) is in the SI Appendix, which is
  not in the paper folder (record `source.missing`). No script written; the unit is marked `no_points` in figures.yaml.
- The main text gives only "unmatched statistically more often (P < 0.05; t test) (Fig. S9)"; no counts, frequencies or
  n per group are printed, so no data.yaml rows either. Re-read this unit if the SI Appendix is added.

## Figures and data reader (unit F6d)
- **F6d: no points.** Fig. 6D (p. 7, vector) shows Ct for 18 genes as grouped bars (Day 1, 2, 3) with error bars
  ("SD of technical duplicates"). In the panel, the vector objects are 132 single lines, 54 three-stroke error bars
  (18 × 3) and 41 rectangles, with no circles or other marker shapes, so no per-replicate values can be read. The
  items involved are F6D_ct d1/d2/d3. Wrote `no_points: F6d`, no script. Fig. 6E is a microscopy image.
- The "15 of 18 consistent" claim (F6D_consistent) has no printed test or criterion. The bars alone cannot verify it
  under a points-only check.
- No released data or table file is in the folder (SI Appendix missing), so no `data.yaml` rows.

## Vocabulary agent

- **CHO not in the pinned Cellosaurus index.** The index loads human lines only, so `lookup cellosaurus CHO` finds
  nothing. Added `cell_line:cho` through `adopt_own`, following earlier non-human lines (Vero, NIH 3T3, C2C12, H9c2).
  Units F2–S3 (CHO cells) record `species: not stated`. The line is Chinese hamster, so the reader may want to re-read
  species. I did not fill it.
- **Flagged time points.** I flagged `before sampling` and `after sampling` (time_point) as *not a context*. They are
  relative times with no number, and time_point takes a printed time or the state *baseline*. The Fig. 4 legend
  prints "immediately after sampling".
- **Flagged measures (several measures).** `normalized GFP` and `normalized RFP` cover both the extracted series and
  the in-cell series. The Fig. 2C brackets do not say which series they refer to. `extracted GFP against GFP in cell`,
  `extracted RFP against RFP in cell` and `extracted and cellular GFP/RFP` each name two or more measures.
- **New measure family for nanostraw sampling.** Added `measure:extracted_protein_amount` (mass) and its child
  `extracted_protein_concentration` (HSP27 by ELISA of the extraction buffer, pg/ml). I kept these apart from the
  secreted and released protein levels. `extraction yield` maps to the extracted amount with `expressed_as: normalised`
  and `normalised_to: total cellular RFP`, following the rule against relative_* terms. I was unsure whether yield
  deserves its own term.
- **In-cell reporter in pg.** I added `measure:intracellular_reporter_mass` under `reporter_fluorescence`. It is a
  mass from calibrated fluorescence, so its dimension (mass) differs from the parent's (dimensionless).
  `GFP lost from cells` maps here, because its values are a before–after difference (fg, %).
- **Gene counts.** `genes detected` and `mRNA signal` (negative control, no detectable signal) map to a new child
  `panel_detected_gene_count`. The parent's definition is per sequencing library and does not fit a 48-gene qPCR
  panel. `genes accurately quantified`, `genes with consistent expression` and `frequency of statistically unmatched
  mRNA` share a new `gene_criterion_count` with a `criterion` qualifier. That term mixes counts and a frequency; the
  key requires `measure.expressed_as`.
- **Ct value (F6D_ct)** maps to gene_expression with `scale: Ct`. The item pools 18 genes, so it names no gene, and
  Ct is a raw cycle number, not the relative level that gene_expression's definition describes. I was unsure whether to
  flag it as *several measures* instead.
- **ΔCt items** map to gene_expression with `scale: ΔCt`, `normalised_to: GAPDH`, `expressed_as: normalised`. The
  gene `SCL2A4` is kept as printed (the record flags it as a suspected error, probably SLC2A4).
- `RFP plasmid` maps to transgene:rfp with the qualifier `vector: plasmid`; I added no synonym, so the vector is kept.
- `astrocyte morphology` maps to cell_morphology with no `feature`, because the paper names none.
- **Possible record issue:** the F5c seeding density (≈50,000 in Results, 500,000–750,000 in Methods) is already
  labelled by the reader.

## Formula agent

- **Code does not know mass units.** `numbers.SI` has no fg or pg (nor ng or µg). Every mass ratio here (the F3
  yields, F4 lost_pct) is therefore rebuilt 1000× off and reported *inconsistent* with a constant-factor flag. The
  inputs are recorded as printed. Once fg = 1e-18 kg and pg = 1e-15 kg are known, my arithmetic gives these rebuilt
  values, all within printed precision: 7.06 % (printed 7 %), 7.5 % (8 %), 5.67 % (6 %) and 720 fg (printed 680,
  interval 480–960). This is a code gap, not a paper problem. The unit "cells" on n is also not known, but it is
  harmless (factor 1).
- **Collection efficiency "∼30%".** 230/680 = 33.8 %, and code judges it *inconsistent* at the printed digit. The spec
  does not say whether "∼" should widen the interval.
- **GFP lost (680 fg)** is taken as 24 × (0.50 − 0.47) pg, through the proposed `total_change_from_means` (derived
  from `mean_def`). n = 24 comes from F4_spots ("these 24 cells"), but the Fig. 4 legend gives 26 cells in the
  region. I mapped "6% of the initial" to L/(n·m0) = 5.7 % and kept (m0 − m1)/m0 = 6.0 % as a labelled alternative.
- **Fig. 2 normalisation.** The sentence "normalized to the highest value in each run" is printed for Fig. 2B. I
  assumed it also applies to the Fig. 2C RFP series. No values have been read, so all four derivations are *cannot
  check*.
- **HSP27 "about five times"** (F5A_d3_d1, F5A_d3_d2). An `item` input cannot name a group (code reports "0 values
  for group None"), and the spec gives no way to point an item input at a group other than the derivation's own.
  Fig. 5A has no readings in any case.
- **Calibrated masses** (F3, plus the F4 cell and buffer masses) are written as no_formula. The method is printed:
  concentration from a linear curve, times area, times an assumed 2 µm height. The curve (Fig. S4) and the per-cell
  intensities are not printed.
- **Left out.** I wrote no ΔCt derivations (normalised to GAPDH, baseline 40 cycles). The F6A gene items carry no
  ΔCt or Ct values, only P. For the matched-gene count, 48 − 7 = 41 fits the abstract (see the record reader's
  note), but the subtraction is not stated, so I wrote no derivation. F6C R is no_formula because the library has no
  correlation entry.

## Vocabulary agent (supplement re-map, vocabulary 325)

- **Re-map.** The earlier edits were already applied, so they are kept as they were. I removed the mapping for
  "frequency of statistically unmatched mRNA" because the re-read record no longer states it. The time_point flags
  ("before sampling", "after sampling") and the five *several measures* flags still stand.
- **"dehydrated" (S6 preparation).** The Methods say the SEM samples were fixed (2 % glutaraldehyde with 4 % PFA),
  dehydrated in ethanol and critical-point dried. I added `preparation:dried_fixed_cells` under `fixed`. I added no
  synonym, because "dehydrated" alone could equally mean a cell-free dried material.
- **ΔCt (S8).** The legend prints "ΔCt", then "The Ct level", and the colour scale runs 10–40, which looks like raw
  Ct. I mapped it as printed (scale ΔCt). The reader may want to re-check which one the heat map shows.
- **Fig. S9.** Both items are mapped to a new annotation-based measure (`gene_product_localisation_confidence`).
  S9_degree spans 11 compartments, but its legend says 12. It is mapped without a compartment, as the pooled heat
  maps are, and is not flagged as *several measures*. That call is borderline.
- **MAP2 vs hGFAP::eGFP.** I mapped this to `staining_colocalisation`, although one of the two signals is a reporter's
  own fluorescence and not immunostaining.
- **"RFP expression" (S3).** The item is the onset of visible RFP. I mapped it to reporter fluorescence presence;
  the timing sits in the groups' time_point.
