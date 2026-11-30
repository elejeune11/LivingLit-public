## Record reader

- **How I read significance lines that span several bars.** Figs 4, 5, 6 and Online Figs VII and VIII draw lines that end at FAM Control (or at another group) and run over the groups in between. Fig. 5B–F, with one line per group ending at FAM, shows these are pairs. So I recorded every such line as the pair at its two ends (e.g. GFAM+GSKA vs FAM, ns), with a note on the item. A single "ns" line over a whole cluster with no other line (Fig. 2C LDHB, Fig. 3A–C FAM, Online Figs IIA, VA, VIIIC, and VI FAM) is recorded as one omnibus item. Another reader could treat the spanning "ns" lines as omnibus tests among the groups under them.
- **The legend contradicts the drawn lines (Figs 4 and 5).** The legends say "All statistical analysis was performed comparing to GFAM controls", but every printed line ends at FAM Control. So the paper prints no test of GSKA or CTM against GFAM control in Fig. 3D, 4A–D, 4F, 5 or Online Fig. VII. Claims that inhibitor-treated cells improve over GFAM control in those panels are judged support/comparison *cannot judge* (Figs 4 and 5, where the legend asserts the GFAM-control comparison) or *does not follow* (Fig. 3D, whose legend says nothing about it). The Fig. 5 text compares treated cells "with FAM"; read literally, the printed tests contradict it. I judged direction *does not follow* for res_ca_up, res_ca_down and res_force.
- **P for asterisks.** No legend gives thresholds. The Methods say "Statistical significance was defined as P<0.05", so * is "*P < 0.05 (Methods)", and ** and *** are written "** (Methods: P < 0.05)". The schema has no way to say that ** probably means a stricter, unstated threshold.
- **Tests come from Online Table II**, matched panel by panel. Its supplementary panel names (S1B, S2A … S8E) match Online Figs I–VIII by position, not by name. Fig. 6A lists Kruskal–Wallis for 2 data sets, as printed.
- **Treatment sets that combine fatty acids and an inhibitor** ("palmitic acid + oleic acid + chetomin") have no single quote of ≤30 words holding every member. I gave these values a ContextObj `anchor` (the inhibitor sentence). Each member is anchored on its own in `context_anchors`. `differentiation_factors` ("CHIR99021 + IWP-4") is handled the same way. The schema could allow one anchor per member of a set.
- **Inhibitor concentrations** (5 nmol/L chetomin, 5 μmol/L GSKA) appear only in the Seahorse paragraph, which also says "for 10 days" against the Methods' "7 days before experiments". I did not carry the concentrations to other experiments: F3 has them as an other_condition, and Seahorse items carry time_point "10 days". I used `time_point` for culture and treatment durations ("7 days", "10 days", "30 days", "96 hours"). No field holds a treatment duration, and day_of_measurement is not stated (Fig. 1A's "20~27" is in an image and is not extractable).
- **Vehicle controls.** Controls are called "carrier control" (fatty acids were dissolved in DMSO), but no carrier is named for the inhibitors. I wrote GLM control treatment as "none" and GFAM/FAM controls as the fatty acids only.
- **FAM supplements.** FAM's composition lists no Gem21, unlike GLM and GFAM, so FAM supplements are "not stated" rather than "Gem21". GLM vs FAM therefore differs in medium, supplements and fatty acids at once.
- **siRNA in `transgene`** ("HIF1A esiRNA", "EGFP esiRNA"). An esiRNA is neither a drug nor a construct, so the field fit is loose. siRNA groups carry time_point "96 hours" and the other Fig. 6 groups "7 days".
- **Cell lines.** For three-line units I used "HUES9 + H7 + iPSC" (the iPSC is BJ RiPS-D, put in a note because no ≤30-word quote names all three). number_of_lines is "three cell lines" there and "not stated" for single-line units, because no quote gives "1". Genotype is `healthy control line` only for the iPSC ("Healthy Donor Control"), and "not stated" for the ESC lines and the mixed units.
- **Which cells were patch-clamped.** The Fig. 5 legend title says HUES9, but the text and Methods say the patch clamp (5J–K) used hiPSC-CMs. I made F5JK a separate unit with iPSC and logged a suspected error. Fig. 4F's legend says hiPSC-CMs, and I followed it.
- **Mixed assays inside one unit.** In F1CK, F2, F3, F6 and others, assay context (platform, substrate, preparation, measurement medium, temperature, seeding density) sits on each item. In units with one assay it sits on the unit.
- **Left out as values:** the literature sarcomere-length lines in Figs 1J and 4A (refs 10, 19, 22; drawn, no number printed); the FACS histograms (1H, 4C), the representative traces (5A, 5J) and the TEM images (Online Fig. IX); and the images in Online Figs IA, III and VB. Online Fig. II B–D percentages are values printed inside representative FACS plots.
- **Online Fig. X adult murine CMs** are a native-tissue group (mouse, adult, isolated as in ref 48). The FAM Control in Online Fig. XB inherits the unit's "30 days", but only the inhibitor-treated cells are stated as 30 days.
- **Supplement reference "47"** (PDMS plates protocol, force Matlab code) does not match main reference 47 (Correia 2018, aggregates); Kijlstra 2015 is ref 46. I recorded it as its own citation `c47s` and used it as the force definition by reference.
- **Claims about matching embryonic hearts or adult murine force** (res_embryo, res_resemble, dis4): no test or value compares across these sources. Comparison is judged *does not follow* or *cannot judge*.
- **Not recorded as claims:** introduction statements that attribute findings to others.

## Figures and data reader (F4AD)

- Fig. 4A, 4B and 4D (journal_version.pdf p. 8) are bars with mean ± error bar only and plot no individual points, so they are recorded under `no_points` with no script. The first look's "yes" referred to panel E, which is unit F4E, not to A–D.
- The paper releases no data files, so there are no data.yaml rows.
- Bar means and error bars were not read, because no check uses them. The legend n (1 iPSC line and 2 ESC lines) cannot be compared with a point count.

## Figures and data reader (F5BI)

- Read Fig. 5B–I from journal_version.pdf p. 10. The whole figure is one 300 dpi greyscale image with no text layer, so the script `figures/F5BI.py` (kind: raster) finds the axis lines, tick marks and category ticks in the image. The tick values are written in the script as they are printed.
- B–F are dot plots, one marker per cell (legend n=30–50 cells per group), with a mean line and error whiskers. The markers overlap heavily: there are dense clumps at each mean and touching filled circles. No marker stands alone, so no points were read (`countable: false`), and the cell count cannot be compared with the legend n. Only the mean line and the upper whisker cap were read. Lines were found on a black-only mask (below 40 grey), because the grey markers (about 75) would otherwise hide them.
- In 5D, FAM Control, the upper cap is buried among touching black filled circles. Its interval was widened to the whole merged band, about ±2.5 px, or about ±0.003 ΔF/msec.
- G–I are bars with error bars and no points (legend n=10–14 cells). The bar top (the centre of its black outline) and the upper cap were read so that the unit is complete. The black GFAM Control bar shows no outline of its own, so the outline thickness measured on the grey bars in the same panel (4 px) was assumed for it.
- The legend does not say whether the error bars are SD or SEM. Each group is stored once for every item that compares it (labels `<item>/<group>`), so the FAM Control values repeat.
- No printed values were found to check the reading means against. The paper releases no data files.

## Figures and data reader (F6)

- Fig. 6 is one 300 dpi greyscale image on journal_version.pdf p. 11 with no text layer. Panels A–D (HIF1α/LDHA mRNA, hexokinase activity, mtDNA/gDNA, ATP per cell) are bars with error bars only. They plot no individual points and were not read. Their item groups get no values from figures.
- Fig. 6E, fractional shortening, is printed with a second "D". It is read by `figures/F6.py` (kind: raster). The script finds the y axis, the tick marks (values 0–20 as printed, written in the script), the five category ticks, and each column's mean line and upper cap. Means read: GFAM Control 4.47, GFAM+siRNA Control 4.02, third column 8.71, GFAM+CTM 9.10, FAM Control 11.29 %. Upper caps read: 6.46, 5.96, 12.28, 12.14, 15.17 %.
- The panel plots one marker per cell, but no column's markers all stand alone. Open circles and triangles touch each other, and filled triangles and diamonds sit on the whisker and mean lines. So no points were read (`countable: false`). The visible markers (about 15, 15, 15, 9 and 11) are cells, but the legend's n is "n=3 independent experiments", so a count could not be checked against it anyway.
- The third column is printed "GFAM+siRNA Control", the same as the second column (this is the record's suspected error). It is stored as GFAM_siH, following the record. If the label is right and the record is wrong, these values belong to GFAM_siC.
- The GFAM+CTM column belongs to no F6E item and is not returned.
- The FAM Control mean line is thinner in the image (about 4 rows, against 6–7 in the other columns). Its centre is taken from the band all the same.
- The legend does not say whether the error bars are SD or SEM. The paper releases no data files, so there are no data.yaml rows.

## Figures and data reader (S4)

- Online Fig. IV (supplement p. 12, vector): panel A (HIF1α nuclear/cytoplasmic ratio, n=41, 31, 34 cells) and panels B and C (normalized mRNA levels, n=3 experiments) are bars with mean and error bars only, no individual points. Recorded as `no_points: S4`; no script.
- No table or released data file gives these values (the paper releases no data files). The error kind (SD/SEM) is not stated in the legend.

## Figures and data reader (S5)

- Online Fig. VA (supplement p. 13, vector): the right panel (normalized HK2 expression, GLM/GFAM/FAM, n=3 independent experiments, ns) is three bars with mean and error bars only, no individual points. Recorded as `no_points: S5`; no script. The left panel is a western blot image; Online Fig. VB is secondary-only control images (no item).
- No table or released data file gives these values (the paper releases no data files). The error kind (SD/SEM) is not stated in the legend.

## Figures and data reader (S6A)

- Online Fig. VIA (supplement p. 14, top panel, vector): normalized ATP per cell for GLM, GFAM and FAM, each Control, +CTM and +GSKA (n=3 independent experiments). Nine bars with mean and error bars only, no individual points. Recorded as `no_points: S6A`; no script.
- No table or released data file gives these values (the paper releases no data files). The error kind (SD/SEM) is not stated in the legend.
- Its tick labels and axis title are not in the page's text layer (only the significance marks are), unlike panels B and C.
- Record problem: the unit S6A anchor quotes the Online Fig. VA legend (HK2 western blot), not Online Fig. VIA; the items' own anchor is correct.

## Figures and data reader (S6B)

- Online Fig. VIB (supplement p. 14, middle panel, vector): peak contractile force of HUES9-CMs for GLM, GFAM and FAM, each Control, +GSKA and +CTM. Nine filled bars with error bars only (vector objects: nine bar rectangles, caps and whiskers; no marker objects), no individual points. Recorded as `no_points: S6B`; no script.
- No table or released data file gives these values (the paper releases no data files). The error kind (SD/SEM) is not stated in the legend.
- The axis title is printed "Force (PN)" (capital P), presumably pN; noted only, nothing recorded from it.

## Figures and data reader (S6C)

- Online Fig. VIC (supplement p. 14, bottom panel, vector): peak contractile force of H7-hESC-CMs for GLM, GFAM and FAM, each Control, +GSKA and +CTM. Nine filled bars with error bars only, no individual points. Recorded as `no_points: S6C`; no script.
- No table or released data file gives these values (the paper releases no data files). The error kind (SD/SEM) is not stated in the legend.
- The axis title renders as "Force (μN)"; the text layer gives "Force (PN)" (the μ is a Symbol-font glyph). Noted only.
- The significance marks on the figure (GLM: ns Control vs +GSKA, * Control vs +CTM; GFAM: * Control vs +GSKA, ** Control vs +CTM; FAM: ns) agree with the record's S6C items.

## Figures and data reader (S7)

- Online Fig. VIIC (sarcomere lengths, µm) and VIID (cell size, µm²), supplement p. 16, vector dot plots: read by `figures/S7.py` (one filled path per marker, so every marker is counted, overlapping ones included). Counted points: C GFAM Control 13, GFAM+GSKA 31, FAM Control 21; D GFAM Control 42, GFAM+GSKA 47, FAM Control 37. The legend prints n=3 independent experiments; the points are cells, so counts do not match the printed n.
- The mean of the read points equals the drawn mean line (within 0.001 µm / 3 µm²), and the upper caps equal mean + SD of the points (not SEM), so the whiskers are SD though the legend does not say.
- Tick labels are raster images (no text layer); their values (C 1.0-2.5, D 0-6000) are written in the script as printed and matched to the vector tick marks. Marker colour/shape per column is consistent (dark blue circles, light blue squares, dark blue triangles, red circles, black circles).
- Panels A (relative hexokinase activity), B (normalized ATP per cell) and E (normalized median mitotracker intensity) are bars with error bars only, no points: not read, so the S7A, S7B and S7E items have no figure values. No table or released data file gives them.
- GFAM+CTM and GFAM+GSKA+CTM columns are in no S7C/S7D item and are not returned.

## Figures and data reader (S8)

- Online Fig. VIIIC (cell size, µm²) and VIIID (sarcomere lengths, µm), supplement p. 18, vector dot plots: read by `figures/S8.py` (one filled path per marker, so every marker is counted, overlapping ones included). Counted points: C GFAM Control 44, GFAM+GSKA 24, GFAM+CTM 21, GFAM+GSKA+CTM 45; D GFAM Control 19, GFAM+GSKA 10, GFAM+GSKA+CTM 22. The legend prints n=3 independent experiments; the points are cells, so counts do not match the printed n.
- The mean of the read points equals the drawn mean line (within 0.001 µm / 3 µm²), and the upper caps equal mean + SD of the points (not SEM), so the whiskers are SD though the legend does not say.
- Tick labels are raster images (no text layer); their values (C 0-6000, D 1.0-2.5) are written in the script as printed and matched to the vector tick marks (D's 1.0 mark lies on the x axis).
- Panels A (mtDNA/gDNA), B (normalized median mitotracker intensity) and E (normalized ATP per cell) are bars with error bars only, no points: not read, so the S8A, S8B and S8E items (18 of the unit's 26 item groups) have no figure values. No table or released data file gives them.
- The D GFAM+CTM column (about 30 triangles) is in no S8D item and is not returned. S8D_GFAMgska_vs_GFAMgc's ns bracket spans GFAM+CTM (record note); read as the two end columns as recorded.

## Figures and data reader (S10A)
- Online Fig. XA (p. 22, top): vector OCR time course, one mean marker with error bars per group per time point (12 points,
  five groups), n=3 independent experiments; no per-sample markers, so recorded under `no_points` and no script written.
  The error kind (SD/SEM) is not stated. No table or released data file gives these values; the S10A_ocr_curve item has no
  figure or data values.

## Figures and data reader (S10B)
- Online Fig. XB (p. 22, bottom): vector OCR time course with six groups (five iPSC-CM groups and Adult Murine CM). Each
  group has one mean marker with error-bar caps at each of 12 time points (x = 163.7 to 403.9 pt; the 13th marker at
  411.5 pt is the legend). n=3 independent experiments; no per-sample markers, so the panel is recorded under `no_points`
  and no script was written. The error kind (SD/SEM) is not stated. Tick and legend labels are raster images. No table or
  released data file gives these values, so the S10B_ocr_curve item has no figure or data values.

## Vocabulary agent

- **siRNA in two fields.** The reader put the esiRNA arms in `transgene`; earlier papers put siRNAs in `treatment`
  (`treatment:sirna_control`, `treatment:sirna_serca2a`, `treatment:sirna_pln`). I mapped this paper's field as stated,
  adding `transgene:sirna_knockdown` (qualifier target) and `transgene:control_sirna` (qualifier control). This is a
  cross-field duplicate for the re-map checkpoint to resolve (one thing, one field); the spec does not say which field
  owns transient RNAi.
- **Glucose-free medium.** Earlier papers set the precedent: `cm_medium:rpmi_1640` has `formulation` and `glucose`
  qualifiers. I followed it (GFAM vs FAM differ in the qualifier `glucose: without glucose`) instead of adding a
  glucose-free RPMI term. GlutaMAX went into `formulation` because it is part of the product name, so it is not split to `supplements`.
- **iPSC line.** "iPSC" is BJ RiPS-D (Methods), adopted as CVCL_X738; "iPSC" is too broad to be a synonym. The `cell_types`
  value "iPSC" maps to CL:0002248 *pluripotent stem cell*, with *no ontology term* for induced pluripotent stem cell.
- **GSK 2837808A** and **Gem21 NeuroPlex** are not in ChEBI: own terms.
- **Flag (not a context):** `seeding_density` "single cell density" is a qualitative phrase, not a number.
- **No synonym (wording not contiguous in the text):** "homogenized in lysis buffer" (paper: "harvested in lysis buffer
  and homogenized") → lysate; "RNA extracted" → RNA extract. Also no synonym for "isolated" → dissociated cells, because it is too broad.
- **Measures, judgement calls:** "cell size" → cell area (axis in µm²); the existing "cell size by a proxy signal" term
  does not fit. "myofibril content" (TEM, no value) → myofibrillar density, a loose fit. "lactate" → metabolite
  abundance (total cellular lactate, not lactate in the medium). "median mitotracker intensity" → mitochondrial mass
  (MitoTracker Deep Red, which the paper uses to count mitochondria). "baseline OCR" → raw oxygen consumption rate,
  not basal mitochondrial respiration (no non-mitochondrial subtraction is stated).
- **Gene names as printed:** NANOG2, KLF (family member not stated), OCT4 and PGC1A were left as printed. PKM1 and PKM2 are gene PKM
  with an isoform.
- **Possible reader issues:** "cardiac troponin T positive cells (FACS)" has its method in the measure wording, and it
  maps to the same measure as the unqualified value. The legend says Fig. 1I shows "Mean" while the axis says median (the reader already marked this as a suspected error).

## Formula agent

- **No numbers to chain.** No derived item has printed values. The only readings (Fig. 5B–I, 6E, Online VIIC–D, VIIIC–D) are of the derived outputs (F/F0, FS, sarcomere length, cell size), not of their inputs, and a reading cannot be a derivation's `output`. So all 181 derivations are symbolic only ("cannot check"). The spec has no way to point an output at a reading.
- **"Relative" with no reference.** Relative hexokinase activity, "Normalized" lactate, ATP, mitotracker and mRNA name a ratio but not its denominator. I recorded them as `ratio_def`, with the reference input `not_stated`. Whether a bare "relative" counts as a stated formula is a judgement.
- **ATP is a two-step chain.** First per cell (ATP / cell number), then normalized to an unstated reference. "Normalized ATP per cell" might name only the per-cell step; I added that as an alternative.
- **Seahorse normalization conflicts.** The supplement says "all measurements were normalized to the number of cells in FAM control (set to 1)". The Fig. 1F legend says "per 30 000 cells" and the Online Fig. X legend "normalized to 10k cells". I recorded each as printed, with the supplement's version as an alternative. Printed "30 000" and "10k" may not parse as numbers.
- **Not recorded as derived.** The Fig. 1D lactate, the Fig. 1I and 4D mitotracker intensities, the Online VIID/VIIIC cell size, the Fig. 5E–F times to 50 %, and resting membrane potential: no normalization or formula is stated for them.
- **No formula.** The Fig. 2C/D and 4F qPCR levels and the Fig. 2B and Online VA western blots: the quantification method is not stated (the record's "normalized to GAPDH" is not in the text). Force: the customized Matlab code of ref. 47 (c47s), so a citation only; it goes on the completeness list. Ca²⁺ and shortening velocities: maximum slopes of traces, not closed-form algebra.
- **Ca²⁺ amplitude.** The formula F/F0 comes only from the axis unit of a raster figure, so its anchor is "not stated". ΔF/F0 is given as an alternative.
- **Sarcomere length.** "Lengths of five sarcomeres from each cell were measured and averaged for each condition" can be read two ways: a mean per cell, or per condition. Online VIIC/VIIID markers are cells. The n is printed as the word "five".
- **Fractional shortening.** Which length is the reference (relaxed or maximum) is not stated. Fig. 6E plots about 9–15 cells per column, while the legend says n=3 experiments.
