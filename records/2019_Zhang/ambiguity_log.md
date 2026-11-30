# 2019_Zhang — ambiguity log

## Record reader

- **A lineage-reporter paper read against an engineered-tissue field.** Every unit is a 2D monolayer of sorted
  hiPSC-derived cells, so `platform: monolayer`, and `composition`, `stromal_cell`, `endothelial_cell`,
  `maturation_strategy` and `mechanical_load` are *not applicable* or *none* throughout. Many of the field set's
  fields never carry a stated value in this paper.
- **What separates the groups.** The paper's groups are FACS subpopulations (G+R+, G+R−, G−R+, G−R−, non-sorted,
  CORIN+/−). No field names a cell subpopulation, so I used `purification` (value "cell sorting" or "metabolic
  purification") with a `population` qualifier carrying the gate's name. A vocabulary agent may want a field of its
  own for this; `purification` is the closest fit the field set offers.
- **Gated versus sorted.** Where the paper only reports the composition of one differentiating culture
  (Fig. 1B–D, Fig. S1J, Fig. 4D–E), I wrote one group for the culture and put the subpopulation in the *measure*
  ("percentage of G+R+ cells"); where cells were physically sorted and then cultured or measured, the
  subpopulation is a group. Both readings are defensible; this one keeps "a group is a condition cells were in".
- **One Seahorse unit across main and supplementary figures.** Fig. 2K–L (palmitate), Fig. S3B–E (basal, pyruvate)
  and the text's glucose result are one assay with four substrate conditions, so they are one unit `SEA` with
  2 purifications × 4 `measurement_medium` levels. The spec's usual rule is one figure per unit.
- **Table S2 is its own unit.** It holds the printed one-way ANOVA / Tukey P values for the Fig. 1E experiment.
  Following "every table is a unit", the 66 pairwise tests are items of `ST2` and Fig. 1E keeps the per-gene
  measurement items (bars, no printed values) for the figures reader. The groups are therefore written twice.
- **Asterisks I could not resolve.** Many panels mark significance with asterisks whose count I could not read
  reliably from a page render (and crops may not be saved). Where the text states which pair is significant I wrote
  the pair; otherwise `p` holds the legend's whole threshold sentence
  ("*p<0.05, **p<0.01, ***p<0.001, ****p<0.0001 (legend)"), which asserts significance without inventing a level.
- **Pairwise brackets recorded as one item.** Fig. 2O–P and Fig. S3H print significance brackets whose endpoints I
  could not assign; those are recorded as one omnibus item across the groups with a note, rather than invented pairs.
  Fig. S3G's three brackets are unambiguous (all three pairs) and are written as three pairs.
- **Figure 2's legend contradicts the Methods.** The Fig. 2 legend reads "*p<0.01, **p<0.01" (the same threshold
  twice) while the Methods define * as p<0.05. Recorded as a `suspected_error` on `F2e_MDP_ventricular`, and Fig. 2
  items keep the legend's wording.
- **Subtype percentages against cell counts.** The bars of Fig. 2B/D/N, S3F and 4Q carry cell numbers that are only
  in the image; they are recorded as values with a unit-kind anchor and an `x` naming the subtype. `x` is meant for a
  point on a curve; I used it to keep ventricular/atrial/nodal apart within one measure. The stated "90% ventricular"
  and the printed counts (11 and 81) do not agree; that is a `suspected_error`, not a correction.
- **Counts I did not record.** The G+R+ atrial count in Fig. 2D, the small subtype counts in Fig. S3F and the
  "normal" count in Fig. 4Q were not legible enough to record; Fig. 4Q's arrhythmic count (4) and the stated 9% are.
  The Fig. 1B quadrant percentages are from one representative plot and are summarised in Fig. 1C–D, so they are
  left to the figures reader.
- **Set values no single sentence states.** `differentiation_factors: "CHIR-99021 + IWR-1"` is anchored to the two
  consecutive rows of the key resources table, because the Methods name the two molecules in different sentences.
  Where even that failed (the reporter line plus ASAP2 lentivirus, the epicardial and EC factor sets), the value
  carries its own inline `anchor` instead of a `context_anchors` entry, which the schema allows but which checks the
  quote less strictly.
- **insulin_day is *not stated*.** The medium switches from B27-without-insulin to B27 after a run of durations;
  computing the day from them is exactly the inference the spec forbids.
- **`substrate` versus `replating_coating`.** Coatings (Matrigel, Synthemax II, gelatin) are recorded as
  `replating_coating`; `substrate` stays *not stated* except for the Matrigel of the tube-formation and plug assays,
  so the same stated words do not fill two fields.
- **Judging direction when no direction is claimed.** Most claims here assert no direction. I judged the `direction`
  dimension *follows* for them (nothing in the paper's evidence contradicts), reserving *cannot judge* for claims
  that do assert a direction the evidence cannot give. The opposite convention would make nearly every verdict
  *cannot judge*.
- **Left out of the record and why.** Fig. S1C's SURVEYOR indel percentages (18.3%, 22.2%) are measured in HEK 293
  cells; recording them would force `cell_line` and the whole culture block out of every unit for one genome-editing
  QC number. Fig. 3A (PCA), Fig. 3G–J (GO terms), Fig. S4A–B (clustering, motif enrichment) and the gel images of
  Fig. S1C–G are analysis outputs or qualitative panels with no measurement; `C_r_distinct_networks` rests partly on
  the motif analysis, and its `presence` dimension is judged *cannot judge* for that reason.
- **Two versions of the paper.** The folder holds the accepted manuscript and the journal version. Two panel
  cross-references are wrong in the manuscript only (Figure 3K-M for 4K-M, Figure 2C-J for 3C-J) and Bao et al. 2017
  is cited in both but listed only in the journal version's references; this is in `source.version_note` and
  `cross_references`, not as a suspected error in the science.

## Figures and data reader (unit SEA)

- **No points.** The Seahorse unit rests on Fig. 2K–L (journal p. 5) and Fig. S3B–E (supplement-3 p. 5). All are raster.
  K and S3B–C are OCR time courses that show only group means with error bars. L and S3D–E are bars with error bars (n=8 wells).
  No individual well values are plotted, so the unit is recorded as `no_points` and no script was written.
- **No data.** NIHMS1523461-supplement-2.xlsx (sheet `venn_result5531`: Names, total, elements) is a Venn gene-list table
  and holds no Seahorse values. The record does not list it in `source.not_used`, but this unit needs no data rows from it.
  The figures gate passes as things stand.
- The glucose condition (SEA_resp_glucose) is "data not shown"; it has no panel.

## Vocabulary agent

- **"Forty eight hours" (wnt_activation_days) is flagged.** The field is a quantity and code cannot parse a number
  spelled in words, so the value is neither matched nor mappable (a quantity field takes no terms). Flagged *not a
  context* with a note asking for the number as printed elsewhere in the same methods ("48 hr"). No flag kind fits a
  quantity code cannot read; the spec leaves this case open.
- **"fetal tissues" (cell_types) is flagged *several conditions*.** The unit's value names six organs that its groups
  separate (brain, heart, kidney, liver, stomach, skeletal muscle); it is not one cell type. The organ belongs in a
  field of its own, which this field set does not have, so no split request was written.
- **Seahorse substrates in `measurement_medium`.** "pyruvate", "palmitate" and "D-glucose" name the substrate added to
  the assay medium, not a medium. They are mapped to *assay or imaging medium* with a new qualifier `substrate`, so the
  four Seahorse conditions differ by a qualifier and the contrast is computable. Mapping them to ChEBI treatments would
  have moved the thing to another field; flagging them would have lost the contrast.
- **ASAP2 optical AP amplitude.** "AP amplitude (-dF/F)" is mapped to *action potential peak amplitude* with
  `expressed_as: % change`, `normalised_to: baseline ASAP2 fluorescence`, following the spec's rule for relative
  measures (no relative_* term added). The underlying signal is fluorescence, not millivolts; a reader comparing it
  with patch-clamp amplitudes must use the measure qualifiers.
- **"cTnT and alpha-SMA immunostaining" vs "ZO1 and WT1 immunostaining".** The ZO1/WT1 panel states that the same cells
  carry both markers, so it is mapped to *co-localisation of two immunostained proteins*; the cTnT/alpha-SMA panel
  shows two different cell types in one field, so it is mapped to *protein staining* with both proteins in the
  qualifier. Neither wording is ideal; a single-protein qualifier cannot hold two names cleanly.
- **"vessel formation in vivo"** is mapped to *endothelial network formation* (marker: human CD31 and VE-cadherin).
  The Matrigel plug is a construct in a host, so the term's scope ("inside a construct") holds, but the nearest
  alternatives (blood vessel density, vessel perfusion) would have claimed a count or a perfusion test the paper
  does not report.
- **Cell line.** The paper names no line ("hiPSCs from healthy donors", Stanford Cardiovascular Institute Biobank).
  Cellosaurus searches for SCVI and for the biobank give no match for an unnamed line, so an own term was adopted.
- **"cell sorting" was not made a synonym of FACS.** The paper's words are generic and would mis-match magnetic
  sorting in other papers; the value is mapped instead, so the vocabulary stays safe at the cost of one stored mapping.
- **Measure of the subpopulation transitions.** Fig. S2I's "percentage of day 8 G+R- cells that became G+R+ cells on
  day 12" had no term; one new measure (*fraction of a population that changes identity*, qualifiers from/to) was added
  with a standing key requiring both qualifiers in value and direction keys.

## Formula agent

- **Fig. 2B's "90% ventricular" does not follow from its own counts.** part_of_whole on 81 ventricular and 11 atrial
  G+R+ cells gives 88.0% (code: inconsistent). The other count-based percentages rebuild: 46/58 = 79.3% (printed 80),
  61/68 = 89.7% (printed 90), 4/47 = 8.5% (printed 9). In each case the counts add up to that group's n in Fig. 2O–Q.
- **Fig. 2D's 93% cannot be rebuilt.** The G+R+ atrial count was not legible to the record reader, so it is `not_stated`.
- **Fig. 4Q's denominator.** I took the 47 from the G−R+ vernakalant n of the Fig. 4O–P legend; Fig. 4Q gives no n of its own.
- **% changes (Fig. 4L–M) have no inputs.** The bars were not read (no points), so all seven are *cannot check*. I mapped
  "prolonged … by 38%" to relative_change and "reduction … (45%)" to relative_decrease. Baseline and drug groups are
  different cells, so only a change of means is possible; I left `aggregation` unset because the output is not a mean.
- **qPCR folds (Fig. 1E).** The Methods state only that mRNA was "normalized to those of 18S mRNA". The fold is written as
  (target/18S)/(reference target/18S) (ratio_of_products), with 2^-ΔΔCt as a labelled alternative. The reference group the
  folds are taken against is not stated. "over 60"/"over 5" are printed lower bounds and cannot be judged. I did not write
  an 18S-normalisation derivation for each of the ~100 other qPCR items; none prints a value.
- **ASAP2 amplitude, "−ΔF/F".** ΔF is written out as F − F0 so the stated formula maps to relative_decrease; how F0 was taken
  is not stated.
- **Seahorse.** The normalisation to live cell count is a stated ratio (ratio_def). Basal, maximal and ATP-linked
  respiration are computed "following instruction in the XF cell Mito Stress Test Kit User Guide": the method is stated by
  reference only, and the guide is not a record citation, so those derivations are `no_formula` with no by_reference input.
  This means mito_stress_test_partition and its assumptions were not invoked.
- **Proposal part_of_whole_three** (derived from ratio_def + sum_of_three_parts) was first rejected because it contradicted
  complement_of_ratio on its test values. The cause was shared variable names (a, b, c), not the maths; renaming them fixed it.
  The gate's contradiction check appears to match entries on variable names alone.
- **Not derivations:** the flow-gate percentages (Fig. 1C, 4B, 4F, S2C, S2E, S2I, S3K) are measured, so they get bounds only.
  The text's "72%" against the figure's "72.1%" is rounding and not a derivation.
