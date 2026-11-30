## Record reader

- **Hepatocytes as groups in a hiPSC-CM field.** Half of this paper's measurements are of human primary
  hepatocytes (or HepG2/C3A), which no group kind fits: they are neither engineered cardiac tissue nor a native-tissue
  or other-study benchmark. I wrote them as ordinary (engineered) groups whose `cell_types` is the hepatocytes, so their
  context (coating, seeding density, medium) is the paper's, and their contrasts against the cardiomyocyte groups are
  never drawn by any item.
- **Co-culture groups per measured cell type.** In a co-culture the construct holds both cell types, so a single
  co-culture group cannot carry both coatings and seeding densities. I wrote two groups per co-culture (`cm_cc`, `hep_cc`)
  that share `cell_types` ("… cardiomyocytes + … hepatocytes") and differ in coating, substrate and seeding density. No item
  compares them; they exist so each measurement sits on the surface it was made on.
- **Medium composition cannot be anchored word by word.** `supplements` holds the HSL2 and HSL3 compositions, which are
  given only as supplementary tables (one component per row), so no 30-word quote holds every word of the set. I wrote the
  value as a `+` set with an inline anchor pointing at the table's caption, which the gate accepts without the
  word-holding check. `cm_medium` is the paper's own name for the medium ("HSL2 medium", "HSL3 medium").
- **Which chip a measurement was made on.** Each flow unit holds both a cMEA and a cantilever chip, so `platform` is
  the housing ("pumpless microfluidic system") and the chip appears as the item's `substrate` (fused silica, or
  silicon-on-insulator) and in its `method`. `pacing` likewise sits on items: spontaneous for beat frequency, the 0.5–4 Hz
  sweep for conduction velocity and mISI, 1 Hz for force.
- **Time after dosing as `x`, not as groups.** In Fig. 6 and Fig. 7 the test is drug against control, measured at 24 h
  and 72 h, so I kept the two time points as the values' `x` and the unit's `time_point`, and made groups only of
  drug/control × with/without hepatocytes. Dose levels, where the test runs along the dose (Fig. 4, Fig. 5), are groups.
- **The two P per parameter in the Fig. 3 legend.** "conduction velocity (p = 0.8, 0.03) …" prints two P per parameter
  for one two-way ANOVA; I assigned the first to the effect of culture time and the second to the effect of the presence
  of hepatocytes, in the order of the preceding sentence. The culture-time effect has no groups of its own (days 1–7 are
  plotted, never printed), so I wrote it as a measurement item over both groups with the test in `stats`.
- **Conflicting numbers kept, not chosen.** The conduction-velocity reduction (24.57 ± 4.75%, p = 0.03 / p = 0.0006 and
  24.6 ± 6.3% in the discussion), the terfenadine viability loss at 10 μM (44.7 ± 11.9% / "50% of cell death"), the mISI
  increase (71.3 ± 39.3% / 71%) and the beat-frequency ANOVA (p = 0.002 / p = 0.049) are each written twice, with
  `p_values` or a `suspected_error`.
- **Significance with no printed P.** Many statements say "significantly" while the only threshold is in the legend. I
  wrote the legend's threshold sentence as the P ("*p < 0.05, **p < 0.01; ***p < 0.001 (figure legend)"), which a parser
  will read as the weakest of them. The Methods' paper-wide threshold is unusual — "differences with p-values < 0.08 were
  taken as statistically significant" — and the Fig. 6 and Fig. 7 legends carry a matching "a p < 0.08" mark.
- **Where the (p < 0.001) in the discussion belongs.** "induced the hepatic CYP 3A4 activity … in a dose-dependent
  manner and without affecting the hepatic viability (p < 0.001)" breaks across pages; the P could belong to the induction
  or to the viability statement. I wrote it for the induction (which the Fig. 8 legend marks ***p < 0.001) and noted the
  ambiguity on the item.
- **Figure-only values left out.** Fig. 4, 5, 8 and 9 plot dose-responses and concentration-time profiles whose
  concentrations, points and significance marks are printed only inside the images; I recorded the levels the text names
  (500 μM, 2 mM, 9 mM, 300 nM, 500 nM, 1/5/10 μM) and left the rest to the figures reader. CYP1A1 under cyclophosphamide
  in the flow system (Fig. 8a) is plotted but never discussed, so it has no item.
- **Model outputs.** The CFD shear-stress field (Supplementary Figure 1), the predicted concentration profiles (Fig. 9a)
  and the fitted Michaelis–Menten constant (Km = 15 μM) are model outputs and are not items. The one exception is the
  printed mean difference between prediction and measurement (23.7 ± 33.1%), which I recorded as an item because the
  abstract's validation claim rests on it; it is noted as resting on a model output.
- **No cell line, no differentiation.** The cardiomyocytes are bought cryopreserved (Cellular Dynamics International),
  so `cell_line`, `number_of_lines`, `differentiation_factors`, the Wnt and insulin days, purity and
  `cm_day_at_formation` are *not stated*; nothing was filled from the vendor's product.
- **Flow, rocking, shear and daily medium exchange** are stated conditions no field holds, so they are
  `other_conditions` of the flow units, together with the PEG and DETA surface chemistry of the chips.
- **Images and the two supplementary media tables are not units.** Fig. 1 (device), Fig. 2a and d, Fig. 3a–b and
  Supplementary Figure 2 are morphology or schematic panels with no measurement; Supplementary Tables 1 and 2 are medium
  compositions, i.e. context, so they feed `supplements` and `cm_medium` rather than becoming table units.
- **The NIH author manuscript is a duplicate.** `nihms-1504264.pdf` is the accepted version of the same article; it is
  in `source.not_used` so that the same number printed in two files is not recorded as two printed values.

## Vocabulary agent

- **mISI mapped to *shortest captured pacing cycle length*** (synonyms "mISI", "minimum interspike interval"). The paper
  measures it from a 0.5–4 Hz frequency sweep (the shortest interval the cells still follow) but calls it a
  "QT-interval analogue". I chose the operational definition over the analogy (not `qt_interval` or
  `field_potential_duration`); a re-map checkpoint should check this against ref. 19.
- **HepG2/C3A in `cell_types`.** CL has no class for cell lines, so I added the own term `cell_types:hepg2_c3a` with
  Cellosaurus xref CVCL_1098, rather than mapping it to hepatocyte (CL:0000182). The `cell_line` field holds hiPSC
  lines only, so I sent no split request.
- **"no drug treatment"** is mapped to `treatment:medium_alone` with control "no drug treatment". It reads like the
  state *none*, but the reader wrote it as the control group's treatment, so a mapping keeps the paper's name for it.
- **Vehicles.** "vehicle control (water)" is mapped to water (CHEBI:15377) and "vehicle control (DMSO)" to DMSO
  (CHEBI:28262), as the vehicle term's scope says to do for a named solvent.
- **"L-Tyroxine"** (Supplementary Table 1) is a misspelling of L-thyroxine. It is added as a synonym of CHEBI:18332 in
  the paper's exact words.
- **Proteins absent from ChEBI** (BDNF, NT-3, NT-4, vitronectin, agrin, laminin, Shh) are own `supplements` terms. BDNF
  has only a recombinant methionyl drug entry (CHEBI:758056), which the paper does not name.
- **"glass coverslip"** is matched by code to {coverslip, material not stated; glass}. Both synonyms exist, so the set
  carries a "not stated" term beside glass. This is a vocabulary overlap, not a reader error, and I did not change it.
- **Albumin and urea production** map to secreted protein level (albumin) and net metabolite exchange (urea).
  `normalised_to` (1 × 10^6 hepatocytes) is stated only for Fig. 2, so I left it out of the mapping.
- **"cytochrome p450 activity"** (TXT1, "CYP activity", data not shown) does not name 1A1 or 3A4. It is enzyme activity
  with enzyme "cytochrome P450 (isoform not stated)", not a *several measures* flag.
- **Possible reader slip.** TXT2's `platform` is *not stated*, but the hepatocytes there sit on glass coverslips
  (`substrate`) in the static and flow set-ups, so the platform may be readable. I did not fix it.
- No flags and no split requests.

## Formula agent

- **No numbers to carry.** The paper has no `data.yaml` or `readings.yaml`; every percentage is built from figure
  values that were not read. All 31 derivations are therefore *cannot check*; only formulas, dimensions and the 17
  fraction bounds (all consistent) are checked. Reading Figs. 3C, 5A, 6A–E and 7A–E would make most of them checkable.
- **What "% decrease" in the flow system means is not stated.** Methods say MEA values and force are "relative to
  measurements taken on day 4 ... and compared to control conditions". I wrote the decrease of the drug group's
  day-4-normalised value relative to the control's (`relative_decrease`), with two labelled alternatives: drop from the
  drug group's own day-4 value (control ignored), and a percentage-point difference of the two normalised values.
  Increases (mISI 71.3%, 117%) are written the same way with `relative_change`.
- **Upper bounds printed as percentages** ("within 18% of the control", "less than 19%", "less than 13% overall") are
  not values a formula produces; I gave them `no_formula`. The library has no entry stating |x − x0|/x0 ≤ b, and
  `fraction_bounds` does not express a paper's own stated bound, so code cannot check them.
- **CV reduction printed twice** (24.57 ± 4.75%, "maximum ... at day 6"; 24.6 ± 6.3%, "average reduction"). I wrote
  both against the same `relative_decrease`; for the "average" one, whether it is the mean of daily reductions or the
  reduction of means over days is not stated. The 0.05 m/s maximum decrease is written as a difference of group means.
- **F9 model difference 23.7 ± 33.1%.** The sign convention, the reference (measured or predicted) and the compound
  are not stated; written as the signed relative change from the measurement, averaged over time points, with
  absolute-difference and relative-to-prediction alternatives.
- **F9 98% loss** is taken relative to the nominal 10 μM dose (printed); a measured initial concentration is possible.
- **Force in μV.** Force from detector voltage via Stoney's equation is stated only by citation [64] and no force in
  newtons is printed; recorded as a `no_formula` derivation with a `by_reference` input (completeness list).
- **Static beat frequency** ("timing the period required to complete ten contractions and dividing by the number of
  intervals") gives a mean period, from which frequency follows by `frequency_def`, but no absolute frequency is printed,
  so no derivation was written for it; it is noted on F2C.
- No model is used, so no assumption reports; no proposals.
