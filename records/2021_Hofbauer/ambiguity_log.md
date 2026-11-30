# Ambiguity log — 2021_Hofbauer

## Record reader

- **`differentiation_factors` cannot be written as one complete, anchorable set.** The protocol runs over three
  media stages (FLyABCH(Ins) → BFIIWPRa → BFI), and no single sentence of ≤ 30 words names every molecule, so no one
  quote holds the whole set as `context_anchors` requires. I wrote the value as the mesoderm-induction set
  (`FGF2 + LY294002 + Activin A + BMP4 + CHIR99021`, anchored in the Methods) and put the cardiac-mesoderm stage
  (`BMP4 + FGF2 + insulin + IWP2`) and retinoic acid in qualifiers, each with its own anchor. The field's set is
  therefore complete across value + qualifiers but not inside the value alone. The schema has no way to carry a
  staged protocol as one anchored set.
- **CHIR99021, activin and RA dosages are written as qualifiers of `differentiation_factors`**, in the paper's own
  wording for each unit (`8 mM`, `CH6`, `A50`, `RA500`, `4 ng/mL`, `no activin`, `increased`). The wordings differ
  between a figure legend and the Methods for the same dosage; I kept each legend's wording so the anchor holds it,
  which means the vocabulary agent will see several spellings of the same dose.
- **Asterisks without a per-pair threshold.** Figures 3, 4 and 7 print only the legend's threshold key
  (`*p < 0.05 … ****p < 0.0001`); which star sits on which bar is visible only inside the image. Following the brief
  I wrote the legend's threshold sentence into `stats.p`, which is not a P for the pair. `stats.test` is the Methods'
  decision rule (normality test, then parametric or non-parametric), not a single named test — the paper never says
  which test produced any one comparison.
- **Two units have groups that no vocabulary field separates**: Fig. 2D (loose central versus dense peripheral layer
  of the same cardioid) and Fig. 7I (injured versus healthy area of the same cardioid). Both are regions within one
  sample, so they are recorded as `other_conditions` on each group, and code flags "no field differs". A field for
  *region within the construct* would hold them.
- **`number_of_lines` is "not stated" throughout.** Legends name the lines used ("Used cell lines in this figure:
  WTC") but never a count, and `context_anchors` requires the quote to hold the value's number, so writing "1" would
  be a count I made rather than read.
- **`cm_medium` is stated by name but defined by citation.** The paper writes "CDM medium (Mendjan et al., 2014)";
  I kept the stated name `CDM-I` with its own anchor rather than marking the field `by_reference`, because the name
  is stated here and only the composition is not. The composition is therefore not in the record.
- **Images-only results are not items.** Chick mesoderm explants (Fig. 2B, S2G–H), sunitinib-blocked EC
  differentiation (S2F), endoderm absence (S2E), epicardial spreading/migration/differentiation (Fig. 7A–D, S7E–I),
  the mono- versus tri-lineage cryoinjury comparison (Fig. 7E–H) and HAND1 KO TNNT2 staining (S3E) are
  qualitative imaging with no printed number or test; claims R11, R4, A4 and D4 therefore rest on fewer items than
  the paper's wording implies, and I marked the relevant judgement dimensions accordingly.
- **Omics heat maps.** RNA-seq, scRNA-seq, Smart-seq2, proteomics and GO-term panels print no values or P in the
  text. I recorded them as items with `stated_direction` where the text states a direction (F1F, F6D, S2C) and left
  the heat maps' own numbers to the figures reader; F1H's percentages are inside the panel.
- **Fig. 3B plots a range of CHIR99021 concentrations** whose levels appear only inside the panel. Per the brief,
  levels of a number are groups, but I could only name the two levels the text and Methods state (4 mM, 8 mM); the
  remaining levels are unrecorded.
- **Fig. 2A is a time course whose time points are only in the panel**, so it has one group and a measurement item
  with no values rather than one group per day.
- **`stromal_cell`, `endothelial_cell` written as "none"**: ECs and fibroblast-like cells in the co-differentiated
  cardioids arise in situ rather than being added, which is what these fields ask about; they are named in
  `cell_types` instead.
- **Videos S1–S7 are listed in `source.missing`** — the paper rests parts of Figures 1, 2, 4 and 7 on them and the
  folder does not hold them. `mmc1.pdf` holds only Table S1 (qPCR primer sequences) and is in `source.not_used`.
- **Fig. 6D compares cardioid ECs with 2D ECs that differ in line, protocol, seeding and age**; code labels every
  pair an aliased confound. That is the paper's design, not a reading choice, and I left it as the groups state it.

## Figures and data reader

### F2D (Fig. 2D, nuclei per square, dense/peripheral vs loose/central)
- No released data (only main.pdf and mmc1.pdf, which holds primer sequences), so the panel was read from the figure.
- Raster panel (page 5 is a single ~300 dpi image). The y axis was calibrated from its six tick marks (0–100). Dots were
  taken as the components left after a 7 px morphological opening removed the axis, bar outline and error-bar lines.
  No two dots touch, so each group is countable. Counts: peripheral 14 and central 14, matching the printed n = 14
  (squares). The N = 3 biological replicates cannot be told apart in the plot: all dots are black.
- Bar tops read 69.21 and 48.38, against dot means of about 69.5 and 48.7. The upper error caps read 80.9 and 58.51, i.e. about
  11.7 and 10.1 above the mean, which fits an SD; the legend does not say what the error bars are.
- Group mapping: the x labels "peripheral" and "central" were mapped to the record groups `dense` and `loose`, as the legend
  and the panel thumbnails pair them.
- Possible record problem: the record (title, measure) says "65 mm2 square", but the y axis prints "Number of Nuclei in
  65 µm2". `unit_of_value` follows the axis. The record reader should check the legend's unit.

### F3AB (Fig. 3A and 3B)
- Not read; recorded as `no_points`. Fig. 3B (page 7) is a raster image with no text layer. It plots one dot per cardioid over bars with error bars, but the dots overlap heavily (N=3; n=66, 63, 70, 60). Each column has merged clusters, worst at the base of the 4 µM bar, so no dot stands alone. Only bar means and error bars could be read, and no check uses them.
- Record problem for the record reader: F3B_diam compares CH8 (8 µM) with CH4 (4 µM), but Fig. 3B plots 4, 5, 6 and 9 µM CHIR99021. 8 µM is not plotted. The CH8 anchor quotes the STAR Methods' "high"/"low" doses for WTC cells, not this figure. The legend of Fig. 3C names 8 µM; Fig. 3B does not. The Methods give 9 µM as the "high" dose for layered (CM/EC) cardioids. The units are printed as "mM" in the text (a µ-to-m extraction slip); the figure axis prints µM.
- The supplement (mmc1.pdf) is not listed in the record's `source.files`.

### F3DG (Fig. 3D-3G, cardioid diameter with Noggin or LDN193189)
- No table in the main text or supplement (mmc1.pdf) and no released data gives Fig. 3E's cardioid diameters; nothing for data.yaml.
- Fig. 3E is part of the page-7 raster image. Its dots (n = 82, 91, 94 per legend) overlap into merged clusters, so no dot stands alone; recorded under `no_points` with no script, as for F3AB. Bar means and error bars are visible but no check uses them.
- Fig. 3F (cells/organoid) has 10-12 separate dots per group, but its items (F3F_nog, F3F_ldn) are not listed by figures-needed, so they were not read.

### F4DE (Fig. 4D and 4E, HAND1 KO vs WT diameter and cavity area)
- No table in the main text or supplement (mmc1.pdf holds only Table S1, primers) and no released data gives these values; nothing for data.yaml.
- Fig. 4D and 4E are part of the page-9 raster image (about 300 dpi). Each plots one dot per cardioid over a mean ± SD bar (D: WT N=6, n=171; KO N=9, n=246; E: WT N=3, n=107; KO N=3, n=130). The dots are about 1 pt across and overlap into merged clusters. A blob count at 300 dpi finds about 198 separate blobs for D's 417 dots, 66 of them merged. In E the KO dots merge at 0-5 % and touch the bar outline and SD caps. No dot stands alone, so the unit is recorded under `no_points` with no script. Bar means and SD bars are readable, but no check uses them.
- Record note: the n of F4D_diam ("N = 9, n = 246", from the Results) is the KO group only; the figure prints WT as N=6, n=171.

### F4FG (Fig. 4F and 4G, WNT rescue of HAND1 KO cardioid diameter)
- No table in the main text or supplement (mmc1.pdf holds only Table S1, primers) and no released data gives these values; nothing for data.yaml.
- Fig. 4F shows images and a timeline only. Fig. 4G is part of the page-9 raster image (about 300 dpi). It plots one dot per cardioid over mean ± SD bars in four columns: WT and KO at 3 µM CHIR99021, and KO at 6 µM and 9 µM CHIR99021 (x labels as printed in the image).
- The WT and KO (3 µM) dots overlap into merged clusters. At 300 dpi each column holds one connected component of about 3,000-4,000 px with the bar outline and most of the dots, so no dot stands alone. The KO 6 µM and 9 µM columns have mostly separate dots (37 and 54 small blobs, plus dots touching the bar and SD lines). But both tests of this unit (KOhigh vs KO, KO vs WT) need WT or KO points. The unit is recorded under `no_points` with no script.
- Record problem for the record reader: the record has a single KOhigh group ("increased WNT"), but Fig. 4G plots two increased-WNT KO columns (6 µM and 9 µM CHIR99021). The record's CHIR99021 qualifier for WT/KO ("1.5-3 mM") is also a µ-to-m slip; the figure prints 3 µM for both.
- The per-column N/n printed under the bars in the image were not transcribed.

### S3B (Fig. S3B, cardioid diameter at d3.5, NKX2-5 KO vs WT)
- No released data or table holds these values. Fig. S3 is a raster page image (page 34). The panel has three columns,
  HET, KO and WT (N=2 each; n=62, 64, 64). The record has no HET group. In every column the dots above about 850 um
  merge into one solid cluster with the bar top and the SD caps, so none can be counted or read. Recorded as
  `no_points`, with no script. Only bar means and SD bars could be read, and no check uses those.

### S3F (Fig. S3F, cells per cardioid at d3.5, HAND1 KO vs WT)
- No released data or table holds these values (mmc1.pdf holds only Table S1, primers); nothing for data.yaml.
- Fig. S3F is part of the page-34 raster image (300 dpi native). Script `figures/S3F.py` calibrates the y axis from the
  four major ticks (0.0, 5.0x10^4, 1.0x10^5, 1.5x10^5; the shorter minor ticks are skipped by length). It reads the dots
  after a 5 px opening that removes the axis, bar and error-bar lines. The dots are 7-8 px across and every one stands
  alone. It also reads the bar tops (means) and upper SD caps.
- Counted points: 6 under KO and 8 under WT. The legend prints N = 3 per group (biological replicates) and no n. Each dot
  is probably one cardioid (or one count) from the 3 differentiations, but the legend does not say what a dot is. The
  record's per_group n (N = 3) is not the dot count.
- Mean of the read points vs bar top: KO 65.5k vs 64.9k; WT 67.8k vs 67.1k. The SD of the points (about 12.2k KO,
  17.2k WT) agrees with the SD bars (about 12.7k and 18.0k), so the bars are SD of the dots, as the legend says.

### F7I (Fig. 7I, COL1A1+ cells, injured vs healthy area)
- Not read: `no_points` in figures.yaml. Raster panel (page 14, 300 dpi native) with one dot per cardioid over bars
  with mean +- SD (grey error bars), N=3, n=10. The Healthy Area dots overlap the bar top, the SD stem and cap and each
  other (an opening that removes the 1-2 px lines leaves 8 blobs for 10 dots), so none stands alone. The Injured Area
  has 10 dots by eye (about 165-1075), two of them (about 790 and 810) touching. As in F4FG, the unit's only test
  needs points of both groups, so no points are read. No table or released file gives these values.

## Vocabulary agent

- **Gene panels and GO-term sets flagged *several measures*.** Five measures name several genes in one value
  (ventricular markers IRX3/IRX4/HEY2/MYL2, atrial markers NR2F2/HEY1, mechanosensitive SOX18/KLF2/FOXO1/FOS, EC
  maturation VWF/TEK/TIE1, GATA4/5/NFATC1/NPR3) and S2C names ~20 GO terms; keys compare gene expression and enrichment
  per gene or annotation, so each was flagged rather than mapped to `gene_expression` with a panel as the `gene`
  qualifier. Unsure: a panel-level mapping would keep these items usable now.
- **"calcium transients" (S1G) flagged *several measures*:** the panel holds an F/F0 amplitude, an inter-spike interval
  and traces.
- **"live imaged" flagged *several conditions*:** in S1GH it covers 3D cardioids (intact tissue) and 2D CMs (live
  cells), which the vocabulary keeps apart; identical text is mapped once, so S1I (cardioid only) is flagged too.
- **"d7" flagged *not a context*:** a valid day that code cannot parse; no flag kind fits an unparsed quantity (spec
  gap). The reader should write "day 7".
- **Cardioid as a kind of embryoid body.** `platform:cardioid` was added under `platform:embryoid_body` (hPSC aggregate
  differentiated in suspension), and "cardioid diameter"/"cardioid size" map to `measure:embryoid_body_diameter`
  (its scope says before differentiation is complete; Fig. 2A runs to d7.5). `measure:tissue_width` (defined for
  engineered tissues) was the alternative.
- **"mean frequency (dT)" = 7.33 s** is mapped to `measure:inter_beat_interval` (a time), not a frequency, after the
  printed unit; the paper's own word is "frequency".
- **"beating rate and frequency"** mapped to `contraction_frequency`; S1H also plots max. contraction and relaxation
  velocity (µm/s), which the record does not hold.
- **"fibroblast-like cells"** mapped to CL fibroblast (CL:0000057) with `no_ontology_term`; no synonym added because the
  paper hedges their identity.
- **"cardiac malformation" → MONDO:0005453 congenital heart disease** (no MONDO class "cardiac malformation" outside
  named syndromes). Suspected reader issue: S3B gives NKX2-5 KO `disease_model: cardiac malformation`, but the paper
  states NKX2-5 KO cardioids show no cavity defect; the disease model there looks inferred from HAND1.
- **Suspected reader issues (not fixed):** F2D measure "65 mm2" is "65 µm²" on the axis (µ extracted as m);
  `treatment: VEGF-A` in F5F/F6D/F7I is part of the co-differentiation protocol (also recorded as a
  `differentiation_factors` qualifier), not a varied exposure; F7I is a cryoinjury (`treatment:cryoinjury` exists) but
  the injury sits only in `time_point`; IWP2 and retinoic acid appear only as qualifiers of `differentiation_factors`,
  not in its stated value; F2A `day_of_measurement` is "not stated" though the panel spans d0–d7.5.
- **CDM-I** became `cm_medium:cdm` (Mendjan et al. CDM) with synonym "CDM-I"; insulin stays in `supplements`.
- **MYL7-GFP** is an endogenous tag (Allen AICS-0052) → new `transgene:myl7_fusion`; **CDH5-Tomato** is
  promoter-driven → new `transgene:cdh5_promoter_tomato`.

## Formula agent

- F5D 55.2 % of n = 29: the count k is not printed, so code cannot check it. Observation for code: k = 16 gives 16/29 = 55.17 %, which rounds to 55.2 %, so the printed value fits a whole-cardioid count pooled over N = 4. A "some integer k fits k/n" check for percentages of small n is not in the library or the checks.
- F1F "fold change from housekeeping gene, PBGD, and pluripotent stem cells": I wrote it as the ratio of target/PBGD to the same ratio in PSCs (ratio_of_products), with 2^-ddCt as a labelled alternative. The Ct method is not named; picking fold_change_from_ct as the primary would have added efficiency assumptions the paper does not state. It is not stated what min-max normalisation runs over (per gene across conditions, or the whole heatmap).
- F7I "normalized to injured area /total area": it is unclear whether the healthy-area counts are also divided by injured/total area, or by healthy/total area. I wrote the stated form and gave both readings as alternatives.
- S1F "overlap between DAPI and TNNI1+ area": the denominator is not stated, so I recorded no_formula with two alternatives.
- S1G F/F0: F0 is defined as background, not as diastolic baseline as is usual. I recorded it as stated.
- S1I "mean frequency (dT) of 7.33 s": the value is a period printed under the name "frequency". No frequency is printed, so I wrote no derivation. Flagged for the record reader and vocabulary.
- F1D and F5F (flow-cytometry percentages) were not treated as derivations because instrument gating gives them directly. They get fraction bounds only. 41 % + 53 % = 94 % ≤ 100 % is not checked because there is no single-value bound for a sum of parts without a printed total.
- F1H and F5B: percentages are printed only inside the panels, so these derivations have no output.
