## Record reader

- **Two large IC50 tables: one item per printed cell.** Supplementary Tables 1 and 2 print 54 and 87 IC50 values.
  I wrote one evidence item per (compound × cell type × exposure × parameter) cell, each anchored to its own
  extracted table row, rather than one item per parameter holding many values, because an item holding 29 rows
  could carry only one row's anchor. This makes 141 of the record's 198 items.
- **The "95% confidence interval" column holds a single number.** Both supplementary tables print one number under
  that header, while the main text prints intervals as two bounds ("95% CI, 9.13 to 234.2"). I recorded the number
  as its own value (`ci95`) and put one `suspected_error` per table on the first such value rather than on all 60.
- **IC50 cells equal to the top concentration tested.** Some cells print "50" or "100" with a dash for the interval
  where other cells of the same table print ">50"/">100". I recorded what is printed and flagged those values as
  suspected errors. For lapatinib, 72 h, cellular viability in hiPS-CM the table prints "100" and the text ">100 µM";
  both are recorded in one item (`ic50_table`, `ic50_text`) with the conflict flagged.
- **The top-concentration-tested column is not recorded as context.** It is a stated condition of each group, but no
  quote exists in which a compound name and its top concentration appear together (the tables extract column by
  column), so a group qualifier could not be anchored. The ">100"-style IC50 values carry it implicitly.
- **Cmax values are not evidence items.** The Cmax column of Supplementary Table 2 is a clinical property of each
  compound taken from the literature, not a measurement in this paper, so I recorded no items for it; the therapeutic
  index items in F6BD name it in their method.
- **Fig. 1e asterisks against the text.** The legend prints **p < 0.01 and ****p < 0.0001 while the text says gene
  expression was "comparable between days 14 and 21"; which genes carry the asterisks is not stated and the panel
  shows bars only. I wrote one item for the biomarker genes and one for collagen 1 A, with the conflict as a
  suspected error, and no per-gene values.
- **Fig. 4's n and first time point are printed twice and disagree** (text n = 3 / n = 4 at "day 14"; legend
  n ≥ 20 at "Day 14 + 24 hours"). I recorded the text's n (it is the n beside the values) and flagged both
  disagreements on all three items. Code's own check then calls ER integrity inconsistent (357 ± 166 vs 489 ± 330,
  n = 4, printed P < 0.01).
- **Low concentrations swapped between Fig. 2d and Supplementary Fig. 2** (0.3 µM sunitinib / 0.1 µM doxorubicin
  against 0.1 µM sunitinib / 0.3 µM doxorubicin) for the same 24 h treatments. The two legends are separate units
  (F2D, S2) with the groups as each legend prints them, and the swap is flagged on an S2 item.
- **Fig. 2a–c have no printed concentrations.** The legend gives none for the images; the text names only 100 µM
  sunitinib and "doxorubicin" without a concentration, so unit F2AC has a `sun100` group and a `dox` group whose
  treatment is just "doxorubicin", and the items use `stated_direction` (no values are printed).
- **Supplementary Fig. 3 prints three exposure times** (72 h for its images, 48 h for its "dose response curves"
  at a single 10 µM concentration), while the text cites it for 24 and 72 h exposures. I used the legend's 48 hours
  for the unit's `time_point`, flagged it on each item, and added a cross-reference.
- **`supplements` is "not stated" for the microtissues.** The endothelial and fibroblast expansion media list
  supplements (FCS, EGF, bFGF, IGF, VEGF, ascorbic acid, hydrocortisone, insulin), but those are the monocultures
  before tissue formation; nothing is stated about additions to the microtissue media, so I left the field unstated
  rather than carrying another culture step's words into it.
- **`incubator_atmosphere` is "not stated"** even though 5% CO2 is printed for the imaging stage: the field is the
  culture atmosphere and the paper states only the assay stage's setting.
- **`preparation` wordings are constrained by the anchor rule.** Each value has to appear in a quote, so the
  histology units use "formalin fixed paraffin embedded", the qRT-PCR unit "lysis with RLT buffer", the biomarker
  units "supernatant" and the imaging units "live". A plainer "intact tissue" is in no sentence of this paper.
- **`mechanical_load`, `pacing` and `transgene` are "none".** The microtissues are free-floating and spontaneously
  beating with no stimulation during measurement; nothing is introduced. This is an assertion of absence from
  "the cardiac microtissues are not attached to a solid surface" and the lack of any stimulation protocol.
- **Fig. 4's two groups differ only in `time_point`,** a quantity, so code currently reports "no field differs" for
  those three pairs; it should resolve when the vocabulary job maps the quantity.
- **Differentiation is by reference.** "Differentiation protocols and cell culture conditions were as detailed in Ma
  et al. 2011" (no entry in the reference list) carries differentiation factors, Wnt days, insulin day, confluency,
  hiPSC medium and coating. Purification, purity and purity method I left "not stated": the cells are commercial and
  the sentence does not cover them.
- **A citation whose content does not match its sentence.** "Compounds were initially formulated in dimethyl
  sulfoxide (DMSO) as a 1000x stock solution (w/v) as previously described24" cites a review of cardiac fibroblast
  characterisation. I recorded the citation with purpose borrows_method and no flag; the schema has no place for a
  mismatched citation.
- **Structure I wanted and the schema lacks:** a group for "all 29 compounds" (F5 and F6 analyse the whole panel at
  once, which I split into a `struct` and a `nonstruct` group so sensitivity and specificity could attach to the
  group each is computed from), and a way to record a ROC curve or a mechanistic fingerprint (an ordering of
  parameters) as a result; the fingerprints are only in claims and count items.

## Figures and data reader

### F1D (Fig. 1d)

- **No released data.** The paper's folder holds only the article and supplementary PDFs. No table gives the
  unstimulated biomarker concentrations.
- **Three raster panels read as `F1D_ctni`, `F1D_ckmb` and `F1D_fabp3`** (one embedded image on page 2, about
  300 dpi). The y axes are broken, so each is calibrated only on the labelled ticks below the break
  (cTnI 0–2000, CK-MB 0–10000, FABP-3 0–5000 pg/mL).
- **Points are not readable, so medians only (`countable: false`).** The legend gives n = >34 per unstimulated
  group.
  - cTnI and CK-MB: the markers merge into one solid band on the zero line.
  - FABP-3: about 15 markers per group are visible, and several touch.
  - So no n check is possible. The legend says the bars are medians.
  - Each median is read from the topmost line that spans the inside of the bar.
  - For cTnI and CK-MB that line is the marker band itself. The interval is the band's full height, so it is
    wide: cTnI about −1 to 56 pg/mL, and CK-MB about −141 to 127 pg/mL.
- **Medians read:** FABP-3 Day 14 is about 2157 pg/mL and Day 21 about 1183 pg/mL, both well above the LLOQ line.
  This agrees with "FABP-3 levels were detectable".
- **The LLOQ and ULOQ have no printed value.** They are drawn only as dotted lines. So "below the lower level of
  quantification" for cTnI and CK-MB cannot be checked against a number. The readings show only that the medians
  lie on the zero line.
- **Not read:** the stimulated (Dox 10 µM) groups. They are not listed for this job, and their fold changes are
  printed.

## Vocabulary agent

- **"cardiac microtissue" → *cell aggregate*, mapped without a synonym.** Here the microtissues are scaffold-free spheroids in
  ultra-low attachment plates. Other sources use "cardiac microtissue" for tissues anchored on pillars, so as a synonym it
  would be broader than its term.
- **"live" is flagged (*several conditions*).** The same word is the preparation for intact 3D microtissues (F3–F6BD, ST2)
  and for live 2D monocultures (S3, ST1). The vocabulary keeps these apart (*intact tissue* vs *live cells*), and one
  stated text gets one mapping per paper. The reader should write each unit's preparation as the paper names it.
- **"H9c2 cells" in `platform` is flagged (*not a context*), with a split request to `cell_line`.** It names a rat line from
  a cited study. No platform is stated.
- **Cardiac microvascular endothelial cells are not in CL.** Mapped to *cardiac endothelial cell* CL:0010008 with
  `no_ontology_term`. CL:2000008 *microvascular endothelial cell* would have been the other choice.
- **Salts.** Following earlier precedent (lidocaine hydrochloride, deferoxamine mesylate), the compound table's salts are
  adopted as the salt ids (Doxorubicin HCl, Sunitinib Malate and others). The text's "doxorubicin" and "sunitinib" stay on
  the free-base ids. In ChEBI the salt and its base are not in an is_a relation, so the ST1/ST2 groups and the text's
  groups will not match as *same*.
- **"Cisapride Hydrate"** is mapped to *cisapride* with `no_ontology_term`, because the hydration state is not stated.
  **"Narigenin"** is read as a misspelling of naringenin; no synonym was added for it.
- **Compound classes** ("structural cardiotoxins", "non-structural cardiotoxins", both together) are mapped to *chemical
  compound library* with a new qualifier `compound_class`, not flagged. Each group stands for a set of compounds each
  tested alone.
- **Four measures are flagged *several measures*:** "cardiomyocyte biomarker gene expression" (several genes),
  "severity of morphological and cardiac biomarker changes", "imaging parameters (ER integrity, ΔΨm and transmitted
  light)" and "α-actinin and cTnI protein expression".
- **Possible record errors (not fixed):**
  - F2AC_actinin, F2AC_ctni, F2AC_vimentin, S1_sarcomeres and S2_structural_proteins give the H&E method. These are
    IHC/IF stains of α-actinin, cTnI and vimentin.
  - `platform.plate` is written as a context-anchor field and not as a qualifier.
- **New measures:** *endoplasmic reticulum integrity*, *transmitted light image signal*, *cell-type composition judged by
  immunostaining*, *IC50 cut-off for classifying compounds* and *position of an assay's ROC curve* (under *assay
  predictivity*). The ROC child is *categorical* under a *dimensionless* parent, and code allowed it.
- **IC50 qualifiers.** Only `target` is set (the paper's parameter name). `response` is left out, so it becomes an
  assumption in comparisons.

## Formula agent

- **IC50s not written as derivations.** The ~200 IC50 items (ST1, ST2, F2E) come from four-parameter logistic fits and
  geometric means of replicate IC50s; neither the fits nor the replicate IC50s are printed, and curve fitting is outside
  closed-form algebra. Only F2E's two IC50s get a derivation: each printed IC50 is the geometric midpoint of its printed
  95% CI (sqrt(lo*hi)), via the proposed derived entry `geometric_mean_ci_midpoint`; code finds both consistent. The
  tables' single "95% CI" numbers (ST1, ST2) cannot be used this way.
- **Fold change formula.** Methods state F = (R1/R2) − 1 ("fold change relative to vehicle"), clipped to 0 when
  negative, and a "mean fold change" over ≥ 3 microtissues: mapped to `relative_change` with aggregation *mean of
  per-sample*. Whether the printed 40.5 / 268.5 / 18.2 / 19 / 92.3 / 10.3 include the −1 is unknowable without the
  concentrations; "F = R1/R2" is listed as an alternative. F1D prints one fold per marker over both days, and which
  day's unstimulated value is R2 is not stated.
- **F1D readings are medians.** R2 points at the unstimulated median readings, but chains use only `point` and `mean`
  readings, so code reports "no readings"; R1 (stimulated) was not read anyway. cTnI and CK-MB unstimulated medians sit
  on the zero line (BLOQ imputed as LLOQ/2), so a rebuilt fold from them would be meaningless.
- **Sensitivity and specificity** are mapped to `part_of_whole` (TP/(TP+FN), TN/(TN+FP)) with counts not stated.
  Observation for code: from Supplementary Table 2 (lowest of the three IC50s at or below 10 µM), 11 of 15 structural
  and 2 of 14 non-structural compounds pass, giving 73.3 % and 85.7 %, consistent with the printed 73 % and 86 %; no
  input type lets a derivation count table rows over a threshold.
- **TI counts.** TI = IC50/Cmax (ratio_def, per compound) is stated, but the TI values are not evidence items (Fig. 6B
  not read), and the counts (12, two, one) come from thresholding: `no_formula`. From Supplementary Table 2 the counts
  are 12 within 10-fold, 2 (clozapine, dasatinib) within 100-fold and 1 (isoproterenol) above, consistent with the text.
  The partition 12 + two + one = 15 and 14 + one = 15 are written as sums, but code reads "two" and "one" (printed as
  words) as not available, so both stay *cannot check*.
- **ΔΔCt** (F1E) maps to `ddct_relative_expression`; the output is printed only as "comparable", and neither
  amplification-efficiency assumption is stated.
- **hESC-CM sensitivity/specificity** (F6A) are values from reference 18: `no_formula`, by reference.
