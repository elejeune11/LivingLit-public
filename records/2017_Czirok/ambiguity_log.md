## Record reader

- **A methods paper with no tests.** No P, statistic, mean or n is printed for any result; every item is a
  measurement (`groups:`) with a qualitative finding. Fig. 8 shows earlier against later times without a test, so I
  wrote `groups: [div7, later4]` and `groups: [div10, later1]` rather than `compares`. The schema allows
  `stated_direction` only on an item, and "synchronization" has no clear up/down measure, so I gave no direction.
- **Model outputs left out.** Figs 3 and 4 (and Eqs 1–23) are model predictions (elastic sheet with substrate
  adhesion k); no units or items. Theory claims ("for a freely floating cell sheet the convergence C … is a measure
  proportional to σ*", "even for large k values localized contractility is identified by positive convergence") are
  not recorded as claims because they rest on no evidence item. Eq. 4 prints "c1 and c1" (surely c1 and c2): a typo
  in the model, not recorded.
- **Correlations between two measures in the same samples** (F2: displacement vs Ca++ fluorescence; F7: convergence
  vs myosin IIa per tile): recorded as one measurement item per measure with a note; no coefficient or test exists
  to record.
- **By reference.** Methods summarise the culture as "In a recent report6 we described…". I marked as by reference
  (ref. 6) the protocol fields the summary leaves out (cell line, number of lines, hiPSC medium and coating,
  confluency, insulin day, purification, CM medium, supplements, seeding density, dissociation reagent). Measurement
  fields (calcium, medium, pacing, atmosphere) are *not stated*. Unsure whether a summary sentence counts as
  "stated only by citing".
- **donor_age `adult`**: Methods say the method reprograms "adult somatic cells such as skin fibroblasts"; the
  donor of the line used is not described further. I used the declared state.
- **Differentiation coating.** "differentiated … in Matrigel coated culture dishes" is a differentiation coating; no
  field holds it (hipsc_coating is for undifferentiated cells; nothing says the imaged cells sat on Matrigel), so it
  is an other_condition of TXT1. Reprogramming with Oct4/Nanog/Sox2/Lin28 DNA and mRNA likewise.
- **Day of measurement.** "after 15–20 days of maturation" is put on every unit except F8 and TXT1; Fig. 8 gives
  DIV 7 and DIV 10, which conflict unless DIV counts from a different start (logged as a suspected error on
  F8ac_sync). The later groups ("4 days later", "One day later") are `time_point` with day *not stated*: computing
  DIV 11 would be a computed value. The reference groups' `time_point` is *not applicable*; unsure whether *not
  stated* is better.
- **Platform `monolayer`** is worded from the mechanics section ("the monolayer can deform") and applied paper-wide,
  including the Ca++ dishes of F2 (glass-coverslip bottoms → substrate `glass`).
- **Preparation `live`/`fixed`** set on the two F7 items (item context), from "the fixed and live specimen".
- **Purity** is written both as context (`purity: more than 85%`) and as a TXT1 measurement item, since it is a
  reported measurement; the printed value is a lower bound, written "more than 85". The schema has no bound flag
  for a value.
- **Suspected errors:** Fig. 7d x axis "MLC2a" against "myosin IIa" in legend and text; Fig. 8d/e time labels in
  10 ms steps against a 10/s frame rate; DIV 7/10 against 15–20 days.
- **Cross-references:** text cites Fig. 8c for the contractile wave (shown in 8d) and Fig. 8c,e for "within a day"
  (8c is 4 days later).
- **Missing:** the image sequences (osf.io/2w63u) and code (github) named under Data availability; every figure is
  computed from them. Fig. 5a/b and 7d plot individual points (radial profiles, tile scatter) that the figures
  reader could read, though no check uses them without a test.

## Figures and data reader

- **F7 (Fig. 7d) read, raster.** No data file is in the folder (the image sequences at osf.io/2w63u are missing),
  and no table gives the tile values, so the scatter was read by `figures/fig7d.py`. Panels 7a–c are micrographs
  and convergence maps, not plots. The axis frame and ticks are light grey; tick labels are raster (no text
  layer), so tick values are assigned in order from the printed labels (y 0–3 by 0.5, x 20–100 by 20; the left
  frame edge, at about 10, has no label). Calibration misfit is 0.24 px (y) and 0.48 px (x), added to the 0.6 px interval.
- **Counts.** 16 red and 11 green markers, each standing alone (27 tiles). No n is printed for tiles; the legend
  says only "the two independent samples". I took red and green to be the two samples; the legend does not say
  which colour is which, so labels are `red_*` and `green_*`, both mapped to group `cm`.
- **Pairing.** Each tile is one point per item: `*_contractility` value = -div u with x = MLC2a; `*_myosin`
  value = MLC2a with x = -div u; the same index pairs them. Unsure whether this two-way storage is the intended
  shape for a scatter of two measures; no schema field holds a second coordinate otherwise.
- **MLC2a values sit on a 5-unit grid** (9.94, 14.93, 20.04 … 94.9 within reading error), so the x values look
  binned or rounded before plotting, not raw tile intensities. Values are recorded as read.
- **Units.** Neither axis prints a unit; `unit_of_value` is the axis label ("-div u", "MLC2a"). The x label MLC2a
  against "myosin IIa" in the legend is the record reader's suspected error, unchanged.
- The green tile at MLC2a 50 lies on the y = 0 frame line and reads -0.00086 (interval spans 0); not marked
  suspect.
- No coefficient or test is printed, so no check value can be compared against a printed statistic.

## Vocabulary agent

- **Every measure is a representation, not a number** (velocity graph, beat pattern, radial profiles, maps, tile
  scatter). Graphs over time went to *image-based contraction trace* and maps to *image-based contraction motion map*,
  each with the metric in qualifier `metric`. The spec does not say whether presentation (trace, map or profile)
  should decide the measure term.
- **Convergence-derived contractility (s\*)**: a new term under *image-based contraction amplitude*. It is a
  divergence of displacement, not a displacement, and no existing term held it. The paper names the same quantity
  *convergence-estimated contractility* (Fig. 6b/7c, maps) and *convergence-derived contractility* (Fig. 7d, tile
  totals). I mapped the first to the motion map term and the second to the new term. Unsure whether one quantity
  shown two ways should map to two terms.
- **Radial profile**: a new term *radial profile of contractile motion around a contractile centre* under the motion
  map (Fig. 5), with metric convergence or displacement magnitude.
- **'mean velocity'** went to a trace, not to *contractile velocity*: Fig. 1b plots speed over time, with relaxation
  peaks.
- **'onset of beating'**: "from day six onwards" does not say what day six is counted from, so `reference` is left
  unknown. The wording is the reader's, not the paper's, so it gets no synonym.
- **'cardiotroponin T and Nkx2.5 positive cells'**: one printed fraction, so one marker-positive measure with a
  combined marker. Not flagged as several measures.
- **No synonym** for 'live' (broader than live cells), 'displacement field' (generic), 'contractile wave propagation'
  (may name a speed elsewhere) or 'Ca++-dependent total fluorescence': the paper prints "Ca++ -dependent" with a
  space, so the synonym is not inside its anchor.
- **Possible reader errors (not changed):** `donor_age: adult` rests on the general method of ref. 6 ("reprogramming
  adult somatic cells such as skin fibroblasts"), not on the donor of the line used. The measure wording
  'Ca++-dependent total fluorescence' drops the space the paper prints.

## Formula agent

- No evidence item has a printed derived value. Every derived quantity is a field operation on the optical-flow displacement field (C = −∇·u, thresholding at C > 0, tile totals, radial averages, local integrals). I recorded four of them (F6_contractility, F7_contractility, F5_convergence, F8ac_beat) as `no_formula` derivations so they go on the completeness list, rather than writing `derived: {}`. The spec doesn't say whether derivations that have no output and can't be rebuilt should be written down or left out.
- F6_contractility's formula is written as the 2-D divergence in sympy (`C = -Derivative(ux, x) - Derivative(uy, y)`), with the coordinates x, y as not-stated inputs. The spec covers closed-form algebra only and doesn't say how to write a stated differential operator.
- F1_velocity ("average magnitude of displacement vectors") could map to mean_def, but its per-pixel inputs aren't in the record, so I left it out. F7 contractility against myosin is a stated correlation with no coefficient or test; it isn't a ratio or a difference, so I wrote no paired derivation.
- Bound: TXT1_purity "more than 85" % against fraction_bounds; code read the lower-bound string as consistent. It's unclear how code handles a printed "more than".
- Possible errors in the paper (for code): the Fig. 8d–e time labels of 10 ms steps at a 10/s frame rate are flagged by the reader; a stated formula can't check them because the frame interval is not part of any derivation.
