## Record reader

- **Fig. 4D numbers above pairs (0.16 … 0.98).** The legend does not say what they are; they are almost certainly P values. Recorded as printed values (`kind: value`, `between: [pat, unpat]`, unit "not stated"), not as `stats.p`, because no "P" is printed. The schema has no slot for "unlabelled number that is probably a P".
- **Brackets read from figure images.** All figure text in the main paper and the SI plots is image-only. The pairs for Figs. 2A, 2D, 2E, S4A/B, S5D, S19B and S20E were read from the brackets at 300 dpi (renders in /tmp, since deleted). The S4A bracket ends are close together, so the S4A pairs (1:1 vs 5:1 \*, 3:1 vs 5:1 n.s.) are the least certain.
- **Comparisons stated in text without a test** (S5A same-as, S5B velocity, F3A "90% less", F4C electrophysiology, S17/S18 inhibitors, S20 text statements). Written as `compares` items with `stats` not stated and a `stated_direction` where the words give one. For S5B, S6B and TXT1 (a statement across three aspect ratios) I used `test_of: omnibus` with no test, because the schema needs a test form for more than two groups.
- **F3A "90% less on 35 kPa than on 6 and 10 kPa"**: written as a main effect (35 kPa groups vs 6+10 kPa groups) with no test. The value attaches to no group, because `between` takes exactly two groups and the paper prints it for the pooled sides.
- **Paired measures in the same cells** (S5D VC vs VR within an aspect ratio; S3 Z-line vs LifeAct channel; S7 relaxed vs contracted). Written as group measurements, with the paired mark in `note`. VC/VR are normalised to the average VC of 3:1 cells (no values printed).
- **S13 legend P.** "P < 0.01 by unpaired Wilcoxon-Mann-Whitney" follows the description of panel D, so I applied it to S13D only. The asterisk in S13A got `significant, threshold not stated`.
- **Transgene (LifeAct) per unit.** The main Methods say cells were transfected for simultaneous force and sarcomere measurement, so F2 (including unpatterned and 1:1 in Fig. 2A) got `LifeAct` at the unit level. Units that do not say so (F3A, S5, S13, F4A/C/D/E, S20) are `not stated`.
- **Unpatterned cells' coating** is not stated (the cells attach "only to regions patterned with Matrigel"), so `replating_coating: not stated` for unpatterned groups.
- **Aspect ratio as `platform` qualifier** (`micropattern`, aspect_ratio, area). No field holds cell shape or pattern geometry. Fig. 3B/S10, S3, S7, S12 and S13D do not state the aspect ratio, so they carry the area only.
- **Glass groups (S12, S20)**: `substrate: glass`. The seeding density (1000 cells/cm2) is stated for hydrogels only, so it is `not stated` on glass.
- **Seeding density, day, calcium, temperature** differ between units (9 days in general, 10 days in S3, 4 days in S20; 37°C imaging vs 35°C patch clamp; 0.4 vs 1 mM calcium). These are written per unit, which makes the unit contexts long.
- **Treatment "none"** is written for units with no drug. The paper never states that no drug was given; it is implicit in the design.
- **Differentiation**: only "small-molecule-mediated, Wnt-modulating protocol (8)". Differentiation factors, Wnt days, insulin day, confluency, hiPSC medium and hiPSC coating are marked by reference to SI ref. 8. The cells are H7 hESCs, not hiPSCs. The ROCK inhibitor (Y27623, 5 µM, first 2 days after replating) was not put in `supplements`, because it was removed before measurement; it is not recorded in any field.
- **S9 "fewer cells on 6 kPa retained organization"**: the sentence names no reference group. I wrote it as 6 vs 10 kPa (the paper's standard substrate).
- **Mouse ventricular CMs (Fig. 4E)**: a native-tissue group (positive control), with species, donor age ("3-month-old"), preparation and cell types from the SI Methods.
- **Left out**: Fig. 1 and S1/S2 (images and heat maps only; no measure is printed); S8, S11 and S21 (method illustrations or images) except where text items rest on them; Movies S1–S12 (not in the folder; listed as missing).
- **Claim judgements I was least sure of**: the replication dimension. All cells come from one differentiation batch of one line, and cells are the unit of n. I judged it *follows* for per-cell claims and *cannot judge* only for the broadest claim. A reviewer might call every population-level claim overstated on replication.

## Figures and data reader (unit S5BCD)

- No released data or table gives Fig. S5D values (the paper's folder holds the two PDFs only), so S5D was read from the figure.
- Panel read: SI Fig. S5D (`figures/s5d.py`, raster). The panel is one embedded image at about 149 dpi, its tick labels included; the y axis is calibrated from its nine tick marks (0–4, step 0.5), and the bottom tick marks divide the six columns. Intervals: 0.6 px at 300 dpi plus half a native pixel plus the calibration misfit.
- Points counted (each dot is one cell): 3:1 VC 6, VR 6; 5:1 VC 6, VR 6; 7:1 VC 8, VR 8. Some markers touch (diamonds at their tips, squares behind mean lines) but none hides another; the VC and VR counts agree in each ratio, as they should for the same cells. Countable judged true. Code does not use raster counts for the n check, so the S5D_VCVR items stay *cannot check*.
- Counts vs printed n: the legend prints "n > 6"; 3:1 and 5:1 show 6 cells each, which is not > 6. Either a marker is hidden exactly behind another (none visible at 900 dpi) or the printed bound is loose. Recorded as read, not corrected.
- Means: the mean lines agree with the point means (3:1 VC points average 1.000, as the normalization to the 3:1 VC mean requires; line 0.995).
- Group links: VC columns → S5D_VCVR_r3/r5/r7 (the items figures-needed listed); VR columns → S5D_VR_anova groups r3/r5/r7. Each (item, group) gets one series so cells are not counted twice. The record has no item that takes VC and VR of one group as two series, so the VCVR items carry only the VC points (record question: a paired VC-vs-VR item per ratio would need two measures in one group).
- Not read: S5B (points exist, but S5B_velocity has no n or test a check could use) and S5C (power vs force scatter; no item needs its values). figures-needed listed neither.

## Figures and data reader (unit S6A)

- No released data or table gives Fig. S6A values (the folder holds the two PDFs only), so S6A was read from the figure.
- Panel read: SI Fig. S6A (`figures/s6a.py`, raster). The plot is one embedded image (~130 dpi) with vector tick labels laid over it and no tick marks, so the y axis is calibrated from the ink centres of the five labels 0–0.2 (calibration misfit included in the intervals). The plot frame top and bottom sit about 1–1.5 pt below the 0.2 and 0 label centres; the labels were used, not the frame (≈0.001 μN difference).
- Points counted: LifeAct labeled 22, not labeled 23, equal to the printed n. Markers touch the mean lines but no marker touches another; countable true.
- Means: the drawn mean lines (0.0774, 0.0818 μN) agree with the point means (0.0774, 0.0819).
- Audit: S6A_force_label points-to-P is consistent within reading (printed n.s.).

## Vocabulary agent

- **platform 'micropattern'** mapped to *micropatterned single cell* without a synonym ("micropattern" alone is broader than the single-cell term). **'unpatterned'** got a new term *unpatterned 2D culture* under *2D culture* with the synonym "unpatterned"; the synonym could mis-match an "unpatterned" 3D construct in a later paper. Should unpatterned sparse single cells be told apart from monolayers?
- **Σ|Fc|** got a new child of *twitch force* (*sum of traction force magnitudes*). Earlier papers' "peak traction force" sits on *twitch force* itself, so TFM forces now sit at two levels.
- **'fraction of cells with disrupted myofibrils'** and **'percentage of cells with ruptured myofibrils'** are mapped to one new term, because the paper uses "disrupted" and "ruptured" for the same breaks. **'fraction of cells retaining myofibril organization…'** got its own term, because its sense is the opposite.
- **'myofibril defects'** became a child of *myofibrillar disarray*. That parent's scope says immunostaining, but here the defects were seen in live LifeAct imaging.
- **'myofibril alignment'** (by eye, live imaging) is mapped to *sarcomere organisation* with aspect "myofibril alignment". That term's scope also says immunostaining.
- **'variation of cell length'** is mapped to *cell length*, expressed_as % change, normalised to the initial length. The paper prints a *reduction*, (initial − after)/initial, so the sign is the opposite of a % change: a computed direction would be inverted.
- **'variation in power'** (Fig. 3C) is mapped to *contractile power* with expressed_as % change. The reference is not printed (presumably the unstretched cell), so normalised_to is left out.
- **VR** is normalised to the average **VC** of 3:1 cells, as the legend prints it. normalised_to is kept as printed.
- **F4D log2Exp** values carry no expressed_as: log2Exp is relative to a detection limit, not a fold against a reference.
- **Flags:** time_point 'overnight' (*placeholder*: a duration with no number in a quantity field). Measures flagged *several measures*: 'VC and VR of the same cells', 'maximal velocity of microbead displacement (VC and VR)', 'myofibril rupture and cell shortening', 'myofibril damage and detachment during EDTA' (which also carries a condition), and 'titin (TTN N2A, N2B) expression'.
- **Possible record issues:**
  - S16_18 group rec_none has treatment 'EDTA', but the group is "4 hours in media" after EDTA was washed out. The other recovery groups write 'EDTA + inhibitor', so EDTA reads as a prior exposure, not a current treatment.
  - F4C pacing 'stimulated' is current injection through the patch pipette. It is mapped to *current clamp stimulation*. The 'current' and 'duration' qualifiers are not declared on that term.
  - S20's methods say "NA2" for the titin isoform; the record writes N2A, which looks right.
- **EDTA:** ChEBI lookup for "EDTA" returned only salts and ions. I adopted the acid, CHEBI:4735 (ethylenediaminetetraacetic acid), because the paper names no salt.

## Formula agent

- **Almost nothing is checkable.** The paper prints no per-group values for any derived measure (force, work, power, velocities, u/v, AI, length reduction, relative expression); data points exist only as readings of S5D and S6A. All 102 derivations are *cannot check*; they record the methods' formulas and parameter kinds so the completeness list and future data can use them.
- **One derivation per item, not per measure.** The brief says every item whose value is derived; the pairwise items of one measure (e.g. F2A_force_*) repeat the same derivation. If one per measure is preferred, the spec should say which item carries it.
- **Eq. 1 (Σ|Fc| = ⟨|P|⟩Ad · Ad)** mapped to `stress_def`. The traction field itself comes from FTTC (cited, ref. 16), outside closed form; not on the completeness list as a separate step.
- **Work and power force input** written `not_stated` rather than `item: F2A_force_anova`: units S4 and F2 have the same groups, but the paper does not say the cells are the same. `work_def` assumes force along the displacement; Σ|Fc| is a sum of magnitudes and the displacement a sum of absolute values, so "work" here is an index, not a mechanical work.
- **Contraction duration** written as t2 − t1 (relaxation minus contraction image times); the order is not printed. Velocity mapped to `ratio_def` (not `conduction_velocity_def`, whose statement is specific to conduction).
- **VC/VR frame velocity** (displacement × frame rate) needed a new derived entry, `velocity_from_frame_rate` (from `ratio_def` + `frequency_def`). The maximum over frames is not in the library. The normalisation to the average 3:1 VC implies the 3:1 VC mean is 1 (read mean 0.995); I found no slot to state that check on readings (`normalized_to_own_control` needs a printed output).
- **VC vs VR within a ratio** (S5D_VCVR_*) written as the per-cell difference from readings, per the brief on paired measures; anchor "not stated". The paper tested them with an *unpaired* test.
- **F2C "Σ|Fc| per μm of shortening"**: per-cell ratio or slope of the drawn line? Left `no_formula` with both alternatives.
- **S19B "variation of cell length"**: the legend's "difference between both lengths" does not fix the order; written initial − final ("Reduction in cell length"). The vocabulary agent mapped it to % change, which has the opposite sign.
- **S20 relative expression**: "normalized to GAPDH and shown relative to unpatterned" written as a ratio of ratios (`ratio_of_products`), with 2^-ΔΔCt as a labelled alternative; the quantification method is not stated. The "titin (TTN N2A, N2B)" items (flagged several measures) got the same derivation.
- **F4D log2Exp** is never defined (only "negative values were assigned a log2 expression of 0"); `no_formula` on all ten items.
- **Bounds**: `fraction_bounds` on the 25 % and 50 % cell fractions and on the 90 % decrease (a decrease of a nonnegative force from a reference is at most the reference).
- **F3C strains** (5, 10, 14 %): only the 14 % rupture strain got a derivation (`relative_change` of cell length); 5 and 10 % bound a range of applied stretches.
- **Not written**: F4C RMP, APA, Vmax (read from traces; no formula stated); sarcomere lengths (S3, S7, TXT1: measured, then averaged).
