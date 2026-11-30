## Record reader

- **A set that no single sentence states.** The EC differentiation uses CHIR99021 (one sentence), then VEGF, FGFb,
  Y-27632 and SB 431542 (another), so no quote holds every word of the complete `differentiation_factors` set, which a
  `context_anchors` entry needs. I wrote the complete set as a `ContextObj` with its own inline `anchor` (which the gate
  accepts without the word check) plus a `note` saying where the rest is stated. The same was done for the mixed iEC/iCM
  units (`confluency`, `purification`, `cm_medium`, `supplements`, `differentiation_factors`), where the two protocols give
  two values each. The alternative — shortening the value to what one sentence holds — would break "a group's set is its
  complete list".
- **HUVECs are neither engineered nor native tissue.** The tube-formation comparison (Fig. 3E) is iECs against commercial
  HUVECs. `kind: native tissue` would have let the group inherit nothing, which is what the comparison deserves, but
  HUVECs are a primary cell line, not a tissue, and setting the kind to dodge inheritance is the anti-pattern the brief
  names. I kept `kind: engineered` and wrote every differing field explicitly for both groups (so code will see a
  confounded pair, which is what it is).
- **Protocol durations are not written.** `wnt_activation_days`, `wnt_inhibition_days` and `insulin_day` are *not stated*:
  the days would have to be computed from the stage sentences ("On day 0 … On day 2 … From day 4 to day 7"), and no
  sentence states a duration.
- **Mouse hosts, human cells.** For the in vivo units I set `species: mouse` (the tissue measured) at unit level; the
  injected cells are human. The field takes one value, so the human origin shows only through `cell_line` and `cell_types`.
- **Post-injection days as `time_point`, not `day_of_measurement`.** Day 0/1/3/7/28 after injection are not culture days,
  so they went to `time_point` and `day_of_measurement` is *not applicable* in vivo. Levels of these days are written as
  separate groups (Fig. 6E, 6G).
- **Significance without a P.** Fig. 4D/4E print no asterisks and no P, yet the text calls the FPD difference
  "significantly increased". I wrote `p: not stated` with a note, rather than the Methods' paper-wide threshold, because no
  mark of significance is shown for those panels. Fig. S5's asterisks have no threshold anywhere in the supplement, so they
  are `significant, threshold not stated`.
- **Two n for the same experiment.** The Methods say "n = 6 in each group" for the five treatment groups; the Fig. 7B
  legend says n = 7. Recorded as the legend's n with a `suspected_error`; Fig. 7D and Fig. 8 carry the Methods' n = 6.
- **Fig. 7D's key lists a group the panel does not draw.** Sham appears in the colour key but only four bars are plotted;
  logged as a `suspected_error` on the first Fig. 7D item, and sham is not a group of that unit.
- **Figure-bracket pairs.** Most pairwise results exist only as brackets in the panels. I anchored those items to the
  legend sentence that prints the thresholds and named the bracket in each item's `note`, since a bracket itself cannot be
  quoted from text.
- **Two printed values for the same quantity.** Fig. 3C prints 0.055 in its Q2 quadrant where the text says 0.05%; both are
  recorded (`ipsc_text`, `ipsc_figure`) and the item carries a note.
- **The spleen, the decellularized matrix and SpGel as "groups".** Fig. 1C compares three materials, not cell populations.
  They are written as engineered groups differing in `substrate`, with every cell field *not applicable*; no kind in the
  schema fits a material.
- **Qualitative panels recorded as items.** Fig. 4F (TEM ultrastructure) and Fig. 8A (MLC2V staining) report directions in
  words with no number or test. They are items with `stated_direction` only, so that the claims resting on them can be
  judged; their support is judged *does not follow*.
- **Table S1** (qPCR primers) holds no group values, so it feeds no item; mmc1.docx is in `source.files` because the
  supplementary figure legends and methods are quoted from it.
- **Proteomics GO/KEGG panels** (Fig. 2C–E, Fig. S4) are counts of proteins per term, not measurements of groups; only the
  protein-species counts are recorded as items, and the enrichment claim is judged against those.

## Vocabulary agent

- **Flag (not a context)**: platform `nonencapsulated` (Fig. 5D control arms) says only that the cells were not in a gel. It
  does not name a culture format, so the SpGel-encapsulated vs nonencapsulated contrast has no platform term on one side.
- **Split requests**: platform `SpGel-coated plates`, `SpGel-covered dishes`, `Matrigel-covered dishes` and
  `SpGel-encapsulated` name the substrate (it agrees with the filled substrate, so nothing is blocked). In cm_medium,
  `EGM-2 plus 10% HI-FCS` names a serum that belongs in supplements, and the iEC supplements value (`B-27 minus insulin`)
  leaves it out.
- **Cyclosporin A**: I adopted CHEBI:4031 (ChEBI's exact label). The vocabulary already holds CHEBI:748220 `cyclosporine` for
  treatment from another paper, so the two papers' immunosuppression will not match as *same*. This needs a re-map
  decision on which ChEBI entry the field uses.
- **HUVEC**: Cellosaurus lists `HUVEC` as a synonym of CVCL_2959 (the ATCC line HUV-EC-C). The paper names no source, so I
  used an own term (`cell_line:huvec_source_not_stated`). It is also doubtful that HUVECs belong in `cell_line`, whose
  scope is hiPSC lines.
- **PBS as substrate**: the cells-only and PBS arms carry `substrate: PBS`, the injection vehicle. I added
  `substrate:saline_vehicle` (no matrix). The vehicle arguably needs a field of its own.
- **Measures I was unsure of**: `cell density` (Fig. 1C) went to cells per tissue area with no type or unit printed.
  `engrafted cell density` went to cells per tissue area with a cell_type qualifier rather than a new engraftment child,
  and only fold ratios are printed for it. `survival and integration of grafted cells (MLC2V+)` went to engraftment
  (it is not quantified). `viscosity` got a new `material_viscosity`, because the existing `ink_viscosity` is for
  printing inks. `DNA concentration` is in ng/ml, so it got a child of tissue DNA content (which is per mass).
- **Possible reader issues**: `number of shared protein species` (F2_shared) carries both a count (858) and a per cent
  (80 % of Myo-Gel), and the per cent is a proteome overlap, a different measure. The record writes
  `left ventricular systolic diameter (LVDS)`, while the Methods print LVSD and the Fig. 7 legend LVDS (I added both as
  synonyms). `PluriSln-1` is how the text extraction renders PluriSIn-1, and I kept it as printed in a qualifier.
- **Matched by the new synonyms**: LVFS, LVDD and LVDS now match by code, so their mappings are not stored.

## Formula agent

- **Venn totals as sums.** No sentence says "1481 = 858 + 623"; I took the Venn diagram (Fig. 2B) and the word "other"
  ("623 other tissue-specific protein species") as stating the partition and mapped both totals to `sum_of_parts`. Both
  rebuild exactly. If a stated partition needs explicit words, these two should be `no_formula`.
- **"Approximately 80%".** 858/1065 = 80.56 %; code judges it consistent with the printed "80" at the edge of its
  interval. The paper's "approximately" is not modelled; a stricter reading of the precision would flip it.
- **LVEF decrease (Fig. 7B).** 65.35 − 31.68 = 33.67 rebuilds exactly as a difference of means (percentage points), with
  the relative decrease (51.5 % of sham) as a labelled alternative. Observation for code: the paper prints an SD of 1.69
  for this difference between two independent groups of mice (SDs 5.39 and 2.17); no per-sample difference exists, so it
  is unclear how that SD was formed. I left `aggregation` unset because the difference is not a per-sample formula.
- **Echo LVEF/LVFS and infarct size** are stated only as "calculated using two-dimensional and M-mode images" and
  "analyze the infarct size"; written as `no_formula` with alternatives (cube, Teichholz; FS as `relative_decrease`;
  area vs midline-length ratio). Teichholz is not in the library and I did not propose it: no diameters are printed, so
  it could not be checked here. Only one LVFS derivation is written (no LVFS value is printed for any group).
- **Ratios with unread inputs** (Fig. 1H G′/G″ 10-fold, Fig. 6F 6×, Fig. 6G 7-fold and 3-fold, Fig. S3 % remaining) map
  to `ratio_def` with inputs `not_stated`; there is no readings.yaml, so all are *cannot check*. Reading Figs. 6F/6G
  would make them checkable.
- **qPCR (Fig. S5).** Nine `ddct_relative_expression` derivations with no output (no value printed); both efficiency
  assumptions are not stated.
- **Not written as derivations:** beat rate and FPD (software outputs from MEA), radiant efficiency (Living Image),
  collagen/GAG per mg (kit), flow-cytometry percentages; these are measured, not formed by a stated formula.
