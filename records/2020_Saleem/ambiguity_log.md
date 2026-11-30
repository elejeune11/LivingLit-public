# 2020_Saleem — ambiguity log

## Record reader

- **Table 1 is seven units, not one.** The spec says every table is a unit, but Table 1 holds seven
  platform-cell experiments (CO:Rabbit, TTM:Pluricyte, CO:Pluricyte, CO:iCell2, CO:R-PAT, EHT:R-PAT,
  EHT:ERC18) whose context differs in almost every field. I split it the way a mixed figure is split
  (`T1_CORb`, `T1_TTMPC`, `T1_COPC`, `T1_COiC`, `T1_CORP`, `T1_EHTRP`, `T1_EHTER`), one group per drug.
  The group counts (10, 10, 10, 10, 27, 27, 27) match Table 2's denominators, which is some check on it.
- **Table 1's numbers could not be anchored to the cells they sit in.** Both extractors render the
  table's `+` as `þ` and its `−` as `\x05`, so no quote holding a signed value can be found. Each item is
  therefore anchored to the table's footnote sentence, which states what the numbers are
  ("mean maximum measurable percentage change relative to baseline"), and the value's own concentration
  goes in `x`. The alternative, `kind: unit` anchors, seemed worse: the numbers are not inside an image.
- **"(5/5)Q" cells.** 28 cells of Table 1 print things like `(5/5)Q`, `(4/5)Q`, `(10/10)Q` instead of a
  percentage. Q is defined nowhere in the table, its footnote, the legend or the text (quiescence is a
  guess). Those items carry no value and a `suspected_error`.
- **Four unsigned values.** Levosimendan CO:R-PAT RT `22`, Ivabradine EHT:ERC18 CT `14`, Zimelidine
  EHT:R-PAT CA `18` and Pravastatin EHT:R-PAT RT `13` are printed without the `+`/`−` every other value
  in those columns carries. Recorded as printed, each with a `suspected_error`; neither extractor shows a
  sign glyph, so this is not an extraction artefact.
- **Figure stars are the only printed test results, and they are raster.** Figures 4 and 5 and
  Supplementary Figures 3, 4A, 6 and 7 print significance only as asterisks over a panel. I read the star
  positions from page renders at 300–400 dpi and recorded one pair item per star, with the P threshold
  taken from the legend sentence (which is in the text) and `where` naming the panel and dose. Star
  positions read by eye are the weakest part of this record; the two faint marks over dobutamine's
  relaxation time in Figure 5 (0.5 and 1.5 Hz) carry a note because they may be plotted points.
- **Unstarred levels are not items.** The same panels plot many drug levels with no printed test result
  and no "n.s." mark. I recorded no item for those: they are points for the figures reader, not printed
  tests.
- **Figure 2's heat maps are left out.** Figure 2A and 2B print roughly 675 percentage changes inside an
  image (no extractable text). I transcribed none of them. `c_abs_ftpc` (the abstract's claim that EHT
  responses align most closely with the FTPC) therefore rests on nothing in this record and is judged
  *does not follow* on presence. An image-table figure job could read them.
- **Figure 3 has no numbers.** The "most informative parameter" bar chart prints percentages only as bar
  lengths, so the claims about CA being most informative for NIs rest on Table 1 amplitudes instead, and
  are judged *overstated* on presence.
- **Figure 1's stars were not read.** Seven platform-cell series overlap in each panel in four or five
  similar colours; I could not assign stars to series with confidence, so Figure 1 is not a unit.
  Supplementary Figure 4B (voltage, five overlapping colours) is left out for the same reason.
- **Supplementary Figure 6 has no vehicle group** although its legend says "Dunnett's stats vs vehicle
  control". The 0.5 Hz level is plotted at zero change with no spread, so I recorded every pair against
  it and flagged the legend once on the unit's first item (not on all 14, to avoid repeating one cause).
- **Ivabradine in Figure 5 could not go in `treatment`.** Every Figure 5 group is pre-treated with 300 nM
  ivabradine *and* given a test drug, but no single sentence of the paper holds both the pre-treatment and
  each drug's name, so a set value "ivabradine + <drug>" would have no quote that holds all its words.
  The group's `treatment` holds the test drug and the ivabradine pre-treatment is an `other_condition`
  on the unit. A `context_anchors` entry that may take two quotes would fix this.
- **Concentrations and pacing frequencies that exist only on an axis** are anchored with `kind: unit`
  quotes transcribing the axis text, because `context_anchors` entries are checked for the value's words
  and figure axes are not extractable.
- **`preparation` left *not stated* for the hiPSC units.** The cells are plainly measured alive and
  intact, but the paper never words it, and `platform` already carries "2D monolayers" / "3D engineered
  heart tissues". Only the rabbit groups state a preparation ("isolated adult rabbit cardiomyocytes").
- **Supplementary Table 1 is background, not evidence.** Its expected effects, EC50s and free therapeutic
  plasma concentrations are values from the literature, with their own citations, for drugs this paper
  tested. They are not measurements of this paper's cells, so I recorded none of them; Table 1's FTPC and
  test-range columns are left out for the same reason.
- **Table 1's "Known Effect" and "Blinded Assignment" columns are left out.** They are categories (PI, NI,
  NE), not quantities; their agreement is exactly what Table 2 counts, which is recorded.
- **`number_of_lines` is *not stated*.** Each unit uses one line and the paper names four, but no sentence
  states a count per experiment, so I did not compute one.
- **Two panel references point at panels that do not exist** (Figure 5's legend cites "Figure 4A" and
  Figure 4's legend cites "(A, web tool)"; Figure 4 has no panels). Both are in `cross_references`.
- **The discussion's doxorubicin cell-death concentration disagrees with its own figure**: the text puts
  cell death at 10 µM after 24 h, Supplementary Figure 7A marks it (D 8/8) at 100 µM with the trend
  running to 30 µM. Recorded as a `suspected_error` on the two trend items; nothing corrected.
- **The web tool is listed under `source.missing`.** The paper names it as the source of all contractility,
  voltage and Ca2+ data; it is not a file in the folder, and most of the study's data exist only there.

## Figures and data reader

**Unit F4 (Figure 4, page 15)**, script `figures/F4_scatter.py`, entry `F4_scatter` (raster).
- No released data: the paper's data are in the web tool (`source.missing`); the supplementary .docx tables
  (Supp. Tables 1–3: compound list, SOPs, cell characterisation) hold no Figure 4 values.
- The figure is one JPEG (about 175 dpi native) of 16 scatter panels. Each panel's y axis is calibrated from
  its own raster tick marks matched to the printed labels 200, 100, 0, −100 (misfit ≤ 0.36 px). The x tick
  marks give the group centres in printed order.
- Points are returned only where every blob in the group is the size of one dot. Of the 42 item-group
  links (21 items, each with its vehicle), only 2 groups are countable: Epinephrine CT 1 µM (6 points) and
  Dobutamine RT 10 µM (6 points). All other groups, including every vehicle group, have touching dots, so
  only their red line is returned (as `mean`). The vehicle readings are repeated under each item that uses
  them.
- The legend does not say whether the red line is the mean or the median. Where points were readable, the red
  line agrees with the mean of the points (Epi CT 1 µM: −39.6 from the points, −39.3 for the line; Dob RT 10 µM:
  −38.9 and −39.2) and not with the median (−42.9 and −39.0). So it is read as the mean. This is a judgement.
- **Counted points vs printed n:** both countable groups show 6 dots, but the record prints "5 wells/compound".
  Vehicle groups show about 7–8 dots. The printed n may not apply per concentration. Left for the record reader.
- Blob-size test: two dots overlapping so heavily that their union stays under 1.45× one dot's area and 1.35×
  its diameter would pass as one dot. I saw none in the two countable groups.

## Figures and data reader (F5)

- Panel read: Figure 5 (page 16), one raster image (~175 dpi) of 18 scatter panels, CA/CT/RT x 6 PIs at 0.5-2.0 Hz; script `figures/F5_scatter.py`, 53 readings (one per drug group of the 53 F5 items). The force-peak traces to the right are not read (no item rests on them).
- No released data or table gives these values (the supplementary .docx has no Figure 5 values; the paper's data are only in the web tool).
- Baseline groups (f5_bl_0p5 ... f5_bl_2p0) are not plotted: the axis is "percentage changes relative to baseline at respective frequency", so baseline is the zero line by construction. No reading exists for them; every F5 item compares a drug group with a baseline group that has no values.
- Counted points vs printed n (6 EHTs/compound): no group shows 6 separate dots (at most 5 separate blobs; others lie under the coloured line or touch), so every group is `countable: false` and returns only its coloured line as the mean. No individual points are stored.
- The coloured line is read as the mean; the legend does not say mean or median.
- Uncertainty widened by half a source pixel because the image (~175 dpi) is interpolated when rendered at 300 dpi.

## Figures and data reader (S3)

- Panel read: Supplementary Figure 3, a raster image embedded in the supplement .docx (`word/media/image3.tif`, 1945 x 1207 px, 150 ppi, transparent background). It has 18 scatter panels (CA/CT/RT x digoxin TTM, digoxin CellOPTIQ, isoprenaline EHT, nifedipine TTM/CellOPTIQ/EHT). Script `figures/S3_scatter.py`, 83 readings. The 8 panels the 8 S3 items rest on are read. The average-trace row is not read.
- Shared parts could not do this: PyMuPDF opens the .docx (45 laid-out pages) but does not place its images, so `fig.render()` shows no figure. The script reads the image from the .docx package (`fig.pdf`), so the entry's page (23, the legend's page in PyMuPDF's layout) and crop are nominal. `page_x`/`page_y` are image positions in points (px x 72/150), not page positions.
- Calibration: each panel's 2-px raster y ticks are matched to its column's printed labels (misfit at most 0.4 px). The dotted zero line falls on the calibrated 0 to within 0.5 px in every panel.
- Uncertainty is 0.6 native px (about 0.29 pt at 150 ppi; coarser than 0.6 px at 300 dpi) plus misfit. Values are rounded to 1e-6 to keep float noise out of the stored readings.
- Countable groups and dot counts: ttm_dig RT 3 + 3; co_dig CA 10 + 10; eht_iso RT vehicle 8; co_nif CA nifedipine 15; eht_nif CA 6 + 6; eht_nif RT nifedipine 6. Means of the counted points agree with the red lines to within 0.4 %.
- Groups with touching dots return the red line only (countable false), per the raster rule: eht_iso CT (both groups), eht_iso RT isoprenaline, co_nif CA vehicle, co_nif RT (both groups), eht_nif RT vehicle. Five items lack points for at least one group (S3_eht_iso_cot, S3_eht_iso_ret, S3_co_nif_coa, S3_co_nif_ret, S3_eht_nif_ret), so the audit reports them as `cannot check`.
- Printed n: the legend gives none for this training set. Supplementary Table 2's protocol replicates (TTM 5 wells/compound, CellOPTIQ 5 wells/compound, EHT 6 EHTs/compound) do not match the counted dots for TTM (3), CellOPTIQ (10, 15) or isoprenaline EHT vehicle (8). Only the nifedipine EHT groups match (6). The table probably describes the blinded study, not the training set; this is not checked.
- The y-axis title reads "% change from baseline", but the legend says the percentage change is relative to the vehicle control. `unit_of_value` keeps the axis title. Vehicle groups sit at 0 by construction (their lines read -0.5 to 2.2).
- The red line is read as the mean; the legend does not say mean or median.
- No released data: the supplement's tables hold no S3 values, and the paper's data are only in the web tool.

## Figures and data reader (S4A_EHT)

- Panel read: Supplementary Figure 4A, a raster image embedded in the supplement .docx (`word/media/image4.png`, 1097 x 1246 px, 150 ppi, transparent background). Script `figures/S4A_EHT.py`, 20 readings. Only the six blue EHT (ERC) panels are read (calcium amplitude, time to peak and decay time, for epinephrine and verapamil). The orange TTM panels below them belong to unit S4A_TTM. As for S3, PyMuPDF does not lay out .docx images, so page 27 (the legend's page in PyMuPDF's layout) and the crop are nominal. `page_x`/`page_y` are image positions in points.
- Calibration: each panel's raster y ticks are matched to its printed labels (misfit at most 0.42 px). Group centres are the six x ticks under each measure's shared (TTM) x axis. Uncertainty is 0.6 native px plus misfit. Line vertices also add the fit residual and half the difference between the left and right segments.
- Dots are 4 x 4 px and often touch. Only verapamil 0.01 uM amplitude has every dot standing alone: 4 points (-19.7, -37.3, -41.3, -48.8). Their mean is -36.8 and the line reads -36.3. Every other listed group has a merged blob, so it returns its line vertex only (countable false). The vehicle dots overlap in every panel, so all 8 S4A_EHT items still lack points for at least one group.
- A 4 x 5 px blob is treated as merged, since it may be two nearly coincident dots. This rule is strict and changes no output here.
- The line is read as the mean; the legend does not say mean or median. Where the dots can be summed it agrees with a mean, not a median: epinephrine 0.01 uM time to peak has 6 dots averaging -17.4, and the line reads -17.3.
- Printed n: the legend gives none. Counted or inferred dots per EHT group are 4-7; not checked against a printed n.
- An asterisk touches the top dot at epinephrine 1 uM amplitude, enlarging that blob. That group is not countable anyway.
- No released data: the supplement's tables hold no S4A values.

## Figures and data reader (S4A_TTM)

- Panel read: the orange TTM (Pluricyte) panels of Supplementary Figure 4A, the same raster image as S4A_EHT (`word/media/image4.png`, 150 ppi). Script `figures/S4A_TTM.py`, 27 readings. The panels read are calcium amplitude (verapamil) and calcium time to peak (epinephrine, verapamil). Page 27 and the crop are nominal, as for S4A_EHT.
- Calibration: the raster y ticks of each TTM panel are matched to the printed labels (misfit 0.0-0.2 px). Group centres are the six x ticks under each TTM axis. The orange mask excludes the pink FTPC dashed line, where green equals blue.
- Asterisks: the orange significance asterisks leave dot-sized cores after the opening. One sits exactly on the epinephrine 0.3 uM tick. They are dropped by a solid-core test (at least 6 pixels with green - blue >= 75; asterisk cores have 2-3, dots 10 or more). This removed all 21 asterisk cores and no dots. The threshold was chosen after looking at these pixels; it is a judgement.
- Countable groups: epinephrine 0.1 uM time to peak has 5 points (-7.3, -18.4, -30.5, -38.1, -41.3; mean -27.1, line -26.8). Its two lowest dots touch in the raw mask but separate after the opening at single-dot size (5.5 px apart), so they are counted. Verapamil 1 uM (amplitude and time to peak) shows one dot at the line's end. It is stored as a point and marked suspect: with Dunnett ****p < .0001 vs vehicle, it may be several coincident dots. Every other listed group, including all vehicles, has merged dots and returns its line vertex only.
- The line is read as the mean; the legend does not say mean or median. Where the dots can be summed (epinephrine 0.1 uM) it agrees with the mean.
- Printed n: the legend gives none. No released data hold S4A values.

## Figures and data reader (S6)
- Panel read: Supplementary Figure 6 (supplement .docx, word/media/image7.png, raster), `figures/S6_scatter.py`: CA, CT and RT panels, 14 items, 28 item groups, 40 readings. No released data hold these values (the supplement has no data table for S6; the web tool is missing).
- Only the CA panel prints y tick labels (250 to -50). CT and RT have seven unlabelled ticks at nearly the same rows; they are read with the CA labels. The 0.5 Hz baseline lies on the sixth tick (0) in every panel, which pins zero, but the 50%-per-tick step for CT and RT is an assumption (shared axis, labels printed once). If the step differs, CT/RT magnitudes scale but signs do not change.
- Red line per group read as the mean (legend silent). Support: the 1.75 and 2 Hz CA dots average within 0.5 of their lines, and the 1.5 Hz CA line (146.4) matches the text's "147% increase".
- Points (countable) only for CA 1.75 Hz (6) and CA 2 Hz (6). Line only for: every 0.5 Hz group (dots hidden under the line at 0), CA 1 Hz (two dots cut by the line), CA 1.25 Hz (two touching dots), all CT groups and RT 1.75/2.5 Hz (dots cut by or hidden under the lines).
- CA 1.5 Hz: 5 visible dots average 130.0 against a line at 146.4, so at least one point is off scale (>250%) or coincides with another dot; returned as line only. The legend gives no n; other CA groups show 6 dots.
- Record note: the legend's "vs vehicle control" has no vehicle group (already flagged by the record reader); the 0.5 Hz reference has no spread, so pair checks against it rest on its line at 0.

## Figures and data reader (S7AB)
- No released data or table gives these values; Supplementary Figure 7A/7B (word/media/image8.png in the supplement .docx, raster) read by `figures/S7AB_scatter.py`, only the vehicle and highest-concentration groups the two items compare.
- Doxorubicin vehicle: 8 separate dots (countable), mean of dots -0.40 vs red line -0.49 (the legend does not say whether the red line is mean or median; read as mean).
- Sunitinib vehicle: 7 blobs, one a merged pair of touching dots, and a dot touches the red line; returned as line only (-0.12), no points.
- Doxorubicin 100 uM and sunitinib 10 uM ("D 8/8", cell death): eight dots merged into one row at -100 that hides the red line except one-row slivers; line only (-99.4, interval -101.8 to -96.9), no points. The legend gives no n; "D 8/8" implies n = 8, matching the 8 dots of the doxorubicin vehicle.
- The dead groups have no spread (all -100), so a pair check rests on the vehicle points and the dead group's line.

## Figures and data reader (S7CD)
- No released data or table gives these values (the paper has no data files; the supplement .docx tables do not hold S7C/D values). Supplementary Figure 7C/7D (lower half of word/media/image8.png in the supplement .docx, raster) read by `figures/S7CD_scatter.py`: C vehicle and 17.5 h; D vehicle and days 1, 3-8 (day 2 is in no item). Groups are placed at the x tick marks.
- Doxorubicin vehicle (C): 4 separate dots (countable): 32.3, 6.8, -9.2, -31.0; dot mean -0.25 vs red line -0.27 (the legend does not say mean or median; read as mean).
- Doxorubicin 17.5 h: three dots merged into one row at -100 plus one dot at about -96; line only (-99.3), no points.
- Sunitinib (D), every read group including vehicle has touching dots, so each returns its red line only: vehicle -0.40, day 1 -22.0, day 3 -26.4, day 4 -43.7, day 5 -58.8, day 6 -76.8, day 7 -63.9, day 8 -71.1. No points, so the printed n = 22 EHTs cannot be compared with a count (the legend's n covers the whole ERC18 contractility analysis, not each group).
- Consequence: no S7CD item has points for both groups; all 7 items stay `cannot check` (the Dunnett post-hoc test is also not in the formula library).

## Vocabulary agent

- **contraction amplitude (CA)** is one wording over several readouts: sarcomere shortening (rabbit, CellOPTIQ), pixel displacement (TTM, CellOPTIQ hiPSC-CMs) and post-deflection force (EHT). Mapped once per paper, so it got a new generic measure `measure:contraction_amplitude` (dimension *not stated*); its value key requires `method`. The reader could instead write per-platform wordings (e.g. "sarcomere shortening", "pixel displacement amplitude") so each maps to its own measure.
- **contraction time (CT)** mapped to *time to peak force* because the paper defines clinotropy as change in time-to-peak force. I added no synonym, because other sources use "contraction time" for the whole twitch.
- **predictivity**: one wording covers PI, NI, NE and total items (and nine-drug vs all-drug sets), and items carry no measure qualifier, so `drug_class` stays unset and a key cannot tell them apart. The reader could put the class in the wording ("predictivity for positive inotropes").
- **R-PAT vs REBL-PAT**: the cited protocols (Mosqueira 2018) suggest R-PAT is the Denning lab's REBL-PAT line, but this paper never says so. I kept it as its own term `cell_line:r_pat` for the re-map checkpoint to merge or keep apart. Pluricyte is not in Cellosaurus (own term).
- Flags: `treatment` "36 drugs" (*several conditions*, Table 2 pools all drugs); `measure` "predicted cardiomyocyte subtypes (atrial:pacemaker:ventricular)" (*several measures*: one value "24:22:54%" holds three proportions).
- Split requests: "rabbit"/"adult" in cell_types and preparation (species and donor_age are already recorded and agree); "no genetic modification" in purification → transgene; "between 2 PDMS posts" in mechanical_load → platform (platform reads only "3D engineered heart tissues", mapped to *3D engineered tissue*, not to *tissue between two pillars*).
- mechanical_load "between 2 PDMS posts" mapped to *auxotonic*. The paper describes force read from elastic post deflection "under loaded conditions".
- **SFM**: the paper defines it as DMEM + galactose + pyruvate, so cm_medium → DMEM (formulation qualifier) and measurement_medium → serum-free DMEM. "Pluricyte medium" and "RPMI-B27" as measurement media → *culture medium as bath*.
- Possible reader issues: the S7CD supplement concentrations are recorded as printed (glutamine 2000 mM, hydrocortisone 137 mM, aprotinin 5 mM, insulin 1.7 mM), and these look like misprinted units in the paper. cm_medium "regular cell culture medium without serum (DMEM, Biochrom F0415" is missing its closing parenthesis. Treatment "Vehicle" mapped to *vehicle, solvent not stated*, though Supplementary Table 2 gives max 0.1% DMSO for the Table 1 platforms.
- calcium "time to peak" / "decay time" wordings ("calcium time to peak", "calcium decay time") are not in the paper's text (figures are images), so I mapped them without synonyms.

## Formula agent

- **Table 1 (335 derivations)** mapped to `relative_change`, with the footnote's "percentage change relative to baseline" as the anchor. Baseline and drug values exist only in the web tool, so every one is *cannot check*. Two other normalisations are stated elsewhere: the EHT methods say "relative change to the mean baseline, normalized to pool time control", and the training-set formula is ([drug/drug baseline]/[vehicle/vehicle baseline])*100-100. I could not tell whether Table 1 uses either one, so both are recorded as alternatives. I set aggregation to *not stated*. "Maximum measurable" picks one concentration; I treated that as a selection, not as a formula.
- **Supplementary Figure 3** uses the stated vehicle-corrected formula. It needs the proposed derived entry `vehicle_corrected_relative_change`, d = (x/x0)/(v/v0) - 1, proved from `ratio_of_products` and `relative_change_from_ratio`. The paper prints it as ×100 − 100. I wrote it as a fraction because a percent counts as a fraction ×100. Whether the vehicle terms are per sample or group means is not stated.
- **Table 2:** Total = PI + NI + NE is checked on the numerators of "k/n (%)" cells. Code reads only the first number of a cell, so the denominators and the percentages in brackets cannot be checked. The percentages are also not a valid output: they would be judged against k. By hand, every denominator sum and every percentage agrees. Counts are exact, but each input carries ±0.5, so a sum that was off by 1 or 2 would still pass as consistent.
- **Max is not accepted** by stated formulas; Min is. I wrote each maximum as -Min(-a, …). No library entry covers extrema, so these derivations are marked no_formula.
- **TXT1 lower ends (-100%)** match no numeric Table 1 CA value: the smallest printed are -98 for 2D and -74 for EHT. They probably come from the cells printed "(k/n)Q", with Q undefined (the record reader already flagged these). I recorded them as *not stated* rather than leaving a min-chain that would give a false conflict.
- **TXT1_sd** ("Where there was an increase in CA, the standard deviation of these mean values was 41.5 versus 12.1"): the set of values is not stated. Taking every positive Table 1 CA value as a check gives sample SDs of 38.2 (2D, n=35) and 11.8 (3D, n=31). That does not reproduce 41.5, so the selection was probably different. I left the inputs not stated.
- **TXT2** lower end of 19%: the set of six EHT values for the three NE drugs includes +2 (ERC18 enalaprilat) and -19 (R-PAT pravastatin). Which values make up "19%-33%" is not stated, so only the upper end (33) is chained.
- **Observation for code, not derived:** Supplementary Table 3 contraction duration is not defined. CT runs from 20% above baseline to peak and RT from peak to 80% relaxation. CT + RT equals the printed duration for TTM:Pluricyte (364) and CO:Pluricyte (658). It differs for CO:R-PAT (428 vs 423) and EHT:R-PAT (477 vs 499). Because no formula is stated, I wrote no derivation.
- **Not derived:** the figure-only items in F4, F5, S4, S6 and S7 are also % changes (EHT ones normalised to pool time control, S7 "normalized to time controls"). They have no printed values and their inputs are not published, so they would add only *cannot check* rows. I left them out.
