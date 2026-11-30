## Record reader

- **Dose levels as groups, and the unmarked doses.** Every dose of doxorubicin, E-4031 and isoproterenol is a group with
  the concentration as a `treatment` qualifier, and each dose is one pair against the vehicle control, because the paper
  prints only "vs. vehicle control" t-tests. Doses the paper neither marks nor prints a value for (0.1 and 1 µM
  doxorubicin, 10 nM E-4031 for peak ratio and interval, 1000 nM isoproterenol for the velocities) are still written as
  items with `p: not stated` and a note, so the absence of a mark is visible; the alternative — leaving them out — would
  hide that the paper tested them. Their values exist only as plotted bars, left to the figures reader.
- **Vehicle values printed once per sentence, reused across doses.** The text prints the vehicle mean once per measure
  ("vs. vehicle control [38.3 ± 2.6/min]") but each dose is a separate item. I wrote the vehicle value into every item of
  that measure that has a printed condition value; the value names are identical across items, which code may read as the
  same printed number written many times. The spec gives no rule for one control value shared by several pairwise items.
- **Which figure mark is a second P.** The text prints p for each marked dose and the bar carries * or **. Where the two
  disagree (Fig. 7B,C: text "p < 0.01" at 10 and 100 nM isoproterenol, one asterisk on the bars) I wrote the text's P in
  `p` and the figure's mark in `p_values`, with a `kind: unit` anchor, because a mark inside an image has no quotable
  text. The quote there reads "mark over the bar", which carries no information; the schema requires a quote.
- **Figure marks for Fig. 1B.** Fig. 1B prints no values at all, only bars with * or ** and a legend threshold. I wrote
  the six qPCR comparisons as items with the legend's threshold as `p` and no values; their directions come from the
  text's "lower"/"higher", not from numbers, yet the spec reserves `stated_direction` for items with no values — these
  have no values, so I could have used it. I did not, because the text states the direction for the group of three
  markers at once, not per gene.
- **`purity` 57% as a paper-wide default.** The 57% cTnT-positive fraction is measured in Fig. 1D on hiPSC-CMs, but every
  3D tissue is built from such cells, so I put it (and `purity_method`) in the cardiomyocyte block of each unit's context
  rather than in `default_context`, because the hiPSC group of Fig. 1B must not inherit it. The discussion's "about 60%"
  is recorded as a second value of the same item.
- **"The experiments were performed in triplicate".** This sentence stands in the LDH and CCK8 Methods only. I wrote it
  as `n: {printed, counts}` for the F3 items and left n *not stated* for the calcium and motion items, where no n is
  printed anywhere. Whether "triplicate" counts tissues or wells is not stated.
- **Suspected error in Fig. 4E.** The downstroke slope at 30 nM E-4031 is printed as 34.1 ± 0.7 inside a sentence calling
  it a significant *decrease* from 16.2 ± 1.5, and the Fig. 4E bar at 30 nM stands near 4. Recorded as printed with
  `suspected_error`; not corrected.
- **The vimentin sentence.** "cardiac troponin-positive cells (57% ± 4.0%) and vimentin-positive cells (43% ± 4.0%),
  which are markers of fibroblast and smooth muscle cells, respectively" assigns the markers in an order that cannot be
  right. Logged as a suspected error on the vimentin item.
- **Preparation and temperature of the drug assays.** The calcium and motion measurements state neither bath nor
  temperature (only the Cal-520 loading is at 37 °C, and the MEA recording at 37 °C); the drugs are added "to the culture
  medium", so `measurement_medium: culture medium` and `temperature: not stated`. I did not carry the MEA's 37 °C across.
- **"Incubated for 3–5 days".** No field holds a culture duration before measurement that is not a differentiation day,
  so it sits in each tissue unit's `other_conditions`. `day_of_measurement` stays *not stated*: the differentiation
  protocol figure runs to day 16, but adding 3–5 days to it would be a computed value.
- **Claims about the literature.** The discussion repeatedly compares this paper's thresholds with cited ones ("greater
  drug sensitivity than animal studies", "equivalent or superior ... compared with the standard methods"). These assert
  something about this paper's data, so I judged them as stated claims (comparison *does not follow*: no such group here)
  rather than marking them literature claims, which would leave them unjudged.
- **Fig. 1A, the differentiation protocol.** The day axis and the factor bars are figure text only; I took the factors
  from the Methods sentence and left `wnt_activation_days`, `wnt_inhibition_days` and `insulin_day` *not stated*, since
  reading days off the schematic is a figure reading, not a stated value. IWR-1 is a Wnt inhibitor but the paper never
  says so, so no Wnt day is inferred from it.

## Figures and data reader
- F1B (Fig. 1B, p. 59): two bar charts on log axes (relative mRNA expression / GAPDH; Oct3/4, Nanog, Lin28 and αMHC,
  cTnT, Nkx2.5; hiPSCs black, hiPSC-CMs white). Each bar is a mean with an upper error bar; no individual points are
  plotted, so the unit is marked `no_points` in figures.yaml and no script was written. The paper releases no data files
  and prints no table of these values, so the six items keep only their printed text (p marks, cTnT %).
- Legend gives no n for Fig. 1B. On the left chart the hiPSC-CM bar for Nanog sits just above the axis floor
  of 0.001 and the Lin28 hiPSC-CM bar is not visible (at or below the floor), so a bar reading would have been limited
  there anyway.
- F3A (Fig. 3A, p. 6, raster image): six solid black bars (doxorubicin 0, 0.1, 1, 2, 5, 10 µM), each a mean with an
  upper error bar, ** over 5 and 10 µM; no individual points, so marked `no_points` and no script written. No data file
  or table gives these values. The bars agree by eye with the printed 145% (5 µM) and 228% (10 µM); upper error-bar ends
  near 193 and 325 fit the printed SDs 48 and 97 (eye check only, not a result). n is "triplicate" from the Methods only.
- F3B (Fig. 3B, p. 6, same raster image as Fig. 3A): six solid black bars (doxorubicin 0, 0.1, 1, 2, 5, 10 µM), each a
  mean with an upper error bar, ** over 2, 5 and 10 µM; no individual points, so marked `no_points` and no script
  written. No data file or table gives these values; the three items keep their printed means and SDs (88.4 ± 13,
  75.3 ± 9.0, 58.3 ± 10). By eye the bars agree with the printed means (eye check only, not a result). n is
  "triplicate" from the Methods only.

## Vocabulary agent

- **number_of_lines "single"** flagged *not a context*: the quantity field holds a word code can't parse. The reader should write `1` (Discussion: "the use of a single cell line of iPSCs"). The spec counts a number in words as a quantity, but the parser doesn't read "single".
- **platform "multilayer tissue"** mapped to *cell-accumulation tissue* (FG-nanofilm-coated cells accumulated), not to its child *unframed accumulation tissue*. The methods seed into "a 6.5-mm transwell … or … onto a 96-well plate", so the format (insert or well plate) is an alternative the record doesn't resolve per unit. The `insert` qualifier is left out. A plate-seeded tissue doesn't strictly fit the term's "insert membrane" definition. No synonym was added, because "multilayer tissue" is broader than this format.
- **"Ca2+ peak ratio"** mapped to *calcium transient frequency*: the wording says ratio, but every printed value is "/min" and tracks the beating rate (≈38/min). No synonym was added, because elsewhere "peak ratio" could mean F/F0.
- **"Ca2+ peak interval"**: added `measure:calcium_transient_interval` under *inter-beat interval*. I kept it beside *calcium transient frequency*, which the vocabulary already keeps apart from contraction frequency. Mapping it to *inter-beat interval* with a synonym would also have been defensible.
- **"upstroke slope" / "downstroke slope"** mapped to the calcium transient rise/decay rates and **"PWD90"** to *calcium transient duration*, `level: PWD90`. I'm not sure the FDSS "peak width at 90 %" is the same as decay-to-90 % (CTD90). Its own unit is not printed.
- **"extracellular field potential"** is a recording, not a measure. I mapped it to *field potential waveform morphology* because the finding describes the pattern. *Presence of electrical activity* was the alternative.
- **LDH release** mapped to *released protein level* (protein LDH, normalised to the vehicle control). LDH is an enzyme, and the term covers it.
- **treatment "vehicle control"**: the paper names no solvent for any drug, so it maps to *vehicle, solvent not stated*.
- Possible record issue: F1D_vim's `suspected_error` was noted. I didn't map or check it.

## Formula agent

- **% of vehicle (Fig. 3A, 3B).** The Methods name the operation ("determined as the percentage of ... compared with that
  of the vehicle control"), so each dose item maps to `ratio_def` with the percentage as ratio ×100. Neither the
  absorbances nor the vehicle's raw value are printed, and the bars were not read, so all ten derivations are *cannot
  check*. Whether the denominator is one vehicle mean per plate or a matched well is not stated (`kind: not stated`,
  `aggregation: not stated`). Doses with no printed value (0.1, 1, 2 µM LDH; 0.1, 1 µM viability) still get a
  derivation without an output, so the method is on record for every plotted bar.
- **ΔΔCt (Fig. 1B).** "Normalized using GAPDH ... evaluated using the delta-delta CT method" maps to
  `fold_change_from_ct`. Which group is the calibrator (hiPSCs or hiPSC-CMs) is not stated; the axis plots both groups as
  "relative mRNA expression / GAPDH". No values, so no output; both efficiency assumptions are *not stated*.
- **Ca²⁺ peak ratio against Ca²⁺ peak interval (Figs. 4, 5): not written as a derivation.** The paper never says the
  "/min" peak ratio is computed from the interval (FDSS software may report both), so I did not infer the formula.
  Observation for code: 60000 / interval(ms) gives 22.0, 4.8, 38.2 (E-4031 30, 100 nM, vehicle) and 54.7, 54.4, 51.3,
  35.1 (isoproterenol 10, 100, 1000 nM, vehicle) against printed 22.4, 4.8, 38.3, 55.0, 54.5, 51.6, 35.1: always equal
  or slightly above, as a mean of per-beat rates would be (mean of 1/T ≥ 1/mean T). If a later rule allows an unstated
  formula as a labelled alternative, `frequency_def` with `aggregation: mean of per-sample` would fit.
- **Bounds.** `fraction_bounds` on the 57 % cTnT-positive and 43 % vimentin-positive fractions (Fig. 1D). Not applied
  to the viability or LDH percentages, which are relative to vehicle and may exceed 100 %.
- No proposals: every stated step was covered by an existing entry.
