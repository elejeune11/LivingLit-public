## Record reader

- **A cell-free (sham) patch inherits the paper's cell fields.** The sham arm is an acellular fibrin patch, but
  `cell_line`, `transgene`, `purity`, `differentiation_factors`, `seeding_density` and the rest sit in
  `default_context`, and a group may not override a field the default holds. I distinguished the sham groups by
  `platform: cell-free patch` and `cell_types: none` only (both pulled out of the default into unit and group
  contexts); the remaining cell fields formally resolve for the sham groups too, which is wrong for them. The
  schema has no "this group has no cells" short of moving every cell field out of the default into all 26 units.
- **Two molecules of one set stated in two sentences.** `differentiation_factors` is "CHIR 99021 + WNT-C59", but no
  single sentence names both, so no one quote holds the value's words. I gave the value its own inline anchor (the
  CHIR sentence) and anchored each molecule through a dose qualifier, so both are anchored. A set spanning sentences
  has no clean place in `context_anchors`.
- **Which asterisk belongs to which bar.** Fig. 1E/1F, 2E and 3C print their thresholds in the legend but the
  asterisks and their brackets are only in the image. I read the brackets from the panel to decide which pair each
  P belongs to (e.g. F3C: * on week 1 vs day zero, ** spanning to week 4) and said so in each item's note.
- **What the Fig. 2E P values are against.** The text gives "2 weeks ... P < 0.05" and "a further reduction from 2
  to 4 weeks (4 weeks ... P < 0.001)" without naming the reference; the 1-way ANOVA is "relative to day 0" and the
  panel's brackets start at Day Zero, so I wrote both items against day 0.
- **What the 10.04% ± 3.1% FAC improvement is a difference of.** The sentence attributes it to the EHT-treated
  group without a comparison. I recorded it as a `difference` value on the patch group at follow up (not `between`,
  which would pick a pair the paper does not print) and wrote the significant pair as patch vs sham at follow up,
  from the position of the ** in the panel.
- **Which test for which panel of Fig. 1.** The legend says "2-way ANOVA and unpaired Student's t test were the
  statistical methods used" for the whole figure. I wrote that whole phrase as the test of every Fig. 1 item.
- **Early and late are defined three ways.** Text: early 4–14 days, late 29–42 days; Fig. 1 legend: "<2 weeks" and
  ">4 weeks"; Supplemental Methods: "early (4-14 days) or late (>28 days)". I used the text's days and noted the
  others on the group.
- **Contraction kinetics have no groups.** Fig. 1F's amplitude and time-to-peak panels plot a time course with no
  printed values, no test and no stated pacing frequency (the Methods list 0, 1 and 2 Hz). I made them a unit with
  no groups and two measurement items; the plotted days are not written as groups because the paper prints none.
- **Weeks after implantation are `time_point`, not `day_of_measurement`.** They are not culture days, and the
  culture day at explant is never stated, so `day_of_measurement` is *not stated* for every in vivo unit.
- **Whose species an in vivo unit is.** Retention, alignment and proliferation measure the human graft cells;
  capillary density and immune infiltration measure host-derived cells; echo, telemetry and arrhythmia measure the
  rabbit heart. I set `species` per unit accordingly rather than paper-wide.
- **`preparation` for in vivo measurement.** No sentence says "intact tissue"; I used only wordings the paper
  prints ("fixed", "Langendorff-perfused heart", "explanted heart") and left echo and telemetry as *not stated*.
- **Proximal and distal zones of the patch** fit no field; they are `other_conditions` on each group of Fig. 3D and
  Supplemental Figure 1, so those groups differ in no field.
- **S8's P values disagree.** The text gives P > 0.05 (control) and P < 0.001 (MI); the supplemental legend prints
  "P<0.02, P<0.001" without saying which panel each belongs to. Both are recorded (the legend's under `p_values`).
- **Two analysis software for optical mapping** (QRecord in the Methods, Optiq in the Supplemental Methods),
  recorded as a suspected error on the item rather than resolved.
- **Image-only content I could not record:** the arrhythmia inducibility scoring table in the Supplemental Methods
  is an image with no extractable text, so the score's definition is kept as a by-reference to Bélichard 1994;
  Figure 7 (the in vivo timeline) and the qualitative staining panels (Fig. 1C/D, 2A–D, 3A/B, 5A–F, 6A/C images)
  carry no measurement and are not units. Supplemental Videos 1–4 are named but absent from the folder; no item
  rests on them, so they are not in `source.missing`.
- **Other studies' values in the Discussion** (Gao's 4 × 2 cm patches, 4 million cells, 10% engraftment) are kept as
  attributed claims and citations, not as groups; only ">2000 capillaries/mm2" for normal adult myocardium, which
  the paper compares its own measurement to, became an other-study group.

## Figures and data reader

- **Fig. 1E (unit F1E), script `figures/f1e.py`, raster.** The whole of Figure 1 is one embedded image (about
  300 dpi), with no vector objects or words. Released data: none (the paper folder holds only the PDF and its
  supplement), and no table prints these values.
- **No points counted.** In all six groups (time to peak, 50% and 75% decay; Early and Late) the markers touch the
  mean line, the SEM caps or each other, so no group's markers all stand alone. Points are not read
  (`countable: false`); only the mean line and the upper SEM cap are read. So no check that needs individual points
  can use this panel. By eye there seem to be 5 Early and 6 Late (TTP), 5/5 (50%) and 5/6 (75%), but values judged
  by eye are not results, and the record prints no n for F1E (the legend's n = 6 is for the contraction kinetics in F).
- **Merged SEM caps.** For decay50_late and decay75_late the upper cap is drawn into the mean line. Its reading
  takes the cap centre one line-thickness below the top of the merged block, and its interval spans from that top
  to the mean line.
- **Tick values** (0.0–0.5 s) are raster text, written into the script as printed. Tick positions are measured.

### Fig. 1F (unit F1F)
- **Half maximum panel read, bar only** (`figures/f1f_halfmax.py`, raster). Early's three outer markers sit on
  the lower SEM cap and against the upper cap; Late's markers touch the upper cap and whisker and its two lowest
  squares touch each other. No group's markers all stand alone, so no points are counted (countable false) and
  the legend's n = 4 early, n = 8 late cannot be checked against a count. Read: mean 0.009539 / upper SEM 0.0108
  (early), mean 0.01384 / upper SEM 0.01489 (late), Arbitrary units.
- **Early's mean line is twice as thick** (6 rows at 300 dpi vs 3 for Late): a doubled line or markers hidden on
  it. The mean is taken at the block centre with an interval wide enough for any single line inside the block.
- **Average curve of alignment not read** (F1F_alignment_curve): mean curves with SEM bands, no individual
  points; recorded in `figures.yaml: no_points.F1F`.
- No released data or table gives these values. Tick values (0.000–0.020) are raster text, written as printed.

### Fig. 2E (f2e, raster)
- Read Day Zero, Two Weeks and Four Weeks: mean line and upper SEM cap (Day Zero mean only). Read means 99.8, 45.5,
  23.3 match the printed 100%, 45.5% and 23.3%; read SEMs (cap minus mean) 17.0 and 6.7 vs printed 17.1 and 6.8.
- **Points not counted** (countable false): Two Weeks shows 5 triangles for the printed n = 6 (one presumably
  under the grey bar); Four Weeks diamonds sit on both SEM caps and on the x axis (7 expected). So no points are
  stored and no check can use individual values from this panel.
- **Panel bracket vs text for Two Weeks**: the panel draws an "NS" bracket from Day Zero to Two Weeks, while the
  Results print "45.5% ± 17.1%, P < 0.05, n = 6" for 2 weeks (item F2E_w2 records P < 0.05 against day 0). Flag for
  the record reader: the two disagree, or the sentence's P is against another group.
- One Week and Three Weeks were not read (not in this job's item groups). No released data or table gives these values;
  tick values (0–120) are raster text, written as printed.

### Fig. 3C (f3c, raster)
- Read Day Zero and Week Four (groups of F3C_w4). Week Four: mean 174.2, upper SEM cap 219.2 /mm2 (SEM ≈ 45);
  no printed week-4 mean or SEM to check against. Day Zero: −0.76 (interval −9.8 to 8.3), consistent with the
  printed 0 (F3C_w1).
- **Points not counted** (countable false): at Week Four 7 triangles are visible for the printed n = 7, but two
  sit on the SEM stem between the caps and the mean line; at Day Zero the dots touch each other and the x axis
  (the record prints no Day Zero n). No points stored, so no check can use individual values from this panel.
- **Day Zero has no mean line or error bar** distinct from the x axis; its value is the vertical centre of the
  marker row, its interval the dots' full row block.
- No released data or table gives these values; tick values (0–500) are raster text, written as printed. The
  legend's n (week 1 n = 3 … week 4 n = 7) follows panel D's description but is read as applying to C too (record's reading).

### Supplemental Figure S6 (figure s6e)
- Panel E (supplement page 18) is one raster image; read by `figures/s6e.py`. Day Zero → mi_d0, Four Weeks → mi_w4
  (item S6_retention_mi). Four Weeks mean 3.08 (printed 3.1%), upper error cap 5.36; Day Zero row centre 99.8 (normalised 100).
- **Markers not counted.** Day Zero's circles touch each other in one row; at Four Weeks, diamonds sit on the upper cap,
  behind the lower cap and on the x axis. No points stored. Day Zero has no visible mean line or error bar, so the
  marker row centre is read as the mean.
- **Day Zero shows six circles, but the record's per-group n for mi_d0 is "3"** (the sentence's "n = 3" may refer to
  the 4-week MI group only). Not corrected; flagged for the record reader.
- **Control hearts (ctrl_w4 of S6_retention_vs_control) are not plotted in S6**; that group cannot be read from this figure.
- The legend does not say whether the Four Weeks error bar is SEM or SD. It is stored as `error` (upper end).
- One Week (one square) and Two Weeks (two triangles, mean line) are not linked to any item and are not read.
- No released data or table gives these values. The tick values (0–100) are raster text, written in the script as printed.

### Supplemental Figure S8 (figure job, unit S8)
- **Panel read: S8B (CD45), raster, `figures/s8b.py`**, supplement p. 20. Bars only, nothing counted (countable false): every
  item group has touching markers. D0 circles touch each other, the bar and the axis; SHAM circles merge into one cluster;
  Control W1, W2 and W4 have markers on the axis, bar outline or error bar; MI W1's single square sits on its bar top.
  Stand-alone markers exist only in Control W3 and MI W2, and they cannot be linked alone because their groups are pooled.
- Read: the mean (bar top) for all 9 bars; the upper error cap for D0, Control W1, Control W4 and MI W4 (judged by eye to be
  clear of markers). No cap is visible for Control W3, MI W1 or MI W2; the caps of Control W2 and SHAM merge with markers.
  The legend does not say SEM or SD.
- **The record pools weeks 1–4 (ctrl_w14, mi_w14)** but the figure plots W1, W2, W3, W4 (Control) and W1, W2, W4 (MI)
  separately, with no weekly n. Week bars are stored with x = week, so checks do not use them. Only ctrl_d0 (≈15) and
  mi_sham (≈30) get a usable bar mean, and neither pooled group gets one. For the record reader: split the groups by week?
- **Panel D (Iba1) is not read.** S8_control and S8_mi give one measure, "CD45 and Iba1 positive cells per mm2", for two
  panels of two markers. Linking both panels to the same groups would mix the markers. For the record reader: split the
  items per marker.
- The y axis is printed "% Area" (stored as unit_of_value), while the panel titles and the legend say cells/mm2.
- No released data or table gives these values. Tick values (0–800) are raster text, written in the script as printed.

## Vocabulary agent

Vocabulary version 226, instructions terms_v4.

- **Code matches echo FAC to an in-vitro term.** "fractional area change" (Fig. 4A) is the echocardiographic LV FAC,
  (LVEDA − LVESA)/LVEDA (Methods). Code matches it to `measure:fractional_area_change`, which is tissue contraction
  from projected area in vitro. A mapping cannot override a match, and a new LV term would collide on the synonym.
  For the re-map checkpoint: the synonym belongs on a left-ventricular FAC term.
- **Table 1 "Contractility (mN/mm2)"** is matched by code to *contractility, quantity not stated*, though its unit
  makes it a stress. Same limit as above.
- **"explanted heart" (F5 preparation)** is mapped to the broader *intact tissue*. `preparation:explanted_host_heart`
  is scoped "not perfused", but the Supplemental Methods add blebbistatin "to the perfusate" for optical mapping. For
  the record reader: the preparation may be a perfused heart. The paper names no Langendorff set-up for this protocol.
- **Three time points flagged.** "Pre Lig" and "Post Lig" are *not a context*: axis labels relative to ligation,
  neither a number nor a declared state ("Pre Lig" may be the state *baseline*). "Follow up" is a *placeholder* for an
  unstated time; hearts were explanted at 1, 2 or 4 weeks.
- **"CD45 and Iba1 positive cells per mm2"** is flagged *several measures*: two markers in two panels, as the figure
  reader also noted.
- **"histology or FACS analysis"** is mapped to the set {immunostaining, flow cytometry} with marker troponin T, not
  flagged as alternatives, because the paper itself says either method was used. Histology of troponin T cells is
  taken as immunostaining.
- **"cell-free patch"** is added as `platform:cell_free_patch` under *cell-free control*. The sham and EHT groups now
  differ in both platform and cell_types, which code computes as a confound. `treatment:cell_free_patch_implantation`
  also exists; the reader may prefer that field for the sham.
- **BTS** is added as a dissociation reagent (a contraction blocker in the dissociation medium, not an enzyme).
  `treatment:bts` already exists in treatment.
- **Ids not found:** ChEBI has no entry for the pro-survival cocktail or for heat shock (both `adopt_own`), and none
  for BTS by name. Macaque is added with xref NCBITaxon:9539 (Macaca).
- **Two new measures have a guessed shape.** For "value at half maximum of the alignment curve" (arbitrary units), the
  paper does not say what is read at half maximum. For "variance of cell angle", the dimension angle squared is assumed
  because no units are printed. Table 1 "systolic pressure" does not say arterial or ventricular, so it gets a *site
  not stated* term.
- **"% of troponin T positive cells"** (F2E, S6) is area-based retention normalised to day 0. It is mapped as
  marker-positive cells (marker troponin T); the values carry expressed_as and normalised_to.
- **Supplements:** "penicllin/streptomycin" (the source's misspelling) is mapped to Pen-Strep. The misspelling is not
  added as a synonym.

## Formula agent

Formula library version 89, instructions formulas_v3. No proposals; no models used, so no assumption reports.

- **FAC (F4A_fac).** The Methods define FAC = (LVEDA − LVESA)/LVEDA (mapped to `relative_decrease`). But the printed
  "fractional area change = 10.04% ± 3.1%" is recorded as an *improvement* (kind difference) with no stated reference
  (baseline, or sham at follow-up). The derivation names no output. If 10.04% is FAC itself, it would be this
  derivation's output. A question for the record reader.
- **Scar reduction 35% (F4C_infarct).** The paper does not say how the abstract's 35% was built. From the two printed
  medians, (18.4 − 11.9)/18.4 = 35.3 %, which code judges consistent. Whether means (not printed) were used is unknown
  (labelled alternative). Code does not know the unit "% LV" and used it as printed.
- **Retention normalisation (F2E, S6).** The paper names one day-0 reference. It does not say whether the MI series
  (Suppl. Fig. 6) has its own day-0 group, or whether values are normalised to a pooled day-0 mean or per experiment
  (labelled alternatives). No per-sample area fractions or absolute day-0 fraction are printed, so every retention
  step is *cannot check*. Only day 0 = 100 % checks (`normalized_to_own_control`).
- **Where a shared upstream step goes.** `F2E_w2.tnt_fraction` (DAB area / haematoxylin area, no printed output)
  feeds both the F2E and the S6 retention steps. It is keyed on F2E_w2 only because a derivation needs one item; the
  spec does not say where a step shared across items belongs.
- **S8 immune cells.** The legend says "cells per mm2" but the read panel's axis says "% Area". The count-per-area
  formula is written with the area-fraction form as an alternative.
- **Not recorded.** The Discussion's "10-fold less vessel infiltration into the scar area in infarcted animals" has no
  evidence item. As an observation for code: the printed week-1 control density (123.9/mm²) against MI (30.1/mm²) is
  about 4-fold, and the week-4 control reading (≈174/mm²) about 6-fold; the paper does not say which values it compares.
  F3D, F2E_w3, S1 and S2 use the same area or count formulas but have no printed values or readings, so they got no
  derivations. F1E calcium parameters are software outputs (pClamp), not formulas.
- **No formula.** F6B2's VE burden % has no stated numerator or denominator; F6B1's inducibility score is stated only
  by citation (r31, Bélichard 1994); F1F's half-maximum value has no stated method.
- **Bounds.** `fraction_bounds` is applied to purity, ki67 fractions and infarct sizes, which are fractions of a whole.
  It is not applied to normalised retention (which can exceed 100 %) or to the FAC improvement (a difference).
