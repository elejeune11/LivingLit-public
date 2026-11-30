## Record reader

- **Significance marks are only in the figures.** Every test in Figures 1–5 is an asterisk or hash printed
  inside the figure; no P value is printed in a sentence except Fig. 2i (`P < 0.01`). I read the marks from
  the PDF's text layer with their coordinates and matched them to the drawn bars, so the assignment of a mark
  to a pair is reconstructed, not printed. Where a mark is `**`, `****`, `##` the legend defines no
  threshold, so the item carries *significant, threshold not stated*; where it is `*` or `#` the legend's own
  sentence (`*P < 0.05 …`) is used.
- **The legends define the asterisk as "DOX vs control", but the marks cannot mean that.** In Fig. 3a,b,e,
  Fig. 4a,b and Fig. 5b a mark also sits over the *control* dose, and in each panel there is exactly one mark
  per dose, over the day 60 bar. I therefore recorded those marks as day 30 against day 60 at each dose,
  which is what the result sentences state ("the day 30 hiPSC-CMs showed significantly reduced cell viability
  compared to the day 60 group"). A `suspected_error` is attached to one item of each affected unit. In
  Fig. 4e (right), Fig. 4h, Fig. 5d and Fig. 5f the marks sit on brackets between two bars of the same day
  group, and there I followed the brackets.
- **Figure 4's legend is one letter ahead of its panels** from (B) onwards: the legend's (B) ("baseline level
  of MitoSOX") is panel C's description, the figure has no panel F, and the text cites "Figure 4F,G". I split
  the two charts of panel E into units `F4E1` and `F4E2` and recorded the mismatch in `cross_references`.
- **Which genes carry a mark in Fig. 2a,b.** The text names only MYL2, LRRC1, MYH7, CACNA1C, KCNH2, KCNJ2,
  KCNQ1 and SCN5A as significantly up-regulated; the panels carry one `**` over each of the six genes of (A)
  and over six of the seven genes of (B). I gave every marked gene an item, and a stated direction only for
  the genes the text names, since the panels print no values and MYL7 (an atrial gene) is plainly lower in
  day 60.
- **Days of Wnt activation and inhibition.** The paper gives a schedule (CHIR on day 0, Wnt–C59 on day 2,
  CDM3 on day 4), not a number of days. I wrote `wnt_activation_days: day 0 to day 2` and
  `wnt_inhibition_days: day 2 to day 4`, worded so one quote holds every word, rather than computing "2
  days".
- **`maturation_strategy: none`.** The paper's whole design is longer culture (30 vs 60 days), but it never
  calls that an intervention; the difference is carried by `day_of_measurement`. I did not want to invent a
  strategy term.
- **`substrate: not stated`.** Cells sit on matrigel-coated coverslips or plates; that coating is recorded in
  `replating_coating`, and I did not copy the same words into `substrate`.
- **Cell line.** The hiPSCs were "purchased from the Cellapy Biological Technology Company" with no line
  name, passage range 20–85 and no count, so `cell_line` and `number_of_lines` are *not stated*. The
  Discussion's "we used the hiPSC-CMs of a healthy individual" gives the declared genotype state *healthy
  control line*.
- **`preparation` for the JC-1 assay** is "stained with 2 μmol/L JC-1": the cells are neither fixed nor
  dissociated and the schema's list has no term for a live monolayer loaded with a dye.
- **Purity "more than 95%"** is recorded as a value printed `>95`, a lower bound, not as 95.
- **Attribution conflict.** The Introduction credits the 2016 hiPSC-CM DOX model to "Burridge et al"
  (reference 18 is Burridge et al); the Discussion credits the same study to "Paul et al". Both are recorded
  (one attributed claim, with a note) and nothing was corrected.
- **Methods citation numbers look wrong.** CDM3 is cited as 19 (Piccini et al, an expression-profiling
  paper) and CHIR99021 as 20,21 (Scuderi & Butcher; Davies & Doroshow, on anthracycline redox cycling), while
  the CDM3 papers (Burridge et al) are references 36 and 37. I recorded the citations as printed, with their
  stated purpose, and did not renumber them.
- **The units of Fig. 2i and Figure S2.** The caffeine response in Fig. 2i is printed without a unit
  (`unit: not stated`); for Figure S2 I took `F/F0` and `s` from the supplement's axis labels and said so in
  the item's note.
- **Qualitative image panels** (Fig. 2e,g,h; Fig. S1; Fig. 3c; Fig. 4c,d,g; Fig. 5a,e) carry no numbers. I
  made items for the ones the text draws a conclusion from (sarcomeric organization, T-tubules, CX43,
  electron microscopy) with a stated direction and no values, and left the staining panels that only
  illustrate a quantified panel without their own item.
- **Structure I wanted and the schema lacks:** a place to say that a whole figure's legend is mis-lettered
  (a `suspected_error` on a unit, not only on an item or value), and a way to mark that a mark's *meaning*
  (which pair it spans) was reconstructed from the figure's geometry rather than printed.

## Figures and data reader

- **F1 (Fig. 1c,h):** not read. Fig. 1c (page 4) is a bar chart of the five pluripotency genes, with hiPSC
  bars at 1.0 and hiPSC-CM bars as means with SEM error bars. It plots no individual points (n = 3), so it is
  recorded under `no_points`. Fig. 1h is a TNNT2 flow-cytometry histogram. No item group needs it (purity >95%
  is printed in Results 3.1).
- No released data: the paper has no .xlsx or .csv. s001 holds supplementary figures and s002 holds the primer
  table, so neither has Fig. 1c values.
- **F2ad (Fig. 2a–d):** not read. Panels A and B (QPCR genes), C (MYL2/MYL7 and MYH7/MYH6 ratios, broken y
  axis) and D (MKI67) show only bars, with day 30 set to 1.0 and SEM error bars. There are no individual points
  (n = 3), so F2ad is recorded under `no_points`. s002 Table S1 lists primers only, so no table gives these
  values. Record note: the record reader flagged the asterisk in D (F2D_MKI67) as a suspected error. The legend's
  "*P < 0.05 doxorubicin vs control" also applies to the C asterisks (F2C_MYL2_MYL7, F2C_MYH7_MYH6), where no
  doxorubicin was given either, but those items carry no suspected_error.

### F3A (Fig. 3a, relative cell viability, CCK8)
- Page 7, panel A is vector: 14 bars (white = day 30, black = day 60; control and 0.1, 0.5, 1, 2.5, 5, 10 µmol/L DOX)
  with error-bar caps. It has no individual points (n = 3), so F3A is recorded under `no_points` and no script was written.
  No table in the main text or supplement (s001 has no viability values; s002 is primers) and no released data give the values.
- Record note: the legend reads the asterisk as "DOX vs control", but the single asterisk in A sits at the 2.5 µmol/L pair,
  which matches the text's day 30 vs day 60 reading. The record reader already flagged this as suspected_error on F3A_viability_c25.

### F3B (Fig. 3b, TUNEL positive cell content, %)
- Page 7, panel B is vector: 8 bars (white = day 30, black = day 60; control and 0.5, 1, 2.5 µmol/L DOX) with SEM
  error-bar caps. It has no individual points (n = 3), so F3B is recorded under `no_points` and no script was written.
  No table in the main text or supplement (s001 holds Supplemental Figures 1–2 without TUNEL; s002 is primers) and no
  released data give the values.
- Record note: the legend reads the asterisks as "DOX vs control", but in B they sit over the day 60 bar of every pair,
  including the control pair (no DOX). That fits the text's day 30 vs day 60 reading, which the record uses. The control
  pair item (F3B_tunel_c0) carries p "*P < 0.05" with no stated_direction.

### F3D (Fig. 3d, Bcl-2/Bax relative gene expression ratio)
- Page 7, panel D is vector: 2 bars (white = day 30 dox, black = day 60 dox, 2.5 µmol/L, 24 h) with upper error-bar caps
  and one asterisk over the day 60 bar. It has no individual points (n = 3), so F3D is recorded under `no_points` and no
  script was written. No table in the main text or supplement (s001 holds Supplemental Figures 1–2; s002 is primers) and
  no released data give the values.
- Record note: the day 60 bar is the taller one. A higher Bcl-2/Bax ratio usually means less apoptosis, so this agrees
  with the text's "higher apoptosis level in the day 30 hiPSC-CMs".

### F3E (Fig. 3e, JC-1 relative fluorescence intensity of RED/GREEN)
- Page 7, panel E is vector: 10 bars (white = day 30, black = day 60; control and 1, 2.5, 5, 10 µmol/L DOX), with each
  control set to 1.0, SEM error-bar caps, and asterisks over the day 60 bars at 1, 2.5 and 5 µmol/L. It has no individual
  points (n = 3), so F3E is recorded under `no_points` and no script was written. No table in the main text or supplement
  (s001 holds Supplemental Figures 1–2; s002 is primers) and no released data give the values.
- Record note: the legend reads the asterisks as "DOX vs control", but they sit only over the day 60 bars at 1, 2.5 and
  5 µmol/L. That fits the text's day 30 vs day 60 reading, which the record uses (items c1, c25, c5; direction up,
  matching the taller day 60 bars). The 10 µmol/L pair has no asterisk and no item.

### F4A (Fig. 4a, MitoSOX fluorescence intensity)
- Page 8, panel A is vector: 10 bars (white = day 30, black = day 60; control and 1, 2.5, 5, 10 µmol/L DOX) with upper
  error-bar caps and one asterisk over each day 60 bar. It has no individual points (n = 3), so F4A is recorded under
  `no_points` and no script was written. No table in the main text or supplement (s001 holds Supplemental Figures 1–2;
  s002 is primers) and no released data give the values.
- Record note: the asterisk over the control pair (no DOX) cannot be "DOX vs control" as the legend says; the record's
  day 30 vs day 60 reading (already noted in its suspected_error) fits the marks. The day 60 bar is taller at every dose,
  matching the stated direction up.
- Fig. 4b (unit F4B, DCFH-DA fluorescence intensity): vector bars (mean, day 30 white, day 60 black) with upper error caps
  for control and 1, 2.5, 5, 10 µmol/L DOX; no individual points, so it is recorded under `no_points` and no script was
  written. No table or released data give the values. As in Fig. 4a, an asterisk sits over the control pair, which
  cannot be "DOX vs control" (the record's suspected_error); the day 60 bar is taller at every dose, matching the stated
  direction up.

### F4E1 (Fig. 4e left panel, Mitotracker fluorescence intensity)
- Page 8, panel E (left) is vector: two bars (white = day 30, black = day 60) with upper error-bar caps on an axis
  4000–8000 and one asterisk over the day 60 bar. No point markers lie in the panel (only the two bar rectangles, their
  caps and the axes), so with n = 3 F4E1 is recorded under `no_points` and no script was written. No table in the main
  text or supplement (s001 holds Supplemental Figures 1–2; s002 is primers) and no released data give the values.
- The day 60 bar is taller, matching the stated direction up. Record note: the legend's letters run one ahead of the
  printed panel letters (legend "(F)" describes this quantification, which sits in panel E), as the record's anchor
  already reflects.
- F4E2 (Fig. 4e right panel, Mitosox/Mitotracker intensity): an embedded raster image (page 8) of six bars (white = day 30,
  black = day 60; control, Dox, Dox+NAC) with upper error caps only, no individual points, so it is recorded under
  `no_points` and no script was written. No table or released data give the values. Record notes: the figure labels the
  groups "Dox" and "Dox+NAC" without a concentration; the record's items carry the ** / # / ## marks as printed.

### F4H (Fig. 4h, CCK8 relative cell viability with or without NAC)
- Page 8, panel H is vector: six bars (white = Control, black = DOX, grey = DOX + NAC, for day 30 and day 60) with SEM
  error caps on an axis 0.0–1.5 and significance lines with asterisks. No point markers lie in the panel, so with n = 3
  F4H is recorded under `no_points` and no script was written. No table in the main text or supplement (s001 holds
  Supplemental Figures 1–2; s002 is primers) and no released data give the values.
- Record notes: the legend describes this panel as "(I)" (its letters run one ahead of the printed panel letters), and
  the figure marks every pairwise difference with "*", where the legend gives "#" for DOX + NAC vs DOX; the record's
  nac_vs_dox items carry '*P < 0.05' as printed in the figure. By eye, DOX + NAC sits above DOX at both days
  and closer to control at day 60, which fits the text; these are not recorded values.

### F5B (Fig. 5b, gamma-H2A.X fluorescence intensity)
- Page 10, panel B is vector: ten bars (white = day 30, black = day 60; control and 1, 2.5, 5, 10 umol/L DOX) with
  upper error caps only on an axis ticked 2000-6000. No point markers lie in the panel, so with n = 3 F5B is recorded
  under `no_points` and no script was written. No table in the main text or supplement (s001 holds Supplemental
  Figures 1-2; s002 is primers) and no released data give the values.
- The figure marks every day 60 bar with "*", including control (the record's F5B_h2ax_c0 item has no stated
  direction). By eye, the day 30 bar is taller than the day 60 bar at every dose, which fits the text ("significantly
  higher in the day 30 hiPSC-CMs"); these are not recorded values. Record note: the record's stated_direction "up"
  on F5B_h2ax_c1..c10 compares d30 against d60, so "up" must mean day 30 above day 60.

### F5C (Fig. 5c, TOP2A and TOP2B gene expression by QPCR)
- Page 10, panel C is vector: two stacked bars (day 30, day 60), each a white TOP2A segment under a black TOP2B segment,
  with an upper error cap on each segment, on an axis 0.00-0.08 ("Gene expression"). No point markers lie in the panel,
  so with n = 3 F5C is recorded under `no_points` and no script was written. No table in the main text or supplement
  (s001 holds Supplemental Figures 1-2; s002 is primers) and no released data give the values.
- By eye, the day 30 TOP2A segment is far taller than its TOP2B segment, and at day 60 the TOP2B segment is the taller
  one, which fits the text (day 60 "a higher percentage of TOP2B", day 30 "mainly TOP2A"); these are not recorded values. The figure prints no significance marks.
  Record note: because the bars are stacked, a TOP2B segment's height is a difference of two bar edges, not its top.

### F5D (Fig. 5d, gamma-H2A.X fluorescence intensity with or without DEX)
- Page 10, panel D is vector: six bars (white = day 30, black = day 60; Control, DOX, DOX + DEX) with upper error caps on
  an axis 1000-5000. The panel's drawings are only bar rectangles, error caps and axes, with no point markers, so with n = 3
  F5D is recorded under `no_points` and no script was written. No table in the main text or supplement (s001 holds
  Supplemental Figures 1-2; s002 is primers) and no released data give the values.
- The figure prints "*" over both DOX bars and both DOX + DEX bars, and "*#" over the day 60 DOX + DEX bar only. The
  record's items (dox_vs_ctrl and dex_vs_ctrl at each day, d60 dex_vs_dox) follow those marks. By eye, DEX lowers the day 60
  bar clearly and the day 30 bar not at all, which fits the text; these are not recorded values.

### F5F (Fig. 5f)
- Fig. 5f is six vector bars (relative cell viability by CCK8, axis 0.0-1.5; white = Control, black = DOX, grey = DOX + DEX
  at day 30 and day 60) with SEM error caps and no individual points, so it is recorded under `no_points` and no script was
  written. No table in the main text or supplement and no released data give the values.
- The figure prints significance lines: day 30 "*" for DOX vs Control and "n.s." for DOX + DEX vs DOX; day 60 "*" for DOX vs
  Control and "*" for DOX + DEX vs DOX, and "n.s." for DOX + DEX vs Control. The outer day 30 line "*" spans Control to
  DOX + DEX. These marks are the only source for the F5F items' tests; no values were read.

## Vocabulary agent

- **DEX was matched to dexamethasone.** An older synonym `Dex` on CHEBI:41879 (dexamethasone) makes code match this paper's
  "DOX + DEX" to doxorubicin + dexamethasone, but here DEX is dexrazoxane ("dexrazoxane (DEX)"). I adopted CHEBI:50223
  "(+)-dexrazoxane" (synonym "dexrazoxane") and stored a mapping for "DOX + DEX" that overrides the match. Edits can only
  add, so the ambiguous `Dex` synonym stays. Any other paper that says "DEX" for dexrazoxane will be mis-matched unless it
  stores a mapping. A person should decide whether such synonyms can be retired.
- Dexrazoxane id: picked (+)-dexrazoxane CHEBI:50223 over razoxane CHEBI:50225 (the racemate). ChEBI has no entry labelled
  plain "dexrazoxane".
- Flags: `preparation` "stained with 2 μmol/L JC-1" is *not a context*: it gives the dye, not the sample's state (live,
  fixed…). `measurement_calcium_mM` "calcium-free" is *not a context*: it is a word in a quantity field and no such state is
  declared. Unit F2i also mixes the transients recorded before caffeine with the caffeine bolus given in a calcium-free
  bath. `measure` "mitochondrial distribution and sarcomere development" is *several measures*.
- Split request: preparation "passaged and cultured in 96-well plates" → "96-well plates" to `platform`.
- Gene expression: `normalised_to: GAPD` is taken from each item's method ("normalized to the average expression of GAPD").
  It is left off the three ratios, where the reference gene cancels. `expressed_as` is not set, because the paper does not
  say whether "relative" means fold against a reference group.
- TUNEL-positive cells went to `apoptotic_cell_fraction`, since TUNEL detects DNA fragmentation. That term's scope names
  PI flow cytometry as its example, and it keeps marker stains out, so this choice is debatable.
- γ-H2A.X intensity went to `protein_fluorescence_intensity` (protein γ-H2A.X). The vocabulary has no DNA-damage measure.
- "relative cell viability" (CCK8) → `metabolic_viability` with assay CCK8.
- "Mitosox/Mitotracker fluorescence intensity" → `superoxide_level`, expressed_as normalised, normalised_to Mitotracker
  fluorescence intensity.
- Possible record issue: "fixed with 4% PFA" and "fixed with 4% paraformaldehyde" are two protocols (imaging, flow), not
  wording copies, so both were mapped.
- Possible record issue: `measurement_medium` "serum-free medium" is the medium the MitoSOX/DCFH-DA dyes were diluted in for
  loading. It is not clearly the bath during imaging.

## Formula agent

- No derived value in this paper can be rebuilt: the methods never print a formula's inputs, and every figure bar chart
  lacks points, a table or released data (no data.yaml or readings.yaml). All 55 derivations give "cannot check". They
  are kept so the completeness list shows what was derived and how.
- qPCR (23 single-gene items): "normalized to the average expression of GAPD" is mapped to `ratio_def` (target/GAPD).
  The quantification method (2^-ΔΔCt or standard curve) is not stated, and neither is the further division by the
  reference group (the figures show the reference bar at 1.0). Both are written as labelled alternatives. I was unsure
  whether the step to the reference group should be a separate chained derivation. Without a printed value, it would
  add nothing that code could check.
- Relative cell viability (CCK8), TUNEL % and Mitosox/Mitotracker are named only in axis labels and legends, with no
  methods sentence. I wrote formula "not stated" and mapped each to `ratio_def` as the operation its name implies. A
  blank-subtracted alternative is given for CCK8.
- S2A amplitude: "F/F0" is the y axis of Figure S2B (supplement). Fura-2 is ratiometric (340/380), but no wavelength or
  ratio is stated. F2I "level of SR function" values are printed without a unit. I mapped them to ΔF/F0
  (`relative_change`) from the "Δ F/F0" text in Fig. 2i. That text may be the trace scale bar, not the unit of the
  printed 0.8167 / 1.307. This is the least certain mapping.
- F1H purity ">95" %: bound `fraction_bounds` applied; the gate accepted a lower-bound printed value as the bound's target.
- Not treated as derived: sarcomere length, transient duration, the raw fluorescence intensities (MitoSOX, DCFH-DA,
  Mitotracker, γ-H2A.X). Their extraction procedure (High Content Analysis, ImageJ) is not stated as a formula.
- No proposals; no models used, so no assumption reports.
