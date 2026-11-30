## Record reader

- **Device-only units (F2, TXT1, TXT2, F7B).** Flow velocity, shear, membrane pressure, surface roughness and medium oxygen are measured on the device; the paper does not say whether cells were present. I gave these units cell fields `not stated` (TXT2 is measured before seeding, so it gets `not applicable`). Because of that, no field holds for every unit, so `default_context` is empty and every unit carries its full context. A schema flag for a "device characterisation" unit would be cleaner.
- **Platform vs mechanical load.** 6-well plate / chips with open culture chambers / microdevice go in `platform`. Static / cyclic pulsatile flow (perfused continuously vs in 6-hour intervals at 0.13 Hz) go in `mechanical_load`. So MPS vs 6-well differs in two fields (a confound, which the paper itself addresses with the geometry control), and semistatic vs MPS differs only in the load regime. The pumping frequency during culture is never stated: Fig. 2 gives 0.77 Hz for the flow measurement and Figure S4 gives 0.25 Hz for the pressure trace. I recorded each frequency only in its own unit.
- **`maturation_strategy` left `not stated`.** The flow is the paper's maturation intervention, but it sits in `mechanical_load`. Writing it twice would put one fact in two fields.
- **Hypoxia (1% vs 21% O2) put in `incubator_atmosphere`.** The O2 level is set in the medium by the oxygenator and pump, not by the incubator (the incubators are "normal non-hypoxic"). No other field fits.
- **Fig. 7C time points (d0, d1, d2).** These are days after the start of hypoxia, so they go in `time_point`. They are printed only on the raster axis, so their context anchors use `kind: unit`. That is a stretch of the context-anchor rule.
- **Fig. 3G and 3I bracket reading.** Two rows of brackets. I read the top row as each group vs the 6-well control and the lower row as each group vs the geometry control. The left-most mark on the lower row repeats the geometry-vs-6-well mark in both panels (*** in G, * in I), which supports this reading. Single asterisks in Fig. 3H–I have no threshold in the Fig. 3 legend (it defines only ** to ****), and the Methods give no paper-wide threshold, so they are `significant, threshold not stated`.
- **Fig. 3C–E asterisks** sit only beside the day-7 points. I recorded them as day-7 Sidak pairs, not as a main effect of culture type. Panel E is outside both test ranges in the legend ("B–D" and "G–I"), so its test is `not stated`, flagged as a suspected error.
- **Fig. 3B angle histogram.** I wrote one item per marked angle (0, 70, 80). The angle is not a context field and items have no `x`, so the three items share their groups and differ only in a note.
- **Significance stated in the text with no mark in the figure** (Fig. 4E TNNI3/TNNI1 at day 7; Fig. 3H MPS vs geometry): `p` = `significant, threshold not stated` from the text, with a suspected error. Day-4 increases stated for MT-CO1 and HEY2 with no mark: `p` = `not stated` plus a stated direction.
- **Fig. 7B oxygen levels (5%, 1%).** The text cites the dotted lines, which the legend says are extrapolated with an oxygen-transport model. I kept them as measurement items with a note instead of dropping them as model output, because the text states them as results.
- **62% flow direction.** The text says "of the analyzed video frames" and the legend says "of the evaluated videos". I recorded both values, with a suspected error on the legend value.
- **Discussion "from 1.8 μm to 1.88 μm" and "from 17% to 21%".** I read these as 6-well static control to MPS chip and stored them as `_discussion` values.
- **Day counting.** Days in this paper count from seeding into the device. I wrote `day N` with qualifier `counted_from: after cell seeding`. The differentiation day at seeding (`cm_day_at_formation`) is not stated; cultures were checked five weeks after differentiation.
- **Imaging units (F4BD, F5C, F6BC).** Cells were dissociated from the chips and replated on coverslips for 24 h before staining. This is recorded in `other_conditions`; `seeding_density` keeps the device seeding density.
- **Unit of replication.** Fig. 4B–D and Fig. 5C test cells pooled over experiments (n = 71–418 cells), so the claims resting on them are judged `overstated` on replication. qPCR "N = 3 with triplicates each, mean ± SEM of all measurements" is unclear about technical vs biological replicates, so `cannot judge`.
- **Figure S4.** It exists in mmc7.docx only as two Word charts whose cached series hold the calibration and pressure trace (linked to an external Pressure-Oxy.xlsx). No item rests on the points; the figures-and-data reader may use them.
- **Left out:** Figure S6A–B scatterplots (frame-wise vectors, not group measures); the Figure S1 flow-profile fits; the Figure S5 images; the RNA elution volumes (60 vs 30 μL per sample).

## Figures and data reader (F4BD)
- Fig. 4B–D (main.pdf p. 8) is one embedded raster image (2000 × 1727 px, about 300 dpi). The job lists only C (cell area) and D (aspect ratio); B (sarcomere length) has its means printed in the text.
- C and D plot individual cells (n = 242 / 120 / 120 / 418), but the dots touch and merge into solid bands in the dense range and lie under the mean ± SEM lines. Not every marker stands alone, so the points are not readable (02-audit, Reading figures). Recorded as `no_points: F4BD`; no script was written. Only means with SEM could be read, and no check uses those.
- No released data. mmc7.docx's only table lists primers, so C and D have no values from a table or data file.
- Unsure: separable outlier dots (for example the top of the MPS chip group in C and D) could be read, but they are an incomplete subset, so none were recorded.

## Figures and data reader (F5C)
- The job lists only Fig. 5C aspect ratio (F5C_aspect, static vs MPS). Mitochondria content (the right panel of 5C) was not listed.
- Fig. 5 (main.pdf p. 9) is one embedded raster image (2150 × 1584 px). The aspect-ratio panel plots one dot per mitochondrial fragment (29,721 static / 56,762 MPS per the legend), not one per cell (the item's n = 213 / 71 cells). The dots merge into solid bands below about 10 and lie under the centre line, so not every marker stands alone. Recorded as `no_points: F5C`; no script was written.
- Mismatch: the plotted points are fragments, but the t-test n in the record counts cells. A per-point check would test fragments, not the printed n.
- No released data: mmc7.docx's only table lists primers.
- Unsure: the panel's centre line may be a median or a mean (the legend does not say). It was not read.

## Figures and data reader (S6CD)
- Figure S6 is one embedded raster image in mmc7.docx (image6.tiff, 1201 × 1393 px). Panels C (gradient) and D (vorticity) each show two solid bars (6-well static control, MPS chip) with mean ± SEM error bars; no per-culture markers (legend n = 24 / 12). Recorded as `no_points: S6CD`; no script was written.
- No released data: mmc7.docx's only table lists primers.
- Panels A–B (per-frame scatter of mean vector components) are not listed for this unit and were not read.

## Vocabulary agent

- **Cell line "iWT.D2.1/2.3 + iBM76.3".** I read "iWT.D2.1/2.3" as two clones of iWT.D2. Cellosaurus 57.0 has iWT.D2.1 (CVCL_A4IV) and iBM76.3 (CVCL_A4IZ) but no accession for iWT.D2.3, so D2.3 is an own term (`cell_line:iwt_d2_3`). If "2.3" means something else, this own term is wrong. Also, `number_of_lines: two` counts donors ("two healthy people"), while the cell_line value names three clones.
- **Preparation "monolayer" (F3AE, F3GI, F7C)** is flagged *not a context* and sent as a split request to `platform`. It names the culture format, not how the sample was prepared. The measurements are videos of living cultures, so `live cells` looks likely, but I did not fill it from other text.
- **time_point "d0", "d1", "d2" (F7C)** are flagged because code cannot read these axis ticks as quantities. Rewriting them as "day 0" (of hypoxia) and so on would parse. These flags fit none of the existing flag kinds well, so I used *not a context*. The spec has no kind for "a quantity written in a form code cannot parse".
- **Platform.** I added `platform:chip_chamber_culture` (a 2D layer in a chip chamber, under 2D culture) for both "microdevice" and "chips with open culture chambers" (qualifier chamber: open). "microdevice" was not made a synonym because it is too broad. "6-well plate" became a synonym of 2D culture, so the plate format is not kept as a qualifier.
- **Mechanical load.** I added "cyclic pulsatile flow" as `pulsatile_flow` under fluid shear stress. The paper argues that pulsing pressure, more than shear, drives the effect, so a second parent (pressure load) was possible. I made "static" a synonym of *static culture*.
- **Measures.**
  - The paper says "maximum shear force", but its unit (dyn cm−2) is a stress, so I mapped it to a stress measure.
  - "Relative contraction velocity" and "relative displacement" are normalised to different references in Fig. 3D/E (6-well at day 3) and Fig. 3H/I (6-well control), so I left `normalised_to` out of the mapping.
  - "mitochondria content" is % of cell area, not % of image area, so I added a `reference_area` qualifier to the mitochondrial area fraction.
  - For gene expression I did not set `expressed_as` (Fig. 7D is relative to the 21 % O2 group, and the other panels were not checked).
  - "BPM index" maps to contraction frequency, normalised to d0.
- **Record notes.** The 62 % flow-direction share is given per "evaluated videos" (legend) and per "analyzed video frames" (text); the reader already labelled this. The reader also already noted that Fig. 7C's legend says "motion amplitude" while the panel shows relaxation velocity.

## Formula agent

- **Spurious F2_shear finding (code gap, not the paper).** `numbers.SI` knows neither `mPa s` (viscosity) nor `dyn cm−2`, so the audit rebuilt τ = 4·1·13.3/0.75 = 70.9 in printed units and flagged "constant factor 100 … inconsistent". In SI, 4 × 1e-3 Pa·s × 13.3e-3 m/s / 0.75e-3 m = 0.0709 Pa = 0.709 dyn cm−2, which matches the printed "about 0.71". Adding `mPa s`/`Pa s` (viscosity) and `dyn cm−2` (0.1 Pa) to the unit table would clear it. I did not rewrite the inputs to dodge the gap.
- **Proposal `plane_poiseuille_wall_shear` (model).** τ = 4μv/h, with v the centre-line velocity and h the full gap. The paper's Eq. (1) cites [21] for it. I treated it as plane Poiseuille flow (textbook) rather than proving it from a velocity profile, because the library has no profile entry.
- **Observations for code:** the viscosity is printed for water at 21 °C, not for culture medium at 37 °C (water at 37 °C is about 0.7 mPa·s, which would give about 30 % lower shear). The flow is pulsatile at 0.77 Hz, but the model is for steady flow. The chamber width is given only in images (Fig. 1F, S1A), so the parallel-plate assumption ("width ≫ height") cannot be checked. Figure S1D reports a "plug-like" profile across the channel width, which bears on that assumption for the channel.
- **F2_velocity.vmax_chamber** uses continuity (v2 = v1·A1/A2), stated in words only. I mapped it to the algebraic `product_over_quotient`, not to a physics entry. It is applied to maximum velocities, which is exact only for similar profile shapes. The inflow-channel velocity is not printed: 600 and 200 mm s−1 are at the pump and after the oxygenator, and neither is named as the inflow channel. The chamber width is not printed, so this derivation cannot be checked.
- **TXT1_pressure** comes from an empirical calibration curve (Figure S4A, a chart in mmc7.docx). There is no closed form and data.yaml has no calibration points, so it gets no formula.
- **"Relative" contraction velocity and displacement (F3D/E, F3H/I):** the reference is not stated anywhere, so I wrote no derivation, except F3E's integral (Eq. 2) as no formula.
- **qPCR:** "normalized to GAPDH" is named, but the method (ΔΔCt or efficiency-corrected) and the calibrator are not. I wrote one no-formula derivation (F4F_d4) with alternatives as the completeness entry, not one per gene item; the same applies to F4F_d7, F5D–F, F6D–E and F7D.
- **S6C/S6D** are "normalized to maximum vector magnitude". ∇|v| divided by a velocity leaves 1/length, so the "index" is dimensionless only if a length scale is also divided out, and the paper does not say whether it is.
- **Bounds:** I applied fraction_bounds to every printed percentage, including O2 %, which is a gas fraction. The F6B parts (about 50 % + 20 % + 20 %) are not stated as summing to anything, so I added no sum check.
