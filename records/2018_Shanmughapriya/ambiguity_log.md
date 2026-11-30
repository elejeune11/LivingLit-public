## Record reader

- **What this paper is.** Only Fig. 5 and Supplementary Fig. 5 are about hiPSC-derived cardiomyocytes. The rest is
  mouse tissue, rat neonatal myocytes, human pulmonary microvascular endothelial cells (HPMVECs), donor fibroblasts
  and undifferentiated hiPSCs/hESCs. I recorded all of it as units, because the brief says to work through the whole
  source, but most units carry little that the hiPSC-CM field set describes.

- **Group kind for primary human cells.** The schema offers *engineered*, *native tissue* and *other study*. GM942
  donor fibroblasts and HPMVECs are primary human cells, not engineered hiPSC constructs and not tissue. I marked them
  `native tissue`, because the alternative (*engineered*) would make them inherit the paper's hiPSC culture context,
  which is plainly wrong for them. Likewise rat NRVMs and mouse embryonic/neonatal myocytes. A *primary cells* kind
  would fit better.

- **hESC H9.** Not native tissue, not another study, so `engineered` by default. That reads oddly for an embryonic
  stem cell line but is the only remaining kind.

- **Which bars an asterisk joins.** Most panels are bar charts with brackets whose ends I could not resolve from the
  page (Fig. 1i–l, 2a–e, 2k, 4d, 4e, 4h, 4i, 5i, 5k, Supplementary Fig. 4b–d, 5d–l). Where the ends were clear
  (Fig. 3, Fig. 5f, 5g, two-group supplementary panels) I wrote one item per printed pair; elsewhere I wrote one
  omnibus item over the unit's groups and put the legend's threshold sentence in `stats.p`, as the brief allows for
  marks of significance. This loses pairwise information the figure does carry.

- **Organ is not a field.** Brain, heart, liver and lung are the only thing that distinguishes many mouse-tissue
  groups. No field holds an organ, so I put it in each group's `other_conditions`. The same applies to the germ layer
  (endoderm/mesoderm/ectoderm) in the trilineage units, which I also put in `other_conditions` and split into three
  units so the groups within a unit differ only in day and MICU1 expression.

- **siRNA as a transgene.** Foxd1 knockdown is an introduced construct but not a gene, reporter or virus. I wrote it
  under `transgene` (with the non-targeting siRNA as the control group's value) rather than `treatment`, because the
  brief forbids putting an introduced construct in `treatment`. A knockdown field would be cleaner.

- **Donor age of the derived lines.** GM942 comes from "an apparently healthy 5 year old female Caucasian donor" and
  SeV3/SeV5 were reprogrammed from GM942, so their donor is the same person. The paper never says so for the iPSC
  lines, so I left `donor_age` *not stated* for them rather than carry the value across.

- **Permeabilized-cell chemistry.** Digitonin went into `preparation` ("digitonin permeabilized cells"), thapsigargin
  into `measurement_medium` ("intracellular-like media (ICM) containing thapsigargin"), succinate into
  `other_conditions`, and the Ca2+ bolus plus CCCP into `treatment`. The split follows the one sentence that states
  each of them; a different reader could put all four in `treatment`.

- **Substrate against coating.** `hipsc_coating` (Geltrex) is in the default context, so for the imaging units I used
  `substrate: 0.2% gelatin` and left `substrate` *not stated* where no coating is stated for that experiment, rather
  than repeat Geltrex in two fields.

- **CM differentiation by reference.** The cardiomyocyte protocol is given only as "using standard protocols55,56", so
  `differentiation_factors` is by reference to ref 55 in the hiPSC-CM units. `wnt_activation_days`,
  `wnt_inhibition_days` and `insulin_day` are *not stated* paper-wide in the default context rather than by reference,
  which is slightly inconsistent with that choice.

- **Conflicting significance thresholds.** Fig. 5c–e prints "**P < 0.001, ***P < 0.001"; Supplementary Fig. 4 prints
  "**P < 0.001, ***P < 0.0001"; the main-text legends print "**P < 0.01, ***P < 0.001"; the Methods state a single
  threshold of P < 0.05. I wrote each legend's sentence as printed and flagged the two supplementary/figure-5 legends
  as suspected errors rather than choosing a convention.

- **Stated test against Methods.** Every legend names a one-way ANOVA, while the Methods say "1-way ANOVA with the
  Kruskal–Wallis test, followed by pairwise comparison using the Dunn test" and, separately, two-tailed paired
  Student's t-test. I recorded the legends' wording in `stats.test` and left the Methods mismatch here.

- **Panels with no test.** Several quantifications are line plots with no error bars or marks (Fig. 2g, 2j, 4b,
  Supplementary Fig. 5c). I recorded them as measurement items over all their groups with `stats` *not stated*.

- **Model and image-only panels left out:** the GO enrichment maps, clustered heat maps, protein–protein interaction
  network and EMT pathway diagrams (Supplementary Fig. 3e–j), the karyotypes and FACS plots (Supplementary Fig. 1c–e),
  the promoter schematic (Supplementary Fig. 1o) and the representative blots and confocal images. Only the protein
  counts the text prints (6220, 662, 985, 1202) are recorded, from Supplementary Fig. 3d.

- **No values to read.** Apart from those four counts the paper prints no numbers for any group: every quantity is
  plotted. There are no source-data files and no data tables (Supplementary Table 1 is a primer list), so `values` is
  empty for 129 of 130 items and the figures-and-data job has bar charts only.

- **Ectoderm day labels.** Fig. 4h and 4i label the ectodermal x axis Day 3, Day 4 and Day 7, while the legend says
  Day 5, 6 and 7 and Supplementary Fig. 4d quantifies ectodermal markers at day 5. Recorded as a suspected error on
  `F4h_ecto`; I used the legend's days for the group contexts.

## Figures and data reader

- **F4ce (Fig. 4d, 4e), not readable for points.** No released data or table gives these values (Supplementary
  Table 1 is primers; the second supplement is the review file). Panel c is traces. Panels d and e are embedded raster
  images (330x235 px, about 300 dpi) of single-cell dots with mean and error bars. The dots overlap into merged
  clusters (d: roughly 50–90 dots per group; e: dots on discrete frequency levels touching side by side, and SeV3,
  SeV5 and SV20 all merged at 0), so no count is possible; in d the mean and error-bar lines are hidden under the dots
  for most groups. Recorded under `no_points`; no script, no readings.
- **Dots vs printed n.** The legend gives n = 3–4 individual experiments and says the dots are "mean data from group
  of single cells", but panel d plots far more than 3–4 dots per group (tens of single cells), so the dots are cells,
  not the n the legend counts. Worth a look by the record reader.
- **F4gi_endo (Fig. 4h, i, endoderm).** No released data or table gives these values (the only supplementary table
  lists primers). h is an embedded raster (257x211 px) of bars (mean ± SEM) with single-cell dots fused into solid
  clusters at the bar tops, so no marker stands alone; i is box plots without individual points. Recorded under
  `no_points`; no script, no readings. Row identity is inferred: h and i carry no germ-layer labels, and the top row is
  taken as endoderm because panel g labels its top row Endoderm and the top row's x axis reads Day 3, 4, 5 (the legend's
  endoderm/mesoderm days). Here too the dots (tens per group) are single cells, not the legend's n = 3–4 experiments.
- **F4gi_meso (Fig. 4h, i, mesoderm).** No released data or table gives these values. h is an embedded raster
  (260x210 px, about 300 dpi) of bars (mean ± SEM) with single-cell dots that merge into clusters (Day 3 − and
  Day 5 + dense masses, Day 4 − fused at the bar top, Day 5 − touching dots along the floor), so no marker stands
  alone and none can be counted; i is box plots without individual points. Recorded under `no_points`; no script, no
  readings. Row identity: the vertical label "Mesoderm" to the left of the row (p. 7, y ≈ 293–312 pt) sits level with
  the middle h/i row (y ≈ 282–333 pt). Here too the dots (tens per group) are single cells, not the legend's
  n = 3–4 experiments.
- **F4gi_ecto (Fig. 4h, i, ectoderm).** No released data or table gives these values. h is an embedded raster
  (256x212 px, about 300 dpi) of bars (mean ± SEM) with single-cell dots that merge into solid clusters (Day 3 −/+ and
  Day 4 −/+ fused at the bar tops, Day 7 + a dense black mass, Day 7 − overlapping dots), so no marker stands alone and
  none can be counted; i is box plots without individual points. Recorded under `no_points`; no script, no readings.
  Row identity: the bottom h/i row (y ≈ 351–402 pt), level with panel g's Ectoderm row. Its x axis reads Day 3, Day 4,
  Day 7 (the suspected label error already logged on `F4h_ecto`). Here too the dots are single cells, not the
  legend's n = 3–4 experiments.
- **S3bc (Supplementary Fig. 3b, c).** Panel b is traces only. Panel c is a raster dot plot (about 300 dpi) of single-cell
  peak fluo-4 fluorescence. +AdControl: every dot is fused into one band at about 500 (one 537 px blob), so it gives no
  count and its mean and error lines cannot be seen. +AdMICU1: 14 dots stand alone, but the others (about 22, between
  about 1200 and 1500) merge with each other and with the mean and error-bar lines into one 1124 px blob. Not every marker
  stands alone, so the panel is recorded under `no_points`, with no script and no readings. No table or released data
  holds these values. The dots are cells ("individual peak fluorescence"), about 36 for AdMICU1, against the legend's
  n = 3-4, which is presumably experiments.
- **F5ce (Fig. 5c–e).** No released data or table gives these values (the paper has no data files). c is traces only;
  d is box plots (median, quartiles, whiskers) without individual points. e is an embedded raster (365x317 px) of bars
  with single-cell dots, about 15 per group, against the legend's n = 3–4 (presumably experiments). The dots touch each
  other and the bar outlines and mean/error lines. One dot is about 50 px at native resolution, and the dots merge into
  blobs of 1166 px (D24 −) and 1465 px (D24 +). D46 − is one fused 701 px band, and the D46 + dots overlap in pairs and
  triples. Not every marker stands alone, so the unit is recorded under `no_points`, with no script and no readings. The
  suspected '**P < 0.001' error on F5e_d24 therefore cannot be checked from points.

## Vocabulary agent

- **Gate blocked by `cell_types: not stated in this source` (60 occurrences, native-tissue groups of F1d–F2ij).** The
  reader wrote the benchmark-group state on ordinary groups. `gate_record` accepts it as a named state, but
  `mapping.NAMED_STATES` does not, so the terms gate reports it as unmapped. The brief says never to fill or flag an
  unknown, so at first I left it alone. On the gate's second run I flagged it *placeholder*, which sends it back to the
  reader to write `not stated` (these are not benchmark groups); no term was inferred. That bends the brief's
  never-flag rule, which assumes code reads this wording as a state. The lasting fix is in code: add the state to
  `mapping.NAMED_STATES` so both gates agree.
- **donor_age `P0`, `P2`, `P4`, `P5`, `P7`** are flagged *not a context*, though really they are postnatal-day ages: code
  cannot parse them as a quantity (a letter comes right before the digit), and a quantity field takes no terms. No flag
  kind fits; please write them as "postnatal day 0" etc. (`E13.5`/`E16.5` happen to parse, but probably with no unit.)
- **treatment `TMRM`, `MitoSOX Red`**: flagged *not a context*. They are the readout dyes, not exposures.
- **hipsc_medium `mTeSR1 or iPS-Brew XF`**: flagged *alternatives* (Methods: "in either mTeSR1 … or iPS-Brew XF").
- **Split request**: `intracellular-like media (ICM) containing thapsigargin` → thapsigargin to `treatment`.
- **SeV3/SeV5** are not in Cellosaurus (only other donors' PENN …-SeV3 lines), so they are own terms. GM942 = CVCL_9W78
  (GM00942); SV20 = CVCL_EL23.
- **`micu1Δ302–297`**: the main text prints "micu1Δ3027-297"; the record's spelling may be a typo. Not checked against
  the figure.
- **`control virus`** mapped to *empty vector*: the paper does not say what the Adcontrol virus carries.
- **`control plasmid`**: new term *control luciferase reporter plasmid* under *luciferase reporter*; the LightSwitch
  control plasmid's content is not stated.
- **`XF96 extracellular flux analyzer`** in `platform` is an instrument; mapped to the broader *2D culture*, with no
  synonym added.
- **`percent MICU1 expression`** (IHC tissue microarray, "as a function of tissue staining") mapped to *stained area
  coverage*. The scoring method is not described, so it could instead be an intensity score.
- **Glucose/FAO OCR**: I added the qualifier `substrate` to *oxygen consumption rate*, so "(glucose oxidation)" values
  carry substrate: glucose. Code already maps the "(fatty acid oxidation)" values to the set {fatty acid oxidation rate,
  OCR term}, so the two substrate arms are encoded differently. A re-map should pick one encoding.
- "relative … abundance" measures carry no `expressed_as` or `normalised_to`, because the legends do not state the
  loading or reference gene. Code takes them from the printed units.
- The synonym "total mCa2+ released after the addition of CCCP" does not match by code, so that value is stored as a
  mapping.

## Formula agent

- **Nothing to rebuild.** The paper prints no group values (only the S3d protein counts), and figures.yaml has no readings or data rows (no per-sample markers; F4ce dots merged). All 118 derivations record the method only; code can check none numerically.
- **"Relative" abundance treated as not a stated formula.** For the 29 western-blot and 41 qPCR "relative" items I wrote `no_formula` (denominator and reference group not stated), with ratio_def / fold_change_from_ct as labelled alternatives. The spec names "fold change" and "normalised to" as stated formulas but says nothing about a bare "relative"; I read "relative" as naming a ratio without its reference. Only the "Fold change over iPSCs" items (F5b, F5fg) were mapped to ratio_def.
- **S4 "relative fold change".** The record's measure says "relative fold change", but that wording is not in the extractable text (axis labels of Supplementary Fig. 4 are images), so I could not anchor it and left these `no_formula`.
- **ChIP fold enrichment: two statements.** The Fig. 2 legend says "relative to the matched input control" (ip/inp); the Methods say "normalized by input DNA ... fold enrichment over basal expression" ((ip/inp)/(ip0/inp0)). I wrote the Methods form, the legend form as an alternative. Which group is "basal" is not stated.
- **Seahorse partitions are named, not defined.** "Spare capacity", "ATP coupled respiration" and "proton leak" are mapped as named operations (difference_from_reference, mito_stress_test_partition); basal and maximal OCR got `no_formula` because the paper never says whether non-mitochondrial OCR was subtracted. No reagent concentrations are stated, so all three partition assumptions are "not stated".
- **Fig. 4e frequency in f.a.u.** Fig. 4e prints "Frequency of oscillation (f.a.u.)", while Fig. 4i and Fig. 5e print "Oscillation frequency (n/s)" for the same measure. A frequency in arbitrary units is odd (observation for code: possible label error); 4e got `no_formula`, the others f = N/t.
- **Not treated as derived:** peak fluo-4 fluorescence (raw f.a.u., no F/F0 stated), TMRM and MitoSox mean fluorescence, and the S3d counts (662 + 985 + 1202 does not make 6220, but the paper does not say they should, so no sum was written).
- **Gate gap:** the gate does not ask for anchors on `no_formula` steps or check that an `item` input belongs to the same unit; a derivation with every input `not_stated` passes, which is right here but leaves nothing for code to do.
