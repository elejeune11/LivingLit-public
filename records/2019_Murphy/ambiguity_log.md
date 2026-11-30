## Record reader

- **Where the hCSCs go.** The intervention is adding c-Kit+ adult cardiac stem cells (hCSCs) at a 9:1 hCM:hCSC ratio. I put this in `cell_types` (group sets "hCM" vs "hCM + hCSC") and `composition` ("9:1 ratio of hCM to hCSC"; control "not applicable"). I left `stromal_cell` as "not stated" so the same fact is not held by two fields. A vocabulary pass may prefer `stromal_cell`, since hCSCs are added non-myocyte interstitial cells.
- **hCSC donor and passage.** The donor (67- vs 59-year-old man with advanced heart failure) and passage (7–12) are written as qualifiers of `cell_types` in the supplemented groups, not as `donor_age`. `donor_age` would be read as the age of the hiPSC donor, which is not stated. The donor differs between F10 (first hCSC line) and F11 (second line).
- **Protocol fields for the second hiPSC line.** The differentiation details (CHIR99021/IWR-1, days, 24–29 days, trypsin) are stated only for SKiPS-31.3. The MSN02–4 hCMs were provided by another lab. So these fields are set per unit: values for the SKiPS-31.3 units, "not stated" for F10 and F11. hiPSC medium, hiPSC coating, confluency and insulin day are by reference to [18] in the SKiPS-31.3 units only.
- **hCSC dissociation reagent.** The hCSCs were split with CellStripper + TrypLE Express, and the hCMs with trypsin. I put trypsin in `dissociation_reagent` for the SKiPS-31.3 units and did not add the hCSC reagent to the supplemented groups. Adding it would make every pair aliased with the cell supplementation. It goes unrecorded as a context value; the schema has no slot for a per-component reagent.
- **Medium.** "RPMI/B27 + Insulin media" is split into `cm_medium` "RPMI/B27" and `supplements` "Insulin". The re-feed medium after testing (RPMI 1640, B-27, 1% penicillin-streptomycin) is not added, because no single quote holds both.
- **Preparation for functional tests.** No sentence names the preparation (intact tissue in the bioreactor), so it is "not stated". Imaging is "fixed whole mount" and RNA is "homogenized".
- **FFR day.** Fig. 6 does not state the day; the n (13/10 of 17/14) suggests day 6. Left "not stated".
- **Table 1 P.** P values are printed bare in a "p value" column. I wrote them as "p = 0.0030 (table)" so the P parser can read them. Fig. 9 stars and text P ("p < 0.05") go in `p_values`.
- **Table 1 has 58 rows; the text says 59 genes.** Noted on the unit, not flagged as an error. "TFGB1" in the text is TGFB1 in the table.
- **Suspected errors.** (1) Fig. 4 legend n (hCSC 17, control 14) is the swap of the text and Fig. 5 (hCSC 14, control 17). (2) CSA day 10 prints the same means and SDs as day 8 (0.74 ± 0.26 vs 1.0 ± 0.05) with a different P.
- **P ranges.** "0.09 < p < 0.49", "0.36 < p < 0.89", "0.32 < p < 0.98", "0.24 < p < 0.54" and "0.41 < p < 0.62" are each printed once for three day-wise tests. I wrote the range on each of the three items, with a note.
- **Bounds printed for several groups.** "within 10%" (passive force), "roughly 25% smaller" (CSA, days 8 and 10) and "average COV of about 15% for all conditions" are written as `over:` values in separate items. The 15% may cover the Fig. 10/11 lines too; I recorded it over F8's groups only.
- **Fig. 6a star.** An asterisk at 1.0 Hz in Fig. 6a has no legend key; not recorded.
- **Capture counts.** 4/13 (31%) of controls captured over the full range (Results; FFR subset) and 8/17 at 1.0 Hz (Discussion). Both are recorded as measurements in F6 and F5.
- **Model outputs left out.** Fig. 9g PCA, Fig. 9h PLSR (R 0.92, explained variances 55%/43%). Fig. 1a–d, Fig. 2, Fig. 3, Fig. 4a, Fig. 6c–d, Fig. 12 and Figure S1 (supplement) are representative images or tracings with no values; their claims (C18, C20, C23, C49) rest on no item.
- **Judgements I was unsure of.** C60, "more mature genotype ... within 6 days": scope judged *does not follow*, because RNA was collected on day 10. C42, "200 to 300% improvements": strength *cannot judge*, because it fits the 2–3-fold changes only if read as % of control. C07, "confirmed with multiple ... cell lines": scope *overstated*, because developed stress, FFR and genes were not repeated. C05, "increased contractility persisted through days 8 and 10": support *overstated*, because DF at day 10 has p = 0.15.
- **F10/F11 text-only dF/dt tests on days 8 and 10.** These have no panel. Their n is taken from the legend of the same figure; it is printed for DF, not for dF/dt.

## Figures and data reader

- **F4 (Fig. 4b–d, page 7), vector, read by `figures/fig4_twitch.py`.** Six groups: DF, +dF/dt, −dF/dt × control (red circles) and hCSC-supplemented (blue triangles), with points, means and SD upper ends. No released data; the supplement has no Fig. 4 table.
- **Counts vs n.** In every panel there are 17 red and 14 blue markers. This matches the Results (hCSC n = 14, control n = 17), not the Fig. 4 legend (hCSC n = 17, control n = 14). That supports the record's suspected_error on the legend.
- **Means and SDs from points vs printed.** DF ctrl 0.998 ± 0.417 (printed 1.0 ± 0.42), csc 2.098 ± 0.787 (2.1 ± 0.79). +dF/dt csc 2.817 ± 1.319 (2.8 ± 1.32), ctrl 0.997 ± 0.538 (not printed). −dF/dt csc 3.023 ± 1.923 (3.0 ± 1.92), ctrl 0.996 ± 0.476 (not printed). The drawn bars agree to within 0.005.
- **Tick labels are outlined glyphs (no text layer).** Tick positions come from the vector tick marks. Tick values (b 0–5 step 1; c, d 0–10 step 2) are hard-coded from the printed labels. The script checks the tick count and that the lowest tick lies on the x axis.
- **Marker centre.** Triangle positions use the bounding-box centre. The point means match the bar means, so no centroid offset is evident.
- **Extra groups.** figures-needed listed only the pdFdt/ctrl and ndFdt/ctrl groups. All six groups were read because their points are in the same vector panels and serve as a check against the printed means.
- **F5 (Fig. 5a–c, page 8), raster, read by `figures/fig5_pacing.py`.** One embedded 300-dpi image, six panels (DF, +dF/dt, −dF/dt × 0.5 Hz top row, 1 Hz bottom row), 12 groups. No released data and no supplementary table for Fig. 5. Tick values are hard-coded from the printed labels (top a 0–4, b/c 0–8; bottom a 0–8, b/c 0–16); positions come from the raster tick marks, with checks on tick count and on the lowest tick lying on the x axis.
- **Counts vs n.** Where every marker stands alone, counts equal the legend n: control 17 at 0.5 Hz (DF, −dF/dt), control 8 at 1 Hz (+dF/dt, −dF/dt), hCSC 14 in all six panels. Two control groups have touching circles (one colour blob for two markers) and give only the mean and SD bar, no points: +dF/dt 0.5 Hz control (two merged pairs; 13 single blobs + 2 doubles = 17) and DF 1 Hz control (one merged pair; 6 + 1 double = 8).
- **Points vs bars.** Circle groups: point means equal the drawn mean line to ≤ 0.008; SDs from points equal the bar to ≤ 0.025 (1 Hz controls, where markers sit on the bar lines). Triangle groups: point means are 0.5–1.6% (about 1.2 px) below the drawn mean line in all six panels, while SDs agree to ≤ 0.03. The triangles' positions are bounding-box centres; the systematic offset suggests the plotting program anchors the triangle a little above its box centre. Not corrected; the stored intervals (0.6 px + misfit) do not cover this offset.
- **Capture.** The 1 Hz control n = 8 matches "8/17 captured at 1.0 Hz" (F5_capture_10); the figure gives no capture value itself.

## Figures and data reader (F7)

- **F7 (Fig. 7a–b, page 9), vector, read by `figures/fig7_timecourse.py`.** No released data and no supplementary table for Fig. 7. Panels a (developed force) and b (passive force), days 6/8/10, 12 groups, 146 points plus mean and SD-bar ends. figures-needed listed DF d6 and PF d6/d8/d10; DF d8 and d10 were also read (same panel) as a check against the printed means. Panels c (CSA) and d (developed stress) were not read: their groups were not in this job.
- **Tick labels are outlined glyphs.** Tick values (a 0–5 step 1; b 0–2.5 step 0.5) are hard-coded from the printed labels; positions from the vector tick marks, checked by tick count and lowest tick on the x axis.
- **Excluded shapes.** Legend keys in b (a marker with a black legend glyph run just right of it at the same height). One red filled shape 0.9 pt wide lying on panel a's x axis between Day 6 groups (data markers are 3.7–4.1 pt): not a marker, excluded by a 2-pt minimum size.
- **Points vs bars vs printed.** In all 12 groups the mean and SD of the read points equal the drawn mean line and SD bar to ≤ 0.003, so no marker is missing. DF matches the printed values: d6 csc 2.098 ± 0.787 (2.1 ± 0.79), ctrl 0.997 ± 0.417 (1.0 ± 0.42); d8 2.173 ± 0.702 vs 0.998 ± 0.187 (2.18 ± 0.70 vs 1.0 ± 0.19); d10 1.366 ± 0.723 vs 0.998 ± 0.323 (1.37 ± 0.72 vs 1.0 ± 0.32).
- **Counts.** No n is printed for Fig. 7. DF: ctrl 17/11/10, csc 14/14/13 (day 6 equals the Fig. 4 n: ctrl 17, csc 14). PF: ctrl 13/8/9, csc 13/13/13 — fewer than DF on every day except csc d10, although the legend says PF comes "from the same twitches analyzed for panel a". Vector shapes have no coincident duplicates and point SDs match the bars, so the figure itself plots fewer PF points; the reason is not stated.
- **Passive force "within 10%".** Read means: csc 0.996, 1.102, 1.108 of control (d6, d8, d10); d8 and d10 lie just over 10% as drawn (F7_PF_within10 is not checked here).

## Figures and data reader (F10)

- **F10 (Fig. 10a–d, page 13), raster, read by `figures/fig10_line2.py`.** One embedded 300-dpi image. No released data; the supplement is a one-page image with no text layer and no Fig. 10 table. Panels a (DF), b (+dF/dt), c (−dF/dt) at day 6 and d (DF) at days 8 and 10: 10 groups, 29 points plus the mean and upper SD end of each group. Tick values are hard-coded from the printed labels (a–c 0–15 step 5, d 0–8 step 2); positions come from the raster tick marks, with checks on tick count and on the lowest tick lying on the x axis.
- **Not plotted.** Items F10_pdFdt_d8, F10_pdFdt_d10, F10_ndFdt_d8, F10_ndFdt_d10: Fig. 10 shows only DF at days 8 and 10. Their p values are printed in the Results ("+dF/dt (p = 0.01 and p = 0.0004) and −dF/dt (p = 0.002 and p < 0.0001)"), but no group values are printed or drawn. The record anchors these items to the Fig. 10 legend; no figure reading can feed them.
- **Counts vs n.** All 10 groups match the legend: n = 3, except day-10 control n = 2. Every marker stands alone (blob areas 156–296 px, no doubles).
- **Points vs bars.** Point means equal the drawn mean line to within 0.045. Triangle groups lie 0.02–0.04 below it, the same small triangle offset as in Fig. 5. SDs from the points equal the bar to within 0.015, with one exception. In day-10 control (n = 2: 0.967 and 1.017) the point SD is 0.035 but the bar reads 0.067. For the controls the SD caps touch the 4-px mean line, so the cap centre is taken from its visible rows, and the interval is widened by 2 px. The control bar ends are rough as a result; the points are not affected. Day-8 control: point mean 0.995, while the bar mean reads 0.975.
- **Significance asterisks** sit directly above the SD caps and were first taken as a cap in d (day 8). The script now follows the vertical SD line up from the mean to find the cap.
- No printed means are given for Fig. 10, so the readings cannot be checked against printed values.

## Figures and data reader (F11)

- **F11 (Fig. 11a–d, page 14), raster, read by `figures/fig11_line3.py`.** One embedded 300-dpi image. No released data; the supplement has no Fig. 11 table. Panels a (DF), b (+dF/dt), c (−dF/dt) at day 6 and d (DF) at days 8 and 10: 10 groups, 52 points plus the mean and upper SD end of each group. Tick values are hard-coded from the printed labels (a, b 0–20; c 0–25; d 0–15; step 5). Positions come from the raster tick marks, with checks on tick count and on the lowest tick lying on the x axis.
- **Not plotted.** Items F11_pdFdt_d8, F11_pdFdt_d10, F11_ndFdt_d8 and F11_ndFdt_d10 have only p values in the Results; Fig. 11d shows DF alone. F11_BR_d6 and F11_COV_d6/d8/d10 are given in the text only. No figure reading can feed these items.
- **Counts vs n.** All 10 groups match the legend: day 6 ctrl 5 / csc 7; day 8 ctrl 5 / csc 6; day 10 ctrl 4 / csc 8. Every marker stands alone.
- **Points vs bars.** Point means equal the drawn mean line to within about 0.06. Control point means are 0.99–1.00, as the normalisation to the mean control requires. Point SDs agree with the upper SD ends (e.g. DF d6 ctrl 1.235 from the points vs 1.246 drawn; d8 ctrl 1.46 vs 1.451; d10 ctrl 1.33 vs 1.356).
- **Panels a and b look duplicated (possible figure error, for the record reader).** The DF (a) and +dF/dt (b) points match marker for marker. Sorted, csc d6 reads 4.883, 7.391, 8.102, 10.57, 14.33, 14.71, 18.3 in a and 4.893, 7.38, 8.111, 10.56, 14.36, 14.71, 18.33 in b. The controls match the same way, and so do the marker x positions and the bars (a 11.24/16.00, b 11.27/16.03). The differences are calibration-level, under 0.03. In Fig. 4 and Fig. 10, DF and +dF/dt differ. Either the two quantities are exactly proportional here, or panel b repeats panel a. The readings are stored as drawn; nothing is corrected or marked suspect.
- **Shared parts.** `dark_mask` (mean < 100) counts this figure's red markers (255, 39, 2; mean 99) as dark, so the script removes red-marker pixels from the dark mask. The control SD caps nearly touch the mean line, and markers cut the line ends. So each category is centred on its vertical SD line, not on the mean-line run's midpoint. Mean-line rows are those at least 75% of the widest row's width. Where no separate cap rows are found, no error value would be returned; this does not happen in Fig. 11.

## Vocabulary agent

- **SKiPS-31.3 = existing line 31.3 (judgement).** Cellosaurus has no SKiPS-31.3. The vocabulary already holds `cell_line:ipsc_clone_31_3`, the Mount Sinai CVRC skin-biopsy line named 31.3; this paper is from the same centre and "SKiPS" reads as skin-derived iPS. I added "SKiPS-31.3" as a synonym of that term instead of a new own term. If the two are different lines, this synonym is wrong.
- **MSN02-4** is adopted as Cellosaurus CVCL_JJ92 (ISMMSi005-B), whose synonyms list MSN02-4.
- **hCSC has no CL class.** Adult c-Kit+ cardiac stem cells are mapped to the nearest broader class, somatic stem cell (CL:0000723), with `no_ontology_term`. hCSC was kept in `cell_types` (not `stromal_cell`, whose scope is stromal non-myocytes).
- **Collagen type.** "Collagen/Matrigel" is mapped to collagen I hydrogel + Matrigel because the same paper says "type-I collagen and Matrigel" (Methods) and "Collagen type-I plus Matrigel" (Fig. 1 legend). The reader could write the substrate value with the type.
- **Split request: B27.** "RPMI/B27" maps to RPMI 1640. B27 belongs in `supplements`, which holds only "Insulin".
- **Platform.** I added `platform:multi_tissue_post_bioreactor` under *tissue between two pillars*. It is a Teflon well plate with a rack of six flexible post pairs, which differs from the same lab's hCTS PDMS mould term. If a person judges them one format, the two terms should be merged.
- **New measures.** `dead_live_ratio` (under cell death; a ratio of dead to live stain area, unlike a share of dead cells) and `force_frequency_slope` (under force-frequency relationship; a numeric slope of normalised DF against frequency, dimension time from Hz⁻¹). Both have loose standing keys.
- **Capture items.** "1:1 capture at 1.0 Hz pacing" and "1:1 capture over the full frequency range" both map to *entrainment to pacing*; the frequencies come from the pacing context (group 1.0 Hz; unit 0.25 to 1.0 Hz), not the measure.
- **Gene names.** "GATA 4" and "NKX2–5" carry the HGNC symbols GATA4 and NKX2-5 as the `gene` qualifier, so they compare as text with other papers. `normalised_to` is left off the gene mappings because the values carry two wordings ("hCM-only control hECTs", "hCM-only controls").
- **Possible record issue: TXT3_batches.** The measure "hECTs per batch of differentiated hCMs" also holds the number of batches ("four", unit batches), which is a second quantity. I mapped it to *number of constructs* (criterion "per batch of differentiated hCMs"). The reader could split the batch count into its own item.
- **No synonym for "cross-sectional area"**, because alone it would also fit cell cross-sectional area. It is mapped to tissue cross-sectional area.
- No flags.

## Formula agent

- **F7_DS_d6 flagged inconsistent by a code limitation (observation for code).** I set `aggregation: mean of per-sample`
  for developed stress: Fig. 7d shows one DS dot per hECT, "calculated from data in panels a and c". For day 6, DF comes
  from the Fig. 7a readings (14 points), but CSA has no per-sample values (Fig. 7c is not read), so code averaged DF_i
  over one CSA mean. That gives the ratio of means (2.31 vs printed 3.13) labelled as mean of per-sample. Days 8 and 10
  (printed DF means) say *cannot check*. With CSA SD 0.35 on a mean of 0.91, a mean of per-hECT ratios can be well
  above the ratio of means, so I do not read the d6 flag as a paper error. The same check of means on day 8 gives 2.95
  vs 3.51.
- **F9 gene ratios.** The "average" MYH7/MYH6 (2.14) and TNNI3/TNNI1 (2.62) ratios do not equal the ratio of the
  genes' Table 1 fold changes (1.68, 1.94); MYL2/MYL7 (2.21) does. Aggregation is not stated: a mean of per-hECT ratios
  (n = 3) could explain the two that differ. Code flags them under the of-means reading only.
- **Fold words.** "twofold" and "threefold" (F4) are outputs code cannot parse. The rebuilt ratios (2.1, 2.81, 3.0)
  are in the audit, but no verdict is given.
- **CSA from diameter.** The area formula is not printed. I wrote `no_formula` with a circular and an elliptical
  alternative. The assumptions of `circular_cross_section_area` are reported as not stated. The spec does not say
  whether a model can be named for assumption reports when the step itself has no_formula.
- **Normalised values.** I wrote one `.normalised` derivation per item (ratio_def, inputs not stated) with no output,
  because an output names a single value and every mean and SD of the item comes from the same step. Raw forces are not
  printed, so none of them can be checked. Controls normalised to 1 could be checked with `normalized_to_own_control`,
  but the paper's formula `y = x/x0` is not that entry's equation, so I did not map it.
- **Not recorded as checkable:** passive force "within 10%" (F7_PF_within10) is a limit, not a value, and the library
  has no entry that judges it, so it is `no_formula`. "Average COV about 15% for all conditions" (F8_COV_15pct): the
  conditions and weighting are not stated (the unweighted mean of the six Fig. 8 group means is 13.8%), so it is
  `no_formula`. The force-frequency slopes need a regression-slope entry and readings of Fig. 6, so they are
  `no_formula`. MatFiber3 circular statistics and force from post deflection (ref. 27) are by citation.
- **Not written:** spontaneous beat rate (Hz) is a measured quantity; how it is computed from the tracking is not stated.
