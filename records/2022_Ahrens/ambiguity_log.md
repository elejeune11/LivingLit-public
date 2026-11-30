## Record reader

- **Building block (aOBB vs spheroidal OBB) has no field.** The paper's central contrast is a macrofilament printed from anisotropic vs spheroidal organ building blocks. I wrote it as a `platform` qualifier (`building_block: aOBB | spheroid`), with sheet alignment (`alignment: parallel | perpendicular`), print pattern (`pattern`) and print speed (`print_speed`) as further platform qualifiers, so code can see the contrast. A `building_block` or `print_architecture` field would fit better.
- **Sets stated across sentences.** `differentiation_factors` (CHIR + iWR1), `dissociation_reagent` (CollagenaseB + TrypLE Express; CollagenaseB + papain for flow) are stated in separate sentences that no single ≤30-word quote spans. I gave them an inline anchor on one sentence plus a note instead of a `context_anchors` entry; the inline anchor does not hold every member. Substrate: bioink is "gelatin + fibrinogen" (polymerised to fibrin); the aOBBs themselves are formed in collagen I, written as qualifier `building_block_gel: collagen I`.
- **Days.** Macrofilament days are counted from printing (`counted_from: printing`), aOBB days from seeding. Days printed only as axis labels (d5, d9, d11, d13; S4 d1–d7) carry an inline `kind: unit` anchor. F4a/c: legend and axis say Day 0, text says Day 1 after printing; recorded Day 0 with a suspected error on the context value and the item, and a cross-reference.
- **Not stated though obvious.** `preparation` for force/CV/pacing (intact tissue) and `mechanical_load` (tissues between pillars) are never worded in the text, so they are *not stated*. `wnt_activation_days` is not printed as a duration (CHIR Day 0, removed Day 2), so *not stated*, not computed. `insulin_day` is by reference to [41] ("following the protocols described in prior work"); `purity` is printed only inside unlabelled flow dot plots (Fig. S2), so *not stated*.
- **Isoproterenol (F5d,e)** is the same sheets before and after; I put only `treatment` in the groups (none vs isoproterenol 10 × 10−6 m) and left `time_point` *not stated*, so the pair is not a treatment × time confound. Paired or unpaired t-test is not stated.
- **Ratios printed without a printed pair.** "threefold higher contractile force" per CM (F4e) is printed for all days at once; it is not attached to any pair and lives only in claim C22. "more than twice" (F5c) is read as Day 1 ("After Day 1 in culture"), between parallel and perpendicular d1.
- **Pairs with no mark.** F3g Day 7 (surface, core) and S13c are in a panel whose legend names a test, but no mark is printed: recorded as pairs with `p: not stated`.
- **Fig. S12c** (pillar E, L, a, r) is an image-only table; recorded as unit S12 with micro- and macro-pillar groups, every cell-culture field *not applicable* (species and atmosphere overridden per item). These are derivation parameters for force (Euler–Bernoulli, formulas printed in S12c), left to the formula agent.
- **Suspected errors not attached to any item:** Fig. S8 panel (c) is labelled "Day 0, Control" in a series that should run Day 0/4/7; the ROCK inhibitor is named Y-27635, Y-27653 and Y-27632 in different places; Methods say *all* aOBBs were pre-incubated in Y-27632, while Fig. S4f shows a control without it.
- **Not recorded:** Fig. S2 dot-plot percentages (image text, columns unlabelled); Fig. S10 images (Cx43, N-cadherin; claim C18 rests on no item); design counts (1050 micropillar wells, ≈10 000 aOBBs per experiment); Fig. 4a,b activation maps beyond CV; Fig. S14c images.
- **Movies.** Movies S1–S8 are not in the folder; only Movie S6 (pacing at 3 Hz) underlies an item (F4g_capture_3Hz), so only it is listed in `missing`. The text cites Movie S5 for pacing, but the Movie 5 legend describes spontaneous contraction of a control (cross-reference).

## Figures and data reader (F3)

- **Panel read:** Fig. 3g, Day 0 surface only (`figures/F3g_rv.py`, raster; groups ctrl_d0s, aobb_d0s of item F3g_rv_d0s). No table, supplement or released data gives these values; the paper has no data files.
- **No points:** at Day 0 the markers do not stand alone (control circles overlap each other and the mean bar; aOBB squares overlap in pairs), so `countable: false` and only the mean bar and upper error cap are read: control 0.0384 (cap 0.0618), aOBB 0.147 (cap 0.201). Ratio of means ≈ 3.8, against the printed "roughly threefold".
- **Error bar:** taken as mean ± SD from the Statistical Analysis default (the Fig. 3 legend does not say); upper and lower caps are symmetric about each mean within 1 px. The aOBB upper cap lies across an aOBB square's edge; it is read in a column band (right of that square's edge) where only the cap is dark.
- **n not printed** for Fig. 3g; nothing to check counts against. Visible markers (by eye, not a result) are about 6–7 per Day 0 group.
- **Calibration:** y axis from five raster tick marks (labels 0.0–0.8 printed as image text, so values are assigned bottom to top); the 0.8 tick is the top frame line, giving a misfit of about 0.003 that is added to every interval.
- Day 7 surface and core pairs (F3g_rv_d7s, F3g_rv_d7c) were not in this job's list and are not read.

## Figures and data reader (F4df)

- **Panels read:** Fig. 4d (force, µN), 4e (force per input CM, nN) and 4f (specific force, mN/mm²) in one vector script, `figures/F4df_force.py`. It returns 18 labels, one for each item group figures-needed listed. No table, supplement or data file gives these values.
- **No text layer:** the tick labels are drawn as glyph paths, so the script holds the printed label values. Positions come from the tick-mark rectangles; the calibration misfit is under 0.01 of an axis unit and is added to every interval.
- **Points:** each marker is its own vector object (grey circles = control, green squares = aOBB), so overlapping markers are still counted. Counts are the same in d and e: control 10/9/7/6 and aOBB 16/16/12/12 (d1/d3/d5/d7). In f: control 4, aOBB 12. n is not printed for d–f, so no count can be checked against a legend. In f, control d7 has 4 tissues against 6 in d and e; the paper does not say why.
- **Means:** the black bar is the mean (the legend for d says "bar presented as mean"; e and f are assumed to be the same). The means of the points agree with the bars (force aOBB d7: 45.40 vs bar 45.40; control d1: 3.20 vs 3.27). d–f have no error bars.
- **Ratio:** the f means give 0.0722 / 0.0325 ≈ 2.2, against the printed "twofold".
- One aOBB d3 marker sits on the zero line (force −0.0095 µN, per CM 0.0001 nN); kept as read.
- F4d_force_time_aobb (aobb_d7 vs aobb_d1) was not in this job's list. In figures.yaml, the aOBB d1 and d7 labels are linked only to F4d_force_d1 and F4d_force_d7.

## Figures and data reader (F5de)

- **Panel read:** Fig. 5e (`F5e_frequency`, vector, p. 7): contraction frequency in Hz for Parallel (`base`) and Isoprot. (`iso`), item F5e_frequency_iso. No released data or table gives these values. There is no text layer, so the tick values are the printed labels 0.0–1.5 and their positions come from the left tick-mark rectangles (the calibration fits exactly).
- **Points:** each marker is its own filled square object (green = Parallel, black = Isoprot.), 4 per group. n is not printed for e (the legend's "n = 4" belongs to c), so the count cannot be checked against a legend. Three Parallel markers sit side by side at the same height (0.866 Hz).
- **Means and SD:** the top of the open bar is the mean and the upper cap is mean + SD (legend: mean ± SD). The means of the points agree with the bars (Parallel 0.850 vs 0.852; Isoprot. 1.083 vs 1.086).
- **Panel d** shows two example displacement traces (before and after isoproterenol). It gives no group values and was not read.
- The record does not say whether the t-test was paired or unpaired, and the figure does not link points between the two groups.

## Figures and data reader (S4d)

- **Panel read:** Fig. S4d (`figures/S4d_force.py`, raster, supplement p. 5): aOBB force on Day 3 in µN, group `aobb` of item S4d_force. No table or released data gives these values (the paper has no data files).
- **Calibration:** the supplementary figure is one embedded image (~200 dpi native, no text layer), so tick values are the printed labels. Positions come from the inward tick marks at 20, 40 and 60, with the x-axis line used as the 0 tick (it has no separate tick mark). The unlabelled top frame edge is dropped. The four marks are evenly spaced within 0.5 px.
- **Points:** 5 open circles, matching the legend's "n=5 separate experiments". They do not touch one another, but two touch the error-bar line and one touches the x-axis line, so they are found by ring-template matching (dark ring, light interior) rather than connected components. Values: 28.54, 7.085, 7.078, 3.392, 1.861 µN.
- **Means and SD:** the bar top (mean) reads 9.588 against a points mean of 9.592. The upper cap reads 20.40, so mean + SD gives an SD of 10.81 against a points SD of 10.84 (legend: mean ± SD).
- **Judgement:** treating markers that touch lines but not each other as "standing alone" for counting. Also, one point (28.5) is about 3× the others; it is kept as read and not marked suspect.

## Figures and data reader (S4e)

- **Panel read:** Fig. S4e (`figures/S4e_force.py`, raster, supplement p. 5): aOBB force on Day 3 in µN for groups `aobb`, `rocki`, `wash` (items S4e_force_aobb/_rocki/_wash). No table or released data gives these values (the paper has no data files).
- **Calibration:** same as S4d. Tick values are the printed labels 20, 40, 60, positions are the inward tick marks, and the x-axis line is the 0 tick. The top frame edge is dropped.
- **No points:** the legend gives n=10 aOBBs per group, but no group's markers all stand alone. Circles and triangles overlap one another and the bar tops, and the ten +ROCKi squares fuse into one black block on the x-axis line. So no points are returned (countable: false), the counts cannot be checked against n, and no check is enabled.
- **Bars (mean ± SD, legend):** aOBB mean 28.46, upper cap 34.34. +Wash mean 28.08, upper cap 36.24. The lower caps (not stored) read about 22.6 and 20.2, which agrees with symmetric SD.
- **+ROCKi:** the bar top is hidden inside the block of squares, so no mean is stored. Its error bar is a short vertical line with no visible cap. Its upper end is the line's top edge (3.49 µN), with the interval widened by one stroke width (3 px). Judgement: the cap is taken as absent or too short to resolve.

## Figures and data reader (S7)

- **Panel read:** Fig. S7a (`figures/S7_density.py`, raster, supplement p. 8): cell density on Day 0, axis "Cell Density (x10^6 cell/mL)", groups `ctrl` and `aobb` of item S7_density. No table or released data gives these values (the paper has no data files). Panels b and c are images (no values).
- **Calibration:** one embedded image (~220 dpi native, no text layer); tick values are the printed labels 0, 100, 200, 300, 400, positions are the five raster tick marks.
- **Points:** 5 black circles (control) and 5 black squares (aOBB), matching the legend's "n=5 tissues from 3 separate experiments". No marker touches another, but some touch the error-bar line or the bar's top outline; the black mask is opened with a 4 px disk (lines ≤5 px, markers ~20 px at 300 dpi) so each marker is one blob. Control: 341.9, 251.0, 234.8, 228.8, 220.9; aOBB: 201.9, 152.8, 148.5, 142.9, 125.9.
- **Means and SD (legend: mean ± SD):** control bar 255.6 (points mean 255.5), cap 305.2 (points mean + SD 305.1); aOBB bar 154.1 (points 154.2), cap 182.4 (points 182.7).
- **Extra group:** figures-needed listed only `ctrl`; `aobb` is read too because the record flags the text value ">200 × 10⁶ cells mL−1" for the aligned (aOBB) macrofilament. The figure gives aOBB 154.1 (all five points ≤ 202) and control 255.6, so the printed ">200" fits control, not aOBB. This supports the record's suspected error.
- **Shared parts could not:** the audit's "against readings" check returns cannot check, because the printed unit `cells mL−1` (value '>200 × 10⁶') and the axis unit `×10⁶ cell/mL` are read as different quantities. unit_of_value is kept as printed on the axis, not rewritten to make the check run.
- **Judgement:** markers that touch lines but not each other are treated as standing alone (countable true), as for S4d.

### Fig. S13a,b (S13_composition)
- **Panels read:** S13a (live cells per filament) and S13b (live CMs per filament), raster (one embedded image, no text layer), suppl. p. 14; each panel calibrated from its own four tick marks (0, 200000, 400000, 600000). Panel c (hNDFs) not read: figures-needed did not list it.
- **Points:** 5 squares (control) and 5 circles (aOBB) per panel, matching the legend's n=5. No marker touches another; some touch error lines, caps or bar outlines, so the black mask is opened with a 4 px disk before taking blobs (countable true, as for S7/S4d).
- **Means and SD (legend: mean ± SD):** the points' means agree with the bar tops (a: ctrl 394.2k vs bar 394.4k, aOBB 229.1k vs 229.5k; b: ctrl 317.5k vs 318.7k, aOBB 173.7k vs 173.8k); for a ctrl, mean + SD of the points is 523.6k vs cap 523.7k.
- **Text value:** b gives aOBB/ctrl ≈ 0.55 (about 45 % fewer CMs), consistent with the printed "roughly 50% fewer".
- **Judgement:** the axis titles print no unit; unit_of_value is written as "cells per filament" from the title wording.

## Vocabulary agent

- **Wrong earlier match, not fixable by an edit:** `platform 'cardiac tissue sheet'` (Fig. 5 groups) is matched by code to *detached multilayer cell sheet* (`platform:detached_cell_sheet`) through an earlier paper's synonym. Here the sheets are bioprinted from aOBBs on macropillars, not detached cell sheets. Edits only add, so this goes to the re-map checkpoint (a narrower term or a person's decision on that synonym).
- **Y-27635:** the paper prints "Y-27635" (and once "Y-27653") for the ROCK inhibitor that the supplement names Y-27632. ChEBI has no Y-27635. The name is not corrected: `supplements 'Y-27635'` maps to the broader class CHEBI:50925 (EC 2.7.11.1 inhibitor), with `no_ontology_term`. The reader already labels the 10 mM concentration a suspected error.
- **BJFF:** Cellosaurus has only BJFF.6 (CVCL_VU02). The paper does not name a clone, so I made the own term `cell_line:bjff` rather than adopt the clone.
- **hNDFs → CL:0002551 *fibroblast of dermis*:** CL has no neonatal dermal fibroblast, so the synonym is narrower than its term (neonatal is lost).
- **Flag (not a context):** `time_point 'after washing'` (S4e). It is not a time, and it names a washout of Y-27632. This belongs with treatment (for example a washout qualifier) or in other_conditions.
- **New platform terms:** *bioprinted tissue* (under 3D engineered tissue, qualifier geometry), *bioprinted macrofilament on macropillars* (under bioprinted tissue) and *aOBB* (under 3D engineered tissue). The paper never states how many pillars hold a macrofilament or an aOBB, so neither goes under *tissue between two pillars*. One parent was needed: fabrication (printing) was chosen over anchoring.
- **S12 pillars:** `micropillar array` and `macropillar platform` are cell-free devices measured for modulus and dimensions. I mapped them to `platform:cell_free_device_chip` (device qualifier). That term's definition is about compound uptake, so the fit is loose. The measures (elastic modulus, device pillar dimension) keep them apart anyway.
- **(-)Glucose → metabolic selection:** the S2 key gives no substrate, so lactate is not assumed for this group. Reading "(-)Glucose" as glucose-free purification (versus "Standard") is a judgement.
- **aOBB stability (%) → anchor detachment:** the share of aOBBs still on their pillars (the complement of the share detached). There is no expressed_as for a complement.
- **aOBB length → tissue length:** this is length over minutes after harvest (compaction), not a beat phase. The term's `phase` qualifier is left out.
- **Normalized displacement (Fig. 4h) → post deflection, expressed_as normalised:** what the displacement is normalised to is not stated in the record or legend.
- **New measures:** *primary orientation angle* (peak angles, e.g. 45°/135° chevrons; distinct from the mean angle) and *cells per tissue volume* (Fig. S7, cells mL−1). Both have loose standing keys.

## Formula agent

- **Force formulas are only in the Fig. S12c image** (F_A = x·6EI/(a²(3L−a)) for micro-pillars, F_B = x·3EI/L³ for macro-pillars, I = πr⁴/4). Image text can't be anchored, so the force derivations anchor on the legend's "Euler-Bernoulli beam theory" and the I steps have anchor *not stated*. Proposed `cantilever_point_load_force` (derived: hooke_spring + cantilever_point_load_stiffness) for F_A. Deflections x are never printed, so no force can be rebuilt.
- **Micro-pillar load height a is printed as a range (279–505 µm).** The schematic shows a different height on Days 1, 3 and 5, and the a used for the Day 3 S4d/S4e forces is not stated. The derivation uses 279 µm, with both ends given as labelled alternatives.
- **Slender beam:** r/L is 78/558 = 0.14 (micro) and 0.75/6 = 0.125 (macro), so the posts are short and thick. I reported the values without a numeric limit, for two reasons. The library gives no threshold. Also, code's `limit.ratio` divides the printed numbers without converting units (the macro r is in µm and L in mm), so a limit there would give a false verdict. **Gap for code:** limit ratios should be unit-aware.
- **Outputs that exist only as readings can't be judged.** Force per CM (Fig. 4e) was rebuilt as F(4d reading)/N(S13b reading). It matches the 4e readings to about 1 % in all 8 groups (e.g. aOBB d1 0.0520 vs 0.0518 nN). Code doesn't compare them, because `output` must be a record value. The text's "threefold higher" per-CM force (≈0.26/0.087 on d7) is not a record value.
- **Number words don't parse.** "roughly threefold" (rebuilt 3.83 from the Fig. 3g readings) and "twofold" (stress, rebuilt 2.23) give "no single value". The text cites Fig. 3b–d for the threefold, but the means are in Fig. 3g. For the "50% fewer" CMs, the rebuilt value is 45 %, judged consistent.
- **Specific force (4f):** the cross-sectional area is never stated. The F/A steps can't be rebuilt. The force and stress readings imply A ≈ 0.63 mm² for aOBB on d7 (an observation, not a check).
- **Unstated methods, not in the library:** the resultant vector length (CircStat, no_formula) has no entry. The library maps exist but no inputs are stated for CV from activation maps, contraction frequency, normalised displacement (normaliser not stated), nanoString fold change ("fold change" appears only on the S11 axis; normalisation not stated) and cell density (imaging window volume not stated).
