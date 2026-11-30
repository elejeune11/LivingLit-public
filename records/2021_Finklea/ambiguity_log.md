## Record reader

- **Fig. 2g bracket.** One asterisk over a bracket that joins {day 8, day 17} against {day −2, day 5}; no pairwise result. Written as `test_of: main effect` with those sides. It is not a factorial main effect, though: it is a pooled two-set comparison. The schema has no form for it.
- **Fig. 2d and Supplementary Fig. 2c: asterisks without brackets.** In Fig. 2d the stars sit over day 3 and day 7, and the legend words the change "from the onset of cardiac differentiation (day 0)". I wrote pairs d3 vs d0 and d7 vs d0. In Supp. Fig. 2c a single star sits over day 7 with no reference group, so I wrote an omnibus over the four days.
- **Fig. 2d measure.** The text says "microsphere diameter … increased by a factor of 1.27"; the axis is "Normalized Microsphere Area"; the legend says "size". I used measure "microsphere size" and labelled the item `suspected_error`, with a cross-reference.
- **Fold values (Fig. 2d, Supp. Fig. 2d).** Factors relative to day 0 are written with `between: [dX, d0]`, kind ratio, and expressed_as fold. Their ± SD are written the same way. Supp. Fig. 2c values ("cells per encapsulated hiPSC on day −3") are written as group values, expressed_as normalised.
- **Fig. 2b IMR90 pair.** No asterisk is drawn and no P is printed, so p is `not stated` with a note. The text's direction ("higher on day −1", worded for both lines) is the stated_direction for both pairs.
- **qPCR (Fig. 3d–h).** No values are printed. Directions come from the text where it gives one. The day 20 pairs for MLC2v and βMHC have asterisks but no worded direction, so they have no direction. Cx43 has no asterisk and is written as an omnibus with p `not stated` and stated direction none. The βMHC/αMHC ratio increase is an item with no test.
- **Fig. 5d.** Two disagreements, both recorded. (1) CTD50: the text gives 450 and 380 ms; the legend gives 430 and 350 ms. Both are written, and the text values are labelled suspected errors. (2) n: the text gives 2 and 3 recordings, the legend "minimum 3200 locations", the Methods "at least 1600 pixels". n uses the text's recordings per group, and the legend wording sits in `printed`.
- **Supp. Fig. 4 / text, EB CM number.** The text gives 1.4 ± 1.3 million and the supplement 1.3 ± 1.2; both are recorded. The MS CM yield appears as 2.0 ± 0.34 (text) and 2.0 ± 0.3 (supp.). The text's MS-vs-EB cTnT contrast uses the Fig. 3a MS value (n = 16), but the significance test is the five-batch Supp. Fig. 4a. Only the EB value is printed for that test.
- **Supplementary Table 1.** Batches 4 and 6 print identical diameter rows (936 ± 46 μm, CV 4.91), while their roundness differs. Left for code's *same data* check rather than flagged.
- **Day of Fig. 1d–e.** The text says "on the day of encapsulation (day −3)"; the Methods and the Fig. 1c legend say "24 h after encapsulation". I wrote day_of_measurement "day −3" plus time_point "24 h after encapsulation", and added a cross-reference.
- **differentiation_factors "CHIR + IWP2".** No ≤30-word quote holds both names (they sit about 37 words apart in Methods 2.4), so the value carries its own `anchor` (the IWP2 sentence) and a note naming the CHIR sentence. The concentrations are qualifiers.
- **dissociation_reagent for replated CMs.** Collagenase type 2 (2 h) *or* Collagenase B (10 min), then trypsin EDTA. These are alternatives, not a set. I wrote "trypsin EDTA" and put the collagenase alternatives in `other_conditions`.
- **Paper-wide test.** "Unless otherwise noted", the Methods give one-way ANOVA with Tukey or Games-Howell and p < 0.05. Items with asterisks carry that test marked "(Methods)", including the two-group Fig. 2b and Fig. 5d pairs.
- **Sarcomere-length benchmarks (Fig. 4l text).** Fetal 1.8 μm, adult 2.0–2.2 μm and hPSC-CM 1.6–1.7 μm are written as `other study` groups citing [39], the reference that ends the sentence. It is unclear whether [39] is the source of all three values.
- **Fields left not stated.** Purity: day-10 flow (≈75% cTnT+) is a measurement here, not a context. Cell line for most units: four lines are named, but only Fig. 2b (IMR90, 19-9-11) and Fig. 3a (IMR90 + SCVI55) say which line was used. hipsc_medium is mTeSR-1 for microsphere culture, though SCVI55 was maintained in E8.
- **Model outputs.** None in this paper.
- **Qualitative image results.** Viability, alignment and collagen are recorded as items without values (stated direction where the text gives one). Cell–cell junctions, Cx43 staining and SEM remodelling are not separate items; claims A9 and R19 rest on the nearest items.

## Figures and data reader

### Supp. Fig. 2c (unit S2c)
- **Source.** mmc1.pdf p. 4, panel c of one embedded raster image (about 220 dpi native). No data file was released (the record lists only main.pdf and mmc1.pdf), so the panel was read with `figures/S2c.py` (raster, 300 dpi render).
- **Points.** 5 dots per day, 20 in total, matching "n = 5 batches". Every dot stands alone, including the five Day −3 dots, which sit side by side at 1.0. Points are returned in batch order (index 0 = batch 1). The batch is taken from the dot's colour, matched to the panel's own legend dots.
- **Calibration.** Six tick marks were detected, and the raster labels 0–5 were assigned to them from bottom to top. Misfit is included in each interval.
- **Bars.** Mean only; no error bars are drawn, so no `error` reading. Bar heights: 0.9998, 0.961, 1.437 and 2.844. The point means are 1.003, 0.966, 1.441 and 2.848, against printed means of 0.96, 1.43 and 2.8. The SDs of the read points (0.55 on day 0, 0.54 on day 7) agree with the printed SDs.
- **Day −3.** This is the normalisation reference (every batch is 1 by construction), so its "points" carry no information about spread. Checks should not treat the Day −3 SD of about 0 as measured.
- **Scope.** The job listed only `S2c_cells/dm3`. Days 0, 3 and 7 were read in the same script because their individual batch points are not printed anywhere.

### Supp. Fig. 2d (unit S2d)
- **Source.** mmc1.pdf p. 4, panel d (right half of the raster shared with S2c; crop 300–540 × 190–346 pt). No data file or table gives the batch values, so the panel was read with `figures/S2d.py` (raster, 300 dpi render).
- **Points.** 5 dots per day (days 0, 3, 10), 15 in total, matching "n = 5 individual batches". All stand alone; batch taken from colour against the panel's legend (batches 1–5 top to bottom), index 0 = batch 1.
- **Calibration.** Six tick marks; raster labels 0.0–2.5 in steps of 0.5, assigned bottom to top (read from a text render of the label glyphs). Misfit is included in each interval.
- **Bars.** Mean only (no error bars drawn). Bar heights 0.999, 1.315, 1.400. Point means 1.319 (day 3) and 1.403 (day 10), point SDs 0.49 and 0.41, against printed 1.32 ± 0.49 and 1.40 ± 0.41.
- **Day 0.** Normalisation reference: all five dots at 1, so its SD of about 0 is not measured spread.
- **unit_of_value.** The rotated raster axis title was not transcribed; `unit_of_value` uses the record's title wording ("DNA content normalized to DNA on day 0").

### Supp. Fig. 4a (unit S4)
- **Source.** mmc1.pdf p. 6, panel a of one embedded raster (crop 72–228 × 72–248 pt). No data file or table gives the batch values, so the panel was read with `figures/S4a.py` (raster, 300 dpi render). The job listed `S4_cTnT/ms`; EB was read in the same script because its five batch points are printed nowhere else.
- **Points.** 5 dots per group, 10 in total, matching "For five batches". All stand alone as colour blobs. The MS dots touch each other, but each has its own colour, so they separate. The two groups use different colour sets (MS: orange, blue, purple, red, green; EB: pink, brown, yellow, grey, cyan), so batches cannot be paired across groups. Points are returned top to bottom, not in batch order.
- **Special dots.** The EB grey dot is unsaturated, so it is found by a separate grey mask. The EB cyan dot is half hidden by the x-axis line. It is centred one radius below its top edge, and the hidden part is added to its interval (0.52, interval −0.25 to 1.28, so it is consistent with 0).
- **Comparison with printed values.** EB point mean 20.9 and SD 19.2, against the printed 20.8 ± 19.3. EB bar 20.75. MS point mean 78.6, MS bar 78.65. No MS value for these five batches is printed. The text's 75.1 ± 6.7% is Fig. 3a (16 batches), as the record notes.
- **Bars.** Mean only (no error bars drawn). Panels b and c (S4_total, S4_CMs, S4_yield) were not read, because their means ± SD are printed and they were not listed for this job. They do plot individual batch points.

## Vocabulary agent

- **SCVI55 is not in Cellosaurus.** The pinned release has SCVIi055-A (CVCL_C1S2, which is SCVI-868) and SCVIi001-A (which is SCVI-550), and neither is SCVI55. I added the own term `cell_line:scvi55`, like the existing `cell_line:scvi20`.
- **IMR90 clone (possible record issue).** The Methods name "IMR-90 Clone 1" from WiCell, which is Cellosaurus CVCL_C434 (IPS(IMR90)-1). Code matches the printed "IMR90" to `cell_line:imr90_ipsc` (clone not stated). That is broader but not wrong. "IMR90 + SCVI55" now matches by code through the new SCVI55 synonym.
- **cm_medium "RPMI/B27".** Mapped to RPMI 1640, with B27 sent as a split request to `supplements`, which is currently *not stated*. The medium is RPMI/B27 minus insulin until day 7.
- **mechanical_load "static suspension".** Mapped to the set {unloaded, static culture}. Free-floating microspheres bear no external load, and "static" means no bioreactor. I was unsure whether *unloaded* alone was enough.
- **Roundness vs circularity.** The paper names the same 0.956 values "roundness" (text and Supp. Table 1) and "circularity" (Fig. 1 legend). I added one measure, `construct_outline_roundness`, whose qualifier `index` keeps each wording. I added no synonyms, because the two ImageJ indices differ in general.
- **"microsphere size" (Fig. 2d).** Mapped to tissue projected area expressed as fold, because the axis plots normalised area. The text words the same factors as diameter; the reader's suspected error stands.
- **"DNA content" (Supp. Fig. 2d).** Mapped to cell number with `proxy: DNA content`. The paper uses it to check proliferation. `tissue_dna_content` was not used, because it is DNA per tissue mass for decellularisation.
- **"relative optical density (XTT)".** Mapped to colorimetric intensity (reagent XTT, normalised). `metabolic_activity` was not used, because it is defined for resazurin reagents. The paper reads the XTT result both as proliferation and as metabolic activity.
- **Counts per batch.** Added `cell_number_per_batch` under cell number for counts summed over a differentiation batch, which are not per construct.
- **Collagen deposition** (Masson's trichrome, images only). No term fit: ecm_component_content is a biochemical assay and protein_staining is immunostaining. I added `matrix_deposition_histology` with qualifier `component`.
- **"maximum relaxation velocity".** The paper prints only "relaxation velocities". I mapped it with `statistic: maximum` from the reader's wording. Its contraction partner matched by synonym, so it carries no qualifier.
- **Possible record issue, TXT2_contracting.** The item holds an onset value ("8", unit day) next to the 78 % fraction. The onset is a different measure (onset of spontaneous beating). I did not flag it, because the measure text names only one measure.
- **"duration of spontaneous contraction in culture".** Mapped to longest culture duration. It rests on Supplementary Movie 7, which is not in the folder.
- **Flags:** none.

## Formula agent
- **Encapsulation rate (TXT1_encaps).** "This equates to" reads as 45 microspheres/min × 9500 hiPSCs = 427,500, against a printed 420,000. Code calls it inconsistent. The paper says "approximately" for both 45 and 9500, but the record's printed values carry no "~", so code judges them at full precision. The approximation, not the arithmetic, is the likely cause.
- **Cells per microsphere (TXT1_cells).** The method is not stated, so I marked it no_formula. Seeding density × sphere volume gives about 9540 with the Introduction's ~900 μm diameter and about 9800 with the measured 908 μm. I wrote both as labelled alternatives.
- **CMs per batch (S4_CMs).** I read "this resulted in" as total cells × cTnT+ fraction. That is a judgement; the product itself is not printed as a formula. For EB, 6.3 × 20.8 % = 1.31: this matches the legend's 1.3 and is "close" to the text's 1.4. The paper prints the EB CM count two ways (1.4 ± 1.3 in the text, 1.3 ± 1.2 in the legend). For MS, the cTnT+ % of these five batches is not printed, so I took it from the Supplementary Fig. 4a reading.
- **EB yield.** The input is "One million cells" (Methods 2.5), entered as printed "1" with unit million cells. Its printed-precision interval (0.5–1.5) is wider than the words imply. The MS yield's input (hiPSCs encapsulated per batch) is not printed.
- **qPCR.** The method is 2^-ΔCt with ΔCt = Ct(sample) − Ct(day 10). No reference gene is named, so the ΔΔCt model's "target and reference" assumption barely applies. I mapped the method to ddct_relative_expression with both assumptions not stated. No values are printed or read.
- **Normalised ratios (S2c, S2d, F2d).** No raw counts, DNA amounts or sizes are available, so these cannot be checked. I set the aggregation for S2c and S2d to "mean of per-sample" because each batch's reference dot sits at 1. For F2d the size measure is diameter in the text and area on the axis, so I wrote both as alternatives.
- **Not recorded.** F1_diameter's 908 ± 40 (n = 8 batches) against the Supplementary Table 1 batch means: the unweighted mean is 904 and the n-weighted mean is about 909. The library has no mean of eight parts, so no proposal was made. F2g modulus: method by citation [33] only.
