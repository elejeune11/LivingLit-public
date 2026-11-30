## Record reader

- **One unit per cell type / assay combination.** The paper studies 2 cell types (iCell, Cor.4U) on 2 platforms
  (MEA, VSD), and the culture conditions (medium, coating, seeding density, measurement medium, day post-thaw, plate
  format) differ in all four combinations. Table 1, Fig. 3, Fig. 7, Supplementary Fig. 6, Fig. 8 and Supplementary
  Fig. 7 were therefore each split into one unit per combination (`T1_iCell_MEA`, `F3_Cor4U_VSD`, …), so that a unit's
  context is exact and only `treatment` varies between its groups. Where one sentence reports a result for several
  combinations (e.g. "eliminated arrhythmias" for all four panels of Fig. 7), the same sentence is written as one item
  per combination with the same anchor. The alternative (one unit with the combination fields in every group) would
  have put 11 context fields in every one of 100+ groups; the spec allows both.
- **Tables where several cell types are shown side by side** (Supplementary Tables II, III, IV; Fig. 2; Fig. 6;
  Supplementary Fig. 5) keep one unit whose groups carry the combination fields, because the rows are paired in one
  table and splitting them would lose the pairing.
- **Table 1 is a matrix of directions, not of values.** Each of its 200 cells is recorded: 100 repolarization items
  (ΔΔFPDc for MEA, ΔΔAPDc for VSD) as pairs against the combined untreated/vehicle control with
  `stated_direction` up/down/none and the footnote's `P-value <.05`, and 100 arrhythmia items as one-group
  measurements whose finding says whether arrhythmias occurred in at least 30% of the replicate wells. No numbers are
  printed in the table, so none are recorded. Which assay each repolarization column belongs to is not printed in the
  table; it follows from the Methods ("APD with VSD and FPD by MEA").
- **Figs 4, 5 and 6 are not separate units.** They plot the same acute tests as Table 1 (least-squares means with 95%
  CI, no individual points, no printed numbers); the only text inside them is each drug's Cmax and maximum-effect
  dose. Creating items there would duplicate the Table 1 items. The claims about which drugs showed the *most*
  prolongation therefore rest on Table 1 items and are judged "cannot judge" on comparison/strength. Fig. 6's one
  printed comparison (Cor.4U stops beating more readily than iCells, often at >50× Cmax) is recorded in unit `F6`.
- **Supplementary Table I (drug doses) is not a unit.** It holds each drug's free Cmax and its four doses: design
  information, not a measurement of a group, and no item rests on it. Doses are recorded as `treatment.dose`
  qualifiers only where the running text states them (unit `F3`). Wording a per-drug dose list so that a context
  anchor's quote holds it was not possible (the table row holds no unit and no word "dose").
- **Fig. 2 significance is unreadable from the text.** The legend says stars mark P < .05, but which of the eight
  comparisons are starred is only in the image, so every Fig. 2 item has `p: not stated` and a `stated_direction`
  taken from the sentence that states the direction. A figures reader could read the stars.
- **Patch clamp is its own unit (`PC`).** The ion channel block data come from stably transfected HEK-293 and CHO
  cells, so almost every hiPSC field is *not applicable* there; the channel is written as `transgene` and the drug as
  `treatment`. Only the four printed block values (~52%, ~52%, ~75%, >60%, >50%) are recorded; the dose–response
  curves of Fig. 3 and Supplementary Fig. 4 print no numbers. Veratridine (for late Nav1.5) is an
  `other_conditions` entry of the unit, not a treatment of a group, because no quote holds "drug + veratridine".
- **Clinical QTc data are other-study groups** (`TXT2`), citing Johannesen 2014/2016 and Florian 2011, with the
  clinical ΔΔQTc definition as `by_reference`. Their values (30 ms, 10 ms, ~5% hERG block) are the only clinical
  numbers printed.
- **Chronic time courses are recorded as stated directions of one group, not as time-point groups.** Fig. 8 and
  Supplementary Fig. 7 plot ΔΔFPDc/ΔΔAPDc against exposure time with no printed numbers and no printed test, so
  writing one group per time point would have invented levels the paper never prints. The spec would have each level
  be a group; this seemed the lesser distortion. The diltiazem statement "ΔΔFPDc shortening decreased after longer
  exposure (24–72 h) in both cell types (data not shown)" is not recorded at all: the paper says the data are not
  shown.
- **`genotype: healthy control line`** was used for both lines on the strength of "Each of the iPSC-CM lines used in
  our study originated from a single healthy donor"; the paper never calls either line a control or wild-type line.
- **`number_of_lines: two`** is written as the word, because the only sentence that states it ("Two commercially
  available iPSC-CMs cell lines were used in this study") does not hold the numeral, and a context anchor's quote
  must hold the value's words.
- **`confluency: one hundred percent confluent`** is a confluency at the assay, not at the start of differentiation
  (the field's stated scope); the cells were bought differentiated, so there is no differentiation step in this paper
  and no better field.
- **Aggregate treatments.** Units that summarise all drugs at once (Supplementary Table IV, Fig. 6, Supplementary
  Fig. 5, the text-count units) carry `treatment: twenty-five drugs studied in acute iPSC-CM experiments`, worded
  from the Table 1 legend. It is a set the vocabulary agent will probably flag; "not stated" would have been false.
- **Counts of drugs are recorded as evidence items** (`TXT1`, `TXT1C`) with `kind: count` values, because the paper
  states them as results with denominators (14 of 17, 7 of 12, 10 of 14, 17 of 20). "only two" is recorded as the
  word "two", as printed, with a `suspected_error` noting that.
- **Measure wordings differ between sources on purpose**: Table 1 prints ΔΔAPDc, the figures print ΔΔAPD90c; both are
  kept as printed, so they will map separately.
- **Printed conflicts recorded, not resolved**: the day of measurement differs between the main text (iCell 10–14,
  Cor.4U 5–10 days post-thaw for both assays) and the Supplementary Methods (MEA 10–13 / 8–10, optical 10–14 / 5–9);
  the supplement's assay-specific values are used, each with a `suspected_error`. Two different Cor.4U lots are given
  for the two assays although the Discussion says a single batch was used (`suspected_error` on the VSD lot). The VSD
  Cor.4U fibronectin dilution is printed as "1:000" (`suspected_error`).
- **Cross-references**: the chronic-exposure sentence cites Fig. 8 for APDc as well as FPDc, but Fig. 8 shows FPDc in
  the MEA assay only (APDc is in Supplementary Fig. 7); the lidocaine/mexiletine sentence cites Supplementary Fig. 3,
  which shows only the five drugs of Fig. 3.
- **Not recorded, by rule**: the sensitivity/specificity denominators and the arrhythmia type tables inside
  Supplementary Fig. 4's panels (image-only tables that no sentence states); the FDA-label QTc/TdP categories of
  Table 1 (a property of each drug's label, not a measurement of a group).

## Figures and data reader (F3_iCell_MEA)

- Fig. 3, iCell MEA panels: no individual points. ΔΔFPDc is plotted as per-dose means with 95% CI error bars, and
  arrhythmia/quiescence is one ×/○ symbol per dose, not per well. Recorded as `no_points`; no script written.
- The legend's "tables" giving the number of arrhythmic wells are not drawn in Fig. 3 in either PDF. The supplement
  .docx tables hold doses, baseline values, CVs and TP/FP/TN/FN counts, with no per-well arrhythmia counts. So the
  k-of-n well counts behind the arrhythmia items exist only as printed sentences (e.g. "6/6 wells", "one out of the three
  replicates").
- No released data files (.xlsx/.csv) are in the folder, so there are no data.yaml rows.

## Figures and data reader (F3_Cor4U_MEA)

- Fig. 3, Cor.4U MEA panels (ΔΔFPDc column, raster images): same layout as the iCell series in the same panels, so no
  individual points: per-dose means with 95% CI error bars, and one ×/○ symbol per dose for arrhythmia/quiescence.
  Recorded as `no_points`; no script written. The black rug ticks along each x axis are not per-well ΔΔFPDc values.
- Well counts behind the arrhythmia items (k of n wells) are therefore available only from printed sentences; no
  table or released data file holds them (no .xlsx/.csv in the folder; no data.yaml rows).

## Figures and data reader (F3_iCell_VSD)

- Fig. 3, iCell VSD panels (ΔΔAPD90c column, raster images, journal p. 238): no individual points. Per-dose means with
  95% CI error bars, and one ×/○ symbol per dose for arrhythmia/quiescence. Recorded as `no_points`; no script written.
- The A/B/C/T arrhythmia types and per-well counts that the legend's "tables" describe are not printed in Fig. 3. The
  supplement .docx has no per-dose VSD arrhythmia counts (its fourth table gives only TP/FP/TN/FN per assay and cell
  type). No .xlsx/.csv in the folder, so no data.yaml rows.
- Possible record problem (seen by eye, not a result): the ranolazine and verapamil ΔΔAPD90c panels seem to show no
  orange (iCell) arrhythmia symbol; verapamil shows grey (Cor.4U) × only. The record reader may want to check
  F3_iCell_VSD_rano_arr_6900, _rano_arr_15000 and _verap_arr against their quotes.

## Figures and data reader (F3_Cor4U_VSD)

- Fig. 3, Cor.4U VSD panels (grey series in the ΔΔAPD90c column, raster images, journal p. 238): no individual points.
  Per-dose means with 95% CI error bars, and one grey ×/○ symbol per dose for arrhythmia/quiescence. Recorded as
  `no_points`; no script written. Per-well counts and A/B/C/T types are not printed; the supplement .docx gives no
  per-dose VSD counts; no .xlsx/.csv, so no data.yaml rows.
- Seen by eye only (not a result), for the record reader: in the ΔΔAPD90c column the quinidine panel shows a grey ○
  near the top dose and no grey ×; the ranolazine panel shows no grey symbol; dofetilide shows grey × at the two top
  doses; moxifloxacin a grey × at the top dose; verapamil grey × at the three top doses. Worth checking
  F3_Cor4U_VSD_quin_arr_*, _rano_arr_6900 and _rano_arr_15000 against their quotes.

### F8_iCell_MEA (Fig. 8, iCell column, journal p. 244)
- Not read: the panels plot per-dose least-squares means with 95% CI error bars joined by lines over 15 min–72 h, plus
  one ×/○ symbol per time point; no per-well points, so `no_points` was written and no script.
- No released data (.xlsx/.csv) and no supplement table holds chronic values; no data.yaml rows.
- For the record reader: items F8_iCell_MEA_diltiazem and F8_iCell_MEA_lidocaine are assigned to Fig. 8, but Fig. 8
  shows only pentamidine, amiodarone, dofetilide and nilotinib; the diltiazem/lidocaine chronic result rests on the
  Results text alone ("Effects of diltiazem and lidocaine ... had no time dependence"), not on any figure.

### F8_Cor4U_MEA (Fig. 8, Cor.4U column, journal p. 244)
- Not read: the panels plot per-dose least-squares means with 95% CI error bars joined by lines over 15 min–72 h, plus
  one ×/○ symbol per time point; no per-well points, so `no_points` was written and no script.
- No released data (.xlsx/.csv) and none of the supplement .docx's four tables holds chronic values; no data.yaml rows.
- For the record reader: items F8_Cor4U_MEA_diltiazem and F8_Cor4U_MEA_lidocaine are assigned to Fig. 8, but Fig. 8
  shows only pentamidine, amiodarone, dofetilide and nilotinib; their chronic result rests on the Results text alone.

## Figures and data reader (S7_iCell_VSD)

### S7_iCell_VSD (Suppl. Fig. VII, iCell plots, supplement .docx)
- Not read: the four raster panels (image35–38 in the .docx, one per drug) plot iCell ΔΔAPD90cF at 50 min and 24 h as
  per-dose means with error bars joined by lines, plus one ×/○ symbol per dose and time point; no per-well points, so
  `no_points` was written and no script. The legend is a title only: it does not say what the error bars are or give n.
- No released data (.xlsx/.csv) and no supplement table holds chronic VSD values; no data.yaml rows.
- Time points: the plots show only 50 min and 24 h for VSD (axis runs to 72 h, empty), whereas the record's unit context
  gives `time_point: 24h post-dose`; the 50 min values are plotted too.
- For the record reader: items S7_iCell_VSD_diltiazem and S7_iCell_VSD_lidocaine are assigned to Suppl. Fig. VII, but
  the figure shows only pentamidine, amiodarone, dofetilide and nilotinib (its title says so); the diltiazem/lidocaine
  chronic result rests on the Results text alone.

## Figures and data reader (S7_Cor4U_VSD)

### S7_Cor4U_VSD (Suppl. Fig. VII, Cor.4U plots, supplement .docx)
- Not read: the four raster panels (image35–38 in the .docx, one per drug) plot Cor.4U ΔΔAPD90cF at 50 min and 24 h
  as per-dose means with error bars joined by lines, plus ×/○ symbols on the zero line; no per-well points, so
  `no_points` was written and no script. The legend is a title only (no error-bar definition, no n).
- No released data (.xlsx/.csv) and no supplement table holds chronic VSD values; no data.yaml rows.
- Some Cor.4U doses have no 24 h mean (a × or nothing at 24 h instead, e.g. the highest pentamidine, amiodarone and
  nilotinib doses), so a 24 h series is incomplete; the record's unit context gives `time_point: 24h post-dose` and the
  50 min means are plotted too.
- For the record reader: items S7_Cor4U_VSD_diltiazem and S7_Cor4U_VSD_lidocaine are assigned to Suppl. Fig. VII, but
  the figure shows only pentamidine, amiodarone, dofetilide and nilotinib; their chronic result rests on the text alone.

## Vocabulary agent

- **ΔΔ values (ΔΔFPDc, ΔΔAPDc, ΔΔAPD90c, clinical ΔΔQTc).** These are baseline- and time-matched-vehicle-*subtracted*
  durations in ms. None of the fixed `expressed_as` values fits a subtracted difference (`% change` is relative, and
  `absolute` would let them compare with baseline FPDc/APD90c). I mapped them `expressed_as: normalised` with
  `normalised_to: baseline and time-matched vehicle control (subtracted)`. The spec may want a fixed value such as
  *difference*. I revised the value keys of `field_potential_duration` and `qt_interval` to require
  `measure.expressed_as` (and `measure.correction` for QT), so ΔΔ values never meet absolute ones.
- **ΔΔAPDc → level APD90.** The Table 1 wording has no level. The item's definition ("APD at 90% repolarization") gives it.
- **Intra-well variability.** "variability within wells" across repeated control recordings fit no existing term
  (spatial, beat-to-beat and cell-to-cell variability are all different). I added `measure:within_sample_variability`
  with a standing key. Inter-well variability went to `between_sample_variability`. Both carry SD and CV in one table
  row, so `statistic` is left to the values.
- **"arrhythmias or cessation of spontaneous beating"** is mapped as one composite outcome of `arrhythmia_incidence`
  (the paper counts wells with either outcome together and never separately). It could be read as *several measures*.
- **Flags:** treatment "twenty-five drugs …" (several conditions); treatment "untreated and vehicle, 0.1% dimethyl
  sulfoxide" (several conditions; the paper pooled the two controls, so the reader may have to keep it, but it is not
  one condition); time_point "multiple time points throughout experiments" (several conditions); preparation
  "whole-cell patch clamp" (not a context: it is the method); transgene "Nav1.5 + Cav1.2" and cell_line "HEK-293 + CHO"
  (several conditions: Nav1.5 was in HEK-293 and Cav1.2 in CHO, separate systems pooled in one group); measure
  "relative Cav1.2 or late Nav1.5 current block" (several measures: two currents).
- **Split requests:** "during chronic drug exposure" (ΔΔFPDc/ΔΔAPD90c) → treatment (acute/chronic timing); "at the drug
  concentration where arrhythmias first developed" (hERG block, S5) → treatment (dose).
- **Ids not found:** CHO (Chinese hamster ovary) is absent from the pinned Cellosaurus release (lookups "CHO",
  "CHO-K1", "Chinese hamster ovary"; check-id CVCL_0213/CVCL_0214 not pinned). This did not matter here because the
  value was flagged.
- **Possible reader slips (not fixed):** cm_medium "CDI Plating Medium" is printed "CDI Plating Media" in the
  supplement. Preparation "confluent monolayers" is not printed as such ("One hundred percent confluent … monolayers").
  I mapped it to *live cells*.
- **Judgement calls:** "Axiogenesis Culture Medium" was added as a synonym of *Cor.4U culture medium* (the term's
  definition names Axiogenesis as its supplier). Patch-clamp "0.1 Hz pacing rate" was mapped to *electrical pacing*
  with `protocol: voltage-clamp command pulses` (the cells do not beat). "hERG" in transgene became a new term under
  *overexpressed gene*. "human adult left ventricle" was mapped to *adult heart tissue* with `region: left ventricle`.
  Gene-expression values are `expressed_as: normalised` to β-actin and adult LV (they could also be read as *fold*).

## Formula agent

- **Intra-well CV (Suppl. Table III).** The legend says only "Intra: variability within wells". I took CV intra = intra SD / the
  row's mean (the mean is printed once per row, so the intra items borrow `mean_st3` from the matching inter item) with
  `aggregation: not stated`; the paper may instead have averaged per-well CVs. All 16 CVs rebuild consistent either way at
  printed precision.
- **Sensitivity/specificity** mapped to `part_of_whole` (TP/(TP+FN), TN/(TN+FP)); the Suppl. Table IV legend defines the four
  counts but not the ratio, so the named operation is the anchor. Both the fractions (Suppl. Table IV) and the text
  percentages (79%, 63%, 47%, 100%) are derived from the same counts.
- **ΔΔFPDc / ΔΔAPD90c** are "vehicle- and baseline-corrected"; I wrote them as (x − x0) − (v − v0) and proposed the derived entry
  `vehicle_and_baseline_corrected_difference` (from `difference_from_reference`). The Statistical analysis says the printed
  values are least-squares means from a linear mixed-effects model against the time-matched control, which code cannot
  rebuild; recorded as an alternative. No input is printed, so these stay *cannot check*. A division-based correction
  (`vehicle_corrected_relative_change`) would also fit the words "vehicle-corrected"; the ms units rule it out.
- **Fridericia (Suppl. Table II).** The formula is named by citation; the uncorrected FPD/APD90 is never printed, and the beat
  period is printed in ms while Fridericia takes RR in s (the paper's FPDc stays in ms). Cannot check.
- **Patch-clamp block.** "peak current … in the presence of drug relative to current amplitude before drug addition" read
  literally is I/I0 (fraction remaining); I wrote block = 1 − I/I0 (`complement_of_ratio`) with I/I0 as an alternative.
  Currents are not printed. The over-group block values (>60%, >50%, 60–80%) have no single group, so they get bounds only.
- **Not derived:** TXT1C union counts ("either cell type": not a sum of the two), F6 "> 50 × Cmax" (a dose ratio with no
  stated Cmax there), clinical ΔΔQTc (by reference to Johannesen 2014/2016).
