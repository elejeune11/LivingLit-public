## Record reader

- **The supplementary files sit inside a zip.** The paper's folder holds `main.pdf` and
  `kfw227_Supplementary_Data.zip`; Supplementary Tables S1–S3 (three .xlsx) and Supplementary Figure S1 (a .tif) are
  inside it. The gate's text extractor and `read_cell` both resolve paths against the paper's folder, so neither a text
  anchor (`file:`) nor a `dataset cell` anchor can reach them. I anchored every supplementary-table value and the
  compound names with `kind: unit` (quote = the printed header or row cell, `where` naming the file inside the zip),
  which is the schema's provision for values that are not extractable. The spec does not say what to do with an
  archive; if zips are to be read, either the gate should look inside them or the folder should be unpacked.
- **µ, ± and ° are destroyed by both extractors.** pdftotext and PyMuPDF both render µ as "l", ± as "6" and ° as a
  control character, so no quote containing them can be found. Every anchor therefore stops short of those characters,
  and two stated context values lost part of their wording: `seeding_density` is "500 cells" (printed "500 cells per
  40 µl") and the IonOptix `temperature` is "35.5" (printed "35.5 ± 1 °C"). I did not write the mangled glyphs into a
  quote, because a quote is supposed to be the printed text.
- **`preparation` has no printed wording.** Nothing in the paper says "intact tissue"; I used the paper's own words
  ("microtissues", and "lysed in RLT buffer" for the qPCR unit) and left the mapping to the vocabulary agent.
- **Fig. 1A–D (immunofluorescence) is not a unit.** The panels show staining with no number and no test, so there is no
  evidence item for them; the claim about markers rests on the Fig. 1E qPCR items only. The same applies to Fig. 3
  (workflow illustration) and Fig. 4 (a representative trace and three optical-flow images).
- **What the Fig. 1E asterisk compares is not stated.** The legend gives the fold change relative to adult heart
  tissue and marks PECAM with "*" with no threshold and no named comparison. I wrote each gene as a pair against the
  adult left ventricle group, with `p: significant, threshold not stated` for PECAM; the Methods state only "T-tests
  … were performed using Graphpad Prism", with no paper-wide threshold.
- **Fig. 2C has a direction but no values.** The frequency–amplitude relationship is stated across four groups
  ("as the frequency increased, the amplitude … decreased") with no pair printed, so I wrote one measurement item over
  the four groups carrying `stated_direction: down`. The spec words `stated_direction` for a condition against a
  reference, which does not fit a trend across several groups.
- **A printed comparison that crosses two measurement systems.** "This basal beat rate was not statistically different
  from data generated using the IonOptix" compares the imaging assay with the IonOptix assay. Groups must belong to one
  unit, so I made a text unit `TXT2` whose two groups differ in `temperature` (37 °C against 35.5); the real difference
  is the instrument, which is an item's `method`, not a context field.
- **Supplementary values as printed.** The .xlsx cells hold full machine precision but are formatted "0.00"; I wrote
  the displayed two-decimal form, which is what a reader sees and what the Discussion prints (verapamil 0.17,
  dobutamine 1.87). The cell's stored precision is not recorded anywhere.
- **The "95% confidence interval" column holds one number per compound**, not a pair of limits; recorded as printed
  with a `suspected_error` on the item.
- **Conflicting printed values and n**, all recorded, none chosen: verapamil peak count IC50 0.51 (Results) against
  0.17 (Discussion, and the table); dobutamine EC50 0.9 (Results) against 1.87 (Discussion, and the table); quinidine
  7.02 and milrinone 48.48 (Results) against 17.95 and 67.07 (table); n = 263 (text) against n = 4 (Fig. 5 legend);
  n ≥ 3 (text) against n > 3 (Fig. 2 legend); n = 4 (text) against n = 3 (Fig. 8 legend). The Results/table
  disagreements for quinidine and milrinone sit in different units, so code will not compare them; only the two the
  Discussion repeats are inside one item.
- **`treatment` for whole-panel units.** Fig. 7, Fig. 8A–B and Fig. 8D are computed over the whole compound panel
  rather than one exposure, so their unit `treatment` is "42 compounds" or "29 inotropic compounds" rather than a
  molecule. A vocabulary flag is the likely outcome; the schema has no way to say "a panel of compounds".
- **The ROC and therapeutic-index items have no group.** Sensitivity, specificity and the counts of detected compounds
  are properties of the assay over the panel, so their values carry neither `group`, `between` nor `over`.
- **Supplementary Table S2 is cited twice for different things.** Methods cite it for the TaqMan probe list, which is
  not in the folder (listed in `source.missing`); the Results cite it for the compound potencies, which is what the
  file holds. Recorded as a cross-reference. Two further cross-references: the text calls the optical-flow contraction
  and relaxation peaks Figure 3B and 3D (they are Figure 4B and 4D), and the text swaps Fig. 1B and 1C against the
  legend.

## Figures and data reader (F2AC)

- **Fig. 2C has no individual points.** Page 6 is one raster image; panel C plots amplitude (nm) for SB, 1, 2 and 3 Hz
  as black bars with upward SD error bars only (legend: n > 3, mean ± SD). Recorded under `no_points` in
  `figures.yaml`; no script written. Fig. 2A is a single representative trace and gives no group values.
- **No released data holds these values.** The supplementary .xlsx files (File010–012, inside the zip) list compounds,
  top concentrations and peak-count/ATP potencies, not frequency-response amplitudes. No `data.yaml` rows written.
- Counted points vs printed n: not applicable (no points drawn).

## Figures and data reader (F6)

- Fig. 6 (page 10) is a raster image. The amplitude panels E-H show the four item groups. Each concentration has one filled circle: the mean of n = 4, with SD error bars, under a fitted curve. No individual microtissue points are drawn, so the unit is recorded under `no_points` with no script and no readings.
- Released data: the three supplementary .xlsx files (File010-012) give drug classes, top concentrations, peak count IC50/EC50 with 95% CI, and ATP IC50. None of them gives amplitude, so no `data.yaml` rows serve F6's amplitude items. The F6 peak count IC50/EC50 items are printed in the Results text.
- Unsure: the per-concentration means on the curves could in principle support the stated directions (verapamil and quinidine down; dobutamine and milrinone up). Following the brief, means with error bars are not read. Some panels look non-monotonic (milrinone H: about 160% at 10 µM, about 113% at 30 µM), so a mean-based direction would have been ambiguous anyway.

## Vocabulary agent

- **Platform "cardiac microtissue"** mapped to *cell aggregate* (a scaffold-free spheroid in ULA round-bottom wells). I added no synonym: other sources use "cardiac microtissue" for tissues between micropillars, so the synonym would be broader than the term.
- **cell_types "hiPS-CMs + hCMECs + hCFs"**: CL has no cardiac microvascular endothelial cell, so hCMECs map to the broader CL:0010008 *cardiac endothelial cell* (*no ontology term*). The same applies to endothelial_cell. An earlier paper's synonym maps hCFs to CL:2000066 (*cardiac ventricle fibroblast*). Here hCFs are PromoCell human cardiac fibroblasts, not stated as ventricular, so I mapped them to CL:0002548, as stromal_cell matches. Code would give the other id if "hCFs" stood alone.
- **preparation "lysed in RLT buffer"** mapped to *RNA extract* rather than *lysate*. RLT is the RNeasy lysis buffer, and the next sentence says total RNA was extracted. Mapping it to *lysate* would have made a false preparation confound against the adult LV "total RNA" group.
- **Flag (two fields in one)**: preparation "canine ventricular myocytes" names a species and a cell type. The canine "other study" group in F8AB also inherits cell_types (hiPS-CMs + hCMECs + hCFs) and platform (cardiac microtissue) from the default context, which contradicts it. The monolayer group inherits the default cell_types and medium, and the adult LV group of F1E inherits the default cell_types, cm_medium and dissociation reagent. I think the reader should state those groups' context fields (or *not stated in this source*) rather than inherit them.
- **Flags (several conditions)**: treatment "42 compounds" (F7) and "29 inotropic compounds" (F8AB, F8D) name whole panels.
- **Flag (several measures)**: "peak count IC50/EC50" (ST2, ST3) is an IC50 for some compounds and an EC50 for others. The reader could split it into two items by direction, or per compound.
- **AZ1–AZ9**: one own term, *internal drug candidate, structure not disclosed*, with the qualifier `code`. Unsure: another AZ paper's "AZ1" may be a different compound, but code compares only the term and the code text.
- **Misspellings**: the tables print "Levosimenden" and "Amoxacillin". I mapped them to CHEBI:50567 and CHEBI:2676 without synonyms, because the words appear only in the supplementary .xlsx, which the gate does not read.
- **"number of contraction transients"** (the paper's peak count over a fixed ~11 s window) is mapped to *contraction frequency*, with no synonym added. Unsure: it is a count per recording, not per minute.
- **Contraction amplitude**: "amplitude of the contraction transients" (IonOptix edge detection), "transient amplitude" and "peak amplitude" (optical flow) all map to *image-based contraction amplitude*, with the metric as qualifier. EC50/IC50 items use `response` "peak amplitude" or "peak count".
- **"correlation of pIC50 (r2)"** covers two correlations (canine sarcomere shortening, monolayer calcium flux), so the qualifier `measures` is left out. The values do not carry it either.
- **F8D "inotropes detected within a therapeutic index of 30-fold"** maps to *number of screen hits* with the criterion "within 30-fold". The item's values also hold the count within TI 100 and the count not detected, which are other criteria. I think the reader should split them.
- **GAPDH mRNA expression** is plotted although GAPDH is the endogenous control. It is mapped as recorded.
- **New terms**: *assay sensitivity* and *assay specificity for compound effects* (under *assay predictivity*), and *dog* (NCBITaxon:9615). Their keys copy the parent's key (platform@1, species, method, drug_class). They leave out treatment, genotype and disease_model: these are assay-performance measures over a compound panel, not functional measures of a tissue.

## Formula agent

- **Counts are taken as rounded numbers.** `F8D_ti30.remaining` (the paper's "remaining 4") rebuilds as 29 − 23 − 4 = 2,
  but code widens each count by ±0.5, so the rebuilt interval [0.5, 3.5] touches the printed 4's [3.5, 4.5] and the verdict
  is *consistent*. Counts of compounds are exact; the paper's 23 + 4 + 4 = 31 does not make 29. An observation for code:
  values of kind `count` should carry no precision interval (or the paper's categories overlap, which it does not say).
- **Cmax is printed but not in the record.** Supplementary Table S2 (File011) has a "Cmax (μM)" column per compound; the
  record holds no Cmax values, so `F8D_ti30.ti` (TI = IC50/Cmax) has Cmax as `not_stated` with a note, and cannot be
  checked. Flagged back to the record reader. TI values themselves are plotted only (Fig. 8D, no readings).
- **Sensitivity and specificity counts are not printed.** Mapped to `part_of_whole` with TP/FN and TN/FP not stated. A
  count of Tables S2/S3 at the stated 50 µM threshold (my count, not entered as an input) gives 23 of 29 inotropes at or
  below 50 µM (79.3 %, outside the printed 80's precision) and none of the 13 non-inotropes (100 %, not 91 %); whether the
  ROC used these tables, and how ">3" (lisinopril) was classed, is not stated. An observation for code if tables were read.
- **GAPDH fold change is 1 by construction.** GAPDH is the stated endogenous control, so its DDCt fold change against
  itself is identically 1; Fig. 1E plots it as a measured value. No readings, so code cannot see it; noted on the derivation.
- **Beat rate from peak count** (`F5A_beatrate`): the paper says peak count is "the number of contractions over a period of
  time" but not how beat rate is computed; I used the printed "approximately 10 s" with 400 images at ~35 fps (≈11.4 s) as
  a labelled alternative. Peak counts are not printed, so it cannot be checked.
- **Curve-fit potencies** (IC50/EC50 in F2E, F2F, F6, F8C, ST2, ST3) are marked `no_formula`: a 4-parameter logistic fit
  plus a geometric mean of four fits, with per-occasion values not printed. I did not propose a geometric-mean entry
  because nothing in the record could exercise it.
