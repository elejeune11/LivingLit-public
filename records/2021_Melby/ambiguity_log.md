## Record reader

- **Two-member set across two sentences (differentiation_factors).** CHIR99021 and IWP-4 are stated about 45 words apart, so no quote of 30 words or fewer holds both. I wrote `differentiation_factors: "CHIR99021 + IWP-4"` as a ContextObj with its own anchor (the IWP-4 sentence) instead of a `context_anchors` entry. CHIR99021 is anchored separately through `wnt_activation_days.CHIR99021`. Code does not check that this anchor holds both words. The schema has no way to give one set value one anchor per member.
- **Supplements list too long for one quote.** The fibrin ECT media list is 31 or more words. I anchored `supplements` with nine members (FBS through aprotinin) and put "1 mg/mL gentamicin" in `other_conditions` on every unit rather than leaving out a member without saying so. There is no record-level `other_conditions`, so the paper-wide conditions are repeated on each unit.
- **Correlations (Fig. 4, S11, S12).** Each is a regression between two measures from the same 8 tissues, pooled over Day 23 and Day 51. I recorded each as a measurement item `groups: [d23, d51]` with R² `over: [d23, d51]` and the printed p. These are not contrasts. Field `preparation` is `not applicable` with a note, because force comes from the intact construct and phosphorylation from its TFA extract.
- **S12 values are model-adjusted** (residuals of a multivariate linear model with age). The brief says model outputs are left out, but the paper prints R² and p tests on these values and claims rest on them, so I kept them as items and described the adjustment in `method`.
- **day_of_measurement** is days of 3D-ECT culture (Day 23 or Day 51), while `cm_day_at_formation` is differentiation Day 30. I added the qualifier `counted_from: 3D-ECT culture` so the two are not read on one scale.
- **Exact P only in figure labels** (p = 0.0057 etc.). These are written in `p`. The legend's asterisk thresholds and the duplicate S9 labels are in `p_values`. The S9 box plots repeat Fig. 3B (labelled Group 1 and Group 2), so I did not make S9 its own unit.
- **"≥95% beating cells by visual inspection"** is a selection threshold, not a stated cardiomyocyte purity. `purity` and `purity_method` are not stated, and the threshold is in `other_conditions`.
- **Fields left not stated, though plausible:** `mechanical_load` (tissues are anchored between the TissueTrain nylon tabs, but no load is named), `genotype`/`disease_model` (DF19-9-11T is never called a healthy or control line), `endothelial_cell`, `treatment`.
- **n for S7 and S10** is not printed in their legends. The panels show four spectra per group, so n is left "not stated".
- **TXT1** compares with Cai et al. 2019 ("no cTnI was observed in the earlier stage hiPSC-ECTs") as an `other study` group. Its only stated context is `stromal_cell: none` ("hiPSC-CFs were not used in the previous study").
- **Qualitative supplementary figures** (S2 SDS-PAGE, S3/S4 injection replicates, S5 BPC, S6 MS/MS identification, S8 spectra) are units with measurement items because claims of reproducibility and identification rest on them. S1 (workflow) and Fig. 1 (schematic) hold no items.
- **Cross-reference.** The text cites Supplementary Figure S10 for cTnI phosphorylation, but S10 shows the cTnI/ssTnI ratio. The phosphorylation box plot is S9A.
- **Not recorded:** box-plot points and medians in Figs. 2, 3B, S7D and S10D (plotted only; left to the figures reader), and the averaged twitch traces with SEM (no printed numbers).

## Figures and data reader

- **Released data:** none. The only missing source is the ProteomeXchange dataset (MS data); no .xlsx/.csv/.docx, so no `data.yaml`.
- **Fig. 2 (unit F2), read as raster.** Journal version p. 5, one embedded image at 300 dpi. The author manuscript has the same image at the same resolution. Tick labels are pixels, so each y axis is calibrated from its detected tick marks, matched top-down to the printed labels (TF 30/20/10/0; CT100 0.30–0.15; RT50 0.20–0.12; RT50−90 0.13–0.08). The tick counts match the labels.
- **Markers vs lines.** The black markers sit on black whisker caps, box edges and medians. A morphological opening (6 px disk) removes the lines (≤3 px) and keeps the markers (8–11 px). A group counts as countable only when every remaining blob is single-marker sized (≤12 px, ≤100 px²). Judgement: a marker on a line counts as standing alone once the line is removed. This is the reading's main assumption.
- **Points read (4 = printed n = 4):** TF d51, RT50 d51, CT100 d23, RT50−90 d23, RT50−90 d51.
- **Not countable:** TF d23 (two dots touching near 9–10 mN/mm²) and CT100 d51 (two pairs of touching squares). These give box quartiles only. RT50 d23 has all four markers on a collapsed box: no points and no quartiles.
- **Cross-checks:** the medians of the four read points agree with the box medians to ≤0.0003 s / 0.15 mN/mm². For RT50−90, a t test (equal variances) on the read points gives p = 0.0274 against the printed 0.0271. The other three panels have one group not countable, so their p cannot be recomputed from points.
- **Not read:** the two trace panels (example trace; averaged traces with SEM dashed lines). No item rests on a value from them that a check uses.

### Fig. 3 (unit F3)
- **Panels read:** Fig. 3B bottom row, three box plots of P_tot (α-Tpm, cTnT6, cTnI), raster (same embedded 300 dpi image as 3A/3B top), with `_util.read_box_panel` as for Fig. 2. Panel windows start at each y-axis line; the rotated axis title otherwise wins the axis search.
- **Marker limits widened for F3 (≤14 px, ≤130 px²):** the top pTpm d23 marker sits on the whisker cap and reads 10×12 px, area 104, just over the F2 limits; touching pairs read ≥25 px wide and ≥235 px². Judgement: this is one marker plus cap residue. F2 keeps its own limits; the helper takes them as arguments.
- **Points read (4 = printed n = 4):** pTpm d23, pcTnT6 d23, pcTnT6 d51, pcTnI d23. **Not countable** (two touching markers, box quartiles only): pTpm d51 (pair near 0.25) and pcTnI d51 (pair near 0.19).
- **Cross-checks:** medians of the read points agree with the box medians to ≤0.0006. The pcTnT6 t test (equal variances) on the read points gives p in [0.0485, 0.0557] against the printed p = 0.0482. The audit marks it inconsistent, by a margin of 0.0003 at the edge of the interval. This may come from marker centroid vs data position at raster resolution (the 0.946 marker sits on the cap). It was not adjusted.
- **Not read:** Fig. 3A (one representative EIC trace for F3A_EIC/d51, no individual points; `no_points` is per unit, so it cannot be marked there while F3B is read) and the 3B spectra. Supplementary Figure S9 repeats the three box plots at lower resolution (labelled Group 1/Group 2) and is not read.

### Supplementary Figure S7 (unit S7)
- **Panel read:** S7D only, a box plot of the MLC-1v/MLC-1a EIC AUC ratio with individual points. Supplement p. 10, raster. The whole of S7 is one embedded image at about 167 dpi, rendered at 300 dpi. The pixel uncertainty is 0.6 native px, i.e. 1.08 px at 300 dpi, plus the calibration misfit. Script `figures/S7.py` is self-contained apart from `_util.black`/`y_axis`.
- **Axis:** tick marks exist only at 0.33, 0.11 and 0.00. The 0.22 label has no tick mark, so it is not used. The three ticks are spaced as labelled.
- **Points read:** 4 per group, every marker standing alone. n is not printed. 4 matches the four spectra per group in panels A/B. Read values: d23 0.3056, 0.2932, 0.2440, 0.1521; d51 0.3122, 0.2774, 0.2517, 0.2254.
- **Mismatch (not adjusted):** the box statistics do not follow from the four visible markers per group.
  - d23 box median is 0.2593, against 0.2686 from the points.
  - d51 box median is 0.2765, against 0.2646 from the points.
  - Equal-variance t on the read points gives p in [0.634, 0.697], against the printed p = 0.7086. The audit marks S7D inconsistent.
  - The d51 box (q1 0.238, median 0.2765, q3 0.2944) fits five points with a hidden duplicate at ~0.277 (Prism quartiles). The d23 box fits no 4- or 5-point set of the visible markers.
  - So either a marker is hidden under another, or the box and p come from data other than the plotted points. It cannot be told from the figure. Judgement: `countable` was kept true because each visible marker stands alone and the count matches panels A/B.
- **Not read:** panels A–C (spectra and EIC traces, no individual points).

### Supplementary Figure S10 (unit S10)
- **Panel read:** S10D only, a box plot of the cTnI/ssTnI EIC AUC ratio with individual points. Supplement p. 13, raster. The whole of S10 is one embedded image at about 178.6 dpi, rendered at 300 dpi. The pixel uncertainty is 0.6 native px, i.e. 1.01 px at 300 dpi, plus the calibration misfit. Script `figures/S10.py` follows `S7.py` (uses `_util.black`/`y_axis`). The y axis is calibrated from four tick marks (0.15, 0.10, 0.05, 0.00).
- **Points read:** 4 per group, every marker standing alone. n is not printed. 4 matches the four spectra per group in panels A/B. Read values: d23 0.0760, 0.0585, 0.0553, 0.0448; d51 0.1105, 0.0917, 0.0824, 0.0708.
- **Cross-checks:** box median, q1 and q3 agree with Prism-style quartiles of the read points (d23 0.0570/0.0472/0.0716 vs 0.0569/0.0474/0.0716; d51 0.0875/0.0741/0.1060 vs 0.0871/0.0737/0.1058). Equal-variance t on the read points gives p in [0.0267, 0.0321] against the printed p = 0.0288. The audit marks S10D consistent within reading.
- **Not read:** panels A–C (spectra and EIC traces, no individual points).

## Vocabulary agent

- **Twitch force is stress.** "twitch force magnitude" is printed in mN/mm2 (Fig. 2 legend and axis), so it maps to *twitch stress*. I added no synonym, because the same words mean absolute force in other papers. The averaged traces (TF axis, mN/mm2) map to *stress trace*. The trace peaks (about 3 and 7.5 mN/mm2) look lower than the box-plot values (10 to 30 mN/mm2). I did not check this; it is for the record or formula agent.
- **RT50-90** maps to *relaxation time* with level "RT50-90". It runs from 50 % to 90 % decay, not from the peak. **CT100** maps to *time to peak force* with level "from pacing stimulus to 100% of peak".
- **Flag:** preparation "HEPES1 + HEPES2 + TFA extracts" (S2) is *several conditions*. The three extracts run in separate gel lanes; the reader could write each extract as a group.
- **"intact hiPSC-ECT construct"** maps to *intact tissue* with no synonym. The phrase is the reader's; the paper does not print it.
- **New terms:** *fibrin ECT medium* (cm_medium, under DMEM, since its base is 60.3 % high-glucose DMEM + 20 % F12; the parent was a judgement). *Myofilament protein extract* (preparation, under lysate, synonym "TFA extract"). Three measures: *monoisotopic mass of a proteoform*, *predominant proteoform of a protein* and *base peak chromatogram*. Adopted CHEBI:32139 (sodium hydrogencarbonate) for NaHCO3.
- **Possible record issue:** items F3B_mass_* hold a "mass_error" value in ppm under a measure whose dimension is mass. The reader may want it as its own item.
- **"method" is not a declared qualifier** on *protein level*, *protein level ratio* or *protein detected by proteomic analysis*. The EIC-AUC and CAD details stay in each item's `method` field.
- **Time-normalised associations (S12):** "time-normalised" is kept in the `measures` qualifier text, so these never match the raw associations (F4, S11). Using expressed_as / normalised_to on an R² seemed wrong.
- **Unsure:** S5, S8 and F3A name several proteins in one measure. I mapped each to one measure term with the proteins listed in the `protein` qualifier, rather than flagging them *several measures*.

## Formula agent

- **Mass error (Fig. 3B insets).** The C (calculated) and E (experimental) masses and the ppm value appear only as image labels; no formula is printed. I wrote `e = 10^6*Abs(E - C)/C` with anchor *not stated*: the ppm label names the operation. The magnitude form was chosen because the figure prints positive values while E < C in all three insets. The usual signed form (E - C)/C gives -6.4, -2.0 and -7.5 ppm and is listed as a labelled alternative. Proposed `relative_error_ppm` (derived from `absolute_difference_over_reference`). The spec does not say whether an unprinted formula with a printed operation label may carry a formula, or whether it must be *not stated* + `no_formula`.
- **Ptotal (eq 2).** The paper calls the numerator "mol Pi" (in Ge-lab usage, usually moles of phosphate per mole of protein, i.e. the weighted sum of `ptotal_from_relative_abundance`). Its text, however, defines it as "the peak intensity of the proteoform" over the summed intensities. I mapped the formula as printed to `ratio_def`. For a protein with a bis-phosphorylated form the two readings differ. Nothing is rebuildable here: no intensities are printed.
- **TF in mN/mm2.** The normalising area and how force was normalised are not stated (methods by citation, refs 11, 24, 27, 28): `no_formula`.
- **Regression R2 and P (F4, S11, S12).** The library has no linear-regression entry, and per-sample pairs are not recorded, so these are `no_formula`. S12A-I each get a derivation; all share the same unstated age-model normalisation. Observation for code: with n = 8 pooled, P from R2 via F = R2(n-2)/(1-R2), df (1, 6) reproduces most printed P values. The exceptions are F4C (R2 = 0.7829 gives P = 0.0035; printed 0.0048), S12F (0.1160 gives 0.409; printed 0.4221), S11F (0.865 against 0.8643) and S12E (0.958 against 0.9583). F4C and S12F look like a printed R2 or P that does not match. A derivation's output must be a `values` path, so no derivation can target a P; a library entry plus a stats check "R2 and n to P" would catch these.
