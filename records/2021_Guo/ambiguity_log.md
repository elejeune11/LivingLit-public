## Record reader

- **Substrate stiffness: `substrate` or `mechanical_load`?** The paper calls substrate elasticity an "afterload". The brief gives stiffness as a `substrate` qualifier, but `mechanical_load` takes post or strip stiffness. I put stiffness in `substrate` (`PDMS-APTES-GA`, stiffness qualifier) so each fact sits in one field, and set `mechanical_load: afterload` at unit level for the stiffness units. Matching against post-stiffness afterload papers will need a person's decision on this.
- **Test per figure not printed.** Methods state one paper-wide rule: one- or two-way ANOVA with Holm-Sidak post hoc; two groups use unpaired Welch t. Where a figure names no test, I wrote that rule with "(Methods)". It is not always clear whether a unit used a one-way or a two-way ANOVA (e.g. Fig. 4J and 5 with day × stiffness).
- **S7 stencil removal** was "recorded before and after stencil removal" on the same tissues, so the design looks paired. The Methods' two-group test is unpaired Welch. I recorded the Methods' test and noted the paired design. The groups differ only in `time_point` (before/after removal).
- **Fig. 4J beat rate: P values conflict.** The legend assigns day-9 p = 0.029 to 30 vs 5 kPa. The text lists p = 0.029 at day 9 under 15 kPa. I recorded both pairs, each with a suspected error. Text-only pairs (day 1: 30 vs 5 p = 0.018, 30 vs 15 p < 0.0001) are recorded too. The figure brackets were not legible enough to settle it.
- **Duplicate P in Fig. S8.** p = 0.182 is printed for both the paced traction (Fig. 4I) and the paced stress (S8D). p = 0.861 is printed for two unrelated 5 kPa pairs. Both are flagged as suspected errors. The S8C axis says "Day 13" while the legend says day 16; also flagged.
- **Asterisk-only pairs** (Figs. S4A/C, S9, 6H) are written with the legend's threshold. The Fig. 6H and S4C brackets join two groups against one. I wrote each as two pairs and noted the bracket.
- **Fitted EC50s** (Fig. 1B: 1.205%; Fig. 1C: 5.08, 2.31, 7.85 μg/mL) are curve-fit outputs and are left out. FEA panels (Fig. 3, S6A, B, E) are model outputs and are left out.
- **Unlabelled ±** in the text (viability 79 ± 5%, sarcomere length 1.85 ± 0.07 μm) gets spread *not stated*, and the ± is recorded as kind `value`. For purity and tensile moduli, the matching supplementary figure says SD, so I used SD (legend).
- **Image-only tables and labels** (Fig. 2D, S2B, S5C, S8A, Fig. 1B p = 0.416, Fig. 4K p = 0.765/0.820, S2D p = 0.205, S3 flow percentages) are anchored `kind: unit`. Context anchors for APTES levels and C2C12 day 6 also come from image text.
- **Fig. 1B levels:** the APTES levels (0, 1, 5, 10, 20%) come from the S2B table. The Fig. 1B omnibus is assumed to span the same five levels.
- **S4 stiffness** is not stated in its legend. I used 5 kPa from the Fig. 2B legend ("different surface chemistry (5 kPa)").
- **S5 FN 5 μg/mL:** the supplement prints "5 g/mL" (μ lost in extraction). I used the same wording as Fig. 1, and S5 notes this.
- **Not recorded as values:** Wnt activation and inhibition durations. CHIR is given at day 0 and IWP-2 "exactly 48 h later", but no duration is stated, so the days are *not stated*. `cm_day_at_formation` is not stated; it would need computing from protocol durations. `number_of_lines` is not printed as a number.
- **No field for some conditions.** S6F shaft vs knob region has no field, so the groups differ only in `other_conditions` and code will find no contrast. The early-culture EB20 medium is a note on `cm_medium`.
- **F2EF** (TCP vs grafted PDMS morphology) is images only. I recorded it as a two-group measurement with `stated_direction: none`.
- **Missing files:** Videos S1–S4 (AVI) are named, but no item rests on them, so `missing` is empty.

## Figures and data reader (S2D)

- **No released data.** The record lists only the two PDFs. S2D values are in no table, so the figure was read.
- **Fig. S2D read (raster, SI p. 4, `figures/S2D.py`).** Blue per-sample markers over open bars with red error bars. The y axis (RFU) is calibrated from the five drawn tick marks (0–400); the tick labels are part of the image. Points: TC 10, unmodified PDMS 8, PDMS-APTES 9, PDMS-APTES-GA 8. The legend prints only n > 3, so the counts cannot be checked against a printed n.
- **Touching markers.** Two unmodified-PDMS squares (near 200 and 184 RFU) share one blended corner pixel. They merge at loose colour tolerances, so markers are found at a tight tolerance (25). There every marker is a separate blob of uniform area (squares 119–132 px, circles 82–91, triangles 43–61). I judged that each marker stands alone and kept the points.
- **Marker centre** is the centre of the blob's bounding box. For triangles this assumes the plotting software centres the symbol's box on the value. The centroid would differ by about 0.4 pt.
- **Bar means vs point means.** The means of the read points (107.4, 161.3, 159.9, 173.0) sit 1.4–3.7 RFU above the bar tops (103.6, 159.9, 158.5, 169.5). The bar outline is about 4 px (≈5.5 RFU) thick and the mean is taken at its centre. TC differs most, by about 2.7 px; its top edge is partly hidden by markers. Nothing was adjusted.
- **Error bar type is not stated** in the legend. (SD of points / bar)² ≈ 0.9–1.0 in every group, which is consistent with SD.

## Figures and data reader (S4)
- **Data first.** No table or released data file gives Fig. S4's values, so panels A and C are read from the figure. Panel B (beat rate) was not read: no listed item group needs it (S4B_br's test is not stated).
- **Figs. S4A and S4C read (raster, SI p. 7, `figures/S4A.py`, `figures/S4C.py`, shared `_s4.py` and `_util.py`).** Each y axis is calibrated from its drawn tick marks (A: 0–200 μm/sec; C: 0–25 μN). Group centres are the x-axis tick marks. Black error-bar lines are drawn over several markers, and two A black circles touch along the stem, so markers are fitted by shape instead of taken as blobs. A centre is feasible when an 11.5 px disc or square holds no white pixel and is at least half marker-coloured. Each cluster of feasible centres is one marker, and its half-height is added to the reading's interval.
- **Counts.** A: 5 / 5 / 5 (unmodified / APTES / APTES-GA). C: 5 black, 5 red. The legend states no n, so the counts cannot be checked against a printed n.
- **Judgement: touching markers.** In A, two unmodified-PDMS circles (≈153 and ≈145 μm/sec) meet only where their outlines touch, joined by the 3 px stem. Two APTES-GA circles (≈42 and ≈33) are cut by the lower cap. Each still fits as a separate disc (cluster ≤ 4.75 px), so I counted them as standing alone.
- **Not countable: S4C PDMS-APTES.** Two blue squares overlap into one 11 × 23 px block at the left of the bar, and their feasible cluster is 17.75 px tall. That group gives its bar only (mean ≈ 1.19 μN, upper cap ≈ 1.65 μN). The bar top and the cap are partly hidden under squares, and a 1 px seam in the cap is bridged, so treat its bar as approximate. The S4C_ga_vs_ap16 comparison therefore has points on only one side.
- **Printed values.** The A point means (130.97 and 80.92 μm/sec) agree with the text's 131 and 81 μm/sec (S4A_vel_text). The A unmodified bar top is read at 129.1, about 2.7 px below the point mean, because the bar line is 5 px thick. (SD of points / error bar)² is 0.5–1.0, consistent with the legend's "Error bar: SD". The lowest is 0.5, for C unmodified PDMS, whose bar is only ≈ 0.9 μN tall.
- **What the numbers enable.** "points to P" stays *cannot check*: the post-hoc family is built only from exact counts (vector readings or data), not raster readings. "n implied by error bar" has no printed n to compare against.

## Figures and data reader (S6F)
- **Data first.** No table or released data gives the S6F values (the record lists only the two PDFs), so the figure was read.
- **Fig. S6F read (raster, SI p. 9, `figures/S6F.py`, using `_util.py`).** The y axis "Stress Distribution (Pa)" is calibrated from its five drawn tick marks (0–4). Group centres are the red error-bar stems. Blue disc markers are fitted by shape (11 px). In the Knobs group the red stem runs through one marker (≈3.30 Pa) and the red lower cap through another (≈2.05 Pa), which splits each one's blue pixels into fragments. A fitted marker may therefore hold red pixels and red/blue blends, but not white or black. Black is forbidden because the shaft markers sit on the bar's top outline, and allowing it let their feasible centres slide along the line (clusters 5–9 px wide).
- **Counts.** Shaft 5, Knobs 5. Every cluster is ≤ 4.25 px and no blue pixel is left outside a marker. The legend states no n, so the counts cannot be checked.
- **Bar means vs point means.** The point means (0.753 and 2.781 Pa) sit about 0.035 Pa (≈2.5 px) above the bar-top centres (0.715 and 2.748). This is the same offset as in S2D and S4: the bar line is thick and the mean is read at its centre. (SD of points / bar)² is 0.8–0.9, consistent with "Error bar: SD". Nothing was adjusted.
- **Judgement.** The Knobs marker under the lower cap is located mainly from its top and bottom edges, which the cap leaves visible. Its interval includes the cluster's half-height (≈0.02 Pa).
- **What the numbers enable.** Welch points-to-P is *consistent within reading* against the printed p = 0.0016.

## Figures and data reader (F4FI)

- **Released data.** None: the paper ships only the main PDF and the SI PDF, and no table gives Fig. 4F–H's values. Panel I (paced) is not read because no check uses its items' readings (`figures-needed` does not list it).
- **Panels read.** Fig. 4F, 4G and 4H (main text p. 9, raster image embedded at 300 dpi) are read by `figures/F4F.py`, `F4G.py` and `F4H.py`, using the shared `_f4.py` (and `_util.fit_markers`). The y axis (0–80 μN) is calibrated from its five drawn tick marks, and the group centres are the x-axis tick marks. Blue discs (12.5 px) are fitted by shape. Red counts as disc fill because the red SD bars are drawn over the discs.
- **Countable groups.** A group is countable only when every disc stands alone: no two fitted centres are closer than 11.5 px, no cluster is wider than 8 px, and every blue pixel lies inside a fitted disc. Two groups pass: G 30 kPa (day 9) with 14 points and H 30 kPa (day 16) with 13 points. The other seven groups (all of F; G 5 and 15 kPa; H 5 and 15 kPa) have overlapping discs, so they give their bar only (countable false). The legend states n only for panel K (n = 5), so neither count can be checked against a printed n.
- **Judgement: cluster width.** The 8 px cluster limit was raised from S4's 6 px. One disc in G 30 kPa sits under the red lower cap, and because red counts as fill it can slide along the cap, which widens its cluster to 6.5 px. Its nearest neighbour is 17.8 px away. Overlap is therefore tested directly by centre distance.
- **Judgement: bar mean read at the top edge of the outline.** In both countable groups the outline is fully visible (6 px thick). There the centre of the line lies 0.6–0.7 μN (2.5–3 px) below the mean of the points, and the line's top edge matches that mean: 50.68 vs 50.65 μN and 15.00 vs 14.98 μN. Cap minus edge equals the SD of the points (17.10 vs 17.22; 6.67 vs 6.68), consistent with "Error bars: SD". I therefore read the bar mean at the top edge, not the centre. This departs from S2D, S4 and S6F, which read the centre and logged the same ≈2.5 px offset. That offset suggests the same drawing convention applies there.
- **Hidden bar tops.** Discs hide most of the top line in several groups (H 5 kPa shows one row of it). Where fewer than 6 rows are visible, the mean's interval reaches upward by the hidden rows. Nothing was adjusted after a check.

## Figures and data reader (F4J)

- **Released data.** None. The paper has no data or table files, and no printed table gives beat rates, so no `data.yaml` rows.
- **Panel read.** Fig. 4J (main text p. 9, raster image embedded at 300 dpi; crop 61, 398, 300, 528 pt) is read by `figures/F4J.py`. The y axis (0–2.5 Hz) is calibrated from its six drawn tick marks. The nine bars (days 1, 9, 16 × 5, 15, 30 kPa, left to right) are found from their side lines, which reach the x axis. Error bars are black and drawn over the markers. The legend says "Error bars: SD" and gives n only for K.
- **No points.** Beat rates are plotted at 0.1 Hz steps, so markers with equal values sit side by side and merge into rows. In every group at least one marker-coloured blob is wider than one marker (20–42 px against 11 px; the check is in code). No group is countable, so all nine give their bar only (countable false), and none of this unit's tests can be checked from points. If a figure without merged markers were ever substituted, the script raises an error rather than skipping the points.
- **Judgement: bar mean at the top edge of the outline.** I followed F4G/H, where the top edge matched the mean of the readable points. In J this cannot be checked, because no group has readable points.
- **Hidden bar tops.** Markers cover the top line in several bars. In 15 kPa day 9 a row of blue squares at 1.0 Hz covers it completely. There the edge is bounded by the white-free rows (310–315 px), giving a mean of 1.015 [0.992, 1.038] Hz. 5 kPa day 1 and 30 kPa day 9 are bounded over 2 rows. In two bars (5 and 15 kPa, day 1), markers hide one of the 4 rows of the upper cap, which widens the error interval by half a row.
- **Record.** The record carries the day-9 P = 0.029 legend/text conflict (30 vs 5 kPa vs 30 vs 15 kPa) as a suspected error. The bar means are 5 kPa 1.04, 15 kPa 1.02 and 30 kPa 0.89 Hz, so the figure does not settle which pair is meant.

## Figures and data reader (S8)

- **Data first.** No table or released data file gives Fig. S8B–D's values (the record lists only the two PDFs; S8A is an image table of mean areas and needs no figure reading), so the figure was read.
- **Panels read.** Fig. S8B, C and D (SI p. 12, one raster image embedded at 300 dpi in six strips; crops 312,80,470,190 / 152,196,310,302 / 312,196,470,302 pt) are read by `figures/S8B.py`, `S8C.py` and `S8D.py` through `figures/_s8.py`, which follows `_f4.py` (same drawing style: blue discs, open black bars, red SD caps) with this figure's disc size (11.5 px), group spacing and 0–200 Pa axis, calibrated from five drawn tick marks.
- **Points.** B 30 kPa 14 points, C 30 kPa 13, D 5/15/30 kPa 19/17/12. In B and C, 5 and 15 kPa discs overlap one another (centres closer than one disc, or merged clusters), so those four groups give their bar only (countable false). Legend states no n, so counts cannot be checked against n. B and C 30 kPa match the 14 and 13 points of Fig. 4G/H 30 kPa (same tissues, traction over area).
- **Checks against bars.** Point mean vs bar top: 105.6 vs 105.5, 43.6 vs 43.5, 45.0 vs 45.5, 58.0 vs 58.5, 42.5 vs 42.8 Pa. Point SD vs cap minus mean: 35.9 vs 36.3, 19.6 vs 19.5, 23.6 vs 22.9, 27.1 vs 26.3, 22.4 vs 21.9 Pa.
- **Judgement: disc on a stem.** In D 30 kPa one disc sits on the red stem and its feasible centres slide 7.5 px along it; `_s8.unexplained` counts blue pixels as explained within a disc of that whole segment (`_util.unexplained` uses the mean centre only and left one edge pixel, which would have made the group uncountable). The reading's interval includes the half-extent (±3.75 px, ±2.6 Pa); its centre (fitted 321.2 px) lies about 2 px below the disc's visible middle (319.2 px), so this point is within its interval but biased low by about 1.4 Pa.
- **Record.** The record's suspected error on S8C_15v5 says the S8C y axis reads "Day 13". Rendered at 600 dpi, it reads "Day 16 Traction Over Tissue Area (Pa)", which agrees with the legend; the flag looks mistaken (record not edited).
- **Cross-panel items.** S8C_*_d16vd9 take day 9 from S8B and day 16 from S8C; S8D_*_paced_vs_spont take paced groups from S8D and spontaneous from S8C. Each panel's entry lists only its own groups.

## Figures and data reader (F5)
- No table or released data gives Fig. 5 values (the SI has no Fig. 5 table; no data files). Panels C, D, E, F, H, I, J
  read as raster (one embedded 300 dpi image, p. 10) by `figures/_f5.py` with one settings script per panel. G not read:
  its item (F5G_omnibus) is not among the groups `figures-needed` lists.
- Markers: C-F red discs / blue squares / green triangles (9 px) with black SD bars; G-J blue discs (10.5 px) with red SD
  bars. Error bars are drawn over markers. A group gives points only when every marker stands alone (fitted by shape;
  no two centres closer than size - 1 px; no cluster wider than 8 px; every core marker pixel explained).
- Countable (points / no printed n anywhere in the legend or methods): C 5 kPa d9 17; D 30 kPa d16 18; F 30 kPa d9 20,
  5 kPa d16 15, 30 kPa d16 16; I 5 kPa 20; J 30 kPa 18. The other 28 groups are bars only (overlapping markers; in C
  30 kPa d9 a triangle is mostly hidden under the lower cap). E and H give no points at all.
- Judgements: triangles are read at their box centre and the interval extends size/6 down to the centroid; faint
  antialiased edge pixels (hue margin < 90) are not required to be explained; MAX_EXTENT 8 px because a disc under a cap
  slides along it (C 5 kPa d9, 7.5 px). Bar mean is the top edge of the bar line; readable groups' point means lie
  0.2-1.3 px below it (C 5 kPa d9 941.6 vs 958.4 RFU, the largest gap, may hide one marker under the bar top and stem).
  Point SDs match cap minus mean within 3 %.
- `_util.py` gained a triangle shape for `fit_markers`/`unexplained` (other panels unaffected; gate passes).

## Figures and data reader (Fig. S9)
- No table or released data gives Fig. S9's values (the record lists only the two PDFs), so the figure was read.
- Panels read: S9A (tau30, spontaneous), S9B (tau30, day 16, 1.5 Hz), S9C (tau50, spontaneous), S9D (tau50, day 16, 1.5 Hz).
  SI p. 13 is one 300 dpi raster image cut into nine strips. Crops: 140,90,284,182 / 370,90,465,182 / 140,205,284,298 / 370,205,465,298 pt.
  `figures/S9A-D.py` use `figures/_s9.py`, which follows `_f5.py` (same drawing style as Fig. 5C-J) with this figure's
  marker sizes (red discs 9.4 px, blue squares 9.5 px, green triangles 9.0 px; paced blue discs 12.3 px), taken from the
  core areas of isolated markers. E and F (tau75) are not read: the record gives them to Fig. 5F and 5J.
- Countable groups (no n is printed anywhere): A 30 kPa day 9 has 20 points. Their mean is 249.6 ms against a bar of
  251.4 ms, and their SD is 56.1 ms against cap minus bar of 55.7 ms. B 30 kPa paced has 18 points: mean 153.5 against
  153.8 ms, SD 24.9 against 24.3 ms. These match Fig. 5F/5J's counts for the same groups (20 and 18).
  Every other group has overlapping or touching markers, so it gives its bar only. C and D give no points.
- S9D 15 kPa: the upper red cap is hidden under discs, so the bar mean is stored without an error.
  `_s9.read_panel` allows a missing cap; `_f5.read_panel` raises.
- Not linked: S9_time_factor (the legend does not say which decay time, tau30, tau50 or tau75, the time factor
  p < 0.0001 refers to). S9_paced_vs_spont has no test printed, so it was not needed.
- The S9D panel title prints "Day 16 Ca2+ tau50 Hz" (no "1.5"). The 1.5 Hz comes from the legend.

## Figures and data reader (Fig. 6)
- No table or released data gives Fig. 6's values (the record lists only the two PDFs), so the figure was read.
- Panels read (main text p. 12, one 300 dpi raster image): 6C (nuclear alignment, crop 462,80,565,180 pt),
  6E (sarcomere organization score, 345,198,450,312) and 6H (cell cross-sectional area, 345,345,450,445).
  `figures/F6C/E/H.py` use `figures/_f6.py`, which reuses `_f5`'s axis, bar and cap helpers (same drawing style as
  Fig. 5G-J: blue discs with red SD bars). Discs measure 14 px in C and E and 11 px in H.
  `_f6` reads each disc at the feasible centres that cover the most blue. One 5 kPa disc in 6E lies partly under the
  bar-top line, and `_f5`'s cluster mean put it about 2 px too high, leaving an unexplained blue arc.
- 6E: 8 / 11 / 12 points (5 / 15 / 30 kPa). The legend states no n. Point means are 0.002614 / 0.003055 / 0.003560
  against bars of 0.002619 / 0.003061 / 0.003565. Point SDs are 0.000281 / 0.000693 / 0.000627 against cap minus bar of
  0.000282 / 0.000679 / 0.000625.
- 6C: the discs pile up near 1.0 in every group, so it gives bars only. The legend states no n. The 30 kPa bar-top line
  is wholly under its discs, so 30 kPa has no reading at all. Its SD caps are visible (1.006 / 0.951), but they were
  not used to stand in for the mean.
- 6H: n > 100 cells per group; the discs overlap, so it gives bars only. The discs cover the bar tops, and the top read
  is the topmost row filled across the bar. The bar means are 49.79 / 64.99 / 61.95 μm2, against SD-cap midpoints
  (a diagnostic only) of 49.03 / 64.61 / 62.33. The gaps are up to 0.8 μm2, wider than the stored interval.
- Fig. 6B and 6F were not part of this job (figures-needed did not list them).

## Vocabulary agent

- **PDMS surface chemistry as a qualifier, not terms.** Unmodified PDMS, PDMS-APTES and PDMS-APTES-GA (FN-grafted) map to
  `substrate:pdms` with a new text qualifier `surface_treatment`. Sylgard grades go to a new `formulation` qualifier, and
  a `stiffness` (stress) qualifier was added because the record's groups carry one. If surface grafting turns out to
  matter across papers, an `fn_grafted_pdms` child term would make it comparable by term instead of by text.
- **μHM** is a new platform term `platform:stencil_microtissue` under `engineered_3d`: a dog-bone tissue whose knobs
  adhere to the substrate. I mapped "micro-skeletal muscles" (C2C12 in the same stencils) to it as well. The label is
  about the format, so it does not say cardiac.
- **afterload → `mechanical_load:auxotonic`.** The elastic substrate is the load. I added no synonym, because "afterload"
  in other papers may mean other regimes.
- **Rate-corrected τ30/50/75.** These map to `rate_corrected_calcium_decay_time` with `level` printed as τ30/τ50/τ75.
  The paper defines τ30 as the return to 70 % of the maximum, so τ75 is the return to 25 %.
- **Sarcomere organization score → `sarcomere_power_score`.** The source is the same lab, and both are FFT peak based.
  This paper does give its method (the height of the periodic peak after background subtraction), while the term's scope
  says the formula is "cited but not given". I did not add the wording as a synonym, because it would sit next to the
  EM-graded `sarcomere_organisation_score` label (British spelling) and invite wrong matches.
- **Maximum twitch force / peak traction force → `twitch_force`.** Tissue force is traction stress integrated over the
  knob footprint (TFM). "peak traction force" was added as a synonym. "traction per unit tissue area" goes to
  `traction_stress` with `statistic` saying it is peak force over tissue occupied area.
- **Tissue occupied area.** F2D is tissue/mold area, so it maps to `tissue_projected_area` with expressed_as normalised.
  S8A is in mm², so it maps with expressed_as absolute. `region` was added to the term.
- **Integrated calcium flux** is a new term, `calcium_transient_integral`, with a free-form dimension `signal_time`
  (indicator signal × time). I am not sure about that dimension name.
- **Flags.** platform "cell adhesion assays" (not a context: it names an assay). time_point "prior to tissue seeding",
  "before/after stencil removal" (not a context: these are events, not time quantities. The S7 arms differ in whether
  the stencil is in place, a condition the reader may want in other_conditions or group labels). Measure "tissue
  alignment and sarcomere morphology" (several measures). Measure "calcium decay times" (several measures: τ30/50/75
  together).
- **Split requests.** cell_types "C2C12 myoblast" → C2C12 to cell_line. cm_medium "RPMI/B27c" and "RPMI/B27 with insulin"
  → B27 to supplements (the supplements value lists no B27).
- **Possible reader issues.** cell_line "WTC" matches the parent line GM25256 (CVCL_Y803), but the paper uses the
  GCaMP6f knock-in WTC clone, which has its own accession in the vocabulary (CVCL_E6IL). The S2FG/S5 units (C2C12) have
  species *not stated*, but C2C12 is a mouse line. The S1 unit (tensile tests on PDMS only) has temperature
  *not stated*, where *not applicable* may fit.

## Formula agent

- **S8 stress outputs are readings only.** Fig. S8 prints no stress values, and an output must be a value path, so the
  per-group `s = F/A` derivations (F4G/F4H traction readings over the S8A average area) report rebuilt values without a
  verdict. By eye they track the S8B/S8C readings (e.g. 30 kPa day 9: 105.5 rebuilt vs 105.5 read; 5 kPa day 16: 33.1 vs
  36.6). The spec does not say how to judge a derived value against a reading; a `reading` output would make these checkable.
- **Own area or average area.** S8A prints one average area per day over the stiffness groups; whether each tissue was
  divided by its own area is not stated, so A is `kind: not stated` with labelled alternatives. The P checks along a
  constant scaling (S8B vs F4G, S8C_15v5 vs F4H_15v5) all agree in significance. The day-16-vs-day-9 S8C items are left
  out of the pair-level derivations because A differs between the two days.
- **S2B normalised intensity does not follow one linear map of the printed gray values.** With white = 0 and black = 1
  set by references, the intensity should be affine in the mean gray value, but the printed pairs (198.0 → 8.36 %,
  144.8 → 28.94 %, 118.5 → 39.63 %, 100.5 → 45.52 %, 97.0 → 49.54 %) give slopes of 0.39, 0.41, 0.33 and 1.15 %/gray. If white
  and black were 8-bit 255 and 0, a0 would be 22.4 %, not 8.36 %. Possibly the references were per image, or the means were
  taken per sample (observation for code; gw and gb are not stated, so code cannot rebuild these).
- **Fridericia units.** Fridericia's formula is named (ref. 40), but the units of the duration and the RR interval are not
  stated (the correction is not unit-free), and neither are the uncorrected times or the beat interval of each calcium
  recording. All 25 rate-corrected items are *cannot check*.
- **Not recorded as derivations:** TFM traction (Boussinesq/Cerruti inverse, beyond closed form), maximum RMS
  contraction velocity (optical flow), beat rate from the force traces, sarcomere length (median of 8 regions of
  peak-to-peak distances), and the FEA panels of S6. Calcium flux (time integral) and nuclear alignment
  (|cos(θtissue − θnuclei)|) are recorded as `no_formula`: the formula checker has no `cos`, and the paper's alignment index has no textbook entry to cite.
