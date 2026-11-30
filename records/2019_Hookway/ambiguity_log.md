## Record reader

- **Gene expression with no values or statistics (Fig. 6).** The heat map prints no numbers and no test; the text states directions for named genes. I wrote one pair item per gene and pair the text names, each with `stated_direction` and `stats` left *not stated` (62 items). The schema describes `compares` as a printed test; these are stated comparisons without one. "Most genes" statements (MSCs higher; iPS-Ftera lower) are claims only, not items.
- **Reference group in Fig. 6 pairs.** No control is named for stromal-vs-stromal statements. I used iPS-Ftera as reference where the text compares against it, aCF (the population "used throughout these studies") for DF-vs-aCF, so ACTN2 and MYBPC3 are `[DF, aCF]` with direction down.
- **Clustering and PCA results (Fig. 2, 3, S3, S5).** I took these to be analyses of measured data, not model outputs. Each stated cluster finding is a measurement item over the groups it names, with no values. PCA variance percentages (91 %/4 %, 62 %/12 %, Fig. 3B 33 %/27 %) and the HOPACH cluster sizes and GO-term elimFisher p-values (Fig. S5C) are left out as analysis outputs, not group measurements. Fig. S4 (more PhenoRipper) and the Fig. 7B averaged traces are also left out.
- **KS p-value table (Fig. S2B) is image-only.** I recorded all 120 cells as pair items with `anchor.kind: unit`. The table prints bare numbers under "Table of p-values", and the code parses only `p <op> value`, so I wrote `p = <cell>`. Several Holm-adjusted values repeat exactly (0.01836, 0.21296, 0.73063, 1.0). Holm's step-down adjustment produces ties like these, so I did not flag them.
- **Fig. 4D and Fig. 7 pairs.** I recorded only the asterisk bars the figures draw, with test = one-way ANOVA + Tukey from Methods. Unmarked pairs are not items. Fig. 7 "n > 10" is in the legend of panel A; I applied it to all of 7B. The +DF group seems to show fewer than 10 points; that is for the figures reader.
- **Stromal cells in microtissues.** `cell_types` = "hPSC-CMs" at unit level, and the stromal population goes in `stromal_cell` (CM alone: "none"). So `cell_types` is not the complete set for co-culture groups. In stromal-only units the population goes in `cell_types`, and `stromal_cell` is *not applicable*. `composition`: "3:1 ratio" for co-cultures, *not applicable* for CM alone (no printed 100:0 in that unit), and "0%"…"25%" in Fig. 4A.
- **donor_age for stromal populations.** Taken from Table S1 per population, in both characterization and microtissue units. For MSCs, Table S1 lists two lots (43 and 22 years) and does not say which was used, so I wrote *not stated*. For iPS-derived populations (WTC11) it is not stated either.
- **differentiation_factors "CHIR99021 + IWP2".** No quote of 30 words or fewer holds both names. I gave the value its own anchor (CHIR sentence) and a note; each dose is anchored as a qualifier. The schema has no way to anchor one set value with two quotes.
- **Measurement temperature.** Aggregates were equilibrated "for 30 min at 37C before measuring". The measurement temperature itself is not stated, so `temperature` is *not stated* and the equilibration is in F7 `other_conditions`.
- **cm_day_at_formation "day 35 ± 7".** Both extractors render ± as "–". The quote is written as extracted, and the value as printed.
- **Stromal culture media** are not `cm_medium` (that field is for cardiomyocytes), so they go in group `other_conditions`. For iPS-FEB the main text says "fibroblast medium" and the supplement says "returned to EB20 medium". I recorded both and did not choose one.
- **Conflicting text, recorded as is:** "MSCs were the most variable with regard to cell size and shape" vs "iPS-FEB displayed the widest distribution in length and area" (items F1B_MSC_variable, F1B_FEB_variable). The Discussion calls iPS-FEB "large and flat", but Results say they had the lowest fiber area. MSCs are called "primary-derived" on p. 781 but grouped with progenitor/stem cell-derived cells on p. 778.
- **Suspected errors not attached to an item:** Methods normalize qPCR to "18s rRNA", but the primer table lists RPS18. Fig. 7 amplitude is titled F/F0 with axis "RFU", and Vmax is in "RFU/s". The text says transients were "monitored for 7 days", but only day 7 is shown. The text gives "~180 µm" for +aCF/+DF, while the Fig. 4D box centres look lower (for the figures reader).
- **Beat rate** is named in Methods as a quantified kinetic, but no result is reported for it.
- **Flow cytometry (Table S4 / Fig. S1).** One unit (ST4), one item per marker. Table values are `_table`, histogram gate labels are `_figure` (image text, more digits) and text values are `_text`.

## Figures and data reader

**Unit F7 (Fig. 7B), script `figures/fig7b.py`, raster.** No released data; Fig. 7 is one embedded 300 dpi image with no text layer. I read the three dot plots (T50 Upstroke in ms, Amplitude (F/F0) on an axis labelled RFU, Vmax Upstroke in RFU/s). Axes are calibrated from the tick marks detected in the image; the tick values are matched in order to the printed labels (T50 0–400, amplitude 0.5–2.5, Vmax 0–3). Panel A and the calcium-transient curves are not read.
- **Points, read only where every marker stands alone:** T50 +aCF (14), T50 +DF (9), amplitude +MSC (20), Vmax +DF (9). In the other 11 group×panel cells some markers touch or overlap, so those cells give only the mean and the upper end of the error bar (`countable: false`). Before ruling them out, I counted lone markers plus merged blobs: CM ≈ 22, +aCF 14, +DF 9, +MSC 20 and +iPS-Ftera ≈ 24–27 in each panel. These rough counts are not stored.
- **Points vs printed n.** The legend says "n > 10". +DF shows 9 points in all three panels (every marker standing alone), so the count is below the printed n. A marker hidden exactly behind another cannot be ruled out. The other counted groups (14, 20) agree with n > 10.
- **Means.** Every point mean agrees with the read mean line within 0.5 (T50 +aCF 203.4 vs 202.9; +DF 134.4 vs 134.3; amplitude +MSC 1.599 vs 1.599; Vmax +DF 1.412 vs 1.413). For the counted groups, the point SD matches the bar half-length ((SD/bar)² ≈ 0.9–1.0), so the bars look like SD, though the legend does not say.
- **Links.** Labels link to the per-group items F7_T50_all, F7_amp_all and F7_vmax_all. The Tukey pair items (F7_*_<A>_<B>) and F7_variability use the same groups but are not linked, because a label links to one item. Raster readings never count as exact, so they could not feed the post-hoc check anyway. `figures-needed` therefore still lists F7 for the pair items.
- The amplitude panel is titled "F/F0" but its axis is labelled "RFU"; `unit_of_value` follows the axis label.

## Figures and data reader (F4CD)
- Fig. 4B–D not read. 4B is a schematic, 4C micrographs, 4D box plots of microtissue diameter (CM, +aCF, +DF, +MSC,
  +iPS-Ftera; n > 125) with no individual points or outlier symbols. Recorded as `no_points: F4CD` in figures.yaml.
- No table in the main text or Supp_Data.pdf gives diameters, and the paper has no released data file.
- The legend calls 4D "Average diameter", but the plot shows box plots (the line is presumably the median). It does not say
  what the whiskers show. Box medians and quartiles were not read, because no check uses them for this unit.
- The y-axis is labelled "Diameter (µM)", a unit slip for µm.

## Figures and data reader (F6)
- Not read: Fig. 6 is a raster heat map of log2 fold change (vs CM-only microtissues, colour bar -2 to 2) with one cell
  per gene and group and a column dendrogram; the duplicate or triplicate samples are not plotted, so no individual
  points can be counted against the printed n. Recorded as `no_points: F6`, no script.
- No table or released data holds the fold changes (Supp. Table S2 is primer sequences; the folder has no data files).
  The cells could be read against the colour bar, but no points check would use them; F6_clustering's finding
  (hierarchical clustering) is not something a points check verifies.

## Figures and data reader (S6)
- Not read: Supp. Fig. S6 (Supp_Data.pdf p. 6) is a raster heat map of log2 fold change (vs homotypic CM-only 3D
  microtissues, colour bar -2 to 2), one cell per gene (37) per 2D stromal population (aCF, MSC, DF, iPS-Ftera), with
  grey cells (no value) and a column dendrogram. No replicate samples are plotted and the legend gives no n, so there
  are no individual points. Recorded as `no_points: S6`, no script.
- The item S6_cardiac_genes lists CM as a group, but CM has no column: it is the ΔΔCt reference (fold change 1).
- No table or released data holds the fold changes; the folder has no data files.

## Figures and data reader (F1B)
- Fig. 1B (main PDF p. 5) is four raster violin plots (cell length, cell width, cell area, fiber area) per stromal
  population, each with a small inner box and median dot. The cells (minimum 150 per population) are not plotted, so
  there are no individual points. Recorded as `no_points: F1B`, no script.
- The inner box marks (median and box ends) are too small and unlabelled to read reliably, and the legend does not say
  what they show; no medians were read.
- No table or released data gives the morphometrics; Supp. Fig. S2B gives K–S p-values only. Printed text values
  (>5000, <2500, >6200 µm2) are already in the record.

## Figures and data reader (S2)
- Supp. Fig. S2A (Supp_Data.pdf p. 3, one embedded raster image) is four violin plots (nuclear area, cell perimeter,
  fiber alignment 1, fiber alignment 2) per stromal population, each with a small inner box and median dot. The cells
  are not plotted, so there are no individual points. Recorded as `no_points: S2`, no script.
- Supp. Fig. S2B is the K–S p-value table (in the record as S2B_* pair items) plus two representative cumulative
  distribution curves for fiber alignment 2; these are continuous lines with unreadable tick labels, not points, and
  are not read.
- The inner box marks are too small and unlabelled to read reliably; no medians were read. No table or released data
  gives the morphometrics; the printed text value (>295 µm2 nuclear area, DF and MSC) is already in the record.

## Figures and data reader (unit S3)

- Supp. Fig. S3 (Supp_Data.pdf p. 4) is a raster PCA scatter of individual cells (PC1 91%, PC2 4%), one colour per
  stromal population. Points are plotted, but most markers of every population sit stacked on one another in a dense
  cluster at the origin, so no group's markers all stand alone: not countable, not readable. Recorded as
  `no_points.S3`; no script. Counted points vs printed n (~100–150 cells per population) cannot be compared.
- PC scores are arbitrary-unit projections; the item S3_pca states a qualitative clustering without a test, so even
  readable points would give no group value a check uses. No table or released data holds the scores.

## Figures and data reader (F2)
- Fig. 2 not read: 2A MDS plots are raster, on axes in arbitrary units with no tick values (no calibration), and the six
  populations' markers overlap heavily (not countable against n > 100 per population); 2B clustergram gives one summary
  value per population per superblock, no individual images. Recorded as `no_points.F2`; no script.
- F2_phenoripper states a qualitative clustering without a test; no table or released data (only Supp_Data.pdf is
  supplied) gives MDS coordinates or superblock values.

## Figures and data reader (F3)
- Fig. 3 not read; recorded as `no_points.F3`, no script. 3A is a row-scaled heat map of unlabelled genes (no gene
  names, so no cell value attaches to a stated measure). 3B is a raster PCA of the duplicate/triplicate samples, but
  each population's markers touch or stack (MSC shows a single disc), so they do not stand alone and cannot be counted
  against "duplicate or triplicate" or located individually.
- F3_recluster and F3_aCF_aCFPC state qualitative clustering with no group statistic or test; no table or released data
  gives PCA scores (only Supp_Data.pdf is supplied).
- Possible record point: the Results text quotes "PC1 captured 62% ... PC2 captured 12%" (Supplementary Fig. S5B, with
  CMs), while Fig. 3B's axes print PC1 33% and PC2 27% (stromal only). Not a contradiction, but the two PCAs should not
  be conflated.

## Figures and data reader (unit S5)
- Supp. Fig. S5 (Supp_Data.pdf p. 5) recorded as `no_points`: (A) heat map of unlabelled genes; (B) PCA of samples whose
  markers touch or fuse within every population (CM and aCFPC appear as one disc each), so counts against n and
  positions are not readable; (C) pie chart and per-cluster box plots of per-gene normalized expression (outlier dots
  only) with GO-term tables. No script written. No released data file holds S5 values (raw RNA-seq at GEO
  GSE129058 is listed as missing).
- The S5 items (S5_vs_CM, S5_pc2, S5_cluster*) state qualitative clustering with no group statistic or test, so even
  readable PCA coordinates would give no checkable value.

## Vocabulary agent

- **Code-matched measure overridden.** 'maximum upstroke velocity' matches the synonym on `measure:upstroke_velocity`
  (action potential, voltage_rate), but here it is Vmax up of the GCaMP6f calcium transient. Mapped to
  `measure:calcium_transient_rise_rate` (statistic: maximum). The synonym is ambiguous across AP and calcium papers;
  the re-map checkpoint should consider whether it belongs on the AP term at all.
- 'calcium transient amplitude' is code-matched but printed as F/F0: re-stored with `expressed_as: fold`.
- **Flags (several measures):** 'calcium handling variability' (SDs of amplitude, Vmax up and T50 up together),
  'TNNI1 and TNNI3 staining' (two proteins), 'cell size and shape variability' (two measures), 'cardiac gene
  expression' (S6: an unnamed panel of cardiac-related genes).
- **Split request:** cm_medium 'RPMI/B27+' → RPMI 1640; 'B27+' to `supplements` (currently not stated).
- **No ontology term:** CL has no class for PSC/teratoma-derived stromal cells; 'iPS cell-derived teratoma outgrowth
  stromal cells' maps to CL:0000499 *stromal cell*. The EB-outgrowth population got a synonym on CL:0000499,
  following an earlier 'EB-derived stromal cells' synonym, so the two iPS stromal populations compare *same* on
  cell type and differ only by name. The paper also calls the teratoma cells 'iPS cell-derived fibroblasts'.
- MSCs are bone marrow-derived (RoosterBio) per Methods, and CL has CL:0002540 *mesenchymal stem cell of the bone
  marrow*. The stated value says only 'mesenchymal stromal cells', so it maps to CL:0000134 (no inference from Methods).
- transgene 'GCaMP' (iPS-FEB) has no version printed; mapped to the broader `transgene:calcium_indicator`, not GCaMP6f.
- purity_method 'cTnT+' is a marker, not a method; mapped to marker staining, read-out not stated (marker: cTnT).
- platform 'cardiac microtissue' → `platform:cell_aggregate` with no synonym, because 'cardiac microtissue' names
  pillar-anchored tissues elsewhere.
- 'fiber alignment' (S2_FEB_align, text) does not say whether it means alignment 1 or 2: mapped to
  `alignment_coefficient` (formula not given). Fiber alignment 1 → angle dispersion; fiber alignment 2 →
  new `principal_moment_ratio`.
- 'transcriptome' and 'cardiac gene expression profile' are sample clusterings with no single reference; both mapped
  to `transcriptional_similarity` with a descriptive reference qualifier. The reader might give 'transcriptome' a
  more specific measure wording.
- Gene expression `normalised_to` is '18s rRNA and 3D microtissues of CMs alone' (ΔΔCt). S6 2D stromal values use
  the same CM-only reference.

## Formula agent

- **No printed derived values.** Every derived measure here (F/F0 amplitude, ΔΔCt fold change, fiber alignment 1
  and 2) has no printed value. Amplitudes are only read from Fig. 7B, fold changes are heat-map cells, and the
  alignments are violin plots. So each derivation has no `output`, and code gives *cannot check*
  (library form consistent). The spec does not say whether a reading (fig7b/amp_*) can be a derivation's output.
  If it could, code could at least bound-check the amplitude points (F/F0 ≥ 0).
- **Amplitude F/F0 vs ΔF/F0.** The legend says "amplitude (F/F0)", so it is recorded as stated (`ratio_def`), with
  ΔF/F0 as a labelled alternative. Read values of about 1.3 to 2.3 fit either. figures.yaml gives these groups the
  unit 'RFU' while the axis says F/F0 (dimensionless). That is the figure reader's choice; I flag it, not change it.
- **ΔΔCt: one derivation per item, not per gene.** `fold_change_from_ct` is written for F6_clustering and
  S6_cardiac_genes only. About 60 per-gene F6 comparison items rest on the same method. Writing a copy for each
  item would add nothing checkable (no values). The spec's rule of "every evidence item whose value is derived"
  leaves this open.
- ΔΔCt is a named method with a citation (ref39). I treated it as a stated formula (the paper also states the
  reference gene and the calibrator), not as "stated only by citation". The calibrator for S6 is 3D CM-only
  microtissues, while the samples are 2D stromal cells. Whether the calibrator Ct is per sample or a mean is not stated.
- **Fiber alignment 1 and 2** are written as `sd_def` and `ratio_def` from the Methods wording ("standard deviation",
  "ratio of second moments"). The SD divisor and which principal axis is the numerator are unstated, so both are
  labelled alternatives. "Is related to" (alignment 2) may mean HCS Studio uses a different formula.
- **Not written:** Vmax up (maximum of the trace's time derivative, from a custom R script; not closed-form algebra
  over recorded quantities) and T50 up (a time read off the trace). There is also the text's "nuclear area-to-cell
  area ratio", which has no evidence item.
- **Bounds:** `fraction_bounds` on all 60 table/figure percentages in ST4. Code reports all of them consistent. Text
  values ('~60', '>98') were left out of the bounds.
- No proposals; no library edits.
