## Record reader

- **Supplements missing.** The folder holds only the main PDF. Figs S1–S4 and Movie S1 are named; items S1A, S1B, S2, MS1 and F4D_coexp_stiff rest on them through text statements only. These are units with `where` saying "not in folder"; Movies S2–S3 only illustrate and are not listed as missing.
- **Bracket reading (Figs 3C, 3H, 5B–E).** A bracket that joins two pair brackets (flat pair ↔ microwell pair, or 9.83 pair ↔ 112 pair) is read as a 2-way ANOVA main effect, not as a pair. Fig. 5 prints only those main-effect marks. The shape pairs in Fig. 5 have no P; I wrote them from the text ("did not affect ... respective flat") with `stated_direction: none` and `p: not stated`.
- **Fig. 4A extra asterisks.** MYL2 and MYL7 show a lone "*" under each "**" bracket. What it compares is not stated, so I noted it on the items and recorded no item for it.
- **Fig. 3D colours against labels.** The bar colours follow 9.83F, 112F, 9.83W, 112W, but the axis labels read 9.83F, 9.83W, 112F, 112W. I recorded the pairs by axis label and marked a suspected_error on each F3D item.
- **Anisotropy wording conflicts.** The abstract says physiologic-like cells have "higher anisotropism". Results 3.3 says flat controls had "higher anisotropy (random shape)" and "higher isotropy". I recorded both as written (F3AB_anisotropy with direction down; the abstract claim with direction cannot judge).
- **Sarcomere length "closer to adult" in microwells** (Discussion). Microwell means (1.73, 1.62 µm) are lower than flat means (1.77, 1.66 µm) and the shape effect is n.s. I judged that claim does not follow.
- **Abstract membrane stiffness 9.83W > 112F.** No such pair is printed, and the stiffness main effect goes the other way. I judged it does not follow on direction, support and comparison.
- **Condition orientation.** For stiffness, condition = 112 kPa and reference = 9.83 kPa (the legends say "pathologic versus physiologic"). For shape, condition = microwell and reference = flat (the paper calls them treatment and control). The abstract's Cx-43 claim uses the printed 9.83W–112F pair, written as [W983, F112].
- **F4C GLM confusion matrix.** It is a classifier output, which could be read as a model output that should be left out. I kept it as items because a claim rests on it and its accuracies are printed. Its groups pool both stiffnesses (Flat, Well). The matrix numbers are inside the image (anchor kind unit), and the unit of the cell entries is not stated.
- **differentiation_factors "CHIR99021 + Wnt-C59".** No quote of 30 words or fewer holds both molecules. I used a ContextObj with its own anchor (the Wnt-C59 sentence) and put the CHIR99021 sentence in a note. A per-member anchor would fit the schema better.
- **insulin_day "day 7".** This comes from the switch from "B27 minus insulin" to "B27" on day 7. The paper never says "insulin" is added, so it may count as an inference.
- **wnt_inhibition_days not stated.** Wnt-C59 is given "after 24 h ... until day 5", which is an end day, not a duration. I did not compute one.
- **GCaMP6f line (F5).** The parent line is not named and the legend calls it "isogenic". I set cell_line to not stated, transgene to GCaMP6f, and put the provenance in other_conditions.
- **Hydrogel-only units (F2B–D, MS1, S1A).** Every cell field is "not applicable". As a result almost no field can sit in default_context; only incubator_atmosphere does.
- **F2D swelling.** I modelled it as day 7 vs day 0 groups per recipe and dimension (8 pairs). The figure prints one n.s. per recipe.
- **F3E "around 20% ... 60-degree difference" in "physiologic conditions".** Flat, microwell or both is unclear, so the value is written `over` both 9.83 kPa groups.
- **Seeding-density sentence skipped.** "Cell seeding density on the pattern also led to the highest number of isolated single hiPSC-CMs on a flat control surface" (Results 3.1) is unclear and has no groups or values. I did not record it.
- **Conflicts and errors.**
  - The carboxylic assay N is 3 in the legend and 4 in Methods (suspected_error).
  - n bounds differ between Methods and legends (qPCR n ⩾ 10 vs n ⩾ 42; calcium n ⩾ 7 vs n ⩾ 36). As lower bounds they are compatible, so I noted them only.
  - TNNI3/TNNI1 is called a "titin isoform" ratio (suspected_error).
  - Methods says the camera is a Hamamatsu Flash 4; Results says a CMOS RedShirt camera.
  - Citation numbers are wrong: Rodriguez et al is cited as [67] (Rao), and Ribeiro et al as [18, 68] (Abadi, Trantidou). These are recorded in claim notes. They are not cross_references because no panel is involved.
- **Spread of the sarcomere values in the text.** The "±" is unlabelled; I took SEM from the Fig. 3 legend (spread_source legend).

## Figures and data reader

- **F4AB (Fig. 4A–B, p. 10): not read; `no_points`.** No table or released data give these values (the record lists only the PDF; the supplement is missing). The panels are an embedded raster image (~235 dpi) of dot plots with mean ± SEM lines, 9 genes/ratios × 4 groups. With n ⩾ 42 cells per group the markers overlap into solid bands, worst near zero (e.g. 9.83W and 112W in every panel), so no marker stands alone and no count or individual value can be read. Only the black mean and SEM lines are readable, and no check uses a bar mean (02-audit, *Tables first, then points only*; *Limits of reading*), so no script was written.
- Counted points vs printed n: not countable (printed N = 4, n ⩾ 42).
- No data files to use.

## Vocabulary agent

- **Flag (several measures):** `cardiac structural marker expression` (F4A_vs_day0) names six genes in one value; each gene is its own measure (`gene` qualifier). The reader should split it per gene or drop it in favour of the per-gene items.
- **Cell line:** `Gibco Human Episomal iPSC Line` added as a synonym of CVCL_RM92 (CBiPSC6.2), which an earlier job adopted for the Gibco episomal line (catalogue A18945). F5 states `not stated` for cell_line though its cells carry GCaMP6f; the GCaMP6f line's origin may be stated elsewhere and was not checked.
- **Platform `3D microwell`:** new term `platform:microwell` placed under `2D culture`, beside `grooved surface` (topographic substrates live there). The cells are confined in wells 8 × 40 × 20 µm deep, so a person could argue for a home outside the 2D tree; there was no better single parent (not an engineered tissue, not a printed island).
- **`flat control surface`** added as a synonym of `2D culture`, not `monolayer`: the cells are isolated single cells on flat hydrogel, not a confluent layer.
- **`cell membrane stiffness`** (AFM, Hertz, 200 nm indentation) became a new child `measure:cell_elastic_modulus` under `elastic modulus`. It is not mapped to the parent with a specimen qualifier, so it is never compared with the hydrogel Young's modulus of Fig. 2B. Its value key requires `method`, because AFM cell moduli depend on tip and indentation depth.
- **`Cx-43 area`** was mapped to `stained_area_ratio` (protein Cx-43), but the record does not give the unit of the Fig. 3D axis. If the axis is an absolute area (µm²), `cell area`-like absolute area would be the better home; units will make cross-paper comparisons *not comparable (units)* rather than wrong.
- **`fraction of cells at 60-degree sarcomere angle difference`** was mapped to `orientation_distribution` (structure: sarcomeres), the same mapping as `sarcomere alignment`: it is one bin of the Fig. 3E histogram.
- **`MYL2/MYL7 protein co-expression`** was mapped to `marker_positive_cells` (marker: MYL2 and MYL7 co-expression), because Fig. 4D(c) is a bar graph of proportions of cells. F4D_flat_myl7 ('only expressed MYL7') sits under the same wording, though it concerns MYL7 alone.
- **Gene expression `normalised_to`:** written as 'GAPDH; hiPSC-CMs day 0 before plating' (ΔΔCt, Methods 2.11; Fig. 4 legend) for single genes and 'hiPSC-CMs day 0 before plating' for ratios (Fig. 4B legend). Methods 2.11 prints n ⩾ 10 and the figure n ⩾ 42.
- **`calcium transient decay rate constant`** (κ, s⁻¹) became a child of the decay time constant (tau) with dimension frequency (k = 1/τ). A formula linking them belongs to the formula library.
- **`carboxylic group concentration`** (µM, Toluidine Blue O) became `functional_group_concentration` (dimension concentration) under `functionalization_degree` (dimensionless, NMR %), so the units do not clash.
- **`Rat Tail Collagen I`** is in replating_coating, but in this paper it is the ECM coupled to the hydrogel by EDC-NHS, not a replating coating as such. It was mapped as recorded (collagen I, source rat tail).
- **`PAAm`** (S1A) was added as a synonym of polyacrylamide. `coupling` was added as a qualifier on polyacrylamide, so that both the EDC-NHS and Sulfo-SANPAH groups carry it.
- **Calcium amplitude** is matched by code without `expressed_as`; the record notes F/F0 (fold) on F5_amp_stiff. Code takes `expressed_as` from the value's unit when values exist.

## Formula agent

- **Hertz model without a geometry.** Methods 2.8 names "the Hertz model for 200 nm indentation with AtomicJ" but not the tip shape, radius or Poisson's ratio (probe: Nanosensors qp-BioAC). Mapped to `hertz_sphere_indentation` with the formula as *not stated*; cone/pyramid (Sneddon) and paraboloid shapes are listed as alternatives. The paper says it assumes "contact of non-adhesive and continuous surfaces, where minimal tension force exists"; no library assumption name matches non-adhesion (adhesion is in the entry's `does_not_apply`), so every Hertz assumption except depth is reported *not stated*. The record's F2B values are recipe values (kind `value`), not means, so no chain runs.
- **Sarcomere length = line length / number of peaks** (Methods 2.10), as stated. A line across k Z-line peaks spans k − 1 sarcomeres, so this formula underestimates spacing by a factor (k − 1)/k unless the line ends are placed half a sarcomere beyond the outer peaks. Observation for code; no per-cell data to check.
- **ΔΔCt.** "The ∆∆Ct method" read as the named formula 2^-ΔΔCt with GAPDH (the only reference probe listed) and the day-0 calibrator. Whether the calibrator is a mean Ct or per cell, and whether ratios (Fig. 4B) are per-cell ratios averaged or ratios of means, is not stated (aggregation *not stated*).
- **TNNI3/TNNI1 "four-fold" / "three-fold"** written as microwell ratio over flat ratio at the same stiffness; to give each side its group, I wrote per-group ratio derivations (W/F) and chained them, since an `item` input cannot name two groups of one item. The text calls TNNI3/TNNI1 "titin isoforms" (troponin I; recorded as a suspected error by the reader).
- **GLM accuracy.** 95/(95+26) = 78.51 % (printed 78.5) and 95/(95+4) = 95.96 % (printed 95.9, truncated rather than rounded); code judged both consistent at its interval. The matrix orientation (rows = actual class) follows the record reader's reading of Fig. 4C; the transposed reading would swap the two accuracies.
- **Swelling ratio** (Fig. 2D) read as the day-7 over the day-0 dimension; the legend names the ratio but no values are printed, and the items compare d7 with d0 widths rather than a ratio with 1.
- **No formula:** carboxylic concentration (Toluidine Blue O standard curve, not given), calcium amplitude (F/F0 on the axis only; F0 not defined), and κ (custom MATLAB fit, function not stated).
- **Bounds** on "around 20" and ">85" (S2 purity) were accepted by code; I did not check how it parses those strings.
