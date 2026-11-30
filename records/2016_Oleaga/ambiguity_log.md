## Record reader

- **Units cut by figure, not by organ.** Each drug figure (Fig. 4–8) is one unit with two groups (control/vehicle and
  the drug); the panels for liver, cardiac, muscle and neurons are items inside it, with the cell-specific conditions
  (substrate, coating, seeding density, preparation, bath, temperature, pacing) written in each item's context. Fig. 2
  is split (F2a–F2d) because its cardiac panel has its own pacing groups. The alternative — a unit per drug per organ —
  would have repeated the same two groups 20 times. Unclear because the spec's "one experiment as the paper presents
  it" does not say whether four organs measured in one co-cultured system are one experiment or four.
- **Table 1 is not a separate unit**, against the brief's "every table is a unit". Every number in it restates a Results
  or Discussion value for the same experiment, so it is recorded as `_table` values inside those items (code's
  reported-twice check then compares them, and it found the 33% / 37% muscle conflict). Only the two table cells that
  state something found nowhere else (DOX muscle viability, VPA neuronal cell number) are items of their drug unit,
  anchored to the table as `kind: unit` because the table is an image in the extracted text.
- **`cell_types` is the whole system, not the measured fraction.** Every measurement is made inside the 4-organ
  co-culture, so the unit context names all four cell types and the measure names the fraction measured
  ("hepatocyte viability", "cardiac beat frequency"). The mono-culture unit (TXT2) overrides it with HepG2/C3A.
- **Which neurons were used is not resolvable.** The Methods describe both NeuralStem motoneurons and CDI iPSC-derived
  cortical neurons; Fig. 2d says motoneurons and the drug sections say only "neurons". I left `seeding_density` and
  `dissociation_reagent` *not stated* for the neuronal items rather than pick a protocol.
- **Two co-culture media are described.** "The defined serum-free medium base composition used to maintain the
  functionality of the 4 organ culture system" lists fifteen growth factors and supplements; the Experimental procedure
  says the system was topped with Neurobasal + B27 + AB/AM + Glutamax. I took the second (it is the medium of the
  experiments as run) for `cm_medium` and `supplements`, and did not record the long list, which no single quote of 30
  words can anchor.
- **`mechanical_load` holds the gravity-driven flow** (qualifier: maximum shear stress 0.25 dynes/cm2). No field fits
  fluid shear on a monolayer; the alternatives were a platform qualifier or a treatment, both forbidden.
- **The vehicle.** Only atorvastatin has a stated vehicle control (0.5% DMSO), recorded as the control group's
  treatment. The APAP and AMAP solutions also contain < 0.13% DMSO but their controls are untreated; I kept the drug
  alone in `treatment` and put the vehicle in those groups' `other_conditions` rather than make every APAP/AMAP pair a
  two-factor difference.
- **`maturation_strategy: not stated`.** The co-culture is not presented as a maturation intervention, and the paper
  never says no maturation was applied, so I did not write "none".
- **Directions come from `stated_direction`.** The drug effects are printed as magnitudes of change ("reduced by
  28 ± 6%") with the direction in words and no per-group values, so each test item carries a stated direction. The two
  beat-frequency items that also print a control mean (0.9 ± 0.2 Hz) still carry one, because no treated-group value is
  printed.
- **Model output left out.** The CFD simulation (Fig. 1b, Supplementary Figure 1, shear and centreline velocity for two
  rocker settings) is not an evidence item and not a group; the abstract's claim about it (`c_cfd`) rests on nothing.
  The supplement is in `source.not_used` for that reason.
- **Supplementary Video 1 is named but absent** from the folder; the Fig. 2c muscle item rests on it. Listed in
  `source.missing`.
- **Methods reference numbering looks broken.** The force method cites "as previously reported from this group4" and
  "Stoney's equation5", the myotube method "the group6", the electrophysiology "a previously described method2" and the
  p450 assay "Li, 200964" — references 2, 4, 5, 6 and 64 of the list are none of those. I did not write these as
  `by_reference` values (that would point code at the wrong papers); the method text is recorded as stated and the
  mismatch is a `suspected_error` on the F2b force item.
- **Claims that mix an assertion about the literature with one about the data** ("We demonstrate here, for the first
  time, …") are recorded as stated claims and judged, with the first-ness noted; only the two pure literature claims
  are `kind: literature`.
- Suspected errors recorded: 0.34 cells/mm2 for 6 × 10^4 cells on a 15 mm coverslip (~1000× off); "cMEA surfaces" for
  the beating-frequency measurement, described nowhere; 33 ± 18% vs 33 ± 13% (DOX neurons); 47 ± 14% vs 47 ± 16% (ATR
  neurons); 33% vs 37% (APAP muscle); "30% reduction in viability and beating frequency" vs 28 ± 6% and 25 ± 4%
  (AMAP); p = 0.082 printed for the loss of spontaneous firing under three different drugs.
- Cytochrome p450 **1A1** activity is in the Methods but no result for it is reported anywhere, so there is no item.

## Vocabulary agent

- **Not a cardiac-only paper.** Liver, skeletal muscle and neuron measures share the hiPSC-CM measure tree. Code matched
  the neuronal `action potential peak voltage` and `resting membrane potential` to the cardiac AP terms. No key
  separates them by cell type, so they may sit beside cardiomyocyte values. Viability, contraction, cell number and
  firing mappings carry a `cell_type` qualifier for this reason.
- **cm_medium** "co-culture defined serum-free medium" was mapped to Neurobasal because the paper defines that medium as
  1X Neurobasal + B27 + AB/AM + Glutamax. The stated words do not name Neurobasal.
- **substrate** "SiO2 surfaces": added `substrate:silicon_dioxide` as a root. The paper does not say whether this is
  thermal oxide on silicon or glass, so it was not placed under glass or silicon-on-insulator. "cantilevers" was mapped
  to silicon-on-insulator using the Microfabrication methods. No synonym was added because "cantilevers" is too broad.
- **Flag (not a context):** substrate "cMEA surfaces" names a device, not a material, and contradicts the plating
  methods (the reader's suspected error).
- **Flags (several measures):** "inward sodium and outward potassium currents", "neuronal electrophysiology" (one P for
  an unnamed parameter) and "skeletal muscle viability and contractile ability" (one P for two readouts).
- **replating_coating** holds coatings for liver (collagen I), muscle and neuron surfaces (DETA). The field's scope
  covers only cardiomyocyte replating. I mapped them anyway; the reader may want to drop the non-cardiomyocyte ones.
- **Splits:** platform "4-organ system under continuous flow" (flow → mechanical_load), "liver mono-culture" (liver →
  cell_types), measure "contractile activity under broad field electrical stimulation" (stimulation → pacing).
- **Mapping choices I was unsure of:**
  - Contractile activity on cantilevers was mapped to `beating_presence`, not twitch force, because no force value is
    reported.
  - TXT1 "cell number" (a decrease over 2 weeks) was mapped to `cell_loss`.
  - "neuronal cell number" (% loss vs control) was mapped to `cell_number`.
  - "expression of cell type specific markers" covers four lineages in one item and was mapped to the lineage panel term.
- **AMAP:** ChEBI has no "N-acetyl-m-aminophenol" label. I adopted metacetamol (CHEBI:76987, 3-acetamidophenol) and
  added the paper's wording as a synonym.

## Formula agent

- **Every chain stops at "cannot check".** All 30 derivations with a library formula (percent change against control,
  % of cultures, fold change, beats per 10 s) have unprinted inputs: the papers print only the change, never the group
  means, and `figures.yaml` reads no bars (Fig. 4–8 are mean ± SEM bar charts). Reading those bars would give x and x0
  and make the percent-change items checkable; that is a reader job, not mine.
- **Viability loss: decrease or ratio?** The Methods name "percentage of cell survival relative to the control" (x/x0),
  the Results print a loss (49 ± 10%). I mapped the printed loss to `relative_decrease` (s = (x0 - x)/x0) with the
  Methods sentence as anchor; `relative_decrease_from_ratio` (s = 1 - r) would be the two-step form. Same for beat
  frequency ("percentage of change compared to the control"), mapped to `relative_change`/`relative_decrease` by the
  stated direction.
- **Aggregation not stated** for every percent change: ± SEM on a percent change implies per-sample normalisation, but
  the paper does not say to what (control mean, or a paired control). Left `not stated` so code runs both.
- **F5_beat / F6_beat:** the control mean "0.9 ± 0.2 Hz" is the x0 of the printed increase; it is the only stated input
  in the whole file. The same 0.9 ± 0.2 Hz is printed for both ATR and VPA controls (different drugs, possibly
  different vehicles: ATR's control has DMSO).
- **Beat frequency from counts** (beats in 10 s, average of 3 areas) is written as ratio_def f = N/T with T = 10 s
  printed; the mean over 3 areas is folded in, not a separate `mean_of_three` step.
- **Muscle contraction:** 60%, 50%, 76% read as shares of drug-treated cultures that stopped (ratio_def), but APAP's
  "33% decrease in the number of … cultures that contracted" reads as a relative decrease against an unstated reference.
  Each carries the other reading as an alternative. Whether "76% loss of contractile ability" is a share or a decrease
  is not resolvable from the words.
- **CYP3A4 "by 12-fold":** ratio a/b; the "increase by 12-fold" (r - 1 = 12) reading is an alternative.
- **Force (F2b):** "a modified version of Stoney's equation" is stated only by a citation whose number points at the
  wrong reference, and no force is printed; written as `no_formula` (completeness list). Stoney's equation is a film-
  stress model; I did not propose it, as nothing in this paper could use it.
- **Not written:** HSA concentrations from a quadratic standard curve and urea "per day" rates (no values printed);
  the HSA "corrected … for cells number" normalisation is unstated in form.
- **Bounds:** only the four muscle "% of cultures" values got `fraction_bounds` (all consistent). The viability and
  neuron losses are also ≤ 100% for non-negative quantities, but the bound entry is worded for fractions of a whole.
