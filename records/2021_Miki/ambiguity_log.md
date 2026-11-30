## Record reader

- **Source data sits inside a zip.** `41467_2021_23816_MOESM4_ESM.zip` holds `Miki et al figures raw data v3.xlsx`
  (one sheet per quantitative panel: Figures 2f, 2h, 3b, 5a–j, 6b–d and Supplementary 1f, 2f, 3b, 4a–i, 6e) and
  `Source data WB v1.pdf` (uncropped blots). `livinglit cells` / `data.yaml` address `file!sheet!cell` inside the
  paper's folder and have no reader for a member of a zip, so no value is taken from it here and the zip is listed in
  `source.files` with a `version_note`. Almost every bar chart of this paper could be checked against points if the
  workbook could be addressed; this is the single largest gap in the record.
- **Compound values that exist only as bars.** Fig. 2f/2h, 5a, 5d/5e/5g, 6c, S4a–i print no numbers in text, legend or
  table, so their items carry statistics and n but no values. I recorded the items anyway (the spec asks for every
  reported measurement) so the figures-and-data job has somewhere to attach rows.
- **Panels left out, and why.** Fig. 1a–d and f, Supplementary Fig. 1a–e, 6a–c (vector maps, PCR and ddPCR panels,
  karyotypes, sequence traces, representative blots) are line-construction QC, not measurements of cardiomyocytes;
  Fig. 1c ddPCR bar values are legible only inside the image and I could not assign them to bars. Fig. 3c–e and 3g,
  Fig. 4a and b, Supplementary Fig. 3c and d are PCA coordinates, correlation matrices, volcano plots, GO/Reactome
  enrichments and heatmaps — computed outputs of an analysis rather than measurements of groups (02-audit, *Model and
  simulation outputs*). Fig. 5k, Fig. 7 and Supplementary Fig. 5 are representative TEM images and a schematic.
- **Supplementary Fig. 2f (TR-FRET) is not a unit.** It is a cell-free binding assay of T112 against GSK4716; every
  field of the field set (cell line, differentiation, platform, preparation) is *not applicable* to it, and because a
  `default_context` field may not be overridden in a unit, including it would have forced every paper-wide field out
  of the default. I left it out rather than empty the default context. The same sentence contains the paper's typo
  "GSK4176" for GSK4716 (Discussion), which therefore has no item to carry its `suspected_error`.
- **Doses printed only inside a supplementary image.** The GSK4716 concentrations (3, 10, 30 µM, Supplementary
  Fig. 6d) and the positive-control doses (ET-1 10 nM, PKCi 1 µM, Supplementary Fig. 2a) are not reached by either
  text extractor, so they could not be anchored and are written in the group labels and notes only, not as
  `treatment` qualifiers. The S6d groups are therefore identical in context except their labels.
- **Compound values that span two sentences.** A context value such as the differentiation factors or the medium
  supplements has no single 30-word quote that holds all its words. For those I put the anchor on the context value
  itself (`ContextObj.anchor`), which the gate accepts in place of a `context_anchors` entry, instead of shortening
  the set and losing members. Flagging this because it means `context_anchors` is not literally one entry per stated
  value.
- **Days of culture that the paper gives only as a duration.** Cell area is measured "for 6 days" after replating,
  roundness after "4 days", the Seahorse assay "six days after the seeding" of day-23 CMs, patch clamp "6–13 days
  after the plating". I wrote those phrases as `day_of_measurement` rather than adding them to the day of
  differentiation, which would be a computed value.
- **`maturation_strategy` left *not stated*.** The compounds are this paper's maturation intervention, but they vary
  between groups and are already the `treatment`; writing "none" would contradict the paper's own framing and writing
  "small-molecule treatment" would copy one field's words into another.
- **Benchmark group with nothing to measure.** The adult heart lysate lane of Fig. 5c is recorded as a
  `native tissue` group of F5c, but the paper quantifies only the hiPSC-CM ratios, so no item compares against it.
- **n that differ within one panel.** In Fig. 5g and Supplementary Fig. 4i the top two measures have per-sample n and
  the bottom measure n = 3 independent experiments; I split them into separate items with their own `n` rather than
  one item for the panel.
- **Asterisk thresholds.** `****` is written with the legend's own threshold ("****P < 0.0001"). Supplementary
  Fig. 4i states "****P < 0.001" where every other legend states P < 0.0001; the two relaxation-velocity items carry
  that as a `suspected_error` rather than a correction.
- **Where a claim has no item.** The T-tubule claims (abstract, discussion) rest on representative TEM images with no
  quantification, so they rest on nothing and are judged *cannot judge* on most dimensions with *follows* on
  presence.

## Figures and data reader

- **F2fh (Fig. 2f and h): not read; released data hold every value.** The source-data workbook inside
  `41467_2021_23816_MOESM4_ESM.zip` ('Miki et al figures raw data v3.xlsx') has sheets 'Figure 2f' (mCherry
  intensity, A.U.) and 'Figure 2h' (number of cells/well): two replicate cells per group for all 26 groups of the unit
  (T112, T433, T623, T790, T746, T728, T220, T506 at 1, 3 and 10 μM in rows 3–10, columns B–G; NC and PC in rows
  13–14, columns B–C). That matches the printed n = 2 per group. Fig. 2h cells F7:G7 (T746 10 μM) and F10:G10 (T506
  10 μM) hold 'n.d.', as the figure prints.
- **No data.yaml rows written.** `data.py` reads .xlsx/.xls/.xlsb/.csv only and cannot address a workbook inside a
  zip, so rows pointing at the zip would fail the gate, and extracting the workbook into the papers folder is not
  allowed. Needed (a generic-core change for the orchestrator): a data row that names a member of a zip, or the
  unzipped workbook supplied as a source file. Until then F2fh has no values.
- **Why no figure script either.** The brief says data first; the panels are also a single raster image (page 4)
  in which many replicate pairs overlap, so a raster count would not be countable for most groups and would only
  duplicate, less exactly, values the workbook gives.

### Unit F3 (Fig. 3b)
- **Read:** `fig3b` (vector, page 6): open circles, mean bar and upper SEM end for NT, PC and DMSO, the groups
  `figures-needed` listed. 3 points per group = printed n = 3. DMSO is returned twice (labels `nt: DMSO`,
  `pc: DMSO`, same points) because figures.yaml links one label to one item. T623, T112 and Combo are not read
  (their means and SEMs are printed in the text).
- **Released data not used:** the panel's sheet is in the MOESM4 zip workbook, which `cells` cannot address
  (see record's version_note); no data.yaml rows.
- **Mismatch to note (not acted on):** DMSO points read 13.01, 7.675, 10.17 (mean 10.28, matches printed 10.30),
  but their SEM is ≈1.54 and the drawn SEM bar ≈1.75, against the printed 2.16 ± (Results text). Bar tops read
  ≈0.25 % below the point means for NT, DMSO and PC (within the 0.5 pt interval).

### Unit F5ab (Fig. 5a and b)
- **Read:** `fig5b` (vector, page 8): open circles, bar top (mean) and upper SEM end for DMSO, T623, T112 and Combo
  in each of the three sections (basal respiration, maximal respiration, ATP production). Counted points equal the
  printed n in all 12 bars (DMSO 4; T623, T112, Combo 5). DMSO of each section is returned once per item (three
  labels, same points). The page also holds a raster image, blank in this region; axes, ticks, error bars and caps
  are zero-width vector lines. One y axis is assumed for all three sections (one tick column; bar bases agree to
  0.02 pt).
- **Fig. 5a not read:** the OCR time course plots only means ± SEM per time point (no individual points), so item
  F5a_ocr gets no reading. Not written as `no_points`, because the unit F5ab is shared with the read panel 5b.
- **Released data hold every value but are not used as rows:** sheets 'Figure 5a' (13 measurements × 19 wells) and
  'Figure 5b' (basal, maximal, ATP per well, B3:D21) of the MOESM4 zip workbook, which `cells`/`data.py` cannot
  address (see F2fh above). The figure was read so the items have checked values now. Cross-check (a temporary
  listing read in memory, nothing stored): every point read matches a workbook value within ≈0.6 units (e.g. DMSO
  basal 54.04, 50.37, 30.92, 55.70 vs read 53.74, 50.00, 30.83, 55.42). Bar tops sit ≈1–1.5 units below the workbook
  means (DMSO basal workbook mean 47.76, bar 46.25), slightly outside the 0.5 pt interval: a small drawing offset.
  When zip members become addressable, data.yaml rows from 'Figure 5b' should replace these readings.
- **F5c (Fig. 5c bottom, fig5c.py, vector).** Bars (mean ± SEM) with 3 open circles each for T112, T623 and Combo;
  3 points per group = printed n = 3. DMSO is not plotted (each ratio is taken against DMSO), so the DMSO groups
  of F5c_t112/t623/combo have no reading. The released workbook (zip MOESM4, sheet 'Figure 5c') holds these values
  but zip members are not addressable by data.yaml, so the figure was read. Cross-check (read in memory, nothing
  stored): the plotted points equal the workbook's 'Ln' row (natural log of the ratio vs DMSO), e.g. T112 read
  3.925, 3.092, 1.563 vs Ln 3.925, 3.093, 1.565; the untransformed ratios are 50.65, 22.05, 4.78. So the axis
  "cTnI/ssTnI relative ratio (vs DMSO)" is in fact ln(ratio); readings are kept in axis units as drawn and the
  unit_of_value is the printed axis label. Record reader: the measure of F5c_* should say the plotted value is a
  log ratio (DMSO = 0), and any check comparing to DMSO should use 0, not 1. Stats on the log values are plausible
  (Dunnett vs a DMSO of zeros), but this is not stated in the paper.
- **F5e (Fig. 5e, fig5e.py, vector).** Roundness (A.U), bars (mean ± SEM) with 3 open circles per group for DMSO,
  T112, T623 and Combo; 3 points per group = printed n = 3 (legend; the unit's "n = 300 cells" is a different count).
  y axis 0.45–0.52, not from zero; 8 ticks calibrate it. Each group is returned once per pairwise item (12 labels).
  The released workbook (zip MOESM4, sheet 'Figure 5e', rows 'average' of Exp.1–3, plus cell counts per experiment)
  holds every value but zip members are not addressable by data.yaml, so the figure was read. Cross-check (read in
  memory, nothing stored): every point matches a workbook average within 0.0002 (DMSO 0.5078/0.5016/0.4966 vs
  0.507866/0.50161/0.496621; Combo 0.4823/0.4667/0.4654 vs 0.482311/0.46671/0.46545). The T112 SEM (≈0.0005) is about
  the size of the 0.5 pt reading interval (≈0.0006 units), so the audit's "n implied by error bar" check on T112 is
  limited by drawing resolution, not a mismatch. When zip members become addressable, data.yaml rows from
  'Figure 5e' should replace these readings.
- **F5g (Fig. 5g, fig5g.py, vector).** Three stacked sub-panels (contraction velocity μm/sec, relaxation velocity
  μm/sec, conduction velocity (max) m/sec), bars (mean ± SEM) with open circles; each sub-panel calibrated from its own
  y ticks (exact fit), its measure taken from its y-axis title. Counted points equal the legend n: DMSO 6, T112 7,
  T623 5, Combo 9 in the top two sub-panels; 3 per group in the conduction sub-panel (n = 3 independent experiments).
  DMSO is returned once per item (18 labels, 132 readings). The released workbook (zip MOESM4, sheet 'Figure 5g':
  per-sample contraction/relaxation by experiment in C:D, conduction per experiment in H:K) holds every value but zip
  members are not addressable by data.yaml, so the figure was read. Cross-check (in memory, nothing stored): every
  point matches a workbook cell within the reading interval (DMSO contraction 29.3, 25.3, 18.5, 16.5, 16.37, 15.5 vs
  29.3, 25.3, 18.5, 16.5, 16.4, 15.5; DMSO conduction 0.3208, 0.3133, 0.1858 vs 0.3212, 0.3136, 0.1862). Two pairs of
  points coincide (Combo contraction 36.2, 36.2; T112 relaxation 17.67, 17.67) but are drawn as separate circles, so
  the counts are complete. When zip members become addressable, data.yaml rows from 'Figure 5g' should replace these
  readings.

## Figures and data reader (unit F5ij)

- **S4j (Supplementary Fig. 4j, s4j.py, raster).** Minimum derivative value of AP traces, one marker per cell (DMSO
  blue n = 21, T112 red n = 18). The supplement page is one embedded raster image (≈ 224 dpi); read from a 300-dpi
  render. Calibrated from the plot frame (top edge = 0, bottom edge = -45, where the first and last tick labels sit);
  the ten tick-label glyph rows check it within ≈ 2 px, added to each interval. T112: 18 red discs, all complete and
  standing alone (drawn on top), 18 = printed n; read as points. DMSO: 18 blue discs visible of 21 (three fully under
  red markers at 0, one partly covered), so DMSO is returned not countable, with no points, and S4j_minderiv has only
  its T112 points. The x axis is list order only (no x returned).
- Cross-check against the released workbook (zip MOESM4, sheet 'Figure 5i & supp fig 4j', in memory, nothing
  stored): every T112 point lies within its interval of the workbook cell (e.g. -38.98 vs read -39.26 [-39.88,
  -38.63]; -0.336 vs -0.128 [-0.756, 0.500]). The sheet holds all 21 DMSO and 18 T112 values, but zip members are
  not addressable by data.yaml. When they are, data.yaml rows from that sheet should replace these readings and give
  the DMSO group.
- **Not read: Fig. 5j** (APA, Vmax, MDP) is box plots without individual points; **Fig. 5i** (fraction of APs with a
  notch) is one stacked proportion bar per group. Neither gives points. The workbook sheet 'Figure 5j' holds every
  per-cell APA, Vmax and MDP value (DMSO 21, T112 18), again inside the zip.
- **Possible inconsistency (flag, for the record reader):** Fig. 5i's vector bars give notch fractions DMSO 0.333 and
  T112 0.721 (bar heights 16.66 and 36.03 of 49.97 pt). With the stated cut-off (derivative < -3), the workbook's
  S4j values give T112 13/18 = 0.722 (matches) but DMSO 6/21 = 0.286, not 7/21 = 0.333; one DMSO cell at -2.91447
  would have to count as notched for the bar to match. Recorded as found; nothing corrected.

## Figures and data reader (F6b)
- **Fig. 6b** (main PDF p. 10, crop 325,50–475,197), TNNI3mCherry+ cells (%) in day-16 ERRγKO hiPSC-CMs, read as a
  vector panel by `figures/fig6b.py`: four open circles per bar, matching the legend's n = 4 for NT, DMSO and T623.
  Bar means NT 8.85, DMSO 6.6, T623 34.85 agree with the means of their points (9.0, 6.72, 34.96). Only the groups
  figures-needed listed are read (NT, T623, DMSO once per item); Fig. 6a is fluorescence images.
- **Possible inconsistency (flag, not stored):** the T112 bar (not read; its values are printed) is drawn at about 14.25
  with its SEM bar reaching about 16.15 (SEM ≈ 1.9), while the text prints 14.45 ± 2.98%. Judged from the drawing
  coordinates while locating the panel; recorded as found, nothing corrected.
- The released workbook (zip MOESM4) likely holds these per-experiment values but is not addressable by data.yaml.

## Figures and data reader (F6cd)
- **Fig. 6d** (main PDF p. 10, crop 318,227–500,350), basal respiration, maximal respiration and ATP production (OCR,
  pmol/min/10μg protein), DMSO vs T112, read as a vector panel by `figures/fig6d.py`: five open circles per bar,
  matching the legend's n = 5 for every group (30 circles, all inside a bar). Point means agree with bar tops within
  about 1.5 (≈0.2 pt; e.g. basal DMSO 169.0 vs 167.8, maximal T112 376.8 vs 375.3). The audit finds all three t-tests
  (p=0.5991, 0.3341, 0.3322) consistent within reading.
- Judgement: the three sections each have their own axis line but only the first carries ticks and labels (0–550);
  all bars share the baseline (341.54) and the axis lines share one height, so the first axis calibrates all three.
  Bars are named by the nearest legend fill colour (DMSO blue, T112 red).
- **Not read: Fig. 6c** (OCR time course, F6c_ocr). It sits in the same embedded raster image as Fig. 6a and plots one
  connected trace per group with error bars (checked in memory from colour masks: one long connected blob per colour,
  no free-standing per-sample markers), i.e. means ± SEM per time point, as Fig. 5a. F6c_ocr gets no values.
- The released workbook (zip MOESM4) probably holds these per-sample OCR values but zip members are not addressable by
  data.yaml. No render could be made (no writable /tmp folder in this job); all checks were from vector objects or
  in-memory pixel masks.

## Figures and data reader (S1f)
- **Supplementary Fig. 1f** (MOESM1 p. 3, crop 120,525–500,650, embedded raster image ≈200 dpi), two scatter plots of
  12 sample means each (TNNI1 mRNA vs EmGFP intensity, green; TNNI3 mRNA vs mCherry intensity, orange). The script
  `figures/s1f.py` finds the marker blobs at 300 dpi and tests the stand-alone rule (12 blobs, each a single disc). It
  returns no readings:
  - TNNI1: 11 single-disc blobs for 12 samples. d0 and d3 both sit at intensity 0 and expression ≈0, drawn as one disc
    at the origin (confirmed in memory from the workbook below), so one marker is hidden.
  - TNNI3: 9 blobs, 3 of them about twice the single-disc area (pairs at x = 0, near 600 A.U. at 4.7–4.9, and near
    760 A.U. at 1.0–1.3). Every sample is visible, but the touching markers do not stand alone.
- Judgement: I did not split the merged TNNI3 blobs into two discs. A geometric split (distance transform, equal radii)
  could locate them, but the spec allows raster points only where every marker stands alone. If a split is allowed
  later, TNNI3 could give 12 (x, y) points against which the printed r=0.7897 can be checked.
- Even with points, no check runs yet: the correlation family is not checked in code (`checks.py`). Also a Reading's `x`
  is a bare number with no interval, so a scatter's x reading (intensity) would carry no uncertainty.
- The released workbook (zip MOESM4, sheet 'Supp fig 1f') holds per-experiment intensity and expression for all 12
  samples (Exp.1–3; the TNNI3 expression columns run past column N). It was read in memory only to cross-check; zip
  members are not addressable by data.yaml. S1f_tnni1 and S1f_tnni3 get no values until they are.

## Figures and data reader (S3b)
- **Supplementary Fig. 3b** (MOESM1 p. 7, crop 330,150–505,250, embedded raster image ≈188 dpi): mCherry intensity
  (A.U.), bars (mean ± SEM) with open rings, n = 4 per group. Script `figures/s3b.py`, read at 300 dpi; y axis from
  its top tick (4000) and the x axis line (0); the nine tick labels disagree with that by up to ≈3 px (the 500 and 0
  labels are 44 px apart, the others 41–42), and this misfit is added to every interval (±45 A.U.).
- Points: Combo 4 and Combo+PC 4 (= printed n). DMSO and PC are bar only (not countable): their rings overlap
  one another and the bar top / cap. Bars (mean, upper error) are read for all four groups. 48 readings
  (each bar returned once per item it is in, as in fig3b).
- Judgement: a ring crossed by an error-bar line or a cap (one Combo ring, two Combo+PC rings) but touching no other
  ring is treated as standing alone. Lines are removed before ring finding, and the ring centre is the centroid of the
  ring's own pixels. If "stands alone" is meant to exclude a crossing line too, Combo and Combo+PC should be bar only.
- Cross-check (workbook read in memory only, zip MOESM4, sheet 'Supp fig 3b', B3:E6; DMSO 621/550/460/746, PC
  1051/1170/1245/1126, Combo 3696/2976/1738/1700, Combo+PC 3347/2476/2886/2651): all 8 points, 4 means and 4 SEM caps
  lie within their intervals. Readings run systematically 4–25 A.U. low (≈0.5–2 px), the same for bars, caps and rings.
- Not recordable: the workbook holds all 16 per-experiment values but zip members are not addressable by data.yaml,
  so DMSO and PC get no points. Because post-hoc (Tukey) pairs are checked from points only and the family needs
  points for all four groups, none of the six S3b p values can be checked. Making the zip member addressable would
  allow all six checks.

## Figures and data reader (S4a)
- **Supplementary Fig. 4a, right** (MOESM1 p. 9, part of the single page raster image, ≈ x 255–520, y 105–180 pt):
  three stacked-bar charts (#8-5-3, 409B2, 1390C1), each bar split into Fractions 1–3 (%), with SEM bars on each
  segment. No per-experiment markers are drawn, so the unit is recorded as `no_points` and no script is written.
  S4a_f1, S4a_f2 and S4a_f3 get no figure values (stacked means with error bars are not read).
- The released workbook (zip MOESM4, sheet 'Supp fig 4a', B2:K7; checked in memory only) holds the three per-experiment
  values of each fraction for #8-5-3 only (DMSO, T112, Combo); 409B2 and 1390C1 are not in it. Zip members are not
  addressable by data.yaml, so even the #8-5-3 groups get no data rows. If the zip member becomes addressable,
  9 of the 11 groups per item stay without values (all 409B2 and 1390C1 groups).

## Figures and data reader (S4b)
- **Supplementary Fig. 4b, right** (MOESM1 p. 9, page raster ≈ 224 dpi, crop 263–408 × 198–280 pt): basal, maximal and
  ATP OCR, 12 bars (mean ± SEM) with open rings, n = 5 per group. Script `figures/s4b.py` calibrates the y axis from
  its seven tick marks and tests the stand-alone rule: a ring counts only as its own ring-shaped connected component
  with an enclosed hole (asterisks of the significance labels have the size but no hole and are rejected).
- No bar passes: stand-alone rings per bar (DMSO/T623/T112/Combo) basal 0/0/0/0, maximal 2/2/1/4, ATP 0/0/1/0. Basal
  and ATP SEMs are ≈ 1–2 px, so rings, bar top and both caps merge; in maximal, rings touch the bar top or error bar
  and two T112 rings touch each other ("8" shape). All 12 groups are not countable; 0 readings stored. Bar means are
  not read (no check uses them; the basal/ATP tops and caps are not separable).
- Judgement: maximal Combo has 4 of 5 rings standing alone; the fifth (≈ 436) lies on the error bar line under the
  cap. Read strictly, the group is not countable.
- Cross-check (workbook read in memory only, zip MOESM4, sheet 'Supp fig 4b right', B4:D26): the 10 stand-alone rings
  read 473.3, 472.3, 397.2, 387.5, 377.9, 338.2, 288.8, 273.8, 207.3, 116.1, each within 1.2 of a workbook value.
- Not recordable: the workbook holds all 5 values of every group (and 'Supp fig 4b left' the time course per sample,
  S4b_ocr), but zip members are not addressable by data.yaml, so none of the nine Dunnett p values of S4b can be
  checked. The left half (S4b_ocr) is a mean ± SEM time course without samples and is not read.

## Figures and data reader (S4c)
- **Supplementary Fig. 4c** (MOESM1 p. 9, page raster ≈ 224 dpi, crop 425–515 × 183–305 pt): TNNI3 relative expression
  (DMSO = 1.0), 409B2 (axis 0–4) and 1390C1 (axis 0–8), bars (mean ± SEM) for T112, T623, Combo with small open rings,
  n = 3 per group. Script `figures/s4c.py` calibrates each sub-panel from its five tick marks and tests the stand-alone
  rule as `s4b.py` does (a ring counts only as its own ring-shaped connected component).
- No ring stands alone (0 of 3 in all six bars): every ring is threaded by the error-bar line, sits on a cap or touches
  the bar outline, and axes, bars, error bars and rings form one connected component per sub-panel (the only small
  components over the bars are p-label glyphs). All six groups are not countable; 0 readings stored. Bar means not read.
- **DMSO is not plotted** (it is the reference, = 1.0), so the six DMSO groups have no figure values and stay listed by
  `figures-needed`; only the treatment groups are linked in figures.yaml (as for fig5c). Because the Dunnett tests need
  DMSO's per-experiment values too, no S4c p value can be checked from this figure even with all rings read.
- Judgement: a looser rule (remove error-bar lines first, as in s3b) might free some rings (e.g. the 409B2 Combo pair
  on the green fill), but not all 3 in any bar was evident, and it would not give the DMSO values anyway.
- The released workbook (zip MOESM4) was not opened for this panel (zip members are not addressable by data.yaml; see
  the record's version_note); it may hold the per-experiment values including DMSO.

## Figures and data reader (S4d)
- **Supplementary Fig. 4d bottom** (MOESM1 p. 9, page raster ≈ 224 dpi, crop 121–205 × 380–446 pt): cTnI/ssTnI
  relative ratio (vs DMSO), axis 0–5, bars (mean ± SEM) for T112, T623, Combo with small open rings, n = 3 per group.
  Script `figures/s4d.py` calibrates from the six tick marks and tests the stand-alone rule as `s4c.py` does. The top
  of the panel is western blot images (not read).
- No ring stands alone (0 of 3 in all three bars): one ring per bar sits on the upper cap, the other two are threaded
  by the error-bar line or touch the bar top; axes, bars, error bars and rings form one connected component (the only
  small components over the bars are p-label glyphs). All three groups are not countable; 0 readings stored.
- **DMSO is not plotted** (reference, = 1), so the three DMSO groups have no figure values; only treatment groups are
  linked in figures.yaml (as for fig5c, s4c). No S4d Dunnett p value can be checked from this figure.
- Released workbook (zip MOESM4, sheet 'Supp fig 4d', read in memory only): rows 'relative to DMSO' hold 3 values per
  group, DMSO = 1, 1, 1; their means (T112 ≈ 3.02, T623 ≈ 1.04, Combo ≈ 2.16) match the bar heights, so this panel
  plots the ratio itself, not ln(ratio) as Fig. 5c does. The T623 row of that block is labelled 'SKP2' in the workbook
  (label slip; the cTnI/ssTnI rows above it say T623). Not addressable by data.yaml (zip member), so not recorded.

## Figures and data reader (S4e)

- **S4e (Supplementary Fig. 4e): no individual points.** The panel is a histogram: grouped bars showing the number of
  cells (y, Count) in each cell-area bin (x, μm², bins 500 wide) for DMSO, T623 and T112. It has no per-cell or
  per-experiment markers, so it is recorded under `no_points` in figures.yaml and has no script.
- Released workbook (zip MOESM4, sheet 'Supp fig 4e', read in memory only, nothing stored): 300 per-cell areas per group
  (DMSO B3:B302, T112 C3:C302, T623 D3:D302; Exp. 1–3 marked in column A), which matches the legend's n=300 cells over
  3 experiments. The S4e_area values are all there, but data.yaml cannot address a zip member, so they are not
  recorded. These cells are the source for S4e_area once zip members can be addressed.
- Record note: unit S4e's `compares` (combo vs dmso), `method` (western blot of cTnI/ssTnI) and `p` (0.0363) appear to
  be copied from S4d; Fig. 4e shows DMSO/T112/T623 cell area by high-content imaging and prints no p value.

## Figures and data reader (S4f)
- **S4f (Supplementary Fig. 4f): no individual points.** Sarcomere length (μm, axis 1.0–2.5) as box-and-whisker plots
  for DMSO, T112, T623 and Combo (MOESM1 p. 9, middle right of the page raster); no per-image markers, so it is
  recorded under `no_points` in figures.yaml with no script, and no readings are stored.
- Released workbook (zip MOESM4, sheet 'Supp fig 4f', read in memory only, nothing stored): 15 values per group in
  B3:E17 (header row 2: DMSO, T112, T623, Combo), which matches the legend's n=15. They are in **nm**, while the figure
  axis is μm. Medians 1581 / 2103 / 1829 / 2120 nm match the box medians (≈ 1.58 / 2.10 / 1.83 / 2.12 μm). These
  cells are the source for all ten S4f groups once zip members can be addressed; until then no S4f Tukey p value can be
  checked.
- Record note: unit S4f's `n` says "n=300 cells over 3 independent experiments" and its method "high content imaging",
  which seem copied from S4e; the items' anchor (n=15 TEM images over 2 experiments, distance between Z lines) fits the
  panel and the workbook.

## Figures and data reader (S4h)
- **Supplementary Fig. 4h** (MOESM1 p. 9, page raster ≈ 224 dpi, crop 113–362 × 558–618 pt): two bar plots, Ki-67+ (%)
  (y 0–35) and Binuclei (%) (Ki-67- cells/Hoechst+) (y 0–15), bars DMSO, T112, T623 40 nM, 100 nM, 1 µM with open
  circles. Script `figures/s4h.py` reads both: each y axis calibrated from its inward tick marks plus the x axis (0),
  checked against the tick-label rows; bar mean = top outline, error = upper cap. Fig. 4g is flow cytometry dot plots
  (no values read).
- **No group is countable**: every group has circles that touch the error line, a cap, the bar top or each other
  (e.g. two DMSO Ki-67 circles hang from the cap, a T112 circle is fused with the error line, the three 1 µM circles
  sit on the bar top). Only bar means and upper error ends are stored (32 readings: 16 labels × mean/error, DMSO once
  per item); no points, so no S4h Dunnett p can be checked from the figure.
- Bar means read: Ki-67 DMSO 19.6, T112 7.36, 40 nM 26.2, 100 nM 15.7, 1 µM 8.74; binuclei DMSO 1.70, T112 6.97,
  40 nM 2.28, 100 nM 8.27, 1 µM 8.05. Released workbook (zip MOESM4, sheet 'Supp fig 4h', A1:F10, read in memory
  only, nothing stored): 4 values for DMSO and T112, 3 for each T623 dose (Exp.2 empty), matching the legend n; their
  means (19.6, 7.44, 26.3, 15.6, 8.74; 1.71, 7.06, 2.26, 8.28, 8.10) agree with the bar reads within ≈ 0.1. These
  cells are the source for all 16 S4h groups once zip members can be addressed (`cells` has no .zip reader).
- Record notes: unit S4h's context `test` (one-way ANOVA + Tukey HSD), `p` (‡P < 0.0001) and `definition` (sarcomere
  length between Z lines) look copied from S4f; the items say one-way ANOVA + Dunnett, which fits the legend's p values.

## Figures and data reader (S4i)

- **Panel read**: Supplementary Fig. 4i (supplement p. 9, lower right), `figures/s4i.py`, raster (one embedded page
  image, ≈ 224 dpi, read from a 300-dpi render). Three stacked bar plots (contraction velocity μm/sec, relaxation
  velocity μm/sec, conduction velocity (max) m/sec), each calibrated from its inward tick marks plus the x axis line,
  checked against the tick labels (misfit ≤ 0.7 px, added to the 0.6 px interval).
- **No group is countable**: stand-alone rings / printed n (DMSO, T112, T623, Combo): contraction 7/8, 1/8, 5/8, 4/10;
  relaxation 1/8, 2/8, 3/8, 1/10; conduction 0/3, 2/3, 0/3, 1/3. The rest are threaded by the error-bar line, sit on a
  cap or the bar outline, or touch each other, so only bar means and upper error-bar ends are stored (36 readings:
  18 labels × mean/error, DMSO once per item); no points, so no S4i Dunnett p can be checked from the figure.
- Bar means read: contraction 24.6, 25.5, 26.0, 25.1; relaxation 10.7, 17.8, 11.6, 17.6; conduction 0.340, 0.882,
  0.293, 0.727. Released workbook (zip MOESM4, sheet 'Supp fig 4i', A2:K39, read in memory only, nothing stored)
  holds every value (8, 8, 8, 10 per group for the top two measures; 3 per group for conduction, H4:K7); their means
  (24.5, 25.5, 26.0, 25.2; 10.8, 17.8, 11.7, 17.7; 0.342, 0.886, 0.294, 0.730) agree with the bar reads within ≈ 0.1.
  These cells are the source for all 18 S4i groups once zip members can be addressed (`cells` has no .zip reader).
- Record note: the legend says the top two measures were "examined over 3 independent experiments", but the
  workbook lists Combo's 10 samples under Exp.1–Exp.4.

## Figures and data reader (S6e)

- Panel read: Supplementary Fig. 6e (supplement p. 14), raster (≈ 223 dpi page image), script `figures/s6e.py`, read
  from a 300-dpi render; y axis 0–100 calibrated from its six tick marks, groups placed by the three category ticks.
- Not readable as points: all values lie below ≈ 11 % on a 0–100 axis, so the n = 9 dots per group crowd the bar tops,
  error bars and each other. Stand-alone dots found: DMSO 1/9, d8-17 dbcAMP 0/9, d10-17 dbcAMP 0/9 (pinned in
  EXPECTED). No group is countable; no readings stored; bar means not read.
- Released data: the workbook in MOESM4 (zip), sheet 'Supp fig 6e', B3:D11 holds all 27 values (9 per group,
  Exp.1–Exp.3 × 3; DMSO 0.8–9.83, d8 3.53–7.55, d10 3.76–9.98). These cells are the source for all four S6e groups
  once zip members can be addressed (`cells` has no .zip reader); no data.yaml row was written.
- Record note: the workbook headers read "DMSO dbcAMP d8-16" and "DMSO dbcAMP d10-16", while the legend and x labels
  say day 8 (or 10) to 17. The record follows the legend; the end day differs between the two sources.

## Vocabulary agent

- **Coded compounds.** T112 (structure printed) and T433, T623, T790, T746, T728, T220, T506 (codes only) are not
  in ChEBI 257; each became its own `adopt_own` treatment term so contrasts between them stay term contrasts. One
  generic "coded compound" term with a `code` qualifier was the alternative; it was rejected because contrasts on
  a text qualifier are not computed.
- **PKC inhibitor unnamed.** "protein kinase C inhibitor" maps to the ChEBI role class CHEBI:37700 (the paper never
  names the compound); it is a synonym there, so code matches it.
- **IWP-3** is absent from ChEBI (only IWP-2): own term `differentiation_factors:iwp_3`.
- **Reporter clones** #4-12-20, #8-5-3, #1-6-11 and their parent 1390D4 are absent from Cellosaurus: own terms,
  kept flat (no clone hierarchy); 409B2 (CVCL_K092) and 1390C1 (CVCL_UP48) adopted.
- **"chemical compound library"** (group `screen`, F2d) stands for 9048 compounds, one per well. Kept as one context
  (own term `treatment:compound_library_screen`) rather than flagged *several conditions*, because the item counts hits
  over the whole screen; a reviewer may prefer the flag.
- **"hiPSC-EmGFP+ CMs"** mapped to FACS with marker TNNI1-EmGFP. The FACS scope note excludes "a genetically encoded
  marker (genetic selection)", but genetic selection is defined by drug resistance; sorting on a fluorescent knock-in
  reporter fits FACS better. The value does not itself say "sorted"; the sorting is in Methods (flow cytometry).
- **"mCherry intensity"** is one wording for two methods (imaging after anti-mCherry staining, Fig. 2f; flow
  cytometry, Supp. Fig. 3b): mapped to `reporter_activity` (reporter TNNI3-mCherry), not protein fluorescence
  intensity, whose definition requires immunostaining.
- **"minimum derivative value of AP traces"**: new child of AP downstroke velocity because it is signed (negative);
  a value comparison with positive downstroke velocities would flip sign.
- **"cTnI/ssTnI relative ratio"**: new `protein_level_ratio` under protein level (the mRNA analogue,
  gene_expression_ratio, already existed); expressed_as fold, normalised_to DMSO.
- **"maximum conduction velocity"**: added qualifier `statistic` to conduction velocity; its standing key (from an
  earlier paper) does not yet require `measure.statistic`; the re-map checkpoint should consider it.
- **"replated cells"** as a platform maps to 2D culture; the words also describe the preparation (already *fixed* in
  those units, no contradiction), so no split request.
- **"binuclei (%) (Ki-67- cells/Hoechst+)"**: mapped to binucleated cell fraction as the paper names it; the
  Ki-67−/Hoechst+ proxy is unusual and is kept only in the note.
- **Not added as synonyms:** "roundness" (broader than cell roundness; construct outline roundness exists),
  "EmGFP"/"mCherry" (mapped to GFP/RFP with a locus qualifier, not new fluorophore terms), "protein extract" (the
  paper prints "Proteins were extracted", so no anchor holds the phrase).
- **SL10 feeder cells**: own hipsc_coating term; the paper does not say the feeder's cell type (REPROCELL SL10 may be
  MEF-derived), so it was not mapped to the MEF feeder term.
- No flags; no split requests.

## Formula agent

- **Seahorse partition not written out.** The methods say only "based on changes in OCR after addition of oligomycin,
  FCCP, or antimycin/Rotenone". Basal and maximal were written with the non-mitochondrial (antimycin/rotenone) rate
  subtracted, with the raw-rate readings as labelled alternatives; which measurement cycle of each phase was used is not
  stated. Basal maps to a proposed derived entry `mito_basal_respiration` (mito_stress_test_partition + sum_of_parts);
  maximal maps to `difference_from_reference`, since no library model states that FCCP gives the maximal rate.
- **No numbers to rebuild.** The OCR time courses (Fig. 5a, Supp. Fig. 4b left, Fig. 6c) are not read, and the bar
  panels are readings only (no printed outputs), so every respiration derivation is *cannot check*. Reading the time
  courses would let code rebuild basal, maximal and ATP from the curves.
- **Western blot ratio.** "cTnI/ssTnI relative ratio" (vs DMSO) read as (cTnI/ssTnI)_treated / (cTnI/ssTnI)_DMSO;
  densitometry, GAPDH use and whether DMSO is per experiment are not stated.
- **qPCR.** "Normalized to GAPDH ... DMSO as a control" written as a ratio of ratios; 2^-ΔΔCt (not named, Taqman) is
  the labelled alternative.
- **Software-computed measures** (maximum conduction velocity, contraction/relaxation velocity, roundness, Vmax) have no
  stated formula. Conduction velocity is recorded as no formula (completeness list); the others were not written as
  derivations because they are outputs of instrument software, not of other evidence items.
- Flow-cytometry percentages are treated as measured (gate fractions), not derived; they are bounded with
  fraction_bounds instead.
- No derivation looked wrong; nothing could be rebuilt numerically.
