## Record reader

- **No field holds the paper's central condition (control / EDC / ODC).** The three conditions are "control, in
  which no additional current was added", "addition of Itarget with EDC" (current injected through the patch
  electrode) and "addition of Itarget with ODC" (the same current generated optically through ArchT). This is
  not a drug (`treatment` is ChEBI-backed), not a culture intervention (`maturation_strategy` lists alignment,
  mechanical, electrical, co-culture and metabolic *culture* regimes), not `pacing` (the pacing stimulus is the
  same in all three), and not `transgene` (every cell carries ArchT, including the control). I followed "never
  squeeze it into a field it does not fit" and wrote each condition as a group `other_conditions` entry. The
  consequence is that code reports *groups have identical context: no field differs* for 18 of the 22 pair items,
  i.e. the paper's whole comparison is invisible to the contrast machinery. A decision is needed: either a new
  field (an acute electrophysiological intervention: injected or optically generated current), or widening
  `maturation_strategy` to acute interventions — the latter would risk false matches with papers that trained
  tissues electrically for weeks, which is why I did not take it.
- **The paper prints no statistics at all.** There is no test, no P, no significance mark and no n in Table S1
  or in any figure legend. Every item therefore carries `stats` at its default *not stated*, and comparisons are
  recorded with `stated_direction` only. For the paper's repeated equivalence claims ("the same magnitude",
  "nearly identical", "no correlation") I judged `support` as *overstated* (or *does not follow* for the two
  correlation claims), because equivalence and null results are asserted with neither a test nor an equivalence
  bound. A reader could defend *cannot judge* instead; I chose the stricter reading because the claims are about
  the absence of a difference.
- **n.** The text states "across 16 individual cells" for Fig. 5, and Fig. 7 plots seven labelled cells (1, 3,
  7, 9, 10, 13, 16) but states no n. Table S1 prints no n at all. I wrote `n` only for the Fig. 5 items (printed
  "16 individual cells") and left it *not stated* for the Table S1 and Fig. 7 items rather than carrying 16 across
  to the table, since cells were also excluded per frequency ("omitted from the analysis ... if they contained
  more than one spontaneous event") and no stimulated AP could be measured for the control of cell 16.
- **Table S1's E-4031 row states no pacing frequency.** Fig. 7 is paced at 0.5 Hz, but the table's "E4031" row
  does not say so and may pool frequencies. Its three groups therefore state `pacing: paced` with no frequency
  qualifier, while the other nine groups carry 0.5, 1 or 2 Hz.
- **The before/after E-4031 comparison is not an item of Table S1.** The table's 0.5 Hz row is the 16-cell
  experiment and its E4031 row is the seven-cell experiment, so the two rows are not a matched pair. The paper's
  "E-4031 increased the APD90" items sit in unit F7 (where the paper presents the paired data, Fig. 7A), with no
  printed values — so they will be *cannot check*.
- **Values the schema has no form for.** "less than 15 ms" (ArchT activation time constant) and "around 0.5
  pA/pF" are written as printed strings; there is no bound or approximate marker on `Value`, so a checker has to
  parse the words. Likewise every "mean ± SEM" cell of Table S1 is two values (a `mean` carrying `spread: SEM`
  and a separate `sem`), because `Value` holds no spread number.
- **Example-trace figures as units.** Figs. 3, 4 and 6 show single representative cells with no numbers. I made
  them units (with groups and items, no values) because results-section claims rest on them; an alternative would
  have been to fold them into F5/F7 and lose the "one cell" scope of those claims.
- **Model outputs left out.** Figs. S10 and S11A are in-silico predictions (the amplifier calibration error, and
  the tolerated activation time constant) and are not units or items. The experimentally measured time constant
  in Fig. S11B is kept (unit S11). Fig. S2's "in about half the cells" is recorded as an item finding with no
  value, since "about half" is not a printed number.
- **mmc2.pdf** is the article and its supporting material bound into one PDF — the same text, figures and Table
  S1 as main.pdf and mmc1.pdf. It is in `source.not_used`; every value and quote comes from the other two files.
- **Two self-reference errors recorded, not corrected.** (a) The legend of Fig. 4 calls its example cell 13 and
  points to Fig. S6 B, while the legend of Fig. S6 says panel B is cell 10 (`suspected_error` on the F4 item, plus
  a cross-reference). (b) The discussion cites Fig. S4 twice for the voltage undershoot, but Fig. S4 shows the
  correlation between EDC−ODC differences; the undershoot is Fig. S7 (two cross-references).
- **Open-world context.** Cor.4U is a commercial cardiomyocyte product, so differentiation (factors, Wnt days,
  insulin day, purification, purity, medium) is *not stated*, not *not applicable*; `disease_model`,
  `stromal_cell` and `endothelial_cell` are *not stated* rather than *none*, because the paper never says.
  `pacing` is worded "paced" (not "electrical pacing") so that the context anchor quote holds the word.

## Figures and data reader

Unit F5 (fraction of repolarization and triangulation of individual cells, control / EDC / ODC at 0.5, 1 and 2 Hz).
No released data: the paper has no data file, and Table S1 prints only PSP, overshoot and APD90 (no fraction of
repolarization or triangulation), so every F5 value comes from figures.

- **Panels read (6 scripts, 258 readings).** `fig5_for` and `fig5_tri` (vector, main.pdf p. 6): Fig. 5C/E points at
  2 Hz, plus the Fig. 5D/F bars (mean and upper SEM cap) at all three frequencies, stored as bar-only groups c05…o1.
  `s8_for_05`, `s8_tri_05`, `s8_for_1`, `s8_tri_1` (raster image, mmc1.pdf p. 11): Fig. S8 individual cells at 0.5 and
  1 Hz. The pre-stimulation potential panels (5A/B, S8 left) were not read: no F5 item needs them (Table S1 holds the PSP
  means).
- **How the markers were read.** Fig. 5 dots are filled paths that the publisher's transparency flattening split into
  pieces (different colours over a yellow band or under the other dot); the pieces of one dot are joined per cell
  column and every union is checked to be one 2.6 pt dot. Controls in Fig. 5 are gray "_" text glyphs, not paths; their
  value is the centre of the glyph's ink (measured on a 600 dpi render of each glyph box). This convention was checked on
  panel 5A: the 16 control PSP glyphs read this way average −65.0 mV against Table S1's −64.9 ± 2.5. In S8, each
  orange/green dot keeps its full height even where it touches a neighbour (cut only at the side), so all groups are
  countable; control dash centres are gray-ink-weighted rows (one thin dash at 1 Hz triangulation falls half outside
  the colour tolerance).
- **Counts vs printed n.** The record gives n = "16 individual cells" for all six per-frequency items, but the figures
  plot 16 cells only at 2 Hz. At 0.5 Hz S8 shows 8 cells (1, 3, 4, 9, 10, 12, 13, 14) and at 1 Hz 14 cells (no 5 or 11),
  matching the methods' per-frequency exclusions of cells with spontaneous events. The record's n for F5_*_05 and
  F5_*_1 is therefore at most 8 and 14 plotted cells; the record reader should look at this.
- **Control of cell 4 missing, not cell 16.** Every fraction-of-repolarization and triangulation strip plot (5C, 5E, S8 at
  both frequencies) has no control marker for cell 4, while cell 16 has one at 2 Hz and 1 Hz. The Fig. 5 legend says the
  control of cell 16 could not be measured. Panel 5A (PSP) shows controls for all 16 cells. Recorded as plotted; the
  legend/figure disagreement is the paper's.
- **Point means vs bars.** EDC and ODC point means equal the bar heights in every group (e.g. 2 Hz fraction of
  repolarization 0.4357 vs bar 0.4357; 0.5 Hz triangulation EDC 129.96 vs 130.0). Control point means are slightly below
  the bars in all six groups (2 Hz: 0.599 vs 0.605 and 217.8 vs 220.1 msec; 1 Hz: 0.550 vs 0.551, 209.8 vs 211.4; 0.5 Hz:
  0.440 vs 0.446, 169.4 vs 170.5), consistent with the bars including a control value for a cell whose control is not
  plotted. Not adjusted; no reading marked suspect.
- **Uncertain judgements.** (a) Fraction of repolarization has no printed axis unit; `unit_of_value` is left empty.
  (b) S8 tick values are part of the raster image, so the scripts carry the printed tick labels as constants. (c) Points
  carry no cell number (`x` is for doses and times); within a group they are in cell order, but groups at one frequency
  do not hold the same cells (controls lack cell 4), so pairing by index is unsafe.

## Vocabulary agent

- **Triangulation.** The paper prints the formula ("triangulation (calculated as APD90 − APD30)"). The scope of
  `measure:action_potential_triangulation` reserves that term for sources that do **not** state a formula and sends a
  stated interval between two repolarisation levels to `measure:action_potential_repolarisation_time`, so that is where
  it went (`level: APD90 - APD30`). The cost is that this paper's triangulation will not meet another paper's
  unexplained "triangulation" under one measure; a re-map checkpoint may want to revisit that scope split.
- **"action potential duration" without a level.** `evidence.F6_apd_e4031` states the measure as "action potential
  duration", which code matches to `measure:action_potential_duration` with no `level` qualifier, while the same
  experiment's Fig. 7 items say "APD90". Because code matches the value, no mapping (and so no level) can be stored for
  it; its standing key requires `measure.level`, so this item will not compare. The record reader could state the level
  for that item.
- **Two correlation items with no coefficient.** Fig. S4 and S5 are named "correlation …" in the record but print no
  coefficient, p value or slope — only scatter plots and the sentence that no correlation was found. Mapped to
  `measure:between_measure_relation` (a plotted relation with no statistic) rather than
  `measure:between_measure_correlation`. If the reader finds a printed statistic, re-map.
- **ArchT.** Added `transgene:archt` under `transgene:optogenetic_actuator`; the stated value "ArchT-GFP" is the
  paper's fusion construct, carried as a synonym, so the GFP tag was not split out as a second transgene.
- **New measures (7) with keys.** `optogenetic_photocurrent` (opsin), `current_activation_time_constant` (current),
  `cells_meeting_criterion` (criterion), `pre_stimulation_potential`, `post_ap_undershoot`,
  `spontaneous_electrical_activity` (event) and its child `spontaneous_event_count` (per). Judgements I was least
  sure of: (a) `pre-stimulation potential` as a child of resting membrane potential rather than a sibling of maximum
  diastolic potential at root — it is the diastolic voltage at a defined instant, so the parent reads as the general
  diastolic voltage; (b) `cells_meeting_criterion` is a deliberately generic term, allowed only because its
  `criterion` qualifier carries the paper's wording, and the two text-only counts (11/16 and 5/16 cells) had no other
  home; (c) the ArchT photocurrent was kept apart from `measure:peak_current_amplitude`, whose scope is a native
  ionic current during a depolarising test pulse.
- **"target current" as current density.** Itarget is printed in pA/pF and computed from the measured Vm with a model's
  IK1 equations, so it mapped to `measure:current_density` with `current: simulated IK1 injected by the dynamic clamp
  (Itarget)`. It is a simulated, injected current rather than a recorded one; code cannot tell the two apart, and no
  field records that.
- **No flags and no split requests.** Every stated value in this record is one context; nothing was a placeholder,
  alternatives or several conditions.

## Formula agent

- **No derived quantity has a printed output.** The fraction of repolarization and triangulation are only plotted,
  and APD50 and APD30 are never printed. Their 24 derivations (F5 × 9 groups × 2, F7 × 3 groups × 2) record the stated
  formula, with the Table S1 APD90 group mean as one input, so code can check the formula against the library
  (consistent) but not the numbers. A bound (fraction_bounds on the fraction of repolarization) needs a value path, and
  these items have none, so no bound is written.
- **Fig. 7 ↔ Table S1 "E4031".** The F7 groups (cpost/epost/opost) take their APD90 input from Table S1 row E4031
  (cd/ed/od). The paper does not say the row is the same cells and condition as Fig. 7; I assumed it is, and noted it on
  each input.
- **Liquid junction potential.** "corrected for the calculated liquid junction potential of 2.8 mV" does not state the
  direction. Written as v = vr - ljp, with "LJP added" as an alternative, for the 8 Table S1 voltage items. The
  uncorrected voltages are not printed, so nothing rebuilds.
- **Fig. S4 differences.** The order (ODC − EDC or EDC − ODC) is not stated, so both are given as alternatives. The
  fraction and triangulation differences are rebuilt from the means of the per-cell readings: only the difference of
  means, because the figures reader warns that pairing by index is unsafe and no aggregation is set. Nothing is printed
  to judge them against. The PSP differences have no per-cell readings, so their inputs are *not stated*.
- **Target current.** It is computed with the IK1 equations of ten Tusscher et al. (ref40), stated only by citation:
  no_formula, so it goes on the completeness list. The stated cap of 1.08 pA/pF is also the value TXT2 says is
  "typically reached". No library bound fits a device cap, so this is noted here only.
- **Proposal** `mean_of_three_differences` (derived: difference_from_reference ×3 + mean_of_three), for the Fig. S5
  current decay (the "average difference between the initial current and the final current" over three pulses). It
  passes the gate; it is not applied yet.
- **Not written.** The AP amplitude (peak − pre-stimulation potential) appears only inside the APDX definition, a
  measurement on a trace. The "11 of 16" / "5 of 16" counts partition the cells, but the paper does not derive one from
  the other.
