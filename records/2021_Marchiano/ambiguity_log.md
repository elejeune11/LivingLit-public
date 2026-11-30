## Record reader

- **Almost every number in this paper is plotted, not printed.** Only ~10 values appear as text (9 %, 71.0 %,
  46.0 %, over 80 %, 80–90 nm, up to 18 %, Ct > 40, less than 25 %) plus the 120 FDR values of Tables S1–S4. Most
  items therefore carry a measure, a method, an n and a direction but no values; the figures-and-data reader will
  have to supply them. Where the text states a direction and no values are printed I used `stated_direction`.
- **Group contexts with a quote that cannot hold a set.** `differentiation_factors` for the UW lines is stated in
  two sentences ("day 0 … 3 μM CHIR-99021" and "day 2 … 2 µM WNTC59") that no 30-word quote spans, so the set
  "CHIR-99021 + WNTC59" has no anchor. I wrote `value: CHIR-99021` with `qualifiers: {wnt_inhibitor: WNTC59}`, each
  with its own anchor. The same was done for the H9 SMC factors (`PDGF-BB + TGF-β1` with
  `mesoderm_induction: FGF2 + LY294002 + BMP4`). The record therefore splits one set over a value and a qualifier.
- **Wnt activation and inhibition days are *not stated*.** The protocol gives CHIR on day 0, WNT-C59 on day 2 and
  plain RBA on day 4; the durations would have to be computed, so both quantity fields stay unknown.
- **Which P to write for MEA panels.** The legends of Figs. 5B, 5E, S5E and S5F state the test ("two-way ANOVA with
  Sidak correction") and a threshold list ("*p < 0.05, ***p < 0.001") for the whole panel; which asterisk falls on
  which time point is visible only in the figure. I wrote the legend's threshold sentence as `p` on every pairwise
  item of those panels and said so in each item's note. If this is too generous, the alternative is
  `significant, threshold not stated`.
- **MOI levels as groups, time as `x`.** A dose (MOI) is a group, but the growth curves and time courses sample one
  condition over time, so time stays on the values as `x` and the unit's `time_point` is *not applicable* with a
  note. Where a single time is stated (48 hpi, 72 hpi, 48 HPI) it is in the unit's context.
- **GO tables.** Each of Tables S1–S4 is a unit with one item per MOI block and its 15 printed FDR values, named
  `r01_<pathway>…`. The tables also print −Log10(FDR); I recorded the FDR only, because the two columns are a
  transform of each other and code would read them as two printed copies of the same value and flag a
  disagreement. The pathway names live in the value ids, as no field holds them.
- **`preparation` for live measurements.** The paper never words the preparation for the MEA recordings or the
  3D-EHT force recordings ("intact tissue" is not printed), so `preparation` is *not stated* there, and stated only
  where the paper says fixed, lysed in RIPA or single-cell suspension. This loses a field the standing keys use.
- **`disease_model: COVID-19` in `default_context`,** anchored on "their application to modeling COVID-19 still
  requires further validation". The infection itself is in `treatment` (SARS-CoV-2 with an MOI qualifier); I did
  not repeat it as a per-group disease model, and healthy/WT lines therefore do not carry `disease_model: none`.
- **The VERO and undifferentiated-hPSC lanes of Fig. 1C/D** are groups of kind *engineered* (the default), because
  the schema's other kinds are *native tissue* and *other study* and neither fits a control cell line measured in
  this study. VERO carries `species: primate` and `cell_types: kidney epithelial`, which forced `species` out of
  `default_context` and into every unit.
- **Lateral-plate-mesoderm versus neural-crest origin of the SMCs** has no field; it sits in the groups'
  `other_conditions`.
- **A text-only unit (TXT1)** holds the statement that viral particles and viral RNA in hPSC-SMCs were "more than
  two orders of magnitude lower" than in hPSC-CMs. The two sides are measured in different figures (S2G against
  2C/2D/S2D/S2E); "two orders of magnitude" is not a number I could write as a value, so the item carries
  `stated_direction: down` only.
- **Fig. 1A is another study's data in this paper's figure.** The methods say the bulk RNA-seq of differentiating
  RUES2 hESC-CMs "had been previously generated and analyzed (Bertero et al., 2019a)". I kept it as a normal unit
  with a note and a `borrows_data` citation rather than as an *other study* group, because the paper presents it as
  its own panel.
- **Not recorded:** the PCA plot (Fig. 4B), the differential-expression heatmaps (Figs. 4C and 4D), the UMAP
  embeddings and the propagation maps and representative traces (Figs. 5C, 5D, S5C, S5D) — displays of analyses
  rather than measurements with groups. Also not recorded: that viral particles were "remarkably greater at 72 hpi"
  in the electron micrographs, because the compared time points are not separate groups of that figure.
- **Suspected errors logged, not corrected:** "GADPH" in the Fig. 1D legend; both axes of Fig. 6C described as the
  right axis; "INFB1" in the results text where the primer table says IFNB.
- **Hayes et al., 2019** is cited in the Supplemental Experimental Procedures but appears in neither reference list;
  the citation entry says so in its `text`.

## Figures and data reader

### F1A (Fig. 1A, script `figures/f1a_ace2.py`)
- No released data or table gives the values: the bulk RNA-seq (GEO GSE106688) is listed as missing, and neither
  main.pdf nor mmc1.pdf tabulates ACE2 FPKM by stage.
- Raster panel (part of a ~300 dpi page image, no vector objects or words). Each stage has two open circles, each
  standing alone; read as the enclosed white interiors of the circles. 2 points per group, matching the printed
  "two independent experiments".
- The y axis is calibrated from the six tick marks found in the pixels; the tick values (0–10 FPKM) were read from the
  printed labels, which are pixels, not text.
- CM bar mean (8.554, top of the black bar outline) and SEM cap (9.235) agree with the two CM points (7.933, 9.233:
  mean 8.583, SEM 0.65). ESC, ME and CP bars cannot be separated from the x axis line; no bar is read for them.
- ESC, ME and CP points read 0.075–0.156 FPKM: the circles sit just above the axis line, so these values are at the
  limit of the reading (circle centres may be offset by the line drawing) and are best taken only as "near 0".

### F1CD (Fig. 1D, script `figures/f1d_ace2.py`)
- No released data or table gives the values (the western blot quantification is shown only in Fig. 1D).
- Raster panel (part of the same ~300 dpi page image). Five bars, each with three open circles; every circle's white
  interior is a separate component (the hPSC and RUES2 circles touch each other and the bar top, but their rings keep
  the interiors apart). 3 points per group, matching the printed "three independent experiments".
- The bars carry no x labels; they are named from the legend, whose left-to-right order of swatches (VERO, hPSCs,
  RUES2-CMs, H7-CMs, WTC11c-CMs) matches the bar colours. The y axis (0–5, "ACE2/GADPH intensity ratio") is calibrated
  from the six tick marks found in the pixels.
- **Groups not in the panel:** `lm_smc` and `nc_smc` appear only as blot lanes in Fig. 1C; Fig. 1D does not quantify
  them, so the item's finding "very low in hESC-SMCs" has no figure values (only the blot image).
- Bar means and SEM caps agree with the points for H7-CMs (points mean 1.765, SEM upper end 2.196; bar 1.757, cap
  2.19), WTC11c-CMs (2.128 / 2.927; bar 2.123 / 2.921), hPSCs (0.113; bar 0.111) and RUES2-CMs (0.378; bar 0.394).
- **VERO mismatch:** the three VERO circles read 1.179, 3.952 and 1.013 (mean 2.048, SEM upper end 3.00), but the bar
  reads 1.741 with its cap at 2.489. The points and the bar cannot both be right; both are stored as read, nothing
  adjusted or marked suspect (all three circles are clear open circles).
- The hPSC and RUES2 whiskers are hidden under the circles; no error is read for them. The hPSC bar top is merged with
  the circle rings, so its mean (0.111) is approximate.

### S1D (Fig. S1D, script `figures/s1d_ace2.py`)
- No released data file or table gives the values; the SMC ACE2 qPCR is shown only in Fig. S1D.
- Raster panel (part of the ~250 dpi Supplementary Figure 1 page image). Every open circle stands alone; read as the
  enclosed white interiors. LM-SMCs: 3 points (0.0801, 0.2097, 0.1199 %HK), matching the printed "3 differentiation
  batches". NC-SMCs: 2 points (0.1001, 0.1400), consistent with the legend's undetectable (Ct > 40) third batch, which
  is not plotted.
- The y axis (0.00%–0.25%, "%HK (HPRT1)") is calibrated from the six tick marks found in the pixels.
- Bars agree with the points: LM-SMCs points mean 0.1366, SEM upper end 0.175 (bar 0.1344, cap 0.175); NC-SMCs
  points mean 0.1200, SEM upper end 0.140 (bar 0.1179, cap 0.1401). So the NC bar is the mean of the two detectable
  batches only; the undetectable batch is left out, not entered as 0.
- `figures-needed` listed only `lm_smc`; `nc_smc` points were read too because they are plotted individually in the
  same panel. The NC whisker cap sits at the same height as the upper NC circle; the cap was probed beside the circle.

### F2C (Fig. 2C, script `figures/f2c_growth.py`)
- No released data or table gives the growth-curve values; they are shown only in Fig. 2C (main.pdf p. 4, raster,
  ~300 dpi native, read at 600 dpi).
- Two series on one hpi axis: viral RNA (magenta circles, left axis "%HPRT1", ticks 0–2×10^7) and PFU/mL (green
  squares, right axis, ticks 0–6×10^5); each axis calibrated from its coloured tick marks found in the pixels.
- One figure label per series and time point (e.g. "RNA 48 hpi"; all map to item F2C_RNA or F2C_PFU, group
  `infected`, with `x` = hpi), so each time point is judged on its own markers. Judgement: the whole curve is not
  declared unreadable because some time points overlap.
- Points stored only where both markers (legend: "two independent experiments") stand whole and alone and their mean
  agrees with the line vertex: RNA 48 hpi (1.634e7, 6.70e6), RNA 72 hpi (1.394e7, 1.257e7), PFU 72 hpi (4.68e5,
  1.01e5). Counts 2 = printed n there.
- Not countable (mean only): RNA 24 hpi (two circles merge), RNA 96 and 120 hpi (at 0 on the axis, one circle visible,
  the other presumably coincident), PFU 24, 96, 120 hpi (squares overlap), PFU 48 hpi (upper square partly under an
  RNA circle).
- Means are the line vertices (segment fits evaluated at each tick) for all ten time points. RNA 96/120 hpi vertices
  read 2.7e4 and 8.3e3 rather than 0 (line drawn on the axis; within ~1 px). The RNA y axis is printed as "%HPRT1"
  with values up to 2×10^7, kept as printed.

### Fig. 2D (f2d_growth)
- Raster panel (main.pdf p. 4, crop [286, 318, 385, 390]), read at 600 dpi; no released data or table gives these
  values. RNA (magenta circles, left axis %HPRT1, 0-4×10^7) sampled at 0, 12, 24, 36, 48, 72 hpi; PFU (green squares,
  right axis PFU/mL, 0-4×10^6) at 12-72 hpi (no green marker or line at 0 hpi). Ticks 0-72 include 60, which has no sample.
- Points vs printed n (two independent experiments): two points each at RNA 72 hpi (3.18e7, 2.27e7) and PFU 72 hpi
  (3.50e6, 1.28e6), both agreeing with the line vertex. Mean only at RNA 48 hpi (two circles merge), PFU 48 hpi (the
  two squares are separate by eye, but the lower one touches the green line and does not pass the whole-marker test)
  and all 0-36 hpi markers (on the x axis, overlapping each other; green squares hidden under magenta circles).
- PFU 12 hpi has no reading: the green 12-24 hpi segment is hidden under the magenta line, so no vertex is fitted.
- Early vertices read slightly negative (RNA 12 hpi −1.4e4, PFU 24 hpi −2.4e4): lines drawn on the axis, within ~1 px
  of 0; stored as read, not corrected.

### S2D (Fig. S2D, script `figures/s2d_growth.py`)
- Panel read: mmc1.pdf p. 4, raster (~250 dpi native, read at 600 dpi). Blue circles = viral RNA (left axis, %HPRT1, 0-2x10^7);
  red squares = PFU/mL (right axis, 0-1.5x10^5); x ticks 24, 48, 72, 96, 120 hpi. No released data or table gives these values.
- Means (line vertices) read at all five time points for both series. Individual points read only where both markers
  (legend: "lines connect the mean of two independent experiments") stand whole and alone: RNA 72 hpi (1.80x10^7, 8.54x10^6;
  mean 1.33x10^7 vs vertex 1.33x10^7) and PFU 48 hpi (1.14x10^5, 4.80x10^4; mean 8.11x10^4 vs vertex 8.13x10^4). 2 points = n 2.
- Not countable: RNA 24 hpi (circles on the left axis, under red squares), RNA 48 hpi (circles touch the blue line; one blob
  19x24 px), RNA 96/120 hpi (at 0 on the x axis, one marker visible); PFU 24 hpi (squares hidden under blue circles), PFU 72 hpi
  (upper square under the blue line apex, so only one blob), PFU 96/120 hpi (one square each; the other at 0 on the axis or
  against the right axis).
- RNA 96 hpi vertex reads -2582 (%HPRT1): a value at 0 within the reading interval, kept as read.
- Figure groups are per series and time point ("RNA 72 hpi"), all mapped to the record's single group `infected` with x = hpi.

### S2E (Fig. S2E, script `figures/s2e_growth.py`)
- Panel read: mmc1.pdf p. 4, raster (~250 dpi native, read at 600 dpi). Blue circles = viral RNA (left axis, %HPRT1, 0-2x10^6);
  red squares = PFU/mL (right axis, 0-2x10^5); x ticks 0-72 hpi every 12 h, markers at 0, 12, 24, 36, 48, 72 (none at 60).
  No released data or table gives these values (the paper has no data files).
- Points only where both markers (legend: "lines connect the mean of two independent experiments") stand whole and alone and
  their mean agrees with the line vertex: RNA 48 hpi (3.71x10^5, 1.21x10^5; vertex 2.45x10^5), RNA 72 hpi (1.74x10^6,
  9.38x10^5; vertex 1.34x10^6), PFU 72 hpi (1.56x10^5, 2.16x10^4; vertex 8.91x10^4). 2 points each = n 2.
- Judgement: the PFU 72 hpi squares are drawn against the red right axis (same colour). The plot area is cut one pixel left of
  the axis; both squares then come out 19x19 px like a whole square, so they are counted.
- Means only: RNA 0/12 hpi (circles on the x axis), RNA 24 and 36 hpi (circles merge), PFU 48 hpi (lower square cut by the x
  axis, 14 of 19 px tall), PFU 24/36 hpi (red line on the axis, squares hidden). PFU 0/12 hpi give no reading (red line and
  squares hidden under the blue line and circles on the x axis).
- RNA 0/12 hpi and PFU 24 hpi vertices read slightly below 0 (e.g. -868 %HPRT1); 0 lies inside each interval; kept as read.
- The top red tick stub is darker than the series red (compression); ticks are found with a tint mask, not the series mask.

## Vocabulary agent

- **Cell line WTC11c.** The paper always writes "WTC11c" (the hiPSCs are "a gift of Dr. Bruce Conklin"), and the pinned
  Cellosaurus has the WTC11 line as GM25256 (CVCL_Y803) with no entry for a subclone "c". I mapped `WTC11c` and
  `H7 + WTC11c` to the line itself and added no synonym, because "WTC11c" may name a subclone and a synonym would make every
  other paper's WTC11 compare as the same material by the paper's own name.
- **VERO is outside the pinned Cellosaurus index.** Cellosaurus 57.0 holds Vero as CVCL_0059, but the loader keeps only
  *Homo sapiens* lines, so `check-id CVCL_0059` reports "not in the pinned releases". I used `adopt_own cell_line:vero` with a
  lookup note saying so. The same will happen for any non-human line; a decision on whether to index non-human lines would
  remove this class of own terms.
- **species: primate.** The record states "primate" (VERO cells, "a primate kidney epithelial line"). I added
  `species:primate` with the NCBITaxon xref for Primates. The tree now has *human* and *primate* as siblings, although human
  is a primate; one parent per term and "edits only add" leave no way to re-parent, so the two will compare as *differ*.
- **"PIKFYVE and FURIN expression" flagged** (*several measures*): one stated value naming two genes, and a gene-expression
  mapping carries one gene. The record reader can split it into two evidence items.
- **Western blot loading control.** The Fig. 1D legend prints "GADPH" and the record labels it a suspected misspelling. The
  mapping's `normalised_to` carries "GAPDH" so the value can meet other papers' GAPDH-normalised blots; the printed string
  stays in the record.
- **Qualitative measures of Fig. 6F.** "cardiomyocyte density", "cell rounding" and "alignment with the longitudinal axis"
  come from immunofluorescent images with no printed numbers, yet carry stated directions. I mapped them to the quantitative
  terms the wording names (cells per tissue area, cell morphology with feature *rounding*, alignment to the tissue axis);
  if Fig. 6F is ever digitised, the roundness wording may deserve the cell roundness index instead.
- **Reporter fluorescence.** "mNeonGreen fluorescence (viral entry)" maps to reporter gene activity with the reporter
  qualifier, although here the reporter is the virus's, not the cell's; the spec's reporter term does not say whose construct
  it is.
- **MOI.** The record carries MOI as a qualifier of the `treatment` value, so I declared `MOI` (and `strain`) on the two own
  virus terms. The spec names dose and timing as treatment qualifiers but not multiplicity of infection.
- **Relative MEA values.** Fig. S5F states beat rate, spike amplitude and conduction velocity "as percentage of mock samples
  at 24 HPI" while Fig. 5E states them absolutely, under the same wording; following the spec I left `expressed_as` and
  `normalised_to` out of those mappings (the measures were matched by code in any case) and the values carry their own.

## Formula agent

- **"% of HPRT1" under a ΔΔCt method.** The methods state "the ΔΔCt method using HPRT1 as the housekeeping gene", but the
  viral RNA axes (Figs. 2C, 2D, 5B, 6C, S2D, S2E, S2G, S5B) and Fig. S1D are in percent of HPRT1, which is what a ΔCt to the
  housekeeping gene gives (100 × 2^-ΔCt); a ΔΔCt needs a calibrator the legends never name. I wrote the stated ΔΔCt formula
  (`ddct_relative_expression`) and a labelled ΔCt alternative. Observation for code: the stated method and the plotted unit
  do not agree.
- **No inputs printed anywhere.** No Ct, band intensity, FPD, beat period, voltage or count is printed, and the only printed
  outputs are F1B/F4A/S2A percentages and F6DE's "less than 25%", so every derivation is *cannot check*. The F1D and growth
  curve readings are of the derived values themselves, not of their inputs, and there is no printed value to judge them against.
- **Voltage to force.** "converted from voltage to twitch force using a characterization constant" I mapped to `ratio_def`
  (c = F/V, written F = c*V). That implies a linear sensor response the paper does not state; the library has no model for a
  linear calibration, and I did not propose one (a given entry for one paper's sensor seemed too specific).
- **Paced FPDc.** The beat period of paced wells (0.5 s) is derived from the printed 2 Hz with `frequency_def`, formula written
  as T = 1/f with anchor "not stated" (the paper gives the frequency, not the period). FPDc is then a constant scaling of FPD
  in paced wells. Spontaneous wells' RR is per sample and not printed; the F5E beat rates are of the same kind of wells but
  were not read (no points), so I did not chain them.
- **Conduction velocity** (F5E, S5E) is computed by the Axion software; I mapped it to `conduction_velocity_def` with formula
  and inputs not stated. Beat rate and spike amplitude, also software outputs, got no derivation (no stated formula, and the
  library has no entry a beat count or a peak-to-peak amplitude would map to usefully).
- **S5F "percentage of MOCK samples at 24 HPI"**: whether each experiment is normalised to its own mock or to a pooled mock is
  not stated; written as two labelled alternatives with x0 kind not stated.
- **TXT1** ("more than two orders of magnitude lower") is a ratio between curves of four figures with no printed number; left
  without a derivation, since one input must be one item and the CM side spans F2C, F2D, S2D and S2E.
- **F1A FPKM** and the RNA-seq/scRNA-seq normalisations (TMM, scale factor 10000) are pipeline steps with no item value built
  from them; not written.
