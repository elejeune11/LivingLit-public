## Record reader

- **Asterisks in Fig. 1c could not be assigned to groups.** The legend states "*p < 0.05 compared to
  'no-pattern' condition", but which of the four hole widths carries a mark can only be judged by eye from a
  line plot with overlapping symbols. I recorded the two measurement items (longitudinal, transverse) across
  all five groups with the legend's threshold sentence in `stats.p`, and wrote no pairwise items. In Fig. 4f
  the two marked bars (200 nM, 1000 nM) are unambiguous, so I did write those two pairs, anchored
  `kind: unit` to the panel. The spec does not say where the line is between reading a mark and reading a value.

- **Fig. 1f compares two measures, not two groups.** The * and *** in Fig. 1f compare longitudinal with
  transverse motion within the same region. Following the brief I recorded each measure as a group item
  (knob, shaft) and noted the paired test; the printed thresholds sit in `stats.p` of both items, which is the
  only place the schema offers, even though no group contrast is being tested there.

- **Conflicting monolayer Verapamil IC50.** The text gives 50 nM, Table 1 gives ~60 nM. Both are recorded
  (`F3G_ic50.ic50_mono_text`, `T1_ic50.ic50_mono_table`), the table value carrying a `suspected_error`. They
  are in different units, so the names do not follow the `_text`/`_table` same-item convention.

- **"higher by more than a factor of 10"** is a printed relation between the two IC50 values, not a number.
  I recorded it as `kind: ratio`, printed "10", unit "fold", `between: [uhm, mono]`; the "more than" is lost
  and is stated in the item's note.

- **Qualitative table rows.** Table 1's Yes/No rows (morphology, chronotropic response, organ bath, inotropy)
  are reported results with no numeric value. I wrote them as items with groups and a finding and no values;
  the schema has no value kind for a Yes/No cell.

- **Durations that would have to be computed.** `wnt_inhibition_days` (IWP-2 given on day 3, medium changed on
  day 5) and `cm_day_at_formation` (day-27 freeze, seeded 5 days after thawing) are left *not stated* rather
  than derived from the protocol timeline. `number_of_lines` is likewise *not stated*: the paper says one line
  was used for all studies but never prints a count.

- **Ca2+ of the F4e bath.** The bath calcium is swept over a curve, so no single number applies.
  `measurement_calcium_mM` for unit F4E is worded from the Methods ("varying concentrations of CaCl2"), which
  is a phrase rather than a quantity; the dose levels themselves are plotted points for the figures reader.
  For the same reason the dose levels of Fig. 4c–e are not groups: no test between levels is printed.

- **H9 hESC-CM and WTC stromal cells (Fig. S2f).** A μHM made from a different cell line and a different
  stromal batch, shown as a representative tracing with no quantification. Recording it as a group or unit
  would force `cell_line` out of `default_context` into all 18 units for one unquantified panel, so it is an
  `other_condition` on unit S2 instead.

- **Parent iPSC with doxycycline (Fig. S3b, "100% of cells").** Undifferentiated iPSC are not a group the
  field's context fields fit (no differentiation, purity or platform applies), so the statement is not
  recorded as an item.

- **Fields written per unit to avoid leaking a default.** `temperature`, `seeding_density`,
  `dissociation_reagent`, `preparation`, `day_of_measurement` and `measurement_medium` differ between the
  functional units and the characterisation units (S1, S3), so they are written in every unit rather than in
  `default_context`. This repeats a lot of identical text; the mapping step collapses it, but the record is
  long.

- **`preparation` for video microscopy** is *not stated*: the cells are imaged live in their plate, and the
  paper names no preparation. "Live imaging" would have been my wording, not the paper's.

- **"as few as 2,000 iPS-CM per individual tissue" (Abstract)** against "fewer than 10,000 cells in total"
  (Introduction) and "~2-5x103 cells" (Fig. 1a schematic). No item measures cells per tissue, so the claim
  rests on nothing and the three numbers are noted in the claim rather than recorded as values.

- **Fig. 2j marks.** The legend defines `**p < 10−4` while the panel draws four asterisks. Recorded as the
  legend's P with a `suspected_error`; not corrected.

- **Group kinds.** Table 1's "Engineered Heart Muscle" column is another study's summary (its IC50 is cited to
  ref. 8), so it is `kind: other study` with citation c8. The adult mouse ventricle in Fig. 2e is a
  representative image with no measurement, so no native-tissue group was written.

- **Videos 1 and 2 are listed as missing**: the paper names them and two items of the Results lean on them
  (independent beating and calcium flux of adjacent μHM), but they are not in the paper's folder. Those two
  observations are therefore recorded only through the Fig. 3a–d legend, and no item rests on the videos.

## Figures and data reader

- **F2J (Fig. 2j, `F2J_aspect`), raster.** No released data or printed values for aspect ratio, so the panel
  is read by `figures/F2J_aspect.py`. The tick labels (0, 5, 10, 15) are part of the image, not the text
  layer; their printed values are matched top to bottom to the tick marks found left of the y axis.
- **1 week μHM: 12 points.** Several squares sit on the error bar, mean line or upper cap, and two pairs sit
  either side of the vertical bar; a morphological opening removes the thin lines (≤ 10 px at 600 dpi)
  and each square then separates as one component of one marker's size (30 × 30 px), so I judged them to
  stand alone and counted them. n is not printed, so 12 cannot be checked against a legend. The mean of
  the 12 points (7.97) matches the drawn mean line (7.98) and their SD (3.17) matches the upper error bar
  (11.15 − 7.98 = 3.16): the error bars are SD, which the legend does not say.
- **Monolayer: mean and upper error bar only (countable: false).** The legend says points "with the same
  aspect ratio value are stacked horizontally"; the bottom row of circles is fused into a chain over the
  mean line and lower cap, so markers do not stand alone and no points are read. Without monolayer points
  no point-based check of the μHM vs monolayer test can run.

## Figures and data reader (F3EF)

- **Panels read:** Fig. 3e,f (srep24726.pdf p. 7) with one raster script, `figures/F3EF_beatrate.py`. One crop holds both
  panels, and the script splits them by their two y axes. Tick labels 0–100 are raster text, taken as printed. No data file
  or table gives these values.
- **E (Monolayer): 9 open squares at each time point (27 points).** Every square stands alone. Squares are found by
  hollow-outline matching, so the error-bar and mean lines that cross some of them do not hide them. The panel title's
  bold letters also match the outline, so the script drops matches in the title's row band.
- **Counted points vs printed n:** the legend gives n = 5 (monolayer), but the panel plots 9 squares per time point.
  Recorded as read; not reconciled.
- **Error bars vs the legend:** the legend says "Error bars: SEM". At 0 hr the 9 points have mean 34.9 and SD ≈ 9.8,
  and the drawn upper bar is 44.7 − 34.9 = 9.8. The bars look like SD, not SEM.
- **Mean of points vs the drawn mean:** 34.93 vs 34.9 (0 hr), 64.6 vs 64.1 (0.5 hr), 47.05 vs 47.2 (2 hr).
- **F (1 week μHM): mean and upper error bar only (countable: false).** Black circles, red squares and blue triangles
  overlap one another in every column, so markers do not stand alone and no points are read.
- **Effect on checks:** with no μHM points, the point-based check of F3EF_sustained (uhm_2 vs mono_2) cannot run.
- **S3 (Fig. S3c–e), not read: no points.** `figures-needed` listed `S3_reporter/nodrug`. Panel E plots two
  bars (No Drug, + Doxycycline) with error bars and no individual sample markers, so no check can use it and
  no script was written. Panels C and D are representative FACS density plots (one dot per cell, not per
  sample); their quadrant percentages are printed as text (No Drug double-positive 0.015%, Dox 6.86%) and are
  already recorded in `S3_facs`. The bar heights in E (No Drug ≈ 0, Dox ≈ 5) are not printed, and the legend
  gives no n or error-bar type. No released data file holds S3 values.

## Vocabulary agent

- **Flags.** `measurement_calcium_mM` "varying concentrations of CaCl2" is *several conditions* (a calcium dose
  response). `time_point` "within five minutes" is flagged *not a context*: it is an upper bound code cannot parse,
  and a quantity field takes no terms, so no flag kind fits exactly (spec gap: a bound such as "within", "<" or
  "up to" on a quantity). `day_of_measurement` "after six passages" is a passage count, not a day (*not a
  context*). The measure "allows organ bath force analysis (yes/no)" is a property of the culture format, not a
  measured quantity (*not a context*).
- **Split request.** `cm_medium` "RPMI medium with B-27 supplement": B-27 belongs in `supplements` (supplements:b27).
- **Unsure judgements.** "baseline force" was mapped to *passive tension* (a mounted tissue's resting force at a set
  length) rather than *diastolic force* (resting force in the device), without a synonym. "Verapamil IC50" has no
  stated target, so `measure.target` (which the IC50 key requires) stays unknown. Transverse motion got its own
  measure, not a qualifier on *fraction of contraction along the tissue axis*, whose definition says "along".
  Rectangular and square holes are one new platform term with a `shape` qualifier, not two terms. The yes/no rows
  of Table 1 (morphology, chronotropic and inotropic response) were mapped to the matching measures, with the
  yes/no carried by the values. "TetO-ACTN2-mKate2" was mapped to the broader α-actinin-2 fusion, without a synonym.
- **Possible record issues (not fixed).** "replicates per 106 iPS-CM" is 10^6 with the exponent lost. "Accutase +
  0.05% trypsin" joins two cell types' reagents ("respectively"), so the concentration qualifier applies to trypsin
  only. T1's unit context sets `treatment: verapamil` for every Table 1 row, including the morphology,
  replicate-count and organ-bath rows, which involve no drug.

## Formula agent

- **"More than a factor of 10" as a ratio.** The record stores the relation as `ic50_ratio` printed "10"; I derived it
  as 543/50 with `ratio_def`. Code calls 10.86 against 10 "close", but the printed number is a lower bound, not a point
  value, so "close" understates agreement. The spec has no way to say an output is a bound ("> 10"). With Table 1's
  monolayer value (~60 nM) the ratio is 9.05, below the stated factor of 10: recorded as a labelled alternative, not as a
  finding (observation for code: the text's 50 nM and the table's ~60 nM disagree, and only one of them supports the claim).
- **Twitch stress vs twitch force (Fig. 4f).** The record's measure is "twitch stress" (from the raster axis label), but
  the legend says "Twitch force" and no text divides by area. I wrote `no_formula` with a `stress_def` alternative fed by
  the cross-section derivation; the axis label cannot be anchored because it is not in the text layer.
- **Cross-sectional area from diameter.** Mapped to `circular_cross_section_area` ("assuming tissues are cylindrically
  symmetrical"), with no output: the only printed area (7500 μm2) is a selection threshold, not a computed area.
- **Yield of molds.** "approximately 60%" of 12 molds and "at least six technical replicates per array": 0.6 × 12 = 7.2 ≥ 6
  is consistent, but "six" is recorded as an n, so it could not be an input or output. The numerator is not printed.
- **Fig. 1f paired comparison.** Written as a difference (longitudinal − transverse, same tissues) per the brief; the paper
  does not say whether its t-test was paired.
- **Percentages not written.** FACS and immunofluorescence percentages (S1, S3) are gated or counted fractions with no
  printed parts; I gave them `fraction_bounds` only, not derivations. Aspect ratio (Fig. 2j) is `no_formula`: the lengths
  divided are not stated.
- **Units of counts.** Printed counts with units "μHM" or "molds per array" are reported by code as unknown units, used as
  printed; the spec does not say what unit to give a count input.
