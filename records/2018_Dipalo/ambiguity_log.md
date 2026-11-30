## Record reader

- **Recording mode (extracellular vs intracellular) is not a context field.** The paper's main contrast is the same cell recorded before and after laser optoacoustic poration. I recorded the two modes as different measures ("extracellular spike amplitude/duration" vs "intracellular action potential amplitude/duration") on one group, following "a test between two measures in the same samples is not a contrast". I did not use `treatment` for the poration. It is in `method` and in unit `other_conditions` (laser power about 1 mW, a 10 ms pulse train). If the field wants poration as an exposure, these items would become pairs.
- **Laser positioning (raster scan vs manual or single-electrode poration)** has no field. Groups `scan`, `single` and `manual` (F3be, TXT1) carry it as `other_conditions`, so their pairs show no contrast in any field.
- **cell_line "Cor.4U"**: Cor.4U is Ncardia's commercial cardiomyocyte product. The paper never names the parent hiPSC line. I wrote Cor.4U as the line.
- **transgene "transgenic"**: the Methods say the cells come from "transgenic hiPSCs" with puromycin selection, but they name no construct. I wrote the wording as printed.
- **HL-1 donor_age "adult"**: this comes from the line's origin ("adult female C57BL/6J mouse"), not from native tissue. disease_model is written as *not applicable* (an AT-1 tumour line, not a disease model).
- **Rat BrdU**: bromodeoxyuridine was added "to prevent fibroblast overgrowth", so I put it in `purification`, not `supplements`. Its 200 µM concentration is not recorded as a qualifier.
- **pacing "none"**: every recording is of spontaneous activity ("spontaneous action potentials"). I wrote the named state rather than "not stated".
- **Units whose cell type is not stated** (S6 viability, S8, TXT1 success rates, TXT3 flat-platinum CMOS): the cell-specific fields are *not stated*. I did not carry hiPSC context into them, even though the main text implies hiPSC for some.
- **Non-cell units** (F1b reflectance, S10 impedance, TXT2 device reuse): all cell fields are *not applicable*. Because fields differ between units, `default_context` is empty and every unit carries its full context.
- **Fig. 3e** (one hiPSC cell, APD50 over 15 min) is filed under group `scan` of unit F3be. A separate group would have differed in no field.
- **Fig. 3f** (one HL-1 cell porated three times): the three poration events could be groups, but no stated value distinguishes them other than ordinal marks (1°, 2°, 3°). I used one group with measurement items.
- **Ncardia APD50 peaks** (about 150 and 350 ms) come from a supplier web page. I recorded them as `other study` groups with the URL as the citation (`borrows_data`).
- **"Within 10–20 min" amplitude decline** (F2g): I made a `late` group with time_point "10–20 min" and a pair with `stated_direction: down` but no test. The figure shows one 30-min recording that the legend calls "stable". Claim C33 opposes this item.
- **n for spike-level histograms** (Fig. 4d "n = 160", S11b "n=21"): it is unclear whether these count spikes per condition or in total. I recorded counts as "not stated (spikes)".
- **Left out, as model outputs**: COMSOL field enhancement (factor 15, Fig. 1b inset, S1a–b, S9c), the thermal simulations (S1c–e: less than 3 degrees, about 10 ns), and the S2 reflectance (the same data as Fig. 1b).
- **Left out, qualitative only**: Fig. 3d example traces (the mV labels are scale bars); S13 screenshots; S15 ("slightly higher noise" during the scan, with no comparison group); S3–S5 set-up and SEM images beyond F1d.
- **Supplementary Movies 1–5** are not in the folder and are listed as missing. MOESM2 (the Reporting Summary) duplicates the pages appended to main.pdf, so it is in `not_used`. Its sentences are anchored through main.pdf.
- **Suspected errors**:
  - Fig. 3c: the APD50 axis is labelled "Time (ms)" with ticks 0.0–0.5; the unit is likely s.
  - Fig. 4 legend: concentrations are printed as "nm" for dofetilide 500 nm and ATX-II 50 nm (Fig. 4d–f).
  - Supplementary Section 7: laser power is printed as "10mV".
  - Propidium iodide is 4 nM in Supplementary Section 15 but 5 µg ml–1 in the Methods.
- **Cross-reference**: Supplementary Section 8 cites "Figure S6a" for the synchronicity recordings, which are in Fig. S7a.

## Figures and data reader (F2ag)
- Unit F2ag (Fig. 2a–g; Supplementary Fig. S12), item groups F2d_recovery/recovered, F2f_types/vent, F2f_types/atrial.
- No released data file holds values (the folder has only the main PDF, the supplement PDF and the reporting summary), and no table gives these groups.
- Fig. 2d and 2f are single example voltage traces with scale bars only (1 mV; 1 s or 0.1 s). They have no axes and no individual points per group.
  Fig. 2g is one continuous amplitude-vs-time line from one recording. Supplementary Fig. S12 is one raw 30-min recording.
  I marked `no_points: F2ag` in figures.yaml and wrote no script.
- F2d_recovery and F2f_types are qualitative waveform claims, each shown with one cell. The printed n ("30 independent experiments") covers the
  whole figure, so there are no counted points to compare with it.

## Figures and data reader (F3be)
- Unit F3be (Fig. 3a–e), item group F3c_apd50/scan. No released data file or table gives these values.
- Fig. 3c (top) is an APD50 histogram over 3,358 electrodes drawn as a frequency polygon. Each marker is a bin count, not one electrode's
  APD50, so it plots no individual points; I marked `no_points: F3be` and wrote no script. The bin counts could be read
  (their sum against the printed 3,358; the two modes), but they are counts per bin, not APD50 values of the group.
- Fig. 3e does plot single-spike APD50 points of one cell (item F3e_apd50, group scan), but that item was not listed by
  `figures-needed`, and marking the unit no_points means it will not be listed later. If F3e_apd50 should be read, the
  no_points mark must be narrowed.
- The x axis "Time (ms)" with ticks 0.0–0.5 is already flagged as a suspected error in the record.

## Figures and data reader (F3f)
- Unit F3f (Fig. 3f), item groups F3f_apd50/hl1 and F3f_amp/hl1. No released data file or table gives these values.
- Fig. 3f is part of one raster image (embedded at about 300 dpi), so it has no vector objects. The top panel plots one dark-red
  APD50 point per spike against time for one HL-1 cell after porations 1°, 2° and 3°. A colour mask at 300 dpi finds
  23 blobs. A lone marker is about 27–30 px², and 17 blobs are 51–361 px², i.e. 2 to about 12 merged markers (about 100 markers
  in all). Because not every marker stands alone, I treated the points as not readable (02-audit, raster counts). There is no
  mean or error bar to read instead. I marked `no_points: F3f` with this reason and wrote no script.
  Judgement: the markers are plotted, so `no_points` is used here in its wider sense, "no readable points".
- The bottom panel (F3f_amp) is one continuous amplitude trace (spikes drawn as lines), with no points.
- The legend's "five independent experiments" cannot be compared with any count: the panel shows one cell.

## Figures and data reader (S11)
- Unit S11, item groups S11b_apd50/ref, dof50, dof500 and S11d_atx_weak/atx. No released data or table gives them (the
  paper releases no data files).
- Fig. S11 is one raster image (MOESM1 p. 19, embedded at about 154 dpi). Panel b is read by `figures/S11b.py`. Each
  marker sits at an integer spike number (x 1–21) and stands alone in its own colour mask, so I read 21 points per group
  (REF triangles, 50 nM circles, 500 nM squares). That matches the legend's n=21. Two 50 nM circles (spikes 18 and 21) are
  cut off at the bottom by the REF triangle drawn over them. Their centres are rebuilt from the top edge, and the interval
  also covers the box centre. For triangles, the interval covers both the box centre and the area centroid.
- Interval: half a native pixel (0.97 px at 300 dpi), not the 0.6 px rule, because the embedded image is coarser than
  300 dpi. The calibration misfit is added. Judgement.
- Inset: bar means are read from the tops of the bar outlines. The SD cap is visible only for 500 nM (upper end 0.204).
  The REF and 50 nM caps are hidden under the inset diamonds, so no error is read for them. The diamonds overlap and are
  not read.
- Mismatch, not adjusted: each inset bar mean lies outside the interval of the mean of the 21 main-plot points.
  500 nM: bar 0.176, points 0.183. 50 nM: bar 0.124, points 0.128. REF: bar 0.102, points 0.097. The REF diamonds also
  cluster at about 0.10. The inset may summarise other spikes, or be drawn on another scale; the figure does not say which.
  The SD of the 500 nM points (0.0295) is close to the inset SD (0.0286).
- The legend's "Mean and Standard Deviation ... n=21" counts spikes from one recording, not experiments. The record
  already gives the counts as "not stated (spikes)".
- Panel d (S11d_atx_weak/atx) shows only superimposed traces with scale bars, so it has no points. Panels a and c are
  example traces. I marked `no_points: S11` with this reason, after reading panel b as figure S11b. Judgement: one
  no_points key covers the whole unit, so it also stops S11 from being listed again.

## Vocabulary agent

- **Intracellular amplitude on electrodes got its own measure.** Amplitudes after optoacoustic poration are a few mV,
  set by cell-electrode coupling. Under `action_potential_amplitude` they would be compared with patch-clamp values
  (~100 mV), and that key does not require `method`. So I added the child `measure:electrode_intracellular_ap_amplitude`.
  Durations (APD50, "intracellular action potential duration") stay on `action_potential_duration`: the paper treats
  them as typical cardiac durations. Neither duration wording prints a level, so `level` is left out except for APD50.
- **Electrode substrates.** I added `substrate:platinum_electrode` and gave `gold_electrode` a `surface` qualifier
  (porous, rough, flat). The paper never says that its "porous platinum" is platinum black, so it is not mapped to
  `platinum_black_electrode`. "flat metal" (Supplementary Fig. S9) does not name the metal. The passive-MEA methods and
  the main text ("flat platinum or gold surfaces") suggest gold, but I did not infer it: it maps to the new
  `metal_electrode_not_stated`.
- **Flags.** `time_point: before poration` is flagged *not a context*: it has no number and is not the declared state
  `baseline`, and the reader should choose. `measure: action potential waveform and duration` is flagged
  *several measures*.
- **Split request.** `cell_types: neonatal rat ventricular myocytes` carries donor_age and species. Both are already
  filled and agree, so the split does not block.
- **Judgement calls.**
  - Several measure wordings ("spike waveform", "cell poration", "intracellular action potential waveform",
    "extracellular recording on non-porated electrodes", the neighbouring-electrodes item) map to
    `recorded_signal_type`, because each judges whether an electrode records extracellular or intracellular spikes.
  - "spike repetition rate" maps to `contraction_frequency`, following earlier FP-rate mappings.
  - "repolarization duration" maps to `action_potential_repolarisation_time` and "depolarization duration" to
    `action_potential_rise_time`; neither prints a level.
  - "electrochemical impedance" is a whole spectrum, so it has no `frequency`.
  - GA-1000 is not in ChEBI and the paper does not give its components, so it is an own term with no parent.
- **Possible record issues.** The F3c APD50 axis-unit suspicion is already logged by the reader. The TXT1 poration
  success rate has no cell type stated (the reader noted this). "cardiac muscle cell line" is in cell_types; "line"
  is source information that is already in cell_line, so it is not split.

## Formula agent

- **Few derived quantities.** The paper is mostly measured waveform values (amplitudes, durations, APD50) printed as approximate text values. I wrote derivations only for the poration success rates (TXT1, scan and manual) and the 50% absorption (F1b). Code can check none of them numerically because no input is printed.
- **"Success rate" read as a named operation** (successes / attempts, `ratio_def`). The paper never prints the numerator or the denominator. For the scan, ">3,500 coupled electrodes" against the 4,096-electrode array would give about 85%, not 90%. I did not use this, because the denominator of the success rate (electrodes under cells? all electrodes?) is not stated. Pooled versus per-experiment averaging over n = 6 is also not stated (`aggregation: not stated`).
- **Absorption from reflectance (Fig. 1b legend, "as high as 50%")**: the paper plots reflectance and prints absorption without stating how one gives the other. I wrote `formula: not stated` with `no_formula` and a labelled alternative A = 1 − R. That relation is `complement_fraction`, and it holds only if no light is transmitted or scattered outside the detector, which the paper does not state. I made no proposal: a model entry would not be applied to a formula the paper does not state.
- **Not treated as derivations:** the per-electrode APD50 and amplitude "averaged over ten consecutive spikes" (F3c), and the 2.5 mV mean over 3,358 electrodes. These are summary reductions of the item's own samples, and no input or output beyond the printed mean is available (the histograms are bin counts, not points). Also not treated as derivations: the 3,358 count, which is a threshold filter (>1 mV) of the >3,500 coupled electrodes, not a formula; and S11b, where readings exist but there is no printed output.
- **Bounds:** `fraction_bounds` on the three percentages (50%, 90%, 95%). All three are consistent.
