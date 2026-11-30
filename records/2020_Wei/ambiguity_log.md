## Record reader

- **A methods paper with almost no printed numbers.** Fig. 4–7 show example traces and (Fig. 7b, 7c) bars and
  line plots with no printed values; only three numbers are printed anywhere (5 minutes of perfusion, spontaneous
  rate < 0.5 Hz, N = 7 / N = 3). I therefore wrote most items with `stated_direction` and left `values` empty, as
  the brief directs when a direction is stated but no values are printed. The figures-and-data reader will have to
  decide whether Fig. 7c line plots give individual points.
- **Spiking HEK cells are not hiPSC-CMs.** Most of the paper's evidence is in an engineered HEK line. The field set
  has no field for "not a cardiomyocyte at all", so I wrote `cell_line: Spiking HEK`, `cell_types: HEK cells`,
  `genotype: Nav1.3 + Kir2.1` and *not applicable* for every differentiation field. Groups stay `kind: engineered`
  (they are not native tissue and not another study's data), so they inherit the unit context, which is right here.
- **Perfusion is the contrast, and no field holds it.** The contrast of the whole paper is perfused vs non-perfused
  wells. I put it in `platform` ("96-well plate + HT-μUPS perfusion" vs "96-well plate"), with flow rate, medium
  volume and manual medium exchange as `other_conditions` of the groups. `mechanical_load` would have been wrong
  (shear during culture is not a load the field describes), and `treatment` would have been wrong (no drug).
  A `perfusion` field would be the clean answer.
- **Time within an experiment vs day of culture.** For the acute units I used `time_point` ("0 h", "2.5 h",
  "2 hours") and for the chronic units `day_of_measurement` ("day 0", "day 5", "day 6", "days 0 to 2"). "days 0 to
  2" is a span, not a day; the quantity field takes it as printed text.
- **Figure-panel labels are images.** "0 h" and "after 2.5 h perfusion" in Fig. 4d are not extractable text, so
  their context anchors are `kind: unit`. The 2.5 h label contradicts the text's "after 3h" — recorded as a
  suspected error on both Fig. 4 time items and as a cross-reference, not corrected.
- **Three perfused traces, one static trace (Fig. 7c).** The legend says blue, grey and orange are perfused and
  yellow is static culture. That is n = 3 vs n = 1 per time point with no test printed. I wrote one group per
  condition × day rather than per trace, since the paper never labels individual traces as separate conditions,
  and noted the imbalance in the unit note and in the claim judgements (`replication: overstated`).
- **CFD simulation (Fig. 2a–c) left out** as a model output, per the spec; only the dye perfusion test (Fig. 2d) is
  a unit. The shear-stress numbers in the Methods ("< 2.5×10⁻³ 1/s", "~2.0×10⁻⁵ dyn/cm²") are therefore not values
  of any item — they are simulation outputs, which I think is right but is a judgement.
- **One sentence, two conflicting flow rates** for the same test (0.2 mL/min in the text, 0.4 mL/min in the legend
  and the figure). Recorded as a suspected error on the item; the 0.4 mL/min is the unit's `other_conditions`
  because the legend states it for the shown result.
- **Spread of Fig. 7b**: legend says mean ± SD, Methods say mean ± SE. Both recorded (suspected error); `spread`
  is not written on a value because no value is printed.
- **Significance threshold**: Methods state "P<0.01 was statistically significant" and Fig. 7b shows "**". I wrote
  `p: "**P<0.01 (Methods)"`.
- **Compound claims.** "improved cell viability and ... calcium responses" asserts two directions on different
  items, so I split it into an a/b pair wherever it recurs (abstract, section title, figure title, discussion) and
  linked the repeats with `restates`. Which of the four repeats is the "original" is arbitrary; I pointed them all
  at the abstract pair.

## Vocabulary agent

- **Perfusion is not a platform.** `platform: 96-well plate + HT-μUPS perfusion` maps to 2D culture only, with a
  split request sending "HT-μUPS perfusion" to `mechanical_load`. The vocabulary already puts medium flow there (scope
  of `platform:chip_chamber_culture`; `mechanical_load:fluid_shear_stress`, "load from flowing medium on a cell
  layer"). The record reader argued the opposite above. Until a re-read, the paper's main contrast (perfused vs
  non-perfused) is invisible to code: both arms are 2D culture and `mechanical_load` is *not stated*. Open question for
  a person: perfusion for nutrient supply has no clean field; a `perfusion` field (decision at a checkpoint) may be
  better than `mechanical_load`.
- **Genotype flagged (two fields in one).** `Nav1.3 + Kir2.1` names channels expressed in the engineered HEK line from
  introduced genes (transgene scope; Kir2.1 is already `transgene:kcnj2_overexpression`), while the units' `transgene`
  gives only ChR2 / ChR2 + R-GECO. Split request to `transgene`. The spec does not say which field holds a stable
  engineered line's introduced genes; the line itself is now CVCL_5I44.
- **Cell line found in Cellosaurus:** "Spiking HEK" → CVCL_5I44 *NaV 1.3 KIR 2.1* (adopted, synonym added).
- **No CL class for HEK cells:** mapped to CL:1000497 *kidney cell* with `no_ontology_term`.
- **R-GECO version from the methods:** the legend's "R-GECO" is the methods' CMV-R-GECO1.2-mCherry; new term
  `transgene:r_geco1_2` under R-GECO1.
- **CDI cell culture medium** → supplier's maintenance medium (supplier CDI); the paper does not say plating or
  maintenance.
- **Medium exchange time** has no `flow_rate` (its key needs `measure.flow_rate`): the record labels the flow rate a
  suspected error (0.2 vs 0.4 mL/min).
- **Loose measure fits:** "membrane voltage" → action potential (no synonym: broader); "PI signal count" → dead cells
  per area (per-image count, denominator implicit); "cell morphology (brightfield)" → cell morphology, though the
  feature (aggregation, monolayer disruption) involves many cells; "proliferation to confluent layers" → cell
  proliferation, assay not stated (could be read as monolayer confluence).
- **Possible record issues:** measure strings carry the method ("cell morphology (brightfield)") and the level
  ("calcium transient duration (CTD90)"); short names would let code match them.

## Formula agent

- No evidence item carries a printed, read or released value that the paper derives from others (only F2d_time '5' min and TXT1_rate '<0.5' Hz, both direct observations), so no derivation has an output to check.
- Written as no_formula, for the completeness list: the normalised-trace measures (F6e amplitude, F7c peak height, max rise and fall rate). Normalisation is stated only by citation ("normalization6,45"). Unsure whether "normalization" alone counts as a named operation; I judged it does not, because it gives no reference value (F0, baseline, max).
- Not written: CTD90 (a duration read off the trace, not built from other items); the CFD shear stress (~2.0×10−5 dyn/cm2 = viscosity × shear rate 2.5×10−3 1/s × 0.89 mPa·s) and the flow rate "calculated based on the volume change". Neither is an evidence item. Observation for code: 0.89 mPa·s × 2.5×10−3 1/s = 2.2×10−6 Pa = 2.2×10−5 dyn/cm2, consistent with the printed ~2.0×10−5 because the rate is an upper bound.
- The perfusion-test flow rate is printed as both 0.2 and 0.4 mL/min (already a suspected error in the record).
