## Record reader

- **In vivo groups and the paper's cell fields.** Fig. 4/5 groups (control, MI, MI+DP, MI+CM, MI+BCP) differ in what is implanted. I put the intervention in `treatment` (saline / decellularized placenta / hiPSC-CMs / bioengineered cardiac patch; control "not stated"), and `disease_model` (control none). The hiPSC-CM derivation fields (cell_line KS1, purification, etc.) stay in `default_context`, so they also resolve for the MI and MI+DP groups, which received no cells. Writing them per group as "not applicable" would make every pair with cells a confound on cell_line as well as treatment. Unsure which the spec wants.
- **Immunosuppression.** Every animal got cyclosporine A and methylprednisolone. A complete treatment set per group would list them, but no single quote holds "saline" and "cyclosporine A" together, so the context-anchor check fails. I put it in the in vivo units' `other_conditions` instead.
- **Species of BCP samples.** The BCP is human hiPSC-CMs on a rat placental scaffold. Units: Fig. 1d is "rat" (a rat growth-factor array). F1c, F2, F3 and S4 are "human". F4/F5 are "rat" (the host). In F1b and S3 the BCP group is "not stated" and DP is "rat". The schema allows only one species.
- **DP-only groups (F1b, F1d, S3, F2)** are kind engineered with `cell_types: none`. In F2, DP vs BCP differs in cell_types only, and CM vs BCP differs in platform and substrate (monolayer/Matrigel vs scaffold/"DP + Matrigel").
- **Native placenta** is `native tissue`, holding only species and donor_age ("18~20-day pregnant", which is the dam's gestation and not quite a donor age).
- **Significance read from images.** Fig. 1d, 2b, 4, 5c/e and S3B print asterisks and "p<0.05"/"p<0.01" brackets only as raster figure text. I anchored these as `kind: unit` and read them by eye at 300 dpi. In Fig. 2b, factors with no asterisk (bFGF, PDGF-BB, PlGF, EGF, HB-EGF) are recorded as BCP vs hiPSC-CMs pairs with p "not stated", not as n.s.
- **Conflicts recorded, not resolved:**
  - Fig. 1d PDGF-AA: the text says DP is significantly lower, but the figure has no asterisk on DP (suspected_error).
  - Fig. 1d bFGF: the text says BCP is similar to native placenta (P > 0.05), but the figure marks BCP with an asterisk (p_values).
  - S3B: the legend says "*, p < 0.05" and the image says "*p<0.001" (p_values).
  - The text says EDP *decreased* in MI vs control, but Fig. 4g plots it higher (suspected_error on F4_EDP_MI_ctrl; claim C31 judged direction does not follow).
  - The Fig. 4 legend swaps g/h (ESP/EDP) relative to the panels (cross_reference).
  - Isoprenaline dose is printed as "10 μmol", "10 μm/ml" and "10umol" (suspected_error on the context value).
- **F5e CM/BCP vs DP.** The text says "significantly higher" with no P attached to that sentence; I wrote "P < 0.05 (Methods)".
- **F5f angiogenin/angiopoietin-2.** Stated as not significantly increased, with no P. I wrote p "not stated" plus stated_direction none.
- **F3d sarcomere length.** n is printed as "three independent experiments", but the figure seems to plot about 9 points per group. Left for the figures reader; not flagged.
- **S4 DEG counts** (3136 up / 2543 down) are "depicted in monolayer cultured hiPSC-CMs compared with BCP", while the text says the genes are upregulated in the BCP. The direction is ambiguous, so I recorded them `between: [CM, BCP]`. The total "5679" is printed only in the image.
- **F3a RNA-seq** "p" is the Methods' screening threshold (FDR < 0.01), not a per-gene P.
- **number_of_lines** is "not stated": the paper says "a KS1 hiPSC line" but prints no number. The hiPSC-medium supplement Y27632 has no field, so it is not recorded.
- **Missing:** Supplementary Videos B and C, on which the conduction-velocity text rests. Video A shows only contraction.

## Figures and data reader

- **Fig. 1d (fig1d, raster, page 3).** The panel is an image embedded at 300 dpi. The y axis is calibrated from the four major ticks, printed 0, 2, 4 and 6. The script finds the tick marks; the tick values are typed into it, because the labels are raster text.
- **Points read:** only native-placenta columns where every black circle stands alone. Lines and asterisks are removed by an opening, and each remaining component must have the area of one circle. Six columns pass: BDNF, GDNF, HGF, IGF-1, PDGF-BB and IGFBP-5. Each has 4 points, which matches "four independent experiments".
- **Native columns not counted:** Activin A, bNGF, bFGF, GM-CSF, PDGF-AA and VEGF-A. Their circles overlap, and VEGF-A has one component about 1.4 times the area of a circle. These give a bar only.
- **DP and BCP:** the red squares and blue triangles overlap in all 12 columns, so no DP or BCP group has points. So no F1d item has points in both of its groups, and the Tukey family cannot be checked from points.
- **Means and error bars:** a mean is read where one clean 3-px mean line crosses the column (25 of 36 columns). An SEM cap is read only where the stem and cap are clear of markers: native HGF and native IGFBP-5. The others are hidden under markers or touch them.
- **Cross-checks:** the mean of the read points matches the read mean line (for example BDNF 1.992 vs 1.988, IGF-1 4.467 vs 4.465). The SEM from the points matches the cap for HGF (0.135 vs 0.131) and IGFBP-5 (0.191 vs 0.191).
- **Duplicate labels:** each native column appears under two labels, one for its DP_native item and one for its BCP_native item, because a figure label links to one item.

### Supplementary Figure S3B (s3b, raster)

- **Source.** Additional file 4 is a JPEG (4501 x 6501 px). PyMuPDF opens it as one page of 2250.5 x 3250.5 pt, so the script renders at 144 dpi, which gives the image's own pixels. The interval is 0.6 of those pixels plus the calibration misfit. The y axis is calibrated from the five tick marks, printed 0, 400, 800, 1200 and 1600; the tick values are typed into the script because the labels are raster text.
- **Native (black circles):** 5 points, matching "five independent experiments". Every circle stands alone after an opening that removes the mean line and error bar.
- **BCP (blue triangles):** 5 points. Two triangles sit on the blue SEM bar, and the upper cap crosses one of them. Same-coloured lines merge with those triangles, so they cannot be counted by area. Each triangle is instead located by its base row, the lowest full-base-width row. Its centre is that base row minus half the height of a triangle that touches nothing. The interval is widened by a sixth of the marker height, the difference between a triangle's box centre and its centroid. Judgement: I counted these two triangles because they overlap only the error bar, not another marker.
- **DP (red squares):** the squares overlap one another and the mean line, and the DP error bar is hidden, so DP gives only its mean line, 45.28 ng/mg. Only S3_DNA_BCP_native (BCP vs native) has points in both of its groups.
- **Cross-checks:** the mean of the points matches the mean line for native (1356.2 vs 1356) and BCP (753.7 vs 753.6). The SEM from the points matches the cap half-height for native (75.9 vs 75) and BCP (93.0 vs 93), so the error bars are SEM.
- **Not recorded:** the asterisks and the "p<0.01" bracket are p-value labels already in the record. No released data or table holds these values.

### Fig. 2B (fig2b, raster)

- **Source.** Panel B of Fig. 2 (page 7) is part of one raster image embedded at 300 dpi; the crop holds the ten sub-panels (pg/ml). No table, supplement or released data gives these values (the paper has no data files). Panel A (radar chart, log scale, means only) is not read: no individual points.
- **Calibration.** Each sub-panel has its own y axis; the tick values are typed into the script from the printed labels (raster text), matched bottom-up to the tick marks found left of each axis line.
- **Groups read.** hiPSC-CMs (green squares, group CM) and BCP (blue triangles); DP is not read because no F2 item compares it.
- **Points (4 of 20 columns).** Angiopoietin-2 BCP, EGF CM, EGF BCP and HB-EGF BCP: 4 points each, matching "Four independent experiments". The other 16 columns have at least one marker that does not stand alone (top or bottom edge under the mean line or a cap, markers touching each other, markers at zero merged with the x axis or other markers), so they give the mean line and, where it is clear, the upper cap.
- **Judgements.** (1) A square cut through by the black mean line or a cap, with both its top and bottom edges visible, is joined and counted (VEGF-type cases). (2) A square with one edge resting against a line or cap is counted with its interval widened by 1 px (two EGF CM squares under the upper cap). (3) Triangles touching the stem or resting on a cap are located by their base row (centre = base - 4 px), interval +1 px. (4) The printed n (4) is part of the countability test: a column whose whole markers number other than 4 gives no points, so for counted columns the count agrees with n by construction.
- **Cross-checks.** Mean of points vs mean line: Ang-2 BCP 13.67 vs 13.69; EGF CM 3.638 vs 3.642; EGF BCP 3.190 vs 3.198; HB-EGF BCP 0.922 vs 0.924. EGF CM SEM from points 0.615 vs cap - mean 0.621, consistent with the legend's "Error bars represent mean ± SEM".
- **Not read.** Upper caps for HGF CM and PlGF CM (cap hidden at the mean line or by markers). Asterisks are p labels already in the record.
- **Consequence.** Only F2_EGF_BCP_CM has points in both of its groups; the other nine items have points in one group at most.

### Fig. 3B and 3D (fig3b, fig3d, raster)

- **Source.** Fig. 3 (page 8) is one raster image embedded at 300 dpi. No table, supplement or data file gives these values (the supplements are JPEG figures). Panel A (RNA-seq heat map) and panel C (TEM images) are not read: no item group was listed for them. The y tick values are typed into the scripts from the printed labels (raster text). In panel D only the five labelled major ticks (0-1600) are used; the minor ticks are not.
- **3B points (1 of 20 columns).** Only MYL6 BCP has three whole squares: 3.911, 3.638 and 2.975 (mean 3.508; the mean line reads 3.501). In every hiPSC-CM column the circles sit on or over the black mean line at 1.0 and touch each other or the line, and NKX2.5 CM shows only two bodies. The other BCP squares touch each other or are cut by the line. These columns give the mean line only (15 of 20 are readable). The mean lines of MYH7 BCP, CAMK2B CM, KCNQ1 BCP, COX6A2 CM, NPPA BCP and both MYOM3 columns are hidden under markers. Judgement: a group's column centre is the gene's tick ± 16 px, measured from the stems.
- **3D points.** hiPSC-CMs has 9 circles and BCP has 8 squares. Each marker stands alone apart from its own stem. The printed n is "three independent experiments" (with 15 randomly selected fields in the Methods), so the counts do not match any printed n.
- **Error bars look like SD, not SEM.** The legend says "mean ± SEM". MYL6 BCP: mean + SD of the points is 3.986, and the cap reads 3.987. 3D CM: the SD of the 9 points is 253, and cap − mean is 251.5.
- **3D BCP mismatch.** The mean of the 8 BCP points is 1266, but the mean line reads 1318. Cap − mean is 186, against an SD of 112 from the points. No ninth square can be hidden: it would have to sit at 1734, which is above the axis. So the plotted BCP bar is not computed from the visible points; the audit flags F3d_sarcomere_BCP_CM inconsistent. The readings are not marked suspect, because each marker reads cleanly.

### Fig. 4A-H (fig4, raster)

- **Source.** Fig. 4 (page 9) is one raster image embedded at 300 dpi; one crop holds all eight panels. No table, supplement or data file gives these values (the supplements are JPEG figures). The y tick values are typed into the script from the printed labels (raster text). Panel G is read as LV EDP and H as LV ESP, as their axis titles print; the legend swaps g and h (already a cross_reference in the record).
- **No points (0 of 40 columns).** The legend prints n = 9 rats per group, but in every column at least one marker touches its stem, a cap, the black mean line or another marker (checked on enlarged renders, e.g. ESPVR BCP: diamonds on the stem, the mean line and the lower cap). No column has 9 whole, separate markers. So every column gives the mean line and, where a cap is clear, the upper cap only (countable false); no item here has points.
- **Bars read.** Means for all 40 columns; upper caps for 34. Caps not read: FS Control, LVEDD MI+CM, LVESD Control, LVESD MI+CM, dP/dt MI, dP/dt MI+DP (the cap block is thicker than a line or has colour just above and below it on both sides of the tick: markers on it). The mean line in coloured columns is black in most panels and in the group's colour in some (e.g. LVEF MI+CM); the script accepts ink of any colour spanning the tick +-34 px.
- **Judgements.** (1) A cap is taken only when, on at least one side of the tick, the rows just above and below it are free of the group's colour. Without this test, two squares beside the LVEF MI and ESPVR MI stems read as caps (47.6 and 0.229, against 49.6 and 0.298 for the real caps). (2) The mean lines agree with the figure by eye (e.g. LVEF 73.0/43.0/44.0/51.9/60.4). They are not cross-checked against printed means: the text prints none.
- **Consequence.** No check can use Fig. 4 for any of its 44 items, because no check uses a bar.

### Fig. 5C-E (unit F5cde, no_points)

- **Source.** Fig. 5 (page 11) is one raster image embedded at 300 dpi. The paper has no data files, and no table or text prints these values. Panels A, B and the E micrographs are images; panel F is a separate unit.
- **No readable points.** I checked the colour masks column by column at 300 dpi. Markers are 6-9 px across. Every column has at least one marker merged with its stem, a cap, the mean line or another marker. 5C MI: 8 separate bodies for n = 9, two of them on the stem and one on the lower cap. 5C MI+DP: three squares are fused with the upper cap and with each other. 5C MI+CM and MI+BCP: triangles are fused with the stem, a cap and the mean line. 5D MI and MI+DP: all markers lie on the x axis at zero as a solid band. 5D MI+CM and MI+BCP: triangles are fused with the caps and stems. 5E: every column has a marker touching a cap (MI circles, an MI+DP square, an MI+CM triangle, an MI+BCP triangle) or the mean line.
- **Result.** Raster counts need every marker to stand alone, so no column is countable. I wrote no script and recorded `no_points` for F5cde. None of the unit's 10 items has points, so no check can use them.
- **Judgement.** The figure does plot individual points; `no_points` here means that no points are readable, not that none are drawn. I did not read means and error bars, because no check uses a bar.

### Fig. 5f (unit F5f, no_points)

- **Source.** The right panel of Fig. 5f (page 11) is in the same raster image at 300 dpi. The paper has no data files, the supplementary files are JPEG figures, and no text or table prints the VEGF values. The left panel is an immunoblot with no axis.
- **No readable points.** I checked colour components at 300 dpi. Markers are about 7 px across, n = 3 per group, and the items need only the VEGF columns. MI: the middle circle is fused with the stem between the upper cap and the mean line. MI+CM: two triangles are fused with the upper cap (one 16 x 11 px component). MI+BCP: the two upper inverted triangles are fused with the upper cap (one 17 x 25 px component).
- **Result.** I recorded `no_points` for F5f and wrote no script. As with F5cde, the points are drawn but cannot be read. I did not read means and error bars. The angiogenin and angiopoietin-2 items were not listed by figures-needed, so their columns were not examined for this job.
- **Shared parts.** The purple of the MI markers also passes a simple blue test (B well above R and G), so a script would need a hue rule that separates purple from blue.

## Vocabulary agent

- **KS1 is not in Cellosaurus.** 'KS1' exactly matches CVCL_D284 (a Krukenberg tumour line), and KS1-iPSC#D is KAUSTi003-A (a KAUST line). Neither is this Tse-lab hiPSC line, so it gets the own term `cell_line:ks1_hipsc` (synonym KS1).
- **Saline is not in ChEBI** as a solution; ChEBI has only the salt, sodium chloride (CHEBI:26710). It gets the own term `treatment:saline`.
- **Platform 'decellularized placental scaffold'** is mapped to *cell-seeded biomaterial scaffold, format not stated*. The paper does not say whether the BCP is a layer or a 3D construct, and *recellularized decellularized matrix* is defined for heart matrix only. The same text is on the cell-free DP groups (cell_types 'none'), so the "cell-seeded" label is loose for them.
- **Platform 'in vivo'** gets a new root term, *heart in a living animal*. I did not add 'in vivo' as a synonym because it is broader than a heart (a subcutaneous plug is also in vivo).
- **Possible record-reader issues (not fixed):** (1) the *native placenta* groups in F1b, F1d and S3 take the unit's platform 'decellularized placental scaffold' and substrate 'decellularized placenta', which describe DP, not native tissue. (2) The F4 control group's treatment is 'not stated', but Methods says control animals "underwent open-chest surgery but without coronary ligation", which is a sham operation (`treatment:sham_operation`). (3) The F4/F5 units carry culture context (cm_medium 'DMEM/F12 (1:1)' + 5 % FBS, seeding density) that fits the BCP arm only.
- **Judgement calls on measures:** 'cTnT-positive cells' → *protein staining* (qualitative repopulation, not a fraction). 'calcium transient' → *calcium transient trace* (could be *synchrony*). 'vessel density' → *vessel count density* (the paper does not say whether vessels were counted or their area measured). 'HNA-positive cell number' → *donor cells per host heart section* (counted over 15 fields). The qPCR 'mRNA expression' values get `normalised_to: GAPDH` but no `expressed_as`, because 'Relative mRNA Expression' could be a fold against hiPSC-CM or a normalised value.
- **New measures:** *LV end-diastolic pressure* and *LV end-systolic pressure* are kept apart from *LV systolic pressure* (the peak). Their keys follow the existing keys for in vivo haemodynamics.
- No flags and no split requests.

## Formula agent

- **Outputs cannot name a reading.** Only F1c_cv has printed values. Every other derived measure (FS, LVEF, F1d, F3b, S3) is a figure reading. `output` must be a record value path, so code reports FS rebuilt from the read LVEDD/LVESD means but never judges it. Example: MI is rebuilt at 18.85 % and the FS reading is 18.79 %. Spec gap: let `output` point at a reading (`<figure>/<label>`).
- **FS treated as a named quantity.** I wrote FS = (LVEDD − LVESD)/LVEDD and mapped it to `relative_decrease`, although the Methods say FS was calculated "as described previously" [25]. LVEF is `no_formula` by citation, with labelled alternatives, because its volume model varies (cube, Teichholz, squared diameter). The brief says a method stated only by citation maps to no formula, so FS could equally be `no_formula`.
- **CV formula as printed.** "√(X1 − X2) ^2 + (Y1 − Y2) ^2 /(t1 − t2)" has no brackets around the root's argument. I read it as sqrt(dx² + dy²)/(t1 − t2). The paper's denominator is t1 − t2 and the library's is t2 − t1, so the library's t1/t2 are mapped to the paper's t2/t1. I proposed a derived entry, `conduction_velocity_two_points`: `conduction_velocity_def` plus an equality for the Euclidean distance. The positions and times are not printed, so the CV cannot be rebuilt.
- **F3b.** I mapped "normalized to GAPDH" to `ratio_def`. The hiPSC-CM bars read ≈ 1, which suggests a second, unstated normalisation to that group, or 2^-ΔΔCt. Both are written as alternatives.
- **F5c infarct size.** "Percentage area with collagen deposition" does not say what area it is a percentage of. I wrote it as `ratio_def` per section, then `mean_of_three` over the 3 sections. p1–p3 all point at the same per-section derivation, because no input form exists for "three samples of one derivation".
- **S3 dsDNA ng/mg.** Only the unit implies the division, so the formula is "not stated", mapped to `ratio_def`.
- **No formula:** LVEF (by citation), ESPVR slope (fit done by the PV system's software), HNA count (whether the 15 fields are summed or averaged is not stated), vessel density (definition not stated), and F5f band density (normalisation to β-actin is implied, not stated).
- No model entries are used, so there are no assumption reports. There are no bounds, because no fraction is printed as a record value.
