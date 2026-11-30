## Record reader

- **Which pair each asterisk bracket spans.** Most panels mark significance with brackets inside the raster figure,
  with only the thresholds in the legend. I read the bracket ends from the page image (no crops are allowed), and
  wrote one pair item per bracket. Where the brackets are unambiguous (Fig. 3A,B; Fig. 4B,E; Fig. 5C,E,G) this is
  safe; in Fig. 1B (*** spanning Control–TnT KO, ** spanning DCM–TnT KO) and Fig. 4A (one ** bracket spanning
  Control–TnT KO) I had to judge the span from the drawing.
- **Significance stated in text but not marked in the figure.** Fig. 1B Control vs DCM, Fig. 4A Control vs DCM and
  Fig. 5I Control vs DCM are called significant (or "increased") in the text with no mark or P in the panel. I wrote
  these items with `p: significant, threshold not stated` (or `not stated` for Fig. 4A, which only says "increased")
  plus a `stated_direction`, and noted it on the item.
- **Thresholds borrowed inside one legend.** Fig. 1C carries a `**` with no test and no threshold in its own
  sentence; the Fig. 1 legend gives `**P < 0.01` for panels D–F. I wrote `p: "**P < 0.01"`, `test: not stated`, with
  a note. The alternative (the Methods' paper-wide `P < 0.05`) would have dropped the printed mark.
- **Supplementary Table 1 and Fig. 1I are one experiment.** The spec says every table is a unit and that figure
  values are taken from the table when both print them. I made a single unit `ST1` ("Supplementary Table 1
  (numerical values of Fig. 1I)") rather than a second unit for Fig. 1I, and recorded all 40 printed numbers there.
- **Calcium levels as groups.** Following "levels of a number are groups", unit `ST1` has 20 groups (2 genotypes ×
  10 Ca2+ levels), each stating `measurement_calcium_mM`. The table row cannot be quoted together with the column
  header inside 30 words, so each group's calcium value carries its own `table cell` anchor (its printed row), which
  is why these values have no `context_anchors` entry. The values additionally carry `x` so the curve keeps its
  points apart. The printed test is the genotype difference across calcium, written as a `main effect`.
- **Fig. 1J frequency.** The x-axis spans 1.0–3.0 Hz but no value and no test is printed per frequency, so I kept
  two groups (control, DCM) and put the frequency in the `pacing` qualifier instead of making frequency groups.
  The Methods state 1.5 Hz field stimulation while the Results and Fig. 1J say pacing at 1 Hz; recorded as a
  suspected error on the item, with the Methods value in the context.
- **`number_of_lines` per group.** The legends state cell lines per group, and they differ (3 / 2 / 1). I wrote it
  in the group contexts, which is what the paper states, although it means code will see a second differing field
  (and so a confound) in most pairs involving the TnT-KO line. Writing it in the unit would have hidden a real
  difference; leaving it out would have thrown away a stated value.
- **Fig. 2 is not an iPSC-CM experiment.** TnT constructs are expressed in HEK 293T cells and incubated with healthy
  control iPSC-CM lysate. I set `cell_types: HEK 293T cells`, `genotype`/`disease_model`: *not applicable* at the
  unit, and put the constructs in `transgene` per group; the DYK negative control (subtracted) and the source of the
  lysate are `other_conditions`. The paper-wide `cell_line` (by reference) still resolves here, since the lysate
  comes from those lines.
- **One-sample tests.** Fig. 2 and the IP panels use "one sample t- and Wilcoxon test" against the WT value
  normalised to 1. I wrote them as pairs (`compares: [mutant, WT]`) with the test as printed; there is no form in the
  schema for a one-sample test against a normalised reference.
- **Fig. 4A,B legend thresholds are out of order** (`*P < 0.05, ***P < 0.01, **P < 0.001`). Recorded exactly as
  printed, with `suspected_error` on the two items that use `**`/`***`.
- **Fig. 6E–G legend n.** The legend gives n for "Control (WT), n = 3 cell lines; DCM, n = 3 cell lines" while the
  panels compare DCM control vehicle with DCM A-769662. I recorded n as printed and noted the mismatch on the unit.
- **Supplementary Fig. 8 vehicle.** The control group is labelled "Cntr vehicle" only inside the panel; the legend
  says nothing about it. I used the wording "control vehicle", anchored to the Fig. 5D–E sentence, rather than
  leaving the treatment *not stated*.
- **Supplementary Fig. 5B** (5'AMP standard curve, y = 0.3911x, R² = 0.9632) is a calibration/model output, not a
  measurement of a group, so it is left out of the record as the spec requires; the PDE activity items name the
  assay in `method`.
- **`preparation` wording.** I used the paper's own word per unit (immunohistochemistry / immunostaining / lysate /
  cross-sections / fixed and permeabilized). For the FRET units the paper never says how the cells were prepared,
  so `preparation` is *not stated* even though the measurement is necessarily on living cells.
- **`cm_day_at_formation: day 25`** comes from "Following 25 days of cardiac differentiation … plated in the
  required assay format"; I applied it to the EHM units too, since EHM casting is one of those assay formats. The
  EHM culture durations (5 days condensation + 12–14 days) are not turned into a day of measurement.
- **Purity.** The only purity number, "TnT positive 89.5 %", is inside the Supplementary Fig. 1E panel. I recorded
  it as a value of unit `S1E` with a `unit`-kind anchor and left the `purity` context field *not stated*, because no
  sentence states it.
- **Qualitative panels as items.** Panels that show images with no quantification (Fig. 1G,H; Fig. 3C) are recorded
  as measurement items with a finding and no values, so claims can rest on them (presence); an alternative would
  have been to leave them out entirely.

## Vocabulary agent

- **IWR2 not in ChEBI.** The paper prints "IWR2" (Selleckchem). ChEBI has only IWR-1-endo and IWR-1-exo; I added
  the own term `differentiation_factors:iwr2` as printed. It may be a misprint for IWR-1 (or IWP-2); not corrected.
- **A-769662 not in ChEBI**: own term `treatment:a_769662`. BML-275 is the catalogue name of dorsomorphin; added as
  a synonym of CHEBI:78510.
- **Preparation "immunohistochemistry" / "immunostaining"** flagged *not a context*: they name an assay, not the
  state of the sample. The reader should give the sample preparation (fixed cells?) or *not stated*.
- **HEK 293T cells in `cell_types`**: CL has no embryonic kidney cell, so I used the broader *kidney cell*
  (CL:1000497) and marked *no ontology term*. Split request: "HEK 293T" belongs in `cell_line` (CVCL_0063). Unit
  F2 inherits the iPSC lines' by-reference `cell_line`, which does not fit HEK cells.
- **PDE activity "sarcomeric" / "cytosolic"**: the fraction is preparation content (the unit says only *lysate*).
  Split requests to `preparation`; the measure maps to *enzyme activity*.
- **"force of contraction at 1 Hz (%)"** (Fig. 1J): the figure shows force over 1–3 Hz ("response to electrical
  stimulation"). I mapped it to *force-frequency relationship*. The wording reads like force as % of the 1 Hz
  value, but the source does not say so. The reader may want to re-read the measure name and the axis.
- **"AMPK activity (p-T172 normalized)"** and the p-TnI / p-PLN measures are phospho-immunoblots. I mapped them to
  *protein level* with an `epitope` qualifier, not to *phospho to total ratio*, because no division by total protein
  is stated.
- **One wording, different normalisations**: "bound TnC/TnI/TnT normalized" covers the DYK pull-down (Fig. 2) and
  the TnT-antibody IP (Fig. 4/5, Supp. Fig. 3). `normalised_to` is left out of those mappings. The bait is TnT in
  all of them.
- **Two wordings of one measure**: "correlation coefficient of TnT and SAA signals" (F6I) and "... of SAA and TnT
  signals" (S1F) are both mapped to *correlation between staining intensities* with the same `signals`. The
  vocabulary's scope for that term says "across samples", but here the correlation is between the line-scan signals
  of two stains. It was still the closest term.
- **"DYK" negative control** → *empty vector* (plasmid expressing the tag alone). The term's definition says a viral
  vector, so the fit is loose.
- **"mechanical stretchers"** → *mechanical load, regime not stated*. The source does not say whether the stretch
  is static or cyclic. No synonym added.
- **MYL**: mapped to gene MYL2, because the Supp. Fig. 1D legend says "MYL2 (MYL)".

## Formula agent

- **No input is available for any derivation.** There are no readings.yaml or data.yaml (every panel was judged to
  have no points, and the bars were not read). The two printed outputs (AMPK 14.6-fold and 2.1-fold, Fig. 5E) rest on
  bar means that are printed nowhere, so every chain is *cannot check*. Reading the Fig. 5E bars would let code
  rebuild both folds.
- **Inputs shown only as bars are written `not_stated`.** The schema has no input form for "in a figure, not read".
  I used `not_stated: true` with a note saying it is a Fig. 5E bar. This is not a claim that the paper leaves it out.
- **What the 2.1-fold compares.** The text says "the increase of AMPK activity was substantially higher in DCM ...
  (healthy control A-769662 vs. DCM A-769662, 2.1-fold)". This reads either as treated DCM over treated control
  (taken as the formula) or as the ratio of the two A-769662/vehicle increases (a labelled alternative).
- **Fig. 4 normalisation wording.** "Bound TnT was normalized by input and GAPDH" is in the Fig. 4C-E legend, whose
  panel E measures bound filamin-C. I applied it to F4E as well (noted). How the input and GAPDH divisions combine
  (one product, or a ratio of ratios) is not stated: I wrote s/(i*g) with an alternative.
- **Fig. 2A self-normalisation.** "Bound protein was normalized by immobilized TnT-DYK" covers panels A-E, but
  panel A *is* the immobilized TnT-DYK, so its reference is unclear. The one-sample tests imply a further
  normalisation to WT = 1 that is never stated (alternative only).
- **FRET ratio wording differs.** The Fig. 3 legend says background was subtracted, while the Supplementary Methods
  give only 535/480. F3E uses the legend form (ratio_of_differences) and S4D the Methods form (ratio_def), each with
  the other as an alternative.
- **No proposals.** Some steps have no library entry: Manders' and Pearson's coefficients, the FFT regularity
  coefficient, and the 5'AMP standard-curve inversion (Supp. Fig. 5B, y = 0.3911x). Their inputs (per-pixel
  intensities, absorbances) are printed nowhere, so a new entry could check nothing here. They are marked no_formula
  for the completeness list.
- **"normalized" with no reference** (phospho and expression blots, Supp. Fig. 3 IPs, AMPK p-T172) and "relative
  mRNA" with no ddCt method or reference gene are written as formula: not stated. The quantification is missing for
  most of the paper's measures.
- **The Fig. 1J "%"** has no stated reference value, so it gets no formula.
