## Record reader

- **Hypoxia as a field.** The O2 level during the exposure is in `incubator_atmosphere` ("21% O2", "5% O2", "1% O2"), and the exposure length in `time_point` ("4 hours" … "24 hours"). The "0h" control in Figs 1F, 2F and 2G is the 21% O2, 24 h group (Figs 1E and 2E label it that way), so the pairs 16 h against 0h differ in both fields. Fig. 3E's 0 h point is `time_point: baseline`. How the hypoxia was made (a hypoxia incubator for 5% O2, a GasPak EZ Pouch for ~1% O2) is not recorded: no field holds it, and it would apply only to some groups.
- **Media as context.** Each medium is split into `cm_medium` (basal medium, with glucose as a qualifier), `supplements` and `culture_calcium_mM`, read from Supplementary Table 1. For MM, the table gives 0 mM glucose in the basal DMEM plus 3 mM D-glucose as a supplement, and I recorded it that way. The media names do not agree across the paper:
  - the main text has DMEM-Glu/L, RPMI-Glu/B27, RPMI/B27 and RPMI-Lac/L;
  - the supplementary PDF table has RPMI-Glu/L and RPMI-L;
  - the .docx has RPMI-Glu and RPMI.

  I matched RPMI-L (Supplementary Figs 1 and 3) to the table's RPMI-L row (0 mM glucose, B27), which is the same as RPMI/B27.
- **RPMI-Lac/L composition conflict.** The text gives "0 mM glucose, lactate, 10% KOSR". The table gives sodium L-lactate, chemically defined lipid concentrate and insulin, with no KOSR. I used the table and put a `suspected_error` on the supplements value.
- **Fig. 4B medium.** The legend says RPMI-B27, while the panel title and the text say RPMI-Lac/L. I read it as RPMI-Lac/L and logged a cross-reference. Supplementary Fig. 3B ("Mature RPMI-L") may be the same cells, but I read it from its own label.
- **Fig. 4E non-MM values.** The text gives non-MM TUNEL values (1.18, 10.6 vs 1.1%; P > .05) without naming the medium. I attached them to the RPMI-Lac/L groups because the 10.6% bar and the P=0,2 label are there. This is a judgement made from the figure.
- **Fig. 3F P=0,051.** The label sits by the 5% O2 point at 4 h, and its reference group is not printed. I recorded it against 0 h. The single asterisk at 24 h is recorded for both 5% and 1% O2, whose points overlap.
- **Asterisk-only pairs.** Figs 4, 5E, 5C, 5G and Supplementary Fig. 3 print only asterisks. Each item's p is the legend threshold for its mark, anchored to the legend. Unmarked bars are recorded as measurements, or as pairs with `stated_direction` where the text speaks to them. Fig. 5 uses a two-way ANOVA (legend) on one-factor designs (three groups).
- **Conflicting P.** Fig. 2D: the text says P < .01, the figure shows *** (P < .001). Both are recorded, the second in `p_values`. Fig. 2G: the figure shows one asterisk, but the Fig. 2 legend defines only ** and ***. The P comes from the text (P < .05).
- **n.** For Seahorse, the Methods say "1-2 biological replicates, with each replicate consisting of 5 technical repeats", while the legends say "2 biological replicates, 1-2 technical replicates (n = 5)". This is recorded as a suspected error. Some panels have no n: Figs 4E, 5C and 5G, and Supplementary Figs 2 and 3.
- **Day of measurement.** It is stated only as "day 40", for Fig. 2G and for Fig. 4 ("40 days after differentiation"). I carried it to Fig. 4D–E because the legend says those are the cells used in metabolic profiling. MM measurement days elsewhere (d40–d60 in the schematics, image only) are left as *not stated*. For non-MM cells, "hypoxic conditions at day 20" is kept as an `other_condition`, not as the measurement day.
- **Fig. 2E–F time points.** The legend names 8 h, but the figure has no 8 h group. Fig. 4's legend names short-term hypoxia (4 h), but panels A–C show only 24 h. Both are recorded as cross-references. The Discussion's claim of decreased respiration "after 4 hours of hypoxia" therefore has no evidence.
- **Lactate.** The Methods say lactate was measured, but no lactate data are shown. The two Discussion sentences about lactate production contradict each other. Both are recorded as claims, with presence judged *does not follow*.
- **Fig. 1E / 2E Triton X-100 controls.** The Fig. 1 controls are groups, because the text states "100% cell death". The Fig. 2E Triton panel has no value and is not a group.
- **disease_model and genotype** are *not stated*. The hypoxia is the experimental exposure, not a modelled disease of the lines, and the paper does not call either line healthy or a control.
- **Supplementary Table 1** is not a unit, because no item rests on it. It feeds context anchors only. Its PDF and .docx versions differ: the .docx adds 25 mM glucose for DMEM-Glu/L.

## Figures and data reader

- **F1BD (Fig. 1C), items F1C_actn1 and F1C_ctnt (group F1_cm).** There is no released data. Supplementary Table 1 (.docx) holds media compositions, not Fig. 1C values.
- **Fig. 1C** (p. 5) is a raster image: it has no vector objects, and its tick labels are drawn as pixels. `figures/fig1c_flow.py` reads it. The y axis is calibrated from the 7 tick marks found in the render, paired with the printed labels 100 to 40 (top to bottom).
- **Points not readable.** In each column, one dot lies almost entirely under the mean line and another sits on the upper SEM cap. The markers therefore do not each stand alone (02-audit, Limits of reading). Each column appears to hold 8 dots, which matches the legend's n = 8. That count was made by eye and is not stored.
- **Read instead:** the mean line and the upper SEM cap of each column (ACTN1 83.83 / 85.09 %; cTnT 83.65 / 84.95 %). They are stored as bar readings with countable: false. No check that uses points is possible for these items.

## Figures and data reader (F1EF)

- Panel: Fig. 1F (p. 5, raster; the whole Fig. 1 is one embedded image of about 410 dpi). Fig. 1E is micrographs.
- No released data or table gives the EthD1/calcein AM ratios; Supplementary Table 1 holds media compositions only.
- Not readable for points: in all 20 groups (4 media x 0/4/8/16/24 h) the markers near 0 merge into clumps and some
  sit under the bar outlines, so no group shows its 8 markers (legend n = 8) standing alone (02-audit, Limits of
  reading). Recorded as `no_points: F1EF` in figures.yaml with that reason; no script written.
- Judgement: the panel does plot points, so `no_points` here means "no readable points", not "no points plotted".
  Bars and SEM whiskers could be read, but no check uses a bar mean, so they were not.
- The printed RPMI-Lac/L means (0.02 ± 0.005 vs 0.11 ± 0.004, Results p. 1043) stay text values in the record.

## Figures and data reader (F2EF)

- Panel: Fig. 2F (p. 6, raster; the whole page is one embedded image of about 258 dpi). Fig. 2E is micrographs.
- No released data or table gives the EthD1/calcein AM ratios; Supplementary Table 1 holds media compositions only.
- Not readable for points: in all four groups (0h, 4h, 16h, 24h) markers lie under the black mean line and SEM
  whiskers; in 24h the black markers merge with them, and in 0h and 4h markers around the mean touch. No group's
  markers stand alone (02-audit, Limits of reading). Recorded as `no_points: F2EF` in figures.yaml; no script written.
- Count mismatch (by eye, not stored): the legend gives n = 15, but the 24h column seems to show more than 15 markers
  (about 22). The other columns look close to 15. This may be a legend error or per-image points; worth a record note.
- The printed 16h and 24h means and SEMs (1.78 ± 0.14, 1.83 ± 0.15) stay text values; 0h and 4h have no printed value.

## Figures and data reader (F2G)

- Panel: Fig. 2G (p. 6, raster; the whole page is one embedded image). Script `figures/fig2g_ldh.py`, crop
  [335, 343, 410, 440]. No released data or table gives LDH values; Supplementary Table 1 holds media compositions only.
- Read 4h only (the one group figures-needed lists): its five yellow markers are drawn on top of the black mean line
  and SEM whiskers, so each is a whole, separate blob of equal area (84–88 px at 300 dpi). Counted 5 = legend n = 5.
  Points 43.03, 27.99, 25.02, 25.00, 24.98 U/L; their mean (29.20) matches the plotted mean line (29.20), and the SEM
  implied by the points (about 3.5) matches the upper cap (32.68). The audit's n-from-error-bar check gives 5.1.
- Judgement: the two lower 4h markers overlap the mean line and lower cap, but they are drawn over them, unlike Fig. 2F
  where markers lie under the lines. I treated these markers as standing alone.
- Not read: 0h (the five red markers touch in one row) and 24h (black markers lie on the black whisker). Their means
  and SEMs are printed in the Results text (25.0 ± 0.01, 39.4 ± 5.8).
- y tick labels are raster: values taken from the printed labels (0–80, step 20), and tick marks located in the render.

### Supplementary Fig. 1 (unit S1, figure figs1_beating)
- Read: vector scatter, p. 1 of the supplementary PDF. MM 21% O2 24h and MM 1% O2 24h only (the groups
  figures-needed lists); RPMI-L groups not read. Each marker is a separate filled vector circle, so all are counted.
- Counted points vs printed n: 12 and 12, matching n=12.
- The mean of the 12 read MM 21% points (54.7) is ~1.5 beats/min below the plotted mean line (56.2); for MM 1% they
  agree (24.5 vs 24.4). No marker is hidden as a separate object; the difference is left as read.
- One MM 1% marker sits at 0 (read -0.0005); kept as read.
- No released data file holds these values (Supplementary Table 1 is the media composition table).

## Figures and data reader (F5BC)
- Fig. 5C (EthD1/calcein AM ratio, p. 10) is a raster dot plot. Not read: in each group some markers lie under the
  black mean line or SEM caps (grey, blue) or touch and merge with each other (grey pairs; red clumps). Recorded as
  `no_points` in figures.yaml with no script, following F1EF and F2EF. Fig. 5B is micrographs.
- No released data hold these values; Supplementary Table 1 (.docx) is the media composition table.
- The Fig. 5 legend gives n = 5 only for D-F, so no n is printed for C. By eye, about 12-16 markers per group are plotted
  (not a result). The method's "averages of 5 images per condition" does not give n either.
- The Nec-1 fold change printed in Results (0.47 ± 0.06) is the only value for C.

## Figures and data reader (S3)
- Supplementary Fig. 3 (supplementary PDF p. 3) is a vector figure. Not read: the bar panels of A and B show mean bars
  with SEM whiskers only, and the OCR time courses show mean markers with SEM whiskers per time point; no individual
  wells or replicates are plotted. Recorded as `no_points` in figures.yaml with no script.
- No released data hold these values; Supplementary Table 1 (.docx) is the media composition table. The legend gives no n.

## Vocabulary agent

- **Supplements vary between groups.** The scope of `supplements` says "the same across compared groups". In this paper the media (DMEM-Glu/L, RPMI-Glu/B27, RPMI-Lac/L, MM) differ in their supplements, and those differences are the contrasts. I mapped them as stated. The reader may prefer to record the energy substrates (lactate, glucose, lipids) as `treatment` or as `cm_medium` qualifiers. I did not change anything.
- **RPMI-Lac/L supplements.** I mapped the wording of Supplementary Table 1: lactate, lipid concentrate and insulin. The main text instead gives "0 mM glucose, lactate, 10% KOSR". The record already carries this conflict as a `suspected_error`. KOSR is not in the mapped value.
- **Chemically defined lipid concentrate** existed only as `treatment:chemically_defined_lipid_concentrate`. Own ids belong to one field, so I added `supplements:chemically_defined_lipid_concentrate` with adopt_own. One product now has own terms in two fields. This should go to the cross-field duplicate check at the re-map checkpoint.
- **Necrostatin-1 is not in the pinned ChEBI.** The search finds only Nec-1s (CHEBI:167705), which is a different compound. I added it with adopt_own as `treatment:necrostatin_1`, with the synonym Nec-1.
- **D-glucose.** I adopted CHEBI:17634 for `supplements` because the table says D-glucose. The id was already adopted in `treatment`. I did not use the broader glucose (CHEBI:17234), so both ids are now in `supplements`.
- **LDH in media** is mapped to `enzyme_activity` (lactate dehydrogenase, absolute), because the values are in U/l from an activity kit. It is not mapped to `released_protein_level`, but either reading can be defended.
- **"glucose concentration in media"** is mapped to `spent_medium_concentration` (component glucose), not to `glucose_consumption`. The text calls it "glucose consumption", but the plotted values are the concentrations left in the medium.
- **"fixation"** is a word for a process. I added it as a synonym of `preparation:fixed` (PFA-fixed cells), and "collected media" as a synonym of `preparation:collected_medium`.
- **TOMM20 intensity/nuclei** is mapped to `staining_signal_per_cell` with protein TOMM20, `expressed_as: normalised` and `normalised_to: nuclei`.
- There are no flags and no split requests. No measure was added, so I wrote no standing keys: every measure used already has one.

## Formula agent

- **Proton leak as stated is oligomycin OCR minus FCCP OCR.** I wrote it as printed (`leak = o - f`) and mapped it to `mito_stress_test_partition` (`leak = o - n`). Code reports "inconsistent with model". The record already has a `suspected_error` here: after FCCP the OCR is above the oligomycin OCR, so the stated leak would be negative. Observation for code, not a correction.
- **Spare respiratory capacity as stated is FCCP OCR minus (first-time-point OCR minus rotenone/antimycin A OCR)**, which is `f - b + n`. The usual definition is maximal minus basal, which is `f - b`. No library entry covered spare capacity, so I proposed `mito_spare_respiratory_capacity` (derived from `mito_maximal_respiration`, `mito_basal_respiration` and `difference_from_reference`). The gate accepts it. Once it is applied, the stated formula should be flagged against it, unless n = 0. The paper may simply have worded the standard calculation badly.
- **Non-mitochondrial respiration** is "defined as the OCR after rotenone and antimycin A infusion". This is a reading of the normalised trace, not a computation, so I wrote no derivation for the `*_nonmito` items. Only the per-cell normalisation applies to them, and I recorded it once per OCR item (`F4_ocr`, `F5E_ocr`, `S3_unmarked`), not on every parameter item.
- **Inhibitor concentrations.** The paper prints "2.5 mM" for oligomycin, FCCP and rotenone/antimycin A. These are about 1000 times the usual µM working concentrations, so it is probably a unit slip. I quoted them as reported values for the model assumptions; there is no numeric limit, so code gives "reported". No FCCP titration is stated, so "uncoupler at the concentration giving maximal respiration" is reported only through this concentration.
- **No OCR values are available.** Fig. 4, Fig. 5D–E and Supplementary Fig. 3 have no readings and no printed parameter values, so every Seahorse derivation is a symbolic check only. All Seahorse inputs are `not_stated`, per sample.
- **Fold-change references.** For Fig. 2F, "compared to normoxic" is taken as group F2_0h (21% O2 24 h). For Fig. 5C, "non-Nec-1-supplemented controls" is taken as F5C_1 (1% O2 24 h, no Nec-1), not F5C_21. Whether the reference is a group-mean constant or each experiment's own control is not stated: I wrote two labelled alternatives with aggregation `not stated`.
- **What Fig. 2F and Fig. 5C plot is unclear: the raw ratio or the fold change.** The printed values are fold changes, but the items without printed values (`F2F_4h`, `F5C_hyp`) carry only the count-ratio derivation. If the panels plot fold change, those items should also chain through a fold derivation.
- **TOMM20 intensity/nuclei** has no stated quantification method, and the axis label is raster text that cannot be found as an anchor. I marked it `no_formula`.
- **Percentages of positive cells** (TUNEL, Ki-67, ACTN1, viability, Triton 100 %) get `fraction_bounds` on their means, but no derivation. The methods state no counting formula, and the flow percentages come from instrument gating. The EthD1/calcein AM ratio gets no bound, because it is dead over live cells, not a part of a whole.
- **Beating rate:** contractions are counted over 10 s and reported per minute, which is a factor of 6 that the ratio leaves implicit. There is no printed output, so nothing is judged.
