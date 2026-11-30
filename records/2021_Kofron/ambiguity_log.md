## Record reader

- **Supplemental Table 1 is an image, not a docx table.** The P-value matrices for Figure 5C (ranolazine) and
  Figure 6B (BPA) are pictures inside the .docx, so their numbers cannot be quoted from extracted text. I wrote one
  item per printed pair (every dose against every other dose, six pairs for ranolazine and ten for BPA, per metric)
  with the P in `stats.p`, anchored `kind: unit` to "Supplemental Table 1 (top/bottom)" as the spec allows for
  values that exist only inside an image. The alternative — leaving them out — would have dropped the paper's main
  statistical result.
- **Which unit the dose series belongs to.** Fig. 5B,C and Supplemental Table 1 (top) report the same ranolazine
  dose series, and Fig. 7A and Supplemental Table 2 (top) report mean differences for the same doses. I made them
  two units (`F5`, `F7R`; likewise `F6`, `F7B`) because the paper presents them as two figures with different
  quantities (metric values vs mean differences), not one experiment.
- **357 ms against 307.389 ms.** The text prints "ΔAPD = 357 ms" for APDMxR at 100 μM ranolazine and Supplemental
  Table 2 prints 307.389 ms for the same mean difference. They sit in different units, so I recorded both as
  printed and put the conflict in a `suspected_error` on the text value rather than choosing one.
- **APDtri is defined twice.** Fig. 1G–I and the Results define APDtri = APDMxR − APD50; Supplemental Table 3 prints
  "APDtri (ms) = APD80-APD30". I recorded the main-text definition on every APDtri item and logged the conflict as a
  `suspected_error` on one of them (`F7R_apdtri_r100`) rather than repeating it on all thirty-odd APDtri items; the
  schema has no place for a measure-level flag.
- **The first of two recordings 20 min apart (Fig. 2E,F) has no stated time.** The paper names the second point
  ("2 time points 20 min apart") but never words the first. I used the declared state `time_point: baseline`, which
  needs no anchor, so that both groups of the unit state the field and code can compute the contrast. The paper does
  not use the word "baseline".
- **Claim quotes trimmed to 30 words.** Five claims are printed as sentences longer than the 30-word anchor limit
  (`C_abs_needs`, `C_bpa_biphasic`, `C_bpa_ikr`, `C_disc_qualify`, `C_bpa_intro`). I quoted the part that carries the
  assertion. For `C_abs_needs` this drops the trailing "and can be leveraged to establish safe human exposure levels",
  which I did not record as its own claim.
- **Computed quantities left out.** The power analysis ("n = 17 cardiac microtissues are required to detect a 10%
  change in APD with 95% confidence"; "n = 8 based on beat-to-beat variation") and the O'Hara-model simulations of
  Supplemental Fig. 6A are model outputs, not measurements, so they are neither items nor groups.
- **Benchmark groups: none.** The paper compares only engineered microtissues with each other; its comparisons to
  native human APD and to other platforms are made by citation, so they are attributed claims, not `native tissue`
  or `other study` groups.
- **Movies.** Movies S1–S4 are named in the paper but are not in the folder. The EAD result (Fig. 4A,B) refers to
  Movie S4, so I listed all four in `source.missing`.
- **Microtissue size (TXT1) groups.** Plating density and day in 3D culture vary together across the four printed
  diameters, so each of the four is its own group with both numbers in its context; code decides whether the fields
  are aliased.
- **Purity as measure and as context.** 70.3 ± 3.1% cTnT positive is both the unpurified line's context value (used
  in `F3`) and a printed measurement, so I also wrote it as an item in a text unit (`TXT2`). Its group repeats the
  value in context because every field of the field set must resolve for the item.

## Figures and data reader

### F3 (Fig. 3, page 5; embedded 300 dpi image)
- **Read: panel F** (`figures/F3F_batches.py`, raster). One marker per batch, told apart by colour (batch 1 black
  square, 2 red circle, 3 blue up-triangle, 4 magenta down-triangle). Each marker is a batch mean with its own SD bar;
  there is no group mean bar, so only points are returned. Counts: 3 without (batch 4 not excitable, as the legend
  says) and 4 with lactate purification, matching "n = 4 batches".
- **Item link.** The job listed `F3D_sd_batch/nolp` (and `F3C_normality/lp`). Panel F's per-batch markers are the only
  per-batch values for either group, so both labels are linked to `F3D_sd_batch` (`- Lactate` → nolp, `+ Lactate` → lp).
  They could equally serve `F3F_apd80`; a label holds one item.
- **Checks against printed values.** Without: mean of read points 130.8 ms, SD 53.6 (printed 130.6 ± 54 ms, Results)
  — agrees. With: mean 251.4 ms, SD 50.6 (printed 263.1 ± 54.9 ms) — the printed mean is about 12 ms above the mean
  of the four batch markers; perhaps pooled over microtissues rather than batches. Not adjusted.
- **F3D_sd_batch does not match panel F.** Printed batch-to-batch SD 19.3 ms (lp, panel D, n = 201) and "42%" lower
  than unpurified imply an unpurified SD near 33 ms; SDs of panel F's batch markers are 50.6 (lp) and 53.6 (nolp).
  Panel D and panel F seem to rest on different data sets; a check using these points for `F3D_sd_batch` may not agree.
- **Occlusion.** At + Lactate the magenta triangle covers the top of the blue one. The blue centre is taken from its
  visible base and the height of the unoccluded blue triangle at - Lactate; its interval is 2 px wider. Triangle
  centres carry 1 px extra (where the symbol's centre sits in the shape).
- **Axis.** Raster: the tick labels (0–400) are not words, so the five major tick rows are matched to 400…0 top to
  bottom in the script; calibration misfit 0.86 ms.
- **Not read: panel C** (`F3C_normality/lp`): a histogram of counts with a fitted normal curve; no individual points.
  Its bars sum to far more than the "35 microtissues in a single mold" of the legend (y axis to ~24 per bin, ~200
  in all; it looks like the n = 201 of panel D). Record problem for the record reader: the item's n (35) may not be
  the n behind the panel.
- Panel E dots are a cumulative probability evaluated at regular APD steps (binned), not one dot per microtissue; not
  read. Panel B (excitability per batch) has printed means and was not listed.
- **Consistency note.** F2GH was marked `no_points` ("batch means with SD error bars") by a first look; panel 3F has
  the same form and was read here as batch-level points. Whether F2G,H should be read the same way is open.

### Unit F4AC (Fig. 4A–C) — `F4B_apd80`

- **Read: panel B bars only** (raster, 300 dpi JPEG). No group's markers all stand alone: the 0 µM black circles
  merge into one band, red stars (EAD) touch and overlap, and blue squares (no EAD) sit under stars and under the
  blue bar. So no points are counted (`countable: false`); the mean ± SD bar of each group is read
  (mean, upper SD end): 0 µM 268.1, 306.5 ms; 2 µM no EAD 573.5, 753.5; 2 µM EAD 706.3, 845.0. No n from the figure.
- **The 0 µM bar** is light grey drawn over the circles; a dark line just below its lower cap (~222 ms, perhaps a
  black bar under the grey one) is not read. Judgement: the grey bar is the group's bar.
- **Printed values disagree with the bars.** Results: "275.2 ± 36 ms vs. 653.3 ± 167.3 ms" (no EAD vs EAD; cites
  Fig. 4C). The blue (no EAD) bar reads 573.5 ± ~180 ms; 275.2 ± 36 matches the 0 µM bar (268.1 ± ~38) instead.
  The red (EAD) bar reads 706.3 ± ~139 ms vs printed 653.3 ± 167.3. Record problem for the record reader: the
  printed "no EAD" value of `F4AC_apd80_EAD_vs_noEAD` may be the 0 µM control.
- **n.** "n = 33 microtissues per group": 2 µM shows blue + red markers that together should total 33 (54% EAD ≈ 18
  stars, 15 squares); not countable here, so not checked.
- **Not read: panel C** (cumulative probability): the same microtissues as points along two curves, overlapping
  heavily on the steep parts; not each standing alone. Panel A: traces only.

### Unit F7B (Fig. 7B,D and Supplemental Table 2) — not read (`no_points`)

- **Not read: panel D scatter** (`F7B_slope/b10`, `F7B_slope/b0`). Embedded ~300 dpi raster; one small square per
  microtissue for five BPA doses, but the 0, 10, 100 and 1000 nM clouds overlap heavily at APDMxR 220–300 ms and are
  crossed by the fitted lines, so few markers stand alone; no group could be counted or its slope refitted.
  Judgement: occlusion is too heavy for a partial refit to be meaningful.
- **Slope bars** (beside the scatter) show mean slope with an upper error bar only, no points; not read (no check
  uses bar means). No n is printed in the legend for panel D.
- **No table gives slopes.** Supplemental Table 2 (bottom, BPA) holds mean differences of rise time, APD30/50/80,
  APDMxR and APDtri only; already in the record as F7B_* items.
- **Record note.** Panel D has a 1000 nM group (red) that the record's F7B unit has no group for (b0, b1, b10, b100);
  the slope bar for 1000 nM is not starred.

### Unit S2 (Supplemental Fig. 2) — not read (`no_points`)

- **Not read: Q-Q plots** (`S2_normality/lp`). The figure is an embedded PNG in the supplement .docx
  (`word/media/image2.png`, 1382x540 px at 150 dpi, transparent background), not a PDF page.
- **Panel B** (single batch, printed n = 35) plots one blue marker per microtissue on the red normal reference line.
  The markers overlap each other and lie under the line along its whole length: the visible blue adds up to about
  23 single markers in area (about 84 px each), and the larger blobs are merged runs. So the markers cannot be
  counted against n = 35, and their sample quantiles cannot be read one by one. Panel A (all microtissues, 7 molds,
  3 batches) is denser still. Neither panel has a mean, bar or other summary.
- **Shared parts.** `FigureSource` opens only PDF pages, so a .docx-embedded image cannot be given to a figure
  script at all. Even if the markers stood alone, this unit could not be read without a shared-parts change (an
  image source).
- No table or released data gives the APD80 values of the 35 microtissues.

### Unit S3 (Supplemental Fig. 3D–F) — not read (`no_points`)

- **Not read: panel D scatter** (`S3_apd80/s2`, `S3_apd80/s0`). Embedded PNG in the supplement .docx
  (`word/media/image3.png`, 1309x568 px at 150 dpi), not a PDF page. One diamond per microtissue (printed
  n = 59–69 per group, 2 molds) for 0, 1 and 2 µM E4031, with a mean ± SD line per group. The 0 µM black diamonds
  form one dense band at about 200–350 ms; the 1 µM blue and 2 µM red diamonds touch in chains and clusters. No
  group has markers that all stand alone, so none can be counted against n. Judgement: by the brief, a raster group
  that is not countable gives only its bar, and no check uses a bar, so the unit is `no_points`.
- **Panel E** (cumulative distribution) plots the same microtissues as dots along fitted curves; they overlap on the
  steep parts. Not read. **Panel F** (`S3_ead`) is a stacked bar of EAD % (no points); not in this job's list.
- **Shared parts.** As for S2, `FigureSource` opens only PDF pages, so a .docx-embedded image cannot be given to a
  figure script even if its markers stood alone.
- No table or released data gives these values (supplement tables hold ranolazine/BPA mean differences and an ion
  channel overview only; the main text gives no E4031 dose-response numbers for this figure).
- **Record note.** Panel D has a 1 µM E4031 group that the record's S3 unit has no group for (s0, s2, s0iso, s2iso).

### Unit S5 (Supplemental Fig. 5) — not read (`no_points`)

- **Not read: per-microtissue dose-response lines** (`S5_apdmxr_s5r/s5r`, `S5_apdmxr_s5b/s5b`). Embedded PNG in
  the supplement .docx (`word/media/image5.png`, 1273x504 px at 150 dpi; image6.tif after the caption is
  Supplemental Table 1, not this figure). Each panel draws one coloured line and marker per microtissue (printed
  n = 34) across the doses; panel A also has a per-microtissue error bar. At every dose the markers stack in a
  single column and overlap one another and the lines (panel A, 0–10 µM: all within about 200–300 ms; panel B: many
  markers hidden), and several microtissues share a colour and marker, so neither markers nor lines can be counted
  against n = 34 or followed from dose to dose. No group mean or bar is drawn. Judgement: not countable, nothing else
  to read, so `no_points`.
- **Shared parts.** As for S2 and S3, `FigureSource` opens only PDF pages.
- **No table or data gives the values.** Supplemental Table 1 gives paired t-test p-values for APDMxR between doses
  and Supplemental Table 2 gives mean differences; both are already in the record (F5/F6/F7 items). Neither gives
  per-microtissue or per-dose group values for these two items.
- **Record note.** The S5 items have no comparison or test of their own; the paired tests they illustrate are the
  Supplemental Table 1 items.

### Unit S6 (Supplemental Fig. 6B–D) — not read (`no_points`)

- **Not read: slope bars** (`S6_slope_e1`, `S6_slope_ap`, `S6_slope_bay`; groups e0/e1, ap0/ap, bay0/bay). The
  tested quantity is a slope of APDtri against APDMxR per group. It is drawn only as a bar with an upper error bar
  (the slope SE: Methods compares slopes with a Z statistic from the two slopes and their SEs). No individual points.
- **Not read: scatter plots** (embedded TIFF in the supplement .docx, `word/media/image7.tif`, 1383x756 px at
  150 dpi; caption follows the image). Each has one marker per microtissue, so slopes could in principle be refitted,
  but no group has markers that all stand alone. (B) The 0 µM squares cluster at 230–330 ms, touching each other,
  the 1 µM diamonds and the fit lines. (C) The 0 mM 4-AP squares merge into one band at 150–180 ms; the 0.5 mM
  diamonds form clumps at 250–290 ms. (D) Most markers are separate, but squares stack in pairs near 195 ms, one
  square touches a diamond near (247 ms, 34 ms) and several sit under the fit lines. No n is printed for any panel,
  so a count could not be checked anyway. Judgement: not countable, so `no_points`. Of the three, D was closest to
  readable.
- **Shared parts.** `pymupdf` opens the .docx only as reflowed text (10 pages, no images), so `FigureSource` cannot
  hand this image to a script.
- **No table or data** gives slopes, their SEs or per-microtissue APDtri/APDMxR for these treatments.
- **Record note.** Panel C's bar legend says "1.5 mM 4-AP" while its scatter legend and the caption say 0.5 mM;
  the record uses 0.5 mM (group `ap`). Panel A (modelling) is not a record item.

## Vocabulary agent

Vocabulary version seen: 216. Instructions `terms_v4`.

**Flags (3, all *not a context*).**
- `hipsc_medium: CDM3 medium`: CDM3 is the differentiation medium ("differentiated ... in high-density monolayer
  cultures using CDM3 medium"), not a medium for undifferentiated hiPSCs; Methods do not name the hiPSC medium.
- `confluency: high-density`: a word, not a number or a declared state; belongs in `other_conditions`.
- `time_point: before acute exposure`: words in a quantity field; the reader may mean the declared state *baseline*.

**Values I think the record reader recorded questionably (not fixed).**
- `stromal_cell`: Results say "primary normal adult human cardiac fibroblasts" (mapped to CL:0002548), but Methods
  say "Commercially available human ventricular cardiac fibroblasts (hCFs, Sigma)", which would be CL:2000066. Two
  wordings of one material; the reader should decide which the record carries.
- `cm_medium` and `supplements` repeat B27; no split request written, since both agree.
- `F7R`/`F7B` "mean difference" measures: the Fig. 7 colour maps are normalised by σCTR, while Supplemental Table 2
  values are recorded in ms. I mapped the base measures without `expressed_as`/`normalised_to`; the values carry their
  own units.

**Judgements the spec left open.**
- `pacing: 0.5 Hz` (and the two Fig. 2D rates) mapped to *field stimulation* from the Methods sentence "stimulated with a
  platinum field stimulation electrode"; the stated value carries only the frequency.
- `excitability` (percentage of captured APs at 0.5 Hz) mapped to *entrainment to pacing*, with no synonym, because
  "excitability" means stimulus threshold in other sources.
- `APDtri` (defined as APDMxR − APD50) mapped to *action potential repolarisation time*, level "APDMxR − APD50",
  following the triangulation term's scope note (a stated interval goes to repolarisation time). `APDMxR` is APD with
  level "APDMxR".
- Zero doses ("0 μM ranolazine", "0 nM BPA") keep the drug with concentration 0, so the dose contrast is a number;
  "0 µM E4031 + 100 nM ISO" maps to isoprenaline alone. "2 µM E4031 + 100 nM isoproterenol" holds both concentrations
  as one text qualifier, because a mapping has one qualifier dict for all its terms.
- Supplement concentrations "1% P/S, 10% FBS" are one text qualifier, for the same reason.
- Added qualifier `replicate_level` on *variability across samples* (microtissue / mold / batch). Its existing standing
  key does not require it, so SDs at different replicate levels would compare as like; the key should be revised at the
  next checkpoint (I did not edit a key another paper wrote).
- New measure *normality of a measure's distribution* for the KS-test and Q-Q results; a normality test is arguably a
  statistical check, not a measure, but the record holds it as evidence.
- "microtissue diameter" mapped to *cell aggregate diameter* without a synonym (another paper's "MT diameter" is
  on *tissue width*).

**Ids.** BPA adopted as CHEBI:33216 (bisphenol A). E4031 and BayK8644 already normalise to the existing labels
E-4031 and Bay-K-8644, so no synonym was needed.

## Formula agent

Run 2026-11-22, instructions formulas_v3, library v84. No proposals. No model entries are used, so there are no
assumption reports.

**Where the spec or gate left me guessing**
- **APDtri has two definitions.** The main text and the Fig. 1 legend give APDMxR − APD50; Supplemental Table 3 gives
  APD80 − APD30. I wrote both as separate derivations for each Supplemental Table 2 item (`.apdtri`,
  `.apdtri_table_s3`) so code judges each one, and also listed the second as an alternative. Spec question: is a second
  derivation with the same output the right way to record a paper that states two formulas?
- **Same microtissues assumed.** Supplemental Table 2 gives mean differences per metric. Rebuilding the APDtri mean
  difference from the other metrics' mean differences assumes every metric was averaged over the same microtissues.
  The paper does not say so (non-excitable microtissues lose metrics at high doses). I set aggregation `not stated`.
- **Excitability has two definitions.** Fig. 1G gives "percentage of captured APs during 10 s ... with 2 s pacing cycle
  length"; Fig. 3B gives "Percent of hiPSC-CM microtissues showing APs". I used the first for F5 and the second for
  F3B, each with the other definition as an alternative. By hand, F5's 97.1% and 85.1% equal 170/175 and 149/175
  (35 microtissues × 5 pulses), which fits the captured-beats definition.
- **F2G "by more than 10%"** could be percentage points or a relative increase. I recorded percentage points
  (difference_from_reference) and listed relative_change as an alternative.
- **F4AC EAD 54%.** "n = 33 microtissues per group" does not say whether 33 is the total at 2 µM. Out of 33, the
  nearest integer count gives 18/33 = 54.5%, which rounds to 55, not 54. I left the counts as not stated.
- **F3F readings.** In figures.yaml the F3F batch-mean readings are mapped to item F3D_sd_batch (an SD item), not to
  F3F_apd80. A reading input gives the mean of its points, and the library has no entry that equates that mean with a
  printed group mean, so I wrote no derivation for F3F_apd80. By hand:
  - − Lactate: the points average 130.8 (printed 130.6), SD 53.6 (printed 54).
  - + Lactate: the points average 251.4 (printed 263.1), SD 50.7 (printed 54.9).

  This is for the record reader (the mapping) and the figure reader (the partly hidden batch-3 marker).
- **F4B readings.** The 0 µM bar reads 268 ± 38 ms, which matches the printed "275.2 ± 36 ms" the record assigns to
  e2_noEAD. The 2 µM no-EAD bar reads about 574 ms. This is for the record reader.

**Observations for code (not verdicts)**
- **APDtri against APDMxR − APD50.** Code finds the Supplemental Table 2 APDtri values inconsistent at printed
  precision. In numbers, BPA is close and ranolazine is not:

  | Drug | Rebuilt (ms) | Printed (ms) |
  |---|---|---|
  | BPA | −6.596 | −6.579 |
  | BPA | −4.521 | −4.485 |
  | BPA | −9.623 | −9.569 |
  | Ranolazine | −7.06 | −3.53 |
  | Ranolazine | −8.07 | 2.56 |
  | Ranolazine | 205.9 | 198.6 |

  APD80 − APD30 fits neither drug.
- **The "constant factor 2" flag on F7R_apdtri_r2** looks like a coincidence (−7.057 / −3.529). No other ranolazine
  dose shows it.
- **Text APDMxR changes differ from Supplemental Table 2** for the same doses:

  | Figure | Text (ms) | Supplemental Table 2 (ms) |
  |---|---|---|
  | F5 | −9, +15, 357 | −10.52, 6.65, 307.4 |
  | F6 | +10.5, −14.2 | 10.25, −31.29 |

  The text values may be differences of group means, which are drawn only as Fig. 5C/6C bars. I recorded them with
  not-stated inputs.
- **F2C:** the batch-to-batch SD of 33.1 ms (n = 7 batches) is the same number as the spread in the mean APD80 of
  160.0 ± 33.1 ms (n = 4 batches), but the n differ. No library identity ties them, so I wrote no derivation.
- **F3D's 42% reduction** is (33.1 − 19.3)/33.1 = 41.7%, consistent. The reference SD is Fig. 2C's (hiPSC-CM + hCF,
  7 batches), not one from the age-matched Fig. 3 controls.
- **Not derived:**
  - the other Supplemental Table 2 mean differences (per-sample paired differences, with no per-microtissue data
    released);
  - the Fig. 2C/3D variability SDs (SDs of unreleased per-beat, per-tissue and per-mold values).
