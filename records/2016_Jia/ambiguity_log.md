## Record reader

- **Peptide identity and concentration have no field.** The whole paper varies which RGD peptide a PEG hydrogel
  spot carries, and at what printing concentration. No field holds a surface ligand, so I put both on `substrate`
  (`{value: "PEGDA-700", qualifiers: {peptide: ..., peptide_concentration: ...}}`). A dedicated field (surface ligand,
  with a concentration qualifier) would be truer and would let the vocabulary map the sequences.
- **hADSCs are the cells of five of the twelve units.** Human adipose-derived stem cells, not cardiomyocytes, carry
  Figs. S2, 4, 5, 6 and S3. The field set is hiPSC-CM shaped, so their differentiation, purity and medium fields are
  *not applicable* and their culture medium (low-glucose DMEM) has no field: I put its additions in `supplements` and
  left the base medium out (`cm_medium` is for cardiomyocytes). Those units are still the paper's own experiments.
- **Group-against-group marks are written as main effects.** Figs. 5C, 6C, 7C, 7D and 7E print one bracket with an
  asterisk spanning a set of bars against another set, with no test named and no pairwise result. The schema's only
  set-against-set form is `compares: {condition, reference}` + `test_of: main effect`, so I used it; none of these is
  stated to be an ANOVA main effect.
- **Which bars the Fig. 7D double asterisk spans is not printed.** "laminin β4 RGD peptides, RGDSP and other RGD
  peptides from ECM proteins" — every peptide in the figure is from an ECM protein. I took the reference side to be the
  remaining "active" peptides (α5-1, Vn, Fn, α5-2, α4) and noted it on the item.
- **No test, no threshold anywhere.** Methods say only "shown in the mean ± standard derivation (SD) and analyzed using
  Sigmaplot and Excel statistical software"; legends say "Asterisk denotes significant difference". So every marked item
  has `test: not stated` and `p: significant, threshold not stated`, and no claim's support could be judged.
- **"about one-fold higher" and "at least a one-fold increase" are not recorded as values.** Each relates a *set* of
  groups to a set, and `between` takes exactly two groups. They are in the items' findings and as `stated_direction`.
- **"~50% of RGD peptides could not support adhesion"** counts peptides, not a measure of any group, so it is a claim
  (`C_half_inactive`) resting on F7D_star and no evidence item.
- **n.** "The screening results have been validated with 18 replicates" is the only n in the paper; what a replicate is
  (spot, slide, differentiation) is not stated, and no n at all is printed for the hADSC experiments.
- **Figure-internal numbers** (R² of each sigmoidal fit, the LC-MS molecular weights and peaks, the Fig. 1B spot
  dimensions) are anchored `kind: unit`: they exist only inside images and no text or table prints them.
- **Fig. 7A classes and Fig. S5** show representative images sorted into no/minimal/moderate/effective adhesion. I made
  S5 a unit with one measurement item per labelled peptide; the four classes of Fig. 7A are not groups of a condition,
  so Fig. 7A itself is not a unit.
- **37 °C is culture, not measurement.** `temperature` is the measurement temperature and every measurement is of fixed,
  stained cells, so it is *not stated*; the incubator's 37 °C has no field (only its 5% CO2, in
  `incubator_atmosphere`), and I did not duplicate it as another field's words.
- **`seeding_density`** holds the pre-culture plating density ("3 × 105 to 4.0 × 105 cells/well"); the density at which
  cells were seeded onto the microarrays — the step that matters here — is not stated.
- **"according to the manufacturer's protocol" and the Novabiochem manual** are statements by reference to documents
  that are not citations in the reference list, so they are not `by_reference` values: the fields they would fill are
  *not stated*. The record holds no by-reference value.
- **Two PDFs of the same paper** (author manuscript and published article) are both listed in `source.files`; quotes are
  found in whichever extracts them. Supplementary Figure 4 (an alignment table, no measured values) is in `not_used`.

## Vocabulary agent

- **"1% antimycin"** (supplements, Section 2.4): printed as "antimycin". ChEBI has ANTIMYCIN (CHEBI:40784), a
  respiratory-chain inhibitor that would be an odd routine medium additive; the vocabulary also has
  antibiotic-antimycotic, which is probably meant. Choosing either would be inferring, so this part is mapped to the
  broader ChEBI *antimicrobial agent* (CHEBI:33281), true under both readings. The reader copied the paper's word
  correctly; a person may want to settle it.
- **Supplement concentrations**: the mapping carries `concentration: 10%` for FBS only (the only term that declares it);
  the three 1 % values are in the note. A set mapping cannot give a qualifier per term.
- **F1_dimensions** is flagged *several measures*: one item holds the spot diameter and two spot spacings; the reader
  should split it into a diameter item and a spacing item.
- **F3_linearity**: the measure is worded as the spots' fluorescence intensity (mapped to *fluorescence of a label bound
  to a surface*), but its only value is the R² (0.9994) of the linear fit of intensity against peptide concentration.
  The reader may want the measure worded as the fit's R² (that would map to *R squared of a fitted curve*).
- **S1 molecular weight**: each item holds a calculated molecular weight (unit not stated) and an observed m/z peak.
  Both map to one new measure, *synthetic peptide molecular mass*, whose definition covers both. If they are ever
  compared, the reader could split calculated and observed values into two items.
- **Sarcomeric actinin per cell** (F7E): the paper sums green pixels through the z-stack ("fluorescence area coverage"),
  divides by cell number and normalises to blank PEG-700 spots. It is mapped to *protein fluorescence intensity* with
  `expressed_as: normalised` and a `normalised_to` that names both divisors, although that term's definition says mean
  intensity.
- **Replating coating "0.1% gelatin"**: the hiPSC-CMs were thawed onto gelatin-coated 6-well plates for 4 days, then
  detached and seeded on the arrays. That is a pre-plating coating, not the surface the measured cells sat on (the
  substrate field holds that). Mapped as stated.
- **New terms**: platform *hydrogel microarray* (under 2D culture); measures *attached cell number per array spot*
  (under adhered cell number per culture compartment), its child *saturated attached cell number per array spot*
  (the fitted plateau), and *synthetic peptide molecular mass* (top level). The substrate qualifiers `peptide` and
  `peptide_concentration` that the reader used are now declared on PEG hydrogel, so PEGDA children inherit them.

## Formula agent

- **Few derived values are printed.** The record has no data.yaml, readings.yaml or figures.yaml, and Figs. 3B, 5B–C, 6B–C
  and 7C–E have no values in the record, so every derivation is *cannot check*. Readings of Fig. 7E (actinin per cell) and
  of Figs. 5B/6B (the points of the sigmoids) would be the first thing to add.
- **Actinin per cell (F7E)** is written as two `ratio_def` steps (fluorescence / cell number, then / blank PEG-700).
  Whether the blank is one mean (one constant: means and SDs scale with it) or each array's own blank spot is not
  stated; both are listed as alternatives. The paper's "fluorescence intensity" is a sum of green pixels ("fluorescence
  area coverage"), an area rather than an intensity; noted for the measure, not a formula conflict.
- **Saturated cell number (F5, F6)**: the plateau of a sigmoid whose equation is not printed (the relationship is cited
  to [10]). It is a curve fit, so it gets `no_formula`, with one entry per comparison item. I did not use
  `boltzmann_activation` because it is a voltage-gating model.
- **R² values (F3, F5, F6)** get `no_formula`, because R² needs the fitted points and no proposal is made for it. I
  applied `fraction_bounds` to all 11 printed R² values, and all are consistent. That bound is exact for the linear fit
  (F3). For the sigmoid fits only the upper limit is strict, since 1 − SSres/SStot can be negative for a poor nonlinear
  fit. I could not find whether the bound entry is meant to cover R².
- **Not recorded as derivations**: "about one-fold higher" (F5) and "at least a one-fold increase" (F6) are stated
  relative changes (≈100 %), but they are recorded only as stated directions with no value, so there is no output to
  attach a `relative_change` step to. The S1 LC-MS peaks are measurements, not derivations. (Observation for code: the
  printed peaks 914.42/914.35 lie about 0.5 below the expected [M+H]+ of 913.89 + 1.007 ≈ 914.90.)
