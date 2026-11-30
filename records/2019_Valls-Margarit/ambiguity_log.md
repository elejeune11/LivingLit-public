## Record reader

- **Claims not written.** Two attempts to write the claims section were cut off before they ran, so `claims` is empty. The claims still need a separate pass: the summary, each results conclusion, the discussion and the title.
- **Chamber differs between Control and CardioSlice.** Unstimulated constructs sat in a Swinnex filter holder; stimulated ones sat in a chamber designed and built in-house ("equivalent inner dimensions"). I wrote this as a `platform` qualifier (`chamber`) in every Control/CardioSlice group, so code will call each pair a confound. A schema field for the "culture vessel" would fit it better.
- **ECG-like signals from control constructs.** The control chamber is described as having no electrodes, yet Fig. 4 records signals from controls. Where they were recorded is not stated (unit note on F4AD).
- **Fig. 4B–D test.** The test is an F test of variances on values normalised to the CardioSlice mean, but the text uses it to claim higher or shorter values. I recorded the test as printed.
- **Fig. 2D brackets.** The plot shows five `***` brackets. I could not resolve the pairs beyond the two the text states (day 7 and day 14, CardioSlice vs Control), so only those two are recorded.
- **Purity day.** The text says after 20 days; the legend and methods say day 19. I used day 19 for the group and gave the item a `suspected_error`.
- **CM:fibroblast ratio.** The main text says 7:1, but the supplement seeds 4.5·10⁶ CMs and 0.5·10⁶ HFF (9:1). I kept 7:1 and gave the composition a `suspected_error`. Fibroblasts are "human dermal primary fibroblasts" in the main text and "human foreskin fibroblasts" in the SI; I used the SI wording.
- **Differentiation factors.** No single sentence names both CHIR99021 and IWP4, so the value carries its own anchor on the CHIR99021 sentence, and IWP4 is anchored through its concentration qualifier.
- **Day not stated.** The culture day is missing for Fig. 3F–H, Fig. 4 and Fig. 3E's companions; only Fig. 3E says 14 days, which I set as an item override.
- **Time point for the >20% QT increase (Fig. 5C).** The text does not say which time point it refers to. The value has no group attached.
- **6-fold amplitude (Discussion).** The culture day is not stated and the figure matches neither day's printed means. It is its own unit, TXT2, with a `suspected_error`.
- **Model outputs left out.** Fig. 1A field and current density, and the shear stresses (0.7 and 1.3 dyn/cm²), are not recorded.
- **Qualitative observations.** Alignment, intercalated discs, the velocity maps and the sotalol traces are recorded as group measurements with no values. A direction is added only where the text states one.
- **"Data not shown".** The 21-day culture, the fibroblast benefit, and drug responses in 2D and controls have no evidence items.
- **Supplementary material.** Table S1 (reagents and primers) is unit ST1 with no items; its GAPDH sense and antisense primers are printed identically. `mmc6.pdf` duplicates `main.pdf` and `mmc1.pdf` and is listed under `not_used`.

## Figures and data reader (F3EH)

- **Fig. 3H not readable for points.** The unit's listed groups (F3H_strain cs/ctrl) are plotted only as two bars with SD error bars (raster, main.pdf p. 6); no individual points, so `no_points` was written and no script. No released data file exists (only main.pdf and mmc1.pdf); no table prints these values.
- **Fig. 3F has points but was not listed.** Panel F plots per-frame <cos 2θ> markers for both groups (heavily overlapping, so a raster count would not be reliable). `figures-needed` did not list F3F_cos2theta, so it was not read.

## Figures and data reader (F5)

- **Fig. 5 and Fig. S5 not readable for points.** Both are single raster images of representative traces (main.pdf p. 10; mmc1.pdf p. 20). Fig. 5B's "solid points" mark prolonged RR intervals on one trace and Fig. 5D's asterisks mark inversions; neither is a per-construct value. Fig. 5C shows signal-averaged beats with QT marked by arrows at basal only, so there's no QT value per construct or per time point. Fig. S5 plots area oscillation over 0–40 min with * and # event symbols. `no_points` written, no script.
- **No data files.** Only main.pdf and mmc1.pdf are used (mmc6.pdf duplicates them). No table prints QT, QRS or beat-rate values, so the ">20%" QT increase is the only number for F5C_qt.
- **No render viewed.** The /tmp scratch folder could not be created in this session, so the judgement rests on the page objects (one embedded image per figure, no vector marks) and the legends, not on a look at the image.

## Figures and data reader (unit S4)

- **Fig. S4D–F not readable for points.** Fig. S4 (mmc1.pdf p. 19) is one raster image, viewed as a render in /tmp, which has since been deleted. D (FAC fold induction), E (excitation threshold, V) and F (MCR, Hz) each show two solid bars (Control, ES) with error bars and no per-construct markers. `no_points: S4` written, no script.
- **No data or table** gives S4D–F values (the source files are PDFs only).
- **S4C not read.** Panel C plots individual sarcomere widths (2D, Control, ES), but no S4C item group was listed for this unit.

## Vocabulary agent

- **ECG-like signals vs field potentials.** The code already matched this paper's "QT interval" (F5C) to `measure:qt_interval`, whose scope says "in vivo ECG". To keep things consistent within the paper, I mapped "QT interval duration" there as well. I then added `qrs_duration`, `qrs_amplitude` and `ecg_waveform_morphology` as ECG-family terms, each scoped against the field-potential terms. A checkpoint should decide whether pseudo-ECGs from bath electrodes belong with the ECG terms or the field-potential terms, and widen the scope of `qt_interval` to match.
- **Strain rate per beat (F3H).** The legend says positive strain rates were integrated over time and divided by the number of beats, which gives a strain per contraction. Following the scope of `cumulative_contraction_strain`, I mapped it to `contraction_motion_amplitude` (metric "PIV strain rate integrated per beat"), not to a new rate term. I am unsure about this: the paper calls it a rate, and the figure's units are not in the text.
- **Sarcomere width (F2D, S4C).** This is the lateral width of the sarcomere on TEM (about 0.5–0.8 µm), not sarcomere length. I added `measure:sarcomere_width` (code matches the label) rather than reuse `z_disk_width`, which is defined from α-actinin light microscopy.
- **Gene expression normalisation.** S2D says "relative expression" with GAPDH as the housekeeping gene, but does not say what the values are relative to. I mapped it as `expressed_as: normalised` with no `normalised_to`. I mapped S3D as `expressed_as: fold`, also with no `normalised_to`.
- **"cells isolated from rat heart ventricles".** This is a mixed ventricular isolate, so I mapped it to CL:0002494 *cardiocyte* (already adopted) and set `no_ontology_term`.
- **"perfusion bioreactor" (platform).** It names the culture system; the construct itself is a Matriderm scaffold seeded with cells. I added `platform:perfused_porous_scaffold_construct` under `engineered_3d` and gave it no synonym, because a "perfusion bioreactor" can also hold whole hearts. Matriderm is a new substrate term under `collagen_sponge`.
- **"hydrated" (preparation, S1A).** I added `preparation:hydrated_scaffold_specimen` and gave it no synonym, because "hydrated" alone would also name hydrated gels.
- **Split request.** cm_medium "RPMI/B27 medium": B27 belongs in supplements. The supplements value for unit S2 leaves it out, while the paper says the medium was "supplemented with B27".
- **Flag (several measures).** "ECG-like signal frequency and morphology" (F5_ctrl_sotalol) covers both beat frequency and waveform morphology. The reader should write it as two items.
- **Spelling.** "penicilin-streptomycin" is the paper's own spelling. I mapped it to penicillin + streptomycin and added no synonym, because one wording cannot belong to two terms.

## Formula agent

- **Steps with an unstated formula are never rebuilt.** The field at the chamber centre (2 V → 400 V/m) and the pore radius (17 µm Feret peak → 8.5 µm) are derived, but the paper prints no formula for either. I wrote `formula: not stated` and mapped each to a proposed entry (`uniform_field_midpoint_potential`, `radius_from_diameter`). Code (`chains.py`) skips any derivation whose formula is "not stated", so these two will stay *cannot check* even once the proposals are applied. The spec does not say whether a library mapping is enough to rebuild a step when the paper does not state the formula.
- **Field: which distance.** 400 V/m = 2 V / 5 mm. I took 5 mm as half the printed 1 cm electrode separation, with the 2 V read between one electrode and the gold electrode at the centre. The electrodes are also 5 mm in diameter, so the paper might mean that length instead. "1 cm apart" does not say whether it is centre to centre or the gap. Observation for code: under a uniform field, 5 V across 1 cm would put 2.5 V at the midpoint, not 2 V. The field is therefore not uniform across the gap, which works against the uniform-field assumption the 400 V/m rests on. The COMSOL statement ("similar values … for the entire region") is the only thing reported about uniformity. The current density (around 600 A/m²) matches conductivity × field (1.44 × 400 = 576), but it is not an evidence item.
- **Pore radius: peak, not mean.** The text calls 8.5 µm the *mean* pore radius and cites Fig. S1A, where the legend gives the *fitted peak* (17 µm) of Feret's diameter. Halving a Feret diameter gives a radius only for circular pores. I reported the circular-section assumption as not stated.
- **6-fold amplitude (TXT2): day not stated.** I wrote two alternatives as separate derivations with the same output: day 7 (code rebuilds 12.1) and day 14 (code rebuilds 3.77). Neither is 6. The ratio of the means pooled over both days, (6.54+7.85)/(0.54+2.08), is 5.5. Neither the record nor the spec has a way to express "one of these alternatives", so code flags both.
- **FAC.** "Fractional area change" names the formula (relative_decrease: (Amax − Amin)/Amax), but the procedure is given only by citation (Tandon et al., 2009). I mapped it to the library and added the citation as a by-reference input. This is a judgement call: the spec puts a method stated only by citation on the completeness list.
- **Relative beat rate (Fig. 4E/F).** The legend says "relative changes with respect to the mean beat rate … (baseline)", which reads as a relative change. The y-axis reads "relative beat rate (%)", which reads as a percentage of baseline. I wrote relative_change and gave % of baseline as an alternative.
- **qRT-PCR (S2D, S3D).** The quantification method and the calibrator are not stated; only GAPDH as housekeeping gene is given. All 20 items are `no_formula`, with 2^-ΔΔCt as a labelled alternative.
- **Not written.** <cos 2θ> (F3F) has no per-vector library entry, and its outputs ("close to 1", "0") are not numbers, so it is `no_formula`. No entry was proposed. Shear stress (0.7 and 1.3 dyn/cm²) is not an evidence item, so it has no derivation. It is computed by citation (Radisic et al., 2008) from viscosity, flow, volume, void fraction and pore radius.
