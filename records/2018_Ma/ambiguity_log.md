## Record reader

- **Field for EleS.** EleS is applied during culture (1–30 days, 5 Hz, 1 or 1.5 V/cm) to drive differentiation and maturation, not during measurement. I put it in `maturation_strategy` (value "EleS", with field strength, frequency and pulse as qualifiers). `pacing` is used only for Supplementary Fig. S2C, where cells were stimulated at 0–5 Hz while contractions were recorded. The paper calls EleS both a differentiation cue and a maturation cue. Neither `maturation_strategy` nor `differentiation_factors` (molecules) fits exactly.
- **Differentiation factors.** The cells differentiate spontaneously in FBS-containing medium, and the paper says BMP4 and activin A were not used. I wrote `differentiation_factors: none` with a note. Wnt days and insulin day are `not applicable`.
- **hiPSC coating density lost.** "vitronectin (0.5 µg/cm2)" extracts as "0.5 lg/cm2" in both extractors, so the qualifier can't be anchored. I dropped it, and `hipsc_coating` is just "vitronectin".
- **Purity.** The CM fraction (~60% control and ~80% EleS) is an outcome of Fig. 3B. It is also the composition of the cell products injected in Fig. 6. I recorded it only as values of item F3B_actinin_pos (all the printed versions, with source suffixes) and left `purity` as not stated. As a result, the Fig. 6 EleS vs control pairs do not show the composition difference as a confound. The Discussion admits this difference.
- **Day of measurement.** Fig. 1 days are attachment-culture days, not differentiation days (noted on each value). The day levels in Fig. 1B (2/7/14/25) and Supplementary Fig. S2B (−7 to 7) are printed only in the figure images, so they are anchored as `kind: unit`. Ionomycin 0.1uM and 0.8uM (Fig. 3D) are anchored the same way. Methods say FACS was done "20 days after differentiation", while Results say Fig. 3 used "EleS preconditioning for 2 weeks". I used 2 weeks for F3B and 20 days for F2D. For F3C, F5B–G, F2B and F2C, no day is stated for the panel, so they are `not stated`.
- **F3D ionomycin.** "In response to different dosages of ionomycin, intracellular Ca2+ levels … were significantly increased" does not name its comparison. I read it as ionomycin against baseline (a main effect) and gave it the Methods threshold. The baseline EleS > Ctrl item has no printed test. The traces are representative, and the legend's asterisks do not appear on panel D.
- **F1A brackets.** I read the two brackets as 1.0 vs 0 and 1.5 vs 1.0 V/cm. No 1.5 vs control pair is printed.
- **F1C.** The single "*" bracket joins both EleS curves to control, so I wrote it as a main effect. The time trend has no test and is recorded as a measurement.
- **Western blots (Fig. 5C, E, F, G; S2B).** None are quantified, so the items carry `stated_direction` only. For "calcium signaling inhibitors reversed the effects" I used a main effect of the three inhibitors against EleS+DMSO. Fig. 5C words some changes as "significantly" (so I wrote the Methods threshold) and others not (P not stated).
- **Fig. 6 PBS group.** The PBS group got no cells. I gave it `cell_types: none` and `maturation_strategy: none`, so hiPSCCtrl vs PBS is a contrast on cells and hiPSCEleS vs hiPSCCtrl is a contrast on EleS. Host details (SCID mice aged 10–12 weeks, 2 × 10^5 cells, EleS for 3 weeks before implantation) are in other_conditions. `species` is human (the cells), and host species has no field.
- **Representative histogram values.** The percentages in Figs. 2D and 3B are from single representative histograms and are not means. They are recorded as `kind: percent` with a note, in separate items for Fig. 2D. The Fig. 3B legend says quantitative data are shown, but only histograms are printed.
- **Suspected errors written:** "U1026", probably U0126. The EF formula's brackets as printed. By eye, the Fig. 1A control mean (text 7.0 days) and the Discussion's "~60/min" both look different from the plotted bars and curves; the figures reader should check them.
- **Not recorded as suspected errors:** "ACTCT1" (probably ACTC1) in the text and Fig. 4A. Supplementary Table S2 lists "Total-KDR 9102", which is probably total ERK. Chelerythrine is described as a "MAPK activator" while ref. 67 concerns PKC.
- **Model output:** none. Fig. 5D is a schematic (cross-referenced by the text as if it were evidence).
- **Missing:** Supplementary Movies S1 and S2. TXT1_GCaMP_flux rests on Movie S2, and the synchronized-transients item is "data not shown".

## Figures and data reader

- F1B (Fig. 1B, page 3, raster image): bar chart of mean + SEM (upper whisker only) for Ctrl, 1.0 V/cm and 1.5 V/cm at attachment days 2, 7, 14 and 25. No individual points are plotted, so no script was written; recorded as `no_points` in `figures.yaml`. The legend's n = 6 per group cannot be checked against counted points.
- No released data: the paper's supplements are PDFs only (figures, primer and antibody tables), none holding Fig. 1B values; no `data.yaml` rows.
- F1C (Fig. 1C, page 3, same raster image as F1B): line chart of mean ± SEM per day (days 2–30) for Ctrl, 1.0 V/cm and 1.5 V/cm; the markers are group means, not individual cultures, so no script was written and it is recorded as `no_points`. The legend's n = 6 per group cannot be checked against counted points. By eye (not a result), the EleS curves plateau near 45–50/min, below the Discussion's "~60/min"; the value stays unchecked by code.
- F2A (Fig. 2A, page 4, raster image 877×473 px): bar chart of mean + SEM (upper whisker only) of mRNA expression relative to Ctrl for Ctrl and EleS, six genes (Nkx2-5, CX43, GATA4, αMHC, KLF4, OCT4). No individual points are plotted, so no script was written; recorded as `no_points`. The legend's n = 4 per group cannot be checked against counted points. No table or released file holds these qPCR values (Supp. Table 1 lists the primers only).
- F2B (Fig. 2B, page 4, same raster image as F2A): bar chart of mean + SEM (upper whisker only) of protein expression relative to GAPDH for Ctrl and EleS, four proteins (Nkx2-5, GATA4, cTnT, Apelin). No individual points are plotted, so no script was written; recorded as `no_points`. The blot shows only two representative lanes per group, while the legend says n = 4 per group; the n cannot be checked against counted points. No released file holds these values (Supp. Fig. 3 holds the uncropped blots only).
- F2C (Fig. 2C, page 4, same raster image as F2A): bar chart of mean + SEM (upper whisker only) of Nkx2-5+ cells (%) for Ctrl and EleS, beside representative immunostaining images. No individual points are plotted, so no script was written; recorded as `no_points`. The legend's n = 4 per group cannot be checked against counted points. No table or released file holds these values.

## Figures and data reader (F2D)
- Fig. 2D (page 4, raster): the two quantitative panels (cTnT+ cells %, Nkx2-5+ cells %; Ctrl vs EleS, n = 4 per group) are bars with an SEM upper whisker only; no individual points are plotted, so no script was written (`no_points` in figures.yaml). The FACS histograms carry only the representative percentages already in the record (7.9/17.5 %, 3.2/13.6 %).
- No released data or table (main text or supplement) gives these group values; the supplementary files are figures, primer and antibody lists.

## Figures and data reader (F3C)
- Fig. 3C (page 5, raster): bar chart of mean + SEM (upper whisker only) of mRNA levels relative to Ctrl for TNNI3, α-Actinin and RYR2, Ctrl vs EleS (n = 4 per group). No individual points are plotted, so no script was written; recorded as `no_points`. The legend's n = 4 cannot be checked against counted points.
- No released data or table gives these values; the supplementary PDFs do not mention TNNI3, α-Actinin or RYR2 values (Supp Table 1 holds primers only).

## Figures and data reader (F5A)
- Fig. 5A (page 6, raster): bar chart of mean + SEM (upper whisker only) of mRNA levels relative to Ctrl for CALM1, CALM2 and CALM3, Ctrl vs EleS (n = 4 per group). No individual points are plotted, so no script was written; recorded as `no_points`. The legend's n = 4 cannot be checked against counted points.
- No released data or table gives these values; the paper has no data files, and the supplementary PDFs are figures, uncropped blots, primers and antibodies.

## Figures and data reader (F5B)
- Fig. 5B (page 6, raster): bar chart of mean + SEM (upper whisker only) of mRNA levels relative to Ctrl for EleS+DM, EleS+Ver, EleS+W7 and EleS+TMB, genes GATA4, TBX5, Cx43, TNNI3 and αMHC (n = 4 per group). No individual points are plotted, so no script was written; recorded as `no_points`. The legend's n = 4 cannot be checked against counted points.
- No released data or table gives these values; the paper has no data files, and the supplementary PDFs are figures, uncropped blots, primers and antibodies.
- The y-axis reads "Relative to Ctrl" while the reference bar is EleS+DM (= 1.0), and the legend's "*versus control group" does not say whether "control" means EleS+DM; the record's items compare each inhibitor with EleS+DM.

## Figures and data reader (F5C)
- Fig. 5C (page 6, raster): Western blot images only, one representative lane per condition (Ctrl/EleS × DM, Ver, W7, TMB) for GATA4, MEF2, HDAC1, cTnT, αMHC, CX43 and Apelin with a GAPDH loading control. No quantification (bars, points or densitometry) is plotted and no n is printed for this panel, so no script was written; recorded as `no_points`. Band intensities judged by eye are not results.
- No released data or table gives these values; Supp. Fig. S3 shows the uncropped blots of Figs. 2B, 5C, 5E and 5F only. The record's F5C items (direction of each protein's level) can rest only on the text's statements.

## Figures and data reader (F6AB)
- Fig. 6A (page 7, raster): representative M-mode echocardiograms only, one per group, with LVDd/LVDs arrows and no values; the F6A_LVDd/LVDs items can rest only on the Results text.
- Fig. 6B (page 7, same raster image): bar charts of mean + SEM (upper whisker only) of EF (%) and FS (%) for PBS, hiPSCCtrl and hiPSCEleS (n = 8 per group). No individual points are plotted, so no script was written; recorded as `no_points`. The legend's n = 8 cannot be checked against counted points.
- No released data or table gives these values; the text states directions only, and the supplementary PDFs are figures, uncropped blots, primers and antibodies.

## Figures and data reader (F6C)
- Fig. 6C (page 7, raster): representative Masson's trichrome sections plus a bar chart of mean + SEM (upper whisker only) of Fibrosis area % for PBS, hiPSCCtrl and hiPSCEleS (n = 5 per group). No individual points are plotted, so no script was written; recorded as `no_points`. The legend's n = 5 cannot be checked against counted points.
- No released data or table gives infarct size; the text states only that infarct expansion was attenuated, and the supplementary PDFs are figures, primers and antibodies.
- The record's measure "infarct size (fibrosis area)" matches the axis label "Fibrosis area %" and the legend's "percentage of infarct size".

## Figures and data reader (F6D)
- Fig. 6D (page 7, raster): representative hMito/Myl2/DAPI immunostaining for hiPSCCtrl and hiPSCEleS plus a bar chart of mean + SEM (upper whisker only) of "hMito+ CMs in infarcted area (%)" for Ctrl and EleS. No individual points are plotted, so no script was written; recorded as `no_points`. The n = 5 per group in the record's item comes from the legend's "(n = 5 per group)", which is printed for this panel; it cannot be checked against counted points.
- No released data or table gives hMito+ counts; Supp. Table S2 lists the human mitochondria antibody only.
- There is no PBS bar in the chart. The F6D_hMito_pbs item rests on the Results text only.
- The text says "fourfold"; by eye the bars are about 5 and 22 (~4.3x). That is not a result, and nothing was stored.

## Vocabulary agent

- **U1026** (printed twice, "ERK inhibitor U1026") is not in ChEBI; mapped to U0126 (CHEBI:90693), the MEK/ERK inhibitor, as a misprint. No synonym added for the misprint. A reader may want to label it a suspected error in the record.
- **TMB-8** is absent from ChEBI under its code and its chemical name: own term `treatment:tmb_8`. **W-7** found only by its chemical name (CHEBI:47738, upper-case ChEBI label).
- **hiPSC derivatives**: no CL class for an unpurified mixed differentiation product; own term `cell_types:mixed_ipsc_derivatives`. It sits close to `cell_types:differentiating_ipsc` (time-course sampling of directed differentiation); the F1A/F1B units (attached EBs, days 2–25) arguably fit that term better than the implanted cells of F6. One stated text is mapped once per paper, so both get the new term.
- **supplements**: "M199" (20 %) is a base medium mixed into low-glucose DMEM. Split request to `cm_medium` (cm_medium:medium_199). The rest maps to NEAA, L-glutamine and FBS.
- **cTnT-GCaMP**: the GCaMP version is not printed (only Addgene 46027), so this maps to the broader `transgene:calcium_indicator`. I did not record cTnT as a promoter qualifier: the paper does not say whether cTnT is the promoter.
- **heart tissue sections** → paraffin section (Methods: formalin-fixed, paraffin-embedded, 8 µm). The record has no thickness qualifier, and I did not add one.
- **time to onset of spontaneous beating**: the reference event is not stated, and the standing key for beating onset requires `measure.reference`, so it stays an assumption.
- **gene/protein names** are kept as printed (Nkx2-5, CX43, αMHC, α-Actinin, p-ERK). Cross-paper matching on `gene`/`protein` text will miss HGNC spellings (NKX2-5, GJA1, MYH6, ACTN2). The spec gives no rule for normalising them.
- **GATA4/CX43 mRNA expression**: the same wording is qPCR fold change (Figs. 2A, 5B) and RT-PCR gel (Fig. 5G), so `expressed_as` is left to the values. The other qPCR-only genes have `expressed_as: fold`. `normalised_to` is left out everywhere because the reference differs (control vs DMSO).
- **p-ERK protein level** is mapped to protein level (protein p-ERK), not the phospho/total ratio, because the paper does not say it divided by total ERK.
- **hMito-positive CMs in infarcted area**: new measure `measure:engrafted_cell_count` under engraftment, with a standing key.
- Possible record issue: the **pacing** value "EleS" (Supp. Fig. S2C) maps to electrical pacing. The same word in `maturation_strategy` is the culture regime. No flags raised.

## Formula agent

- **EF formula as printed.** Methods print "EF (%) = [LVDd3 - LVDs3/(LVDd)3] · 100". I wrote it as printed (`EF = dd**3 - ds**3/dd**3`; the "· 100" read as the percent convention), mapped to `ejection_fraction_cube`, and gave the bracketed cube-method form as an alternative. Code reports the printed form inconsistent with the library. To me this looks like a typesetting error (the record reader flagged it too); the FS formula on the next line has its brackets right.
- **Cube-method assumptions in infarcted hearts.** Neither assumption of `cube_lv_volume` is reported. Mice after MI have regional wall-motion abnormalities, which is the case the model's second assumption excludes. Code reports "not stated".
- **qPCR fold change.** The paper says "standardized to internal control (GAPDH) and expressed as fold changes … normalized by the gene expression levels in control cells". I wrote it as (t/g)/(t0/g0) (`ratio_of_products`), with 2^-ΔΔCt as an unstated alternative. How the relative levels come from Ct is cited to ref. 61 only. F5B is "relative to Ctrl", but Ctrl is not a group of unit F5B, so the reference group is outside the unit.
- **Percentages with no denominator.** For F1B, F2C, F2D, F3B, F6C and F6D I wrote p = a/b (`ratio_def`), with both inputs not stated. I could not tell whether a FACS gate percentage counts as a "derived" value or a direct read-out. F6C's reference area (LV area, LV circumference) is not stated. F6D's legend speaks of "cell numbers" while its axis is in %.
- **"fourfold higher" (F6D).** I took it as a ratio of 4, with "relative change of 4" as an alternative. The printed value "fourfold" may not parse as a number for the output check.
- **Nothing can be rebuilt.** There is no data.yaml and no readings.yaml (every bar figure is `no_points`, and no group means were read). LVDd/LVDs are not printed, and no LVDd/LVDs item covers the hiPSCEleS group. So every chain is cannot check, and only the symbolic checks against the library and the fraction bounds on the six printed FACS percentages run.
