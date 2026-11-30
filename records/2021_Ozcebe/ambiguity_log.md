## Record reader

- **Cell age as a field.** Young vs aged iCMs (35–55 vs 100–120 days of culture before seeding on ECM) is the paper's main factor. No field is "cell age"; I used `cm_day_at_formation` (day of differentiation when cells were put on the coated coverslips). In F1 (no replating), the culture length is `day_of_measurement` instead.
- **ECM age as a field.** The coating (fibronectin control, or solubilized decellularized heart ECM from 1–3, 6–9 or 22–24-month mice) is `replating_coating`, with the mouse age as qualifier `mouse age`. The code sees the ECM-age contrast only through that qualifier. `donor_age` holds the mouse age only for the native-tissue groups of F2.
- **Young-cell culture period printed three ways:** 35–55 days (Methods, Results 3.1), 35–60 days (Fig. 1 legend and figure) and "1-2-month-old" (Introduction). Methods' 35–55 is used for the ECM units, the legend's 35–60 for F1, and that value carries a suspected error.
- **Fig. 3F "Control" = fibronectin.** The heat map labels its control columns only "Control". Methods says fibronectin "was used as the control coating protein", so the control columns are the fibronectin groups (Y_FN, A_FN). This is not stated for Fig. 3F itself.
- **P from figure labels.** All pairwise P are raster figure text (p=0.030 etc.), so they are anchored `kind: unit`. The bracket endpoints were read from 300-dpi renders. Each label's asterisks go under `p_values` with the legend threshold. Several disagree with the label: `***` over p=0.001 (Fig. 4B, 4G); `****` over "p<0.001" (Fig. 4C, 4I). Text P are added to the same items: lipofuscin text "p < 0.01" against figure p=0.01; sarcomere "regardless … p < 0.01" against p=0.041 (young cells, young vs aged ECM) and p=0.012 (aged cells, adult vs aged ECM).
- **Fig. 4C (young cells):** one bracket joins young + adult ECM against aged ECM (****, p<0.001). I recorded it as `compares: {condition: [Y_aged], reference: [Y_young, Y_adult]}` with `test_of: main effect`. It is a pooled comparison, not a factorial main effect, and the schema has no form for it.
- **Text P attached to figure pairs.** "young ECM promoted aged cell proliferation … ~14% (p < 0.05)" names no reference ECM. I attached it to the only significant pair printed (young vs aged ECM, p=0.045); young vs adult ECM is p=0.055.
- **Cell-age comparisons** ("dropped with cell aging", "young cells performed significantly better", "Cyt C release (p < 0.01) … higher in the aged cells") are written as main effects: all aged-cell groups against all young-cell groups. The paper prints no two-way ANOVA results (Methods mentions a two-way ANOVA for interaction), so the test is "not stated". Where the text says only "significantly", P is the Methods threshold.
- **Correlations** (r = 0.90, 0.93; Supplementary Fig. 3) are omnibus items over the three ECM-age groups. r = 0.85 ("accumulation rate … chronological aging") names neither groups nor what "rate" is. It is recorded as a cell-age contrast with a note.
- **Ranges over groups** ("Young cells beat at 0.43–0.80 Hz", sarcomere 1.47–1.83 / 1.76–2.59 μm) carry `over` the three ECM groups and leave out fibronectin; aged cells on fibronectin did not beat. The 2.59 μm upper end conflicts with the 2.60 ± 0.30 μm printed in the same section, so it carries a suspected error.
- **Spread** of text "mean ± x" values is SD per Methods and legends ("Data were presented as the mean ± standard deviation"), so `spread_source: methods`.
- **n:** legends print "n ≥ 3"; Methods prints "Sample size (n) ≥ 4 for individual experiments". The legend value is recorded on items. The conflict is logged here, not flagged per item. Fig. 5E (aged cells, young ECM) visibly has 3 points.
- **APD50/APD90 and "action-potential curves"** are measured from Fluo-4 calcium fluorescence. They carry a suspected error (naming) but keep the paper's measure names.
- **I/RI (Fig. 5):** `treatment: ischemia/reperfusion injury` (3 h / 12 h as qualifiers), `incubator_atmosphere` 1% oxygen (reperfusion 21% as qualifier) and `disease_model: myocardial infarction` ("MI-mimicking"). The glucose-free RPMI and B27 minus antioxidants used during I/RI are `other_conditions`, because the default `cm_medium`/`supplements` describe routine culture. `day_of_measurement` for F5 is not stated: the paper never says when I/RI was applied relative to the 21 days on ECM.
- **day_of_measurement "21 days"** for F3/F4/S2/S3 comes from "maintained in CM(+) media for 21 days", backed by the Discussion's "after a 3-week incubation". It counts from seeding on ECM, not from differentiation day 0 (see note).
- **Seeding medium.** The DMEM + 5% FBS used at seeding is an `other_condition` on each ECM unit.
- **Ki67 / Sudan Black / SA β-gal preparation** is cited only ("as previously described [100, 101]"), so `preparation` is by reference. The contractile analysis is "as previously described [37]", so the beating measures' `definition` is by reference to [37]. The method summary given is still recorded.
- **Qualitative statements** about images and heat maps (Fig. 1, Fig. 2B–E, Fig. 3F, Fig. 5F) are items with `stated_direction` and no values. Where the text names no reference group, I used the one implied by the preceding sentence and noted it (TRAILR1/2 on aged ECM vs young ECM). Heat-map trends along ECM age are omnibus items with direction up.
- **F2 native vs decellularized:** native and decellularized mouse hearts are `kind: native tissue` groups with species, donor_age and preparation. Strain and sex (C57BL/6J, female) are `other_conditions`.
- **Benchmarks.** Fetal (1.6 μm) and adult (2.2 μm) human sarcomere lengths are other-study groups. They cite one combined citation "[65–68]": the paper does not say which reference gives which value.
- **Left out (model output):** Supplementary Fig. 1 (linear fit of mouse age to human age, R²=0.9679 / "R=0.97", from refs 38, 40, 42). It is a model mapping, not a measurement; its citations are kept as borrows_data.
- **Not recorded as items:** the 24 individual proteins of the Fig. 3F heat map and the ~35 of the Fig. 5F heat map, beyond those the text names. They are plotted only and have no stated values; one array-level item each covers them.
- **Cross-references:** the Discussion cites "Figs. 1C" (Fig. 1 has no panel C). Results 3.9 compares to "normal cell culture conditions (Fig. 5A)", but Fig. 5A shows no non-I/RI condition.
- `mmc2.xml` is a data-availability record ("Data will be made available on request") and is listed as not_used.

## Figures and data reader

**Unit F3 (Fig. 3C–E), script `figures/F3CDE.py`, raster.** No released data: `mmc2.xml` holds none and the supplement has no table of these values. Fig. 3 is one embedded raster image with no text layer. The script finds the axis lines and tick stubs in the pixels. Tick values are the printed labels, listed in the script. Markers are filled discs, picked out by a morphological opening (disc 7 px at 300 dpi) that removes lines, brackets, text and asterisks.

- **Points read (groups where every marker stands alone):**
  - 3C young iCM: Young ECM 9, Adult ECM 10.
  - 3C aged iCM: Young ECM 6, Adult ECM 5.
  - 3D aged iCM: Aged ECM 4.
  - 3E young iCM: Aged ECM 6.
  - 3E aged iCM: Fibronectin 7, Aged ECM 7.
  - Every count is at least the printed "n ≥ 3". No exact n is printed.
- **Bar only (countable false):** markers touch or overlap so that they merge into one component (area > 1.35 × one disc). This covers:
  - 3C young iCM: Fibronectin and Aged ECM.
  - 3C aged iCM: Fibronectin.
  - 3D: every young iCM group; aged iCM Fibronectin, Young ECM and Adult ECM.
  - 3E: young iCM Fibronectin, Young ECM and Adult ECM; aged iCM Young ECM and Adult ECM.
- **Nothing readable:** 3C aged iCM/Aged ECM, 3D young iCM/Young ECM and Adult ECM, 3D aged iCM/Adult ECM. The points overlap near the mean, and the mean line and caps are hidden under them. Their labels are in figures.yaml but return nothing. Some other bars lack their error cap for the same reason.
- **Judgement:** two discs that only touch at a narrow neck, and that the opening separates into components of single-disc size, are counted as standing alone. Examples: 3C young iCM/Young ECM near 8.5–9; 3C aged iCM/Young ECM at 9.0 and 8.0. A stricter reading of "stands alone" would drop those groups to bar only.
- **Grey marker:** in 3C young iCM/Young ECM one marker is grey, not black (≈21.5, just under the upper cap). It is counted. With it, the mean of the points (14.66) matches the drawn mean (14.65).
- **Mismatch:** in 3C young iCM/Adult ECM, the 10 points average 10.5 (SD ≈ 3.9). The drawn bar shows mean 12.0 and upper end 18.5 (SD ≈ 6.5). Every visible marker is read (checked on an overlay). The bar does not summarise the plotted points. In the other countable groups, the mean of the points is within 0.15 of the drawn mean.
- **Groups and items:** one figure label per (item, group) of the pairwise Tukey items in 3C–E. The same points feed every item that compares that group. Fibronectin groups are in no pairwise item: 3E aged iCM/Fibronectin points were read but are not linked.
- **Not read:** Fig. 3F is a heat map of a protein array with no individual points (item F3F_array). Figure jobs read points only.

## Figures and data reader (F4AD)

- **Released data:** none. mmc2.xml is in `source.not_used` (data on request), so Fig. 4 values come only from the figure.
- **Panels read:** Fig. 4B young iCM, 4B aged iCM, 4C aged iCM (script `figures/F4AD.py`, raster, one embedded 300 dpi image, no text layer). Tick values are the printed labels, listed in the script.
- **Points read (n printed: n ≥ 3):** 4B young/Aged ECM 4 points (mean 0.435; drawn mean 0.440, drawn SD ≈ 0.032; text range low end 0.43); 4B young/Adult ECM 4 points (mean 0.806; drawn mean 0.800); 4B aged/Aged ECM 3 points (no drawn bar found: the discs cover the mean line); 4C aged/Young ECM 3 points (no bar found).
- **Bar only (countable false):** 4C aged/Aged ECM. Two of its three discs touch: mean 23.17, upper end of the error bar 28.0.
- **Nothing readable:** 4B young/Young ECM and 4B aged/Adult ECM. Their discs touch (the opened components are larger than one disc), and the mean lines are hidden under the discs. Labels F4B_Y_aged_young/Y_young and F4B_A_aged_adult/A_adult return nothing.
- **Mismatch:** the text gives young iCM on adult ECM 0.80 ± 0.15 Hz (SD). The 4 plotted points give SD 0.178, and the drawn error bar gives mean 0.800 with upper end 0.992 (SD ≈ 0.19). The figure agrees with itself but not with the printed SD 0.15, so the audit's "which spread" check reports inconsistent. Every marker in the column was read; none is hidden.
- **Extra label:** F4B_Y_aged_adult/Y_adult is read although figures-needed did not list it (the text gives its mean and SD). This lets the pairwise item be checked from points of both groups.
- **Judgement:** discs whose centres are at least 1.1 disc diameters apart (about 12.5 px apart, 9–10 px wide) and that open into single-disc components count as standing alone. Examples: 4B young/Aged ECM and 4C aged/Young ECM, where the mean line and caps join them in the raw mask.
- **Not read:** Fig. 4A shows velocity heat maps of single samples (no points). Fig. 4C young iCM and Fig. 4D hold no listed group: their items are a combined-reference comparison and omnibus tests.

## Figures and data reader (F4EH)

- **Released data:** none (mmc2.xml is in `source.not_used`). Fig. 4F–H values come only from the figure.
- **Panels read:** Fig. 4F (time-to-peak), 4G (APD50) and 4H (APD90), young iCM only. Script `figures/F4EH.py`, raster, the same embedded 300 dpi image as F4AD, no text layer. Tick values are the printed labels, listed in the script. The algorithm is copied from `F4AD.py`, with new axis positions and links.
- **Points read (n printed: n ≥ 3), 4 per group:** 4F Adult ECM (mean of points 506.6) and Aged ECM (718.6); 4G Adult ECM (608.8) and Aged ECM (844.2); 4H Young ECM (1455) and Adult ECM (1606; drawn mean 1632, upper end 1864). Most drawn bars are not found: the discs are large next to the bars and cover the ends of the mean lines and caps.
- **Bar only (countable false):** 4F Young ECM: three of its four discs merge (drawn mean 866.6, upper end 979.9). 4H Aged ECM: two discs merge (drawn mean 2156, upper end 2517).
- **Nothing readable:** 4G Young ECM. Three of its four discs merge, and the mean line and caps are hidden under them. Label F4G_aged_young/Y_young returns nothing.
- **Small mismatch:** in 4H Adult ECM the mean of the points (1606) is 26 ms (≈1.5 px) below the drawn mean (1632). This is within reading error and is not marked suspect.
- **Not read:** Fig. 4E shows calcium curves of single samples, with no individual values (item F4E_profile lists no groups). The Fibronectin columns are in no pairwise item, so they are read but not linked.
- **Audit:** the Tukey points-to-P check cannot run in any of these panels, because each panel has one group without points (4F Young, 4G Young, 4H Aged) and Fibronectin is not linked. The audit note also lists Y_adult and Y_aged as "groups without points", although their points are stored. Possibly this is how the audit builds the family across items; worth checking.

## Figures and data reader (unit F4I)

- **Read:** Fig. 4I (post-ISO beat fold increase, young iCM), script `figures/F4I.py`. It is a raster with no text layer and uses the F4EH crop and its `_subplot` routine. The y axis has no printed unit (a ratio), so it is recorded as "fold".
- **Points:** Fibronectin, 4 points (1.449, 1.398, 1.314, 1.207). This fits the legend's n ≥ 3. Its mean line and caps are hidden under the discs, so no bar is given.
- **Bar only (countable false):** Young ECM has two discs touching vertically at the centre (drawn mean 2.788, upper end 3.029). Adult ECM has the same (drawn mean 1.903, upper end 2.082).
- **Nothing readable:** Aged ECM. All four discs merge into one blob, and the mean line and caps are hidden. Labels F4I_aged_young/Y_aged, F4I_aged_adult/Y_aged and F4I_text/Y_aged return nothing.
- **Printed vs drawn:** Results 3.8 gives "almost 3" for young ECM against a drawn mean of 2.788, and "2" for adult ECM against 1.903. Both are consistent.
- **Data:** no released data (mmc2.xml is "available on request"), so there are no data.yaml rows.
- **Fig. 4E:** calcium curves of single samples. They give no values for the F4I groups and are not read.

## Figures and data reader (unit F5)

- **Read:** Fig. 5B–E (survival %, ROS RFU, Cyt C RFU, clvCas3+ %), script `figures/F5BE.py`. It is a raster with no text layer, native 300 dpi, and uses the same disc/bar routine as F4EH. The subplots read are B young, C young, C aged, D aged and E aged, the ones that hold listed groups. I added F5B_Y_adult_young/Y_adult (bar only) beside the listed Y_young.
- **Points (all fit n ≥ 3):** B Y_aged 12; C A_adult 9, A_aged 5; D A_FN 9, A_young 6, A_adult 7; E A_young 3, A_aged 6.
- **Bar only (touching discs, countable false):** B Y_young, Y_adult; C Y_aged, A_young; E A_FN.
- **Nothing readable:** C Y_adult (touching discs; mean line not found) and D A_aged (9 discs by eye, two merged; the mean line's left half is hidden under discs). Labels F5C_Y_aged_adult/Y_adult and F5D_A_aged_adult/A_aged return nothing.
- **Point mean vs drawn mean:** within 0.5% for C and E, and 1% for D A_adult. D A_FN (19129 vs 18727) and D A_young (11033 vs 11437) differ by about 2–3 px. A marker hidden under the bar is possible. The readings are not adjusted or marked suspect.
- **Printed values:** B Y_adult is printed as 66.56 ± 7.85; the drawn mean is 65.84. That is consistent.
- **Not read:** Fig. 5F is a heat map with one value per group and no individual points, so the F5F_* groups (array, A_young) stay unread and will keep appearing in figures-needed. Fig. 5A is micrographs. There is no released data (mmc2.xml), so there are no data.yaml rows.
- **Audit:** the Tukey points-to-P check needs points for every group in a subplot. No subplot has that, because FN and the touching-disc groups are missing.

## Vocabulary agent

- **APD50 / APD90** are computed from Fluo-4 calcium intensity traces (Methods 2.7, "50% decay", "90% decay durations"). Mapped to `measure:calcium_transient_duration` with `level` APD50 / APD90, not to action potential duration. No synonym added, so "APD50" never matches a calcium measure by code. The reader's suspected error on the naming is right.
- **time-to-peak** is the calcium transient time to peak ("Rate of Ca2+ release (time to peak Ca2+ transient amplitude)"). Mapped to `calcium_transient_rise_time` with no synonym, because the bare wording also names contraction time to peak.
- **maximum displacement (of a pixel in a frame)**: Fig. 4C prints no unit (block matching on 16×16 px regions; could be px or μm), so it goes to the parent `contraction_motion_amplitude` with a `metric` qualifier, not to `contraction_displacement` (length).
- **preparation "native"** (F2 native mouse hearts) mapped to `excised_tissue_sample`, the counterpart of `decellularized_tissue` in that term's scope. No synonym, because "native" alone is too broad. Arguably "native vs decellularized" is the tissue's state, not how it was prepared for the measure, and the native hearts were measured by sections (H&E, trichrome) and by mass spectrometry, so one preparation term fits neither well.
- **New terms:** `replating_coating:decellularized_heart_ecm` (qualifiers `mouse age`, `concentration`, as the reader wrote them); `treatment:simulated_ischemia_reperfusion` (own term under `simulated_ischemia`; ChEBI has no entry; qualifiers `ischemia`, `reperfusion`); `measure:lipofuscin_area_fraction` (under `lipofuscin_granules`; Fig. 3D in %); and `measure:cytochrome_c_release`. The paper does not say whether Fig. 5D is a share of cells or an intensity, so its value key requires `method`.
- **Disease model + treatment double-up:** F5 has `disease_model: myocardial infarction` ("MI-mimicking") and `treatment: ischemia/reperfusion injury`. The disease model is an in-vitro mimic, not a disease of the cells. Comparisons keyed on `disease_model` will treat these healthy-line cells as an MI model. The reader may want `disease_model: not stated` here (not changed; no flag, as the fields don't contradict).
- **Protein lists** ("PON2, HSP27 and catalase expression", ECM protein shares in Fig. 2B) are mapped as one measure with the list as the `protein`/`component` qualifier. They are not flagged *several measures*, so they compare only with an identical list. **Array heat maps** (stress and apoptosis arrays) go to `protein_class_abundance` with the class as qualifier. "relative cytokine content" (three items, different cytokines each) goes to `protein_level` without a protein qualifier.
- **"lipofuscin accumulation"** covers both F1 (qualitative) and S3 (quantified as area). Mapped once to `lipofuscin_granules` (the broader term) and given that synonym. "lipofuscin accumulation rate" is undefined in the paper, so it is mapped to the same broader term.
- **SA β-gal activity** goes to `marker_positive_cells` (marker *senescence-associated β-galactosidase*), following the `lipofuscin_granules` scope note, though the paper reports presence, not a fraction.
- **Flags (several measures, back to the reader):** "cell size and shape", "collagen abundance and unit fiber thickness", "beating velocity magnitude and distribution", "cytochrome c release and clvCas3 activity", "I/RI response" (the whole I/RI readout set) and "Ki67 expression and mitosis".

## Formula agent

- **Few checkable chains.** Ki67 %, survival %, the post-ISO fold, the F1 velocity fold and the F2B ECM fold all have per-sample inputs (cell counts, beat rates, abundances) that are never printed or plotted, so these derivations are *cannot check* by construction. Only the ROS fold (F5C aged/young from the F5BE bar readings) rebuilds: 3.90 [3.65, 4.20] against a printed "4", consistent.
- **"4-folds more ROS"** is read as a ratio (aged/young = 4), with "more" as a relative increase (ratio 5) as a labelled alternative. The readings favour the ratio reading. `aggregation: of means` was set because the groups are unpaired, so no per-sample ratio exists. The paper does not state this.
- **Survival** ("live cell number (subtracting dead cell number from total) to total") maps to `complement_of_ratio` (s = 1 − D/T). That entry also declares unused variables `f` and `t`, which looks odd but passes.
- **Ki67 "presenting cell ratio"** names no denominator. I wrote it as Ki67+ / total cells (N). "Percentage of the Ki67 presenting cells" implies all cells, but the paper does not say whether N means nuclei or cTnT+ cells.
- **The post-ISO fold's pre-ISO rate** comes from calcium imaging, not from the video-based F4B beating frequency, so it is not linked to F4B. The F4I figure means (readings) are the fold itself, not inputs to it. So "almost 3" and "2" are only checked against them as the same quantity, not along a derivation.
- **Not written:** (1) The paper prints a Pearson r formula (Methods 2.12), and r = 0.85 / 0.90 / 0.93 are recorded as stats, not values. With no output value and no x/y data, there is no derivation to attach. A `pearson_r` definition could be added to the shared statistical entries by the build. (2) Lipofuscin area % (F3D) and clvCas3+ % (F5E) are ratios too, but no value is printed (readings only). Their derivations would have no output, so they are left out. Fig. 3D's anchor names no denominator ("calculated as the covered area"). (3) Beating frequency, displacement, TTP and APD50/90 are treated as measured, not derived. Beating velocity is recorded as `no_formula` (method by citation [37]).
- **Bounds:** `fraction_bounds` is applied to every printed % value of Ki67 and survival, including "<5". Code read "<5" and passed it, but I am unsure how it treats an inequality as a printed value.
