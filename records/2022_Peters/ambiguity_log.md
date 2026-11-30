## Record reader

- **mmc2.pdf**: holds the article and its supplement merged into one PDF, the same as main.pdf + mmc1.pdf. I put it in `not_used` and anchored to main.pdf and mmc1.pdf.
- **Brackets that meet at glylow (Figs 2B, 2D, 2F)**: each bracket runs from Control to glyhigh, with a centre tick at glylow and one star at the centre. It could be read as glylow vs control, or as glylow vs glyhigh. I recorded one pair, glylow vs control, as the text says, and noted the reading on each item. In Figs 2J, 3C, 3E and 3G the halves carry their own marks, and those show Dunnett comparisons against glylow (glyhigh vs glylow). I recorded those as `[hi, lo]`.
- **Stars without brackets (Fig. 2L, 3I dose curves; Fig. S3A)**: I took the reference to be the 0 ng/mL point for the curves and cFB-only (the first bar) for S3A, and said so in each item's note. Neither figure prints the reference.
- **Legend panel swaps**: the Fig. 2 legend says pH3 is G–H and Aurora B is I–J, but the panels and the text show the reverse. Fig. 3 has the same swap (legend: pH3 D–E, Aurora B F–G). I logged both as cross_references and as suspected errors.
- **DESeq2 threshold**: the Results use an adjusted P threshold of 0.1, the Methods < 0.05. I logged this as a suspected error on F4_deg_lo_vs_ctrl.
- **Text P vs figure stars**: F1F glylow (text p < 0.01; legend ***), F6A cFB 24 h (text p < 0.01; ***) and F6A CM 24 h (text p < 0.01; *). I put both in `p_values`.
- **Decimal commas** (Fig. 3 "P=0,12", "P=0,08"; S3 legend "P<0,05") are written as printed. A parser that reads the comma as a thousands separator would misread them.
- **n against plotted points**: Figs 2F/2J, 3C–G, 5D and 5F plot more points than the legend's n = 3 biological replicates. I flagged it as a suspected error on representative items, not on every one. Fig. 1 gives "n = 3" only inside the panel F legend sentence, so I left n not stated for 1D. S3 states no n.
- **Treatment timing**: the Methods say FSTL1 was given "Twenty-four hours prior to hypoxia". The Results say "at the onset of 24 h hypoxia". Methods: hypoxia "after 24 h glucose starvation"; the schematics show starvation during hypoxia. No field holds timing, so I put starvation in other_conditions and left timing as is.
- **Control groups**: I wrote treatment `none` for "Control" groups, and `sham-treated` for RNA-seq, where the paper says "sham-treated controls". The 0 ng/mL point that both EdU curves share is a single group with treatment `none`. The text calls it "0 ng/mL glylow-FSTL1" (Fig. 2) and "control" (Fig. 3).
- **FSTL1 concentration**: 100 ng/mL comes from the Methods sentence that covers KI67/PH3/Aurora B staining, RNA expression and flow cytometry. The Methods give no concentration for TUNEL (F1EF), so the treatment there carries no qualifier.
- **differentiation_factors (CM)**: "CHIR99021" and "Wnt-C59" sit on either side of a page break, so no single quote holds both. I used an inline anchor for the CHIR99021 part and noted Wnt-C59.
- **Cell lines for iPSC-cFBs**: the Methods name SCVI-273 and NP0141-31B as the iPSC lines. The Acknowledgments say someone else provided the iPSC-derived FBs. So I left cFB cell_line not stated. Co-culture groups get "from the same cell line" as an other_condition.
- **Co-culture groups**: the schema has one value per field, but each cell type has its own differentiation protocol. I wrote the protocol fields as not stated and put both cell types in cell_types ("iPSC-CMs + iPSC-cFBs"). A per-cell-type context is the structure I wanted here.
- **cm_medium for fibroblasts**: I used the field for the fibroblast media. iPSC-cFB: the Methods medium. fcFB: "DMEM" from the Fig. 5A schematic, anchored to its unit. fcFB kind is engineered (cultured primary cells, not tissue). donor_age `fetal`.
- **Hypoxia**: written as incubator_atmosphere "1% O2". The Methods also give "<1% O2" in a GasPak pouch, without saying which experiments used it. Fig. 3 is "hypoxia and reoxygenation" with time_point "48 h". disease_model is not stated: the paper calls this an "in vitro model of cardiac ischemic injury", but no field fits an injury exposure.
- **F1B** (western blot of the recombinant proteins): has no cells. Its groups are the two variants, held in treatment, and the cell fields are `not applicable`.
- **F6E** is an image-only, colour-coded table. I wrote one item per distinct comparison, each with a stated_direction anchored to the unit. The table does not say which co-culture ratio or which hypoxia duration it summarises.
- **Left out**: PCA (Figs 4A, S2A; model output), images-only "Healthy" panels (Figs 2E, 2K, 3H), Fig. 6B–C co-culture images, and the Fig. S1 flow plots (representative, no numbers). Each is referenced in an item note where the text cites it.
- **Claim res_coculture_still_higher**: its stated exception (80%:20% short-term hypoxia vs iPSC-CM) contradicts Fig. S3B, where 80/20% > CM-only (***). The real exception is 80/20% < cFB-only at 24 h (S3C). Recorded in the claim's note and as `opposes`.

## Figures and data reader (F2EJ)
- **No released data** for Fig. 2E–J (the paper ships PDFs only), so the unit was read from the figure. main.pdf p. 3 is vector; both panels are bars with SEM and open grey dots.
- **F2F** (KI67, Control and glylow; for F2F_ki67_lo_vs_ctrl) and **F2J** (pH3, glylow and glyhigh; for F2J_ph3_hi_vs_lo): one script each, sharing `figures/_util.py`. Groups that no listed item needs (F glyhigh, J Control) are not read.
- **Axis**: tick labels are outlined glyphs, not text, so the y axis is calibrated from the tick lines with the label values (F 0–25 by 5; J 0–8 by 2) written into the scripts as read off the panel.
- **Counts vs n**: Control 14 and glylow 15 dots in F; glylow 10 and glyhigh 6 in J. The legend says n = 3 (biological replicates). The error bars match SEM over the dots ((SD/bar)² ≈ dot count), so the dots are the units of the statistics, probably fields or technical replicates.
- **Means**: J agrees with the text (glylow bar 4.127 vs printed 4.13%; dot mean 4.13) and glyhigh dot mean 0.61 vs bar 0.607. F Control dot mean 8.37 vs bar 8.375. **F glylow does not agree**: the 15 dots average 12.74 but the bar is at 11.50 (SEM top 12.67). No marker is hidden or missed (every grey circle near the bar is listed). Nothing is corrected.
- One glyhigh dot in J sits on the zero line (read as 0.000); it is stored as read.

## Figures and data reader (F3BG)
- **No released data** (PDFs only). Fig. 3 is on main.pdf p. 5 (legend on p. 6), vector; C, E, G are bars with SEM and open grey dots (stroke grey 0.57, not 0.48 as in Fig. 2). B, D, F are images.
- **F3C** (KI67), **F3E** (Aurora b, per the panel's y-axis label), **F3G** (pH3, per the panel): glylow and glyhigh only, for the three `*_hi_vs_lo` items; Control is not read (no listed group needs it). Shared `_util.py` got two backward-compatible options: dot grey level, and error bars drawn as two segments meeting at the mean (top = higher segment). F2F/F2J readings are unchanged (gate reran them).
- **Axis**: tick labels are outlined glyphs; ticks calibrated with values read off the panel (C 0–5 by 1; E 0–10 by 2; G 0–2.5 by 0.5).
- **Bars vs text**: glylow bars agree with the printed results: C 1.846 (SEM 0.60) vs 1.84% ± 0.61%; E 6.208 (2.18) vs 6.2% ± 2.2%; G 1.892 (0.435) vs 1.89% ± 0.44%.
- **Counts vs n**: dots per group C 7/5, E 10/7, G 9/10 (glylow/glyhigh) against n = 3 biological replicates; (SD/SEM)² is 2.2–10, so the error bars are not consistently SEM over the dots.
- **Dot means vs bars**: the glyhigh dot means equal the bars (0.612, 1.071 vs 1.067, 0.483), and C glylow is close (1.873 vs 1.846). **E and G glylow do not agree**: dot means 3.785 vs bar 6.208 (E) and 1.206 vs bar 1.892 (G). Every grey circle in a wider crop was listed, and none falls outside a bar, so no marker was missed. Same pattern as F2F glylow. Nothing is corrected or marked suspect; the bar heights match the text.
- Two glyhigh dots in G sit on the zero line (read as ~0); they are stored as read.

## Figures and data reader (F5EJ)
- **No released data** (PDFs only); no table gives Fig. 5F values. Fig. 5 is on main.pdf p. 8 (legend p. 9), vector. Only F (fcFBs) was needed: the listed groups are fc_n24 and fc_h24 for F5F_fc50_h24_vs_n24 and F5F_fc37_h24_vs_n24. H and J (iPSC-cFB, iPSC-CM) were not requested; the 4h 1% O2 bars in F are not read.
- **F5F**: white outlined bars with SEM and filled dots, blue = ~50 kDa, red = ~37 kDa (legend). Tick labels are outlined glyphs; the axis is calibrated from the tick lines with values 0.0–2.0 by 0.5 read off the panel. The y axis reads 'Protein expression' with no unit, stored as `no unit printed`.
- **Counts vs n**: 5 dots in each of the four groups under the legend's n = 3 (biological replicates), as the record's suspected_error already notes.
- **Means**: dot means equal the bar tops within 0.006 (~50 kDa: 1.000 vs 0.995, 0.555 vs 0.550; ~37 kDa: 0.973 vs 0.968, 0.457 vs 0.452).
- **Error bars are drawn about 0.97 pt (~0.026 units) above the bar top**: each two-segment error bar is centred ~0.026 above the mean in all four groups. Its half-length matches SEM over the 5 dots (e.g. 24h 21% ~50 kDa: half-length 0.107, dot SEM 0.106), so the stored `error` upper ends (as drawn) are about mean + SEM + 0.026. Stored as drawn; nothing corrected.

## Figures and data reader (F6D)
- **No released data** (PDFs only); no table gives Fig. 6D values. Fig. 6 is on main.pdf p. 10, vector. **F6D** is one script: open outlined bars with SEM error bars (each error bar is one path: cap, line, cap) and filled dots, black = 24h 21% O2, blue = 4h 1% O2, red = 24h 1% O2, ordered black/blue/red in each culture cluster. Tick labels are outlined glyphs; the axis is calibrated from the tick lines with values 0–20000 by 5000 read off the panel.
- **Groups read**: the 11 groups the six listed items compare (12 links: 80/20% 24h 21% O2 is returned twice, once for F6D_c80_h4_vs_n24 and once for F6D_c80_h24_vs_n24, because a figure label links to one item). Not read: cFBs-only 4h, CMs-only 24h 1% O2, 70/30% 24h 1% O2 (no item), and 50/50% 24h 21% O2 (its item's values are printed in the Results).
- **Dots drawn two ways**: most are one fill+stroke path; some are a fill-only plus a stroke-only path at the same centre, counted once. No two full paths share a centre.
- **Counts vs n**: 4 dots in every group except **80/20% 4h 1% O2, which has 3** (only three blue circle paths are drawn there) under the legend's n = 4. Stored as read; the audit flags it.
- **Text check**: 50/50% 24h 1% O2 dot mean 14,824 and dot SEM 690 vs printed 14,835 ± 688 pg/mL.
- **Bars are drawn ~50 pg/mL (~0.2 pt) below the dot means in every group, and the error bar's upper end ~45 pg/mL above mean + dot SEM**, so (SD of dots / drawn half-length)² comes out 2.3–2.9, not 4; this is why the n-implied checks read `close`. Within the 0.5 pt interval; stored as drawn, nothing corrected.

## Figures and data reader (S3)
- **Fig. S3A–C** (mmc1.pdf p. 3) is one raster image (1732×708 px) of three bar charts (normoxia, 4h hypoxia, 24h hypoxia), five bars per panel with error bars and significance stars; **no individual points**, so it is recorded under `no_points` and no script was written. No table or released data (PDFs only) gives these values; the legend states no n and does not say whether the error bars are SD or SEM.

## Vocabulary agent
- **FSTL1 has no ChEBI entry** (searched 'follistatin', 'FSTL1'): own term `treatment:fstl1`. glylow and glyhigh are one term with the qualifier `glycosylation` (step 4), not two terms, so another paper's plain "recombinant FSTL1" still meets it.
- **`incubator_atmosphere: hypoxia and reoxygenation`** (F3BG) is flagged *several conditions*: two atmospheres in sequence (1% O2, then normoxia). A split request sends it to `treatment` (the vocabulary has `treatment:simulated_ischemia_reperfusion`). The reader should write `1% O2` plus its time points.
- **`measure: vimentin and collagen 1 staining`** is flagged *several measures* (two proteins). It could instead be one judgement of fibroblast identity over a panel, but no fibroblast marker panel term exists.
- **`preparation: recombinant FSTL1`** (F1B): new root term `preparation:purified_protein` (a cell-free protein run on a gel). Split request: "FSTL1" → `treatment`, which the groups already fill consistently.
- **fcFBs** → CL:0002548 (fibroblast of cardiac tissue) with qualifier origin 'fetal heart, primary'. CL has no fetal cardiac fibroblast. No synonym was added, since "fcFBs" is narrower than the CL class.
- **`cm_medium: DMEM/10% fetal bovine serum/1% B27 plus insulin`** is the iPSC-cFB group's fibroblast medium, held in `cm_medium` (whose scope is cardiomyocyte medium). It maps to DMEM, with split requests sending FBS and B27 plus insulin to `supplements`.
- **`sham-treated`** → `treatment:medium_alone` (control: sham-treated). The paper does not say what the sham treatment was; it may have been a vehicle.
- **`normalized reads of cell cycle, DNA repair and antioxidant genes`** → `gene_set_expression` with one gene_set naming three categories. It could also be read as three sets (*several measures*).
- **qPCR measures** carry normalised_to TBP (Methods; Fig. 5D legend). expressed_as is left to the value's unit.
- **FSTL1 bands**: added the qualifier `isoform` to `measure:protein_level` for the ~50 and ~37 kDa bands. 'molecular weight' and 'FSTL1 molecular weight variants' are two wordings of one measure, both mapped to apparent band mass.
- **`purification: RPMI 1640 with no glucose`** → metabolic_selection (synonym added). The paper does not mention lactate.

## Formula agent

- **Percentages of cells as derivations.** The % viable, TUNEL+, KI67+, Aurora B+, pH3+ and EdU+ values are written as `f = a/b` (`ratio_def`) with the count and the denominator not stated. The printed "%" is treated as a named operation. No counts are printed or released, so all of them are *cannot check*. The denominator (all cells, ACTN1+ cardiomyocytes or DAPI nuclei) is never stated. The real check here is `fraction_bounds` on every printed % mean (23 values, all consistent). The two `*_hi_vs_lo` items in Fig. 3 have only figure-glyph anchors (`P=0,12`, `P=0,08`, which are not in the text), so their derivation uses the Fig. 3 legend as its anchor.
- **qPCR (F2B, F5D).** Mapped to `fold_change_from_ct`; the anchor is the Methods sentence "normalized to control using the DDCT quantification method". The Fig. 5D legend says only "normalized to TBP levels", so a 2^-ΔCt alternative is listed. For F5D normoxia (three cell types), it is not stated which cell type is the DDCT calibrator. Amplification efficiencies are not stated (both assumptions are reported as not stated).
- **Western blot (F5F, F5H, F5J).** The Methods give no band quantification or normalisation (no loading control). Recorded as `no_formula`. Observation for code: the read normoxic means in F5F are 0.99 and 0.97, which fits normalisation to the normoxic mean. This is not stated, so it is not used.
- **Luminex (all secreted FSTL1 items).** Concentrations come from a standard curve whose fit is not stated. Recorded as `no_formula` (curve fits fall outside closed-form entries). This adds 31 no-formula steps; drop them if the orchestrator treats instrument-calibrated concentrations as measurements rather than derivations.
- **DEGs.** F4 total = up + down (`sum_of_parts`): 1,981 + 424 = 2,405, consistent. This is the only checkable chain.
- **Spec gap.** Readings of a % panel are the output itself, not inputs, so they do not turn a percentage derivation into a check. The derivation keeps only an `output`.
