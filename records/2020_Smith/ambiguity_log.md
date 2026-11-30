## Record reader

- **Where nanotopography goes.** Flat versus patterned is the paper's main factor. I could have put it in `platform`
  (2D surface format), `maturation_strategy` (alignment cue) or `substrate`. I wrote it as a `substrate` qualifier
  (`Nafion`, `topography: flat` / `nanotopographically patterned`, `feature_size`) so that it sits in one field across both
  device and cell units. `maturation_strategy` is `not stated` everywhere so the same fact is not written twice. A field
  convention for surface topography would help.
- **PEDOT electrode coating.** No field covers electrode material. I wrote it as a member of the `substrate` set
  (`PEDOT`, `Nafion + PEDOT`). I chose that over `other_conditions` because otherwise the PEDOT pairs (F1g, Table S1)
  would differ in no field.
- **Device-only units (F1g, ST1).** Noise and impedance were measured with no cells. Cell fields are `not applicable`
  there, so almost every field differs between units and `default_context` is nearly empty.
- **LCV against TCV (Fig. 2c, 2d, 2k–l).** These are tests between two measures in the same wells or images. I wrote them
  as `groups:` items with the printed mark in `stats` and a note. Fig. 2c also has a *** bracket between flat TCV and
  patterned LCV, which differs in both group and measure. The schema has no form for it, so it is a measurement item
  with a note.
- **Fig. 1f single asterisk.** It sits over the PUA bar with no bracket. I recorded it as an omnibus item and did not
  pick a pair.
- **Neuron burst values (Fig. 3c–e text).** "patterned neurons exhibited increases ... (343.88 ± 33.79 versus 496.00 ±
  32.49, respectively)". Read with "respectively", this gives patterned the smaller value, but the figure and the word
  "increases" say the opposite. I attached the values in the sentence's order (as printed) and flagged a suspected error
  on all three items.
- **Text "significant" with no P or asterisk** (drug against baseline, cTnI, carbenoxolone in TXT1, patterned TCV vs LCV
  curves): written as `P < 0.05 (Methods)`, the paper-wide threshold. Text "no significant difference" or "no
  difference" with no P: `not significant`.
- **Tests.** The Methods say only "t-tests or Mann Whitney-U ... depending on normality" for two groups and "ANOVA, with
  post hoc tests" for more. I wrote the matching Methods sentence with "(Methods)". Exception: for the 4-group calcium
  unit (exact pairwise P printed) and the drug-against-baseline items, I left the test `not stated`. For the curve and
  IC50 comparisons I used "extra sum of squares F test (Methods)", which the Methods give for comparing fitted curves.
  The IC50 comparison itself is not named.
- **Fit statistics (R², residual SD).** I recorded these as measurement items because claims rest on the residual SDs.
  The fitted curves themselves are model outputs and were left out.
- **Drug-unit groups.** Baseline and drug groups differ in both `treatment` and `time_point` (aliased by design). Dose
  levels are not groups because no printed test runs along dose. The only values tied to a dose are "roughly 20%" and
  "more than 30%" at 1 μM, carried as `between` with `x`. The DMSO vehicle in MEA units is an `other_condition`: no single
  sentence names both a drug and DMSO, so it could not enter the treatment set. In the calcium unit it is in the set.
- **"over 100-fold" impedance decrease.** It is printed once for three PEDOT pairs. I put it on a measurement item over
  all six groups with no group attached, rather than pick a pair.
- **day_of_measurement.** "Cultures were maintained for 21 days prior to analysis (unless otherwise stated)" sits in the
  MEA seeding paragraph. I used it for MEA units only. Imaging, patch clamp and ROS units are `not stated` unless their
  own text gives a time.
- **Left out:** Fig. 2i average calcium traces, Fig. 2e,f and S5a,b representative traces, Fig. S1b representative noise
  readouts (13.02, 6.40 inside the image), and SEM/immunostaining images with no quantification. Videos S1–S6 are
  missing, and TXT1 rests on Videos S3–S4.
- **Suspected errors not attached to an item:** the Methods give electrode diameter "30 µm" while fabrication says "50 µm
  diameter electrode openings". The patch-clamp Methods mention "patched neurons" in the cardiomyocyte paragraph (noted on
  S2d_mdp).

## Figures and data reader
- **Fig. S4c (unit S4c):** only in the supplement .docx (raster `word/media/image4.tif`); not in either PDF. It shows
  bars (mean) with error bars for median, mean and SD of ΔBI, flat vs patterned, and N.S. brackets; no per-well markers
  (n = 3 wells per condition). Recorded as `no_points`; no script. No table or released data file gives these values.
- **Shared parts:** `FigureSource` opens PDFs only, so a figure held only as an image inside a .docx could not be read by
  a script even if it had points.
- **Fig. S2c (unit S2c):** only in the supplement .docx (raster `word/media/image2.tif`). Each angle bin per
  condition (flat, patterned) is a mean probability density over n = 10 images with an error bar, joined by a smooth line
  (the Methods say per-image histograms were "averaged per condition"); no per-image markers. Recorded as `no_points`; no
  script. No table or released data file gives these values. The error bar type (SD or SEM) is not printed.
- **Fig. S2d (unit S2d):** only in the supplement .docx (raster `word/media/image2.tif`, the Fig. S2 composite); not in
  either PDF. It shows two bars (mean MDP, mV, axis inverted from 0 to -50) with error bars for flat and patterned and a *
  mark; no per-cell markers (n = 25 cells per condition). Recorded as `no_points`; no script. Neither the text nor any
  table or released data gives the MDP values. The error bar type (SD or SEM) is not printed.
- **Fig. S2e–i (unit S2eghi):** only in the supplement .docx (raster `word/media/image2.tif`). Panels e and g are blot
  images; f, h and i are bars with error bars and no per-blot markers (n = 2 or 4 blots). Recorded as `no_points`; no
  script. No table or released data holds the values. Panel f plots relative expression (patterned relative to flat)
  for Cx43, β-MYH and cTnI only, with no flat bar, so the record's S2eghi_ctni/flat and /patterned groups are not
  plotted as two groups anywhere. `FigureSource` opens PDFs only, so a docx-only raster figure could not be run through
  the shared runner even if it had points.
- **Fig. S3d–f (unit S3):** only in the supplement .docx (raster `word/media/image3.tif`); not in either PDF. Panels d
  (nitric oxide), e (ROS) and f (superoxide expression, AU) are four bars each (NO-/ROS-, NO+/ROS+, flat, patterned) with
  error bars and * marks; no per-image markers. Recorded as `no_points`; no script. The legend prints no n and no error
  bar type, and neither the text nor any table or released data gives the values.

## Vocabulary agent
- **Flags (5, all *several measures*).** "longitudinal against transverse conduction velocity" (F2c, two items), "Cx43 intensity,
  transverse against longitudinal", "carbenoxolone dose response of transverse against longitudinal conduction velocity"
  are tests between two measures in the same samples. I did not map them to `conduction_anisotropy_ratio`: the paper
  prints no ratio, and mapping would be inferring. "cell alignment, polarity and organization" and "axon and dendrite
  orientation" (opposite findings for axons and dendrites) each hold more than one judgement. The spec has no form for a
  within-sample test between two measures, so flagging may just send these back with nowhere to go.
- **FPDc wording.** The record writes "corrected for beat period" (Fig. 1j, the paper's words) and "corrected for beat rate"
  (S5, F2eg). Both are the paper's FPDc, so both get `correction: FPDc` and will meet. The paper does not name the formula
  (Bazett or Fridericia).
- **Dose-response curves** (FPDc vs dose) are mapped to `field_potential_duration` with `expressed_as: normalised`. The
  value is a fitted curve compared by an F test, not one number. No measure term covers "a whole curve", and I did not add one.
- **"monolayer" in `preparation`** is mapped to live cells, with a split request to `platform` (it is a format word).
- **c-PTIO** adopted as ChEBI carboxy-PTIO (CHEBI:90702). "c-PTIO" gave no hit; carboxy-PTIO is the usual expansion, but
  the paper never spells it out. **Pyocyanin** adopted as ChEBI "pyocyanine" (CHEBI:8653), the neutral compound.
- **Nitric oxide staining** got its own root term: NO is a reactive nitrogen species, not ROS. Superoxide sits under ROS.
- **IC50 target** is left unset (the paper names carbenoxolone's effect on CV, not a molecular target). `response` carries
  TCV/LCV. I revised the keys of `conduction_velocity` (now requires `measure.direction`), `ic50` (`measure.response`),
  `beat_interval_change` and `curve_fit_residual` (`measure.statistic`) and `qualitative_cell_alignment`
  (`measure.structure`). Without these, LCV would be compared with TCV, and mean ΔBI with SD of ΔBI.
- **Device measures (noise, impedance)** have no cells. Their keys require `substrate` (and `measurement_medium` and
  `method` for noise), not the functional trio of treatment, genotype and disease model.
- **Neuron units (F3).** This hiPSC-CM field has no neuronal measures, so I added a small network-burst tree, spike firing
  rate, cell migration speed and neurite outgrowth speed. Their keys require `cell_types` so they never meet cardiomyocyte
  values.
- **Reader wording vs paper wording.** "percentage of active electrodes", "network burst duration", "neurite outgrowth
  speed" and "time to peak calcium release" are not printed in the paper as such. Their synonyms could not be anchored, so
  the values are mapped instead.

## Formula agent
- **"over 100-fold" (ST1_fold).** The printed value is a lower bound, not a number. With it as `output`, code read it
  as 100 and flagged the rebuilt 197-fold (bare) as "constant factor 2 ... conclusion unaffected", which does not hold.
  I kept the three ratio derivations (gold/PEDOT per pair, rebuilt 197, 157, 161) without an `output`. Code could judge
  "over", "more than", "roughly" values as bounds or approximate values. No form exists for "this printed bound applies
  to three derivations".
- **Spikes per burst per channel (F3cde_perch).** I mapped the named operation to spikes per burst / electrodes
  participating. Code rebuilds 52.9 (patterned) and 83.5 (flat) against the printed 55.95 and 74.25, which is
  inconsistent. With the groups swapped (the record's suspected error), the ratios are 76.3 and 57.9, which sit closer.
  Means of per-well ratios need not equal ratios of means, and how Axis computes "per channel" (per burst or per well)
  is not stated. `aggregation: not stated` was set, but no per-well data exist.
- **Conduction velocity (F2c_LCV/TCV).** The methods name the inputs (per-electrode time delay from the activation
  point) and call LCV/TCV "component magnitudes". I wrote `CV = d/(t - t0)` (conduction_velocity_def), but how delays
  become one LCV per well (fit, projection, average) is not stated. The MATLAB code is said to be on GitHub. Global CV
  is an Axion software output: no formula.
- **FPDc.** The correction (Bazett or Fridericia) is never named. I used `no_formula` with both as alternatives on the
  items that print FPDc values (S5) and on F1hj_fpdc.
- **Drug % change.** SI Methods give two descriptions: "normalized to baseline, then expressed as a percent change from
  vehicle-treated wells", and "corrected based on differences observed between baseline and DMSO ... calculated as fold
  change relative to baseline". I mapped them to vehicle_corrected_relative_change (ratio form). The subtraction form and
  the uncorrected form ("compared with baseline", p. 1565) are alternatives. No inputs are printed or read (Fig. 2g has no
  per-well points), so "roughly 20%" and "more than 30%" cannot be checked.
- **Normalised dose-response curves.** These map to min_max_normalised with xmin = 0 % (untreated). xmax is "patterned
  samples at the highest dose", which the methods apply to flat curves as well. For the carbenoxolone TCV/LCV curves, it
  is not stated which direction sets the 100 %.
- **Paired measures.** LCV vs TCV in the same patterned wells and Cx43 transverse vs longitudinal in the same images are
  written as differences (difference_from_reference). The stated tests are ANOVA post hoc and an unpaired t-test, not
  paired tests. For F2c_LCVvTCV_pat the rebuilt difference has no unit in the audit (0.2331, i.e. m/s): code drops the unit
  when there is no output.
- **Calcium t90 "about 20%"** rebuilds to 17.9 % from the printed means (code: close).
- **Not written:** R² and residual SDs of the curve fits (fit statistics of a Prism nonlinear regression, beyond closed
  form), F2c_patLCV_flatTCV (different samples), F2kl TvL curve comparisons (F test between fits), TXT2 beat rate (no
  values; rate from beat period not stated). Pearson r (F3jkl) has `no_formula`: it is a statistical entry, which belongs
  to the build's shared library, not to a paper's proposal.
