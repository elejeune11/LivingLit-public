## Record reader

- **A two-species construct in a one-organism field set.** The paper's unit of study is a rat EHT with a human
  hiPSC-CM embryoid body cast into it. Almost every field (cell_line, differentiation, purity, donor_age) applies
  to one component only. I wrote the hiPSC fields as *not applicable* in rat-only groups (EHT only), and for
  whole-organoid groups I kept them with `species: human and rat` and `cell_types: hiPSC-CM and rat cells`. The
  schema has no way to say "this field describes one component of the construct".

- **Regions of one organoid as groups.** Fig. 3C, 4C, 6I, 6J and the discussion frequencies compare *locations*
  (EB, transitional zone, rat tissue) inside a single tissue, not separately made tissues. I made them groups
  whose context differs in `species` and `cell_types`, with the location in `other_conditions`, and left the
  construct's provenance (cell line, medium, posts, differentiation) in the unit context. A consequence worth
  knowing: the resolved context of the "rat tissue" group therefore still carries the hiPSC cell line, because
  that tissue was built with an EB in it. Marking those fields *not applicable* per region felt less true, since
  the region is not a separately cultured tissue. The alternative (kind: native tissue) would have been wrong —
  the rat cells are part of an engineered construct — and the brief warns against choosing a kind to dodge
  inheritance.

- **Species is confounded with region, by the paper's design.** Every EB-vs-rat-tissue pair differs in species
  and in location at once; code will label these confounded/aliased. That is the honest reading, and the paper
  says so itself ("species-dependent differences in AP shape"), but it means almost none of this paper's
  comparisons are clean contrasts.

- **Asterisks I did not read.** For APD20/50/90 and Vmax (Fig. 4C) the text asserts significance but prints no P;
  the legend gives the thresholds (*, **, ***) and the figure carries the marks. I did not read the number of
  asterisks from the figure, so I wrote `significant, threshold not stated` with a note on each item. The
  figures reader can supply the marks. Same choice for the Fig. 1B panels (ns marks) and for which TZ pairs
  Fig. 4C marks — I recorded only pairs the text names.

- **n from a paper-wide methods sentence.** Fig. 1B prints no n. Methods say "Experiments were performed at least
  for 3 batches ... if not indicated otherwise". I recorded that as `n: at least for 3 batches` for the Fig. 1B
  items rather than *not stated*. It is stated, but it is a default, not a measured n for that figure.

- **Which group is the condition.** For Fig. 6I/6J I followed the paper's printed order ("rat tissue vs.
  transitional zone"), so the rat tissue is the condition and the EB the reference. Conceptually the EB is the
  manipulation, so the sign of the computed direction is the opposite of what one might expect; the claims that
  rest on these items were given `asserts_direction` in the direction of this printed order.

- **cm_day_at_formation conflicts with Methods.** Results say the EB is added at "day 17–22 of differentiation";
  Methods say EBs were used "between 9 and 22 days after the start of cardiac differentiation". I recorded the
  Results value, which is specific to this model, and did not mark a suspected error because the Methods range
  contains it.

- **number_of_lines.** The paper says "an in-house hiPSC control cell line" (singular) but never states a count.
  I left it *not stated* rather than inferring 1.

- **transgene.** The Venus/LeGO transduction is described in Methods and Fig. 5 uses "Venus-labeled" EBs, but the
  paper never says which experiments used labelled cells. I set `transgene: not stated` everywhere except the
  TXT4 unit, which records the transduction itself.

- **mechanical_load.** The paper names no load regime, only "PDMS posts" the tissue is cast around and deflects.
  I wrote `PDMS posts` rather than inferring "auxotonic".

- **preparation "intact EHT".** Only the AP methods say the EHT was intact; the contractility and calcium
  measurements obviously are on living tissue but do not say so. I used the AP sentence as the one anchor for
  that wording in every unit where the tissue is plainly intact.

- **Qualitative figures left out.** Fig. 1C, 5 and 6A–H, K–L are representative images with nothing quantified;
  Figs. S1, S3, S4, S6, S7, S8, S14, S15 likewise. They are not units. Claims that rest on them (the
  transitional zone, the migration) therefore rest on no item and were judged accordingly.

- **Supplementary figure images are missing.** mmc5.docx holds the legends of S1–S15 and three embedded images
  only; the panels themselves and Movies S1–S4 are not in the folder. Listed in `source.missing`.

- **Two reference entries for one paper.** Refs [26] and [30] are the same Lemoine 2017 Sci. Rep. article printed
  twice in the reference list. I recorded both, since both labels are cited, with the same DOI. The schema has no
  place to say two citations resolve to one source.

- **"Mouse iSAB" unit.** Fig. S11 reports n = 1 and no number. I kept it as a unit with one item so the
  discussion claim about iSABs has something to rest on, but it carries no value and no test.

## Figures and data reader

- **Fig. S10 read (raster, 26 points).** The record lists the supplementary figure images as missing, but
  they are in the folder: mmc5.docx embeds three PNGs (word/media/image1–3.png) holding panels S1–S3, S4–S11 and
  S12–S15. S10 is in image2.png. PyMuPDF opens the .docx but renders it without its images, so
  `figures/S10_force.py` reads the embedded PNG from the archive in memory (`_util.docx_image`). In figures.yaml
  `page` is the .docx page with the S10 legend; `crop` and stored point positions are pixels of the embedded image,
  not PDF points. The shared FigureSource cannot read images embedded in a .docx.
- **Counts.** 13 points for Center and 13 for Close to post; 26 in total, which equals the legend's "n=26".
- **Overlapping markers.** Mean and SEM lines are drawn over several markers. A morphological opening removes them.
  One pair of markers in Close to post (≈0.240 and 0.238 mN) overlap each other. I separated them by fitting two
  equal disks and gave each an extra 1.5 px of uncertainty. All the other markers stand alone once the lines are
  removed, so I set `countable: true`. This is a judgement: strictly, one blob holds two markers.
- **Agreement with the drawn bars.** Mean of the read points against the mean line: 0.1670 against 0.1666 (Center)
  and 0.1969 against 0.1968 (post). Mean + SEM from the points against the SEM cap: 0.1841 against 0.1841, and
  0.2121 against 0.2119.
- **Record problem: n=26 is a total, not per group.** The S10_force item gives `n: n=26` and the audit applies it to
  each group. That makes the "n implied by error bar" check inconsistent (Center) or close (post): the points
  imply n≈12.5–13.3 per group. The figure has 13 + 13 = 26, so the printed n is the sum over both groups. The
  record should state it as a total.
- **Not mine to read, noted.** Now that the images have been found, S2, S8, S9 and S12 are quantitative panels
  (bars or means ± error, no individual points except S10). The record reader may want to look at them again.
- **Fig. S11: no points.** The panel is a photo of one rat EHT with a mouse iSAB and one example force/velocity
  trace (legend: n=1). It has no group points, means or error bars, so I wrote `no_points: S11` and no script. One
  could count beats in the 20 s trace to get a rate, but the item has no value and no test, so I did not.

## Vocabulary agent

- **Platform "cardiac organoid model"**: a rat EHT between two PDMS posts with one hiPSC-CM EB embedded. Added
  `platform:tissue_with_embedded_aggregate` under *tissue between two pillars*. "cardiac organoid model" was not added
  as a synonym, because other sources use it for other constructs. The synonym is "2-component cardiac organoid model" instead.
- **Mechanical load "PDMS posts"** mapped to *auxotonic* (posts: PDMS) because the paper reports "deflection of the
  anchoring PDMS posts" by the beating tissue. This is a reading of the text, not a stated load regime. *mechanical
  load, regime not stated* would be the cautious alternative.
- **Flags**: time_point "T1" and "T3" (*placeholder*) are labels for frames of the Fluo-4 image series, i.e. phases
  within one beat, not times. The spec has no measure qualifier for a phase of the transient, so the phase could not
  be moved there. day_of_measurement "d0" is flagged *not a context* because no better kind exists: it is a real day
  that code does not parse, because the digit follows a letter. The flag kinds have no "unparsed quantity", so the
  kind is a guess.
- **Cell types**: "neonatal rat ventricular heart cells" are unpurified heart cells, so mapped to *cardiocyte*
  (CL:0002494) with no_ontology_term, because CL has no class for ventricle cells of all types. Mouse iSABs mapped to
  *myocyte of sinoatrial node* (CL:1000409), because CL has no stem-cell-derived sinoatrial cell.
- **Split requests**: species, donor age and platform words inside cell_types values; "non-failing" and "human" in
  the LV platform value; "1.8 mM calcium" in a measurement_medium value (measurement_calcium_mM already agrees).
- **Possible record errors**: S12's measurement medium is "DMEM + high glucose" (Fig. S12 legend), but Methods 2.4
  says the DMEM used for ivabradine exposure had 0.6 mM CaCl2, while S12 records measurement_calcium_mM *not stated*.
  cm_medium "RMPI medium" (a misspelling the record already labels) was mapped to RPMI 1640 without adding the
  misspelling as a synonym.
- **Measures**: "Fluo-4 signal intensity" is the signal at one frame (T1/T3) normalised to baseline, so it went to
  *calcium indicator signal, statistic not stated*. Cx43/Cx45 "expression in area fraction" went to *tissue area
  fraction* (component: Cx43/Cx45-positive area), not *stained area ratio*, because the paper divides by a region of
  interest, not by a labelled area. "delay of the calcium signal" went to *activation delay* with no synonym.
  "RR'scatter" went to *regularity of beating*, because the plot is the method. "force" went to *twitch force*, with no
  synonym because "force" is too broad.
- **New measures**: *irregular beating score* (under regularity of beating, qualifier scale), *capture of a
  construct's beating by an embedded pacemaker* (a new top-level term, because *pacing entrainment* covers electrical
  stimuli only) and *transduction efficiency* (under marker-positive cells). Each has a standing key; both rhythm
  measures require pacing in both parts of their key.

## Formula agent

- **Nothing is checkable from numbers.** Figure readings exist only for S10 (force points), and force is not derived
  in a stated way: it comes from video-optical recording "as previously described [21]", so `S10_force.force` and
  `S2_force.force` are `no_formula` (stated only by citation). Every other input (Fig. 1B, 2E, 3C, 6I/J bars, the S13
  traces) has no points and was not read. So all 35 derivations are *cannot check*; only the 18 `fraction_bounds`
  bounds give verdicts (all consistent).
- **Fig. 2D success rates** were written as `s = k/n` (ratio_def). The per-group n (15, 15, 8) is printed only inside
  the Fig. 2D table image, so it is entered as `not_stated` with a note. Observation for code/record reader: every
  printed rate is k/15 or k/8 for whole k (67 = 10/15, 73 = 11/15, 80 = 12/15, 47 = 7/15, 25 = 2/8, 50 = 4/8, 75 =
  6/8), **except lt300 on d19: 21% is not k/15** (3/15 = 20%, 4/15 = 27%; 3/14 = 21.4%). Either an EHT was missing
  that day or the value is a misprint. The gate cannot take a figure-text anchor for n, so code cannot see this.
- **"∼80%" over the three groups** (`F2D_success80`) has no stated formula: `no_formula`, with the mean of the day-23
  rates (78.3%) and the n-weighted pooled rate (78.9%) as labelled alternatives.
- **"∼10-fold lower" (F1B_MLC2V_EHTEB)** was read as LV / EHTEB_d14 (a fold above 1). The GUSB normalisation method
  (standard curve vs ΔCt) is not stated, so `ratio_def` was used with a ΔCt alternative. I wrote one normalisation
  derivation per F1B item (8) rather than per group; the fold derivations point at not-stated group means, not at those
  derivations, because a group-less derivation used as both numerator and denominator would rebuild to 1.
- **Fig. 2E drop**: written as `s = 1 - r` after normalisation to the respective baseline. Methods 2.4 says time
  controls "were used to account for time-dependent frequency reduction"; whether the 89% / 14% subtract the time
  control's drop is not stated (labelled alternative). Aggregation (mean of per-EHT % vs ratio of means) not stated.
- **Fig. 3C normalisation** "normalized to 0 and highest pixel intensity per measured EHT" was mapped to
  `min_max_normalised` with xmin = 0 (printed); the alternative is the lowest intensity per EHT. The averaging of 3
  frames per time point is noted, not written as a separate mean step.
- **S12** is recorded as "normalized to the respective baseline", but the S12 legend in mmc5.docx does not say so (only
  Fig. 2's legend does); no derivation was written for S12. Possible record over-reach for the record reader.
- AP amplitude (F4C_APA) is conventionally peak minus MDP, but the paper states no formula and prints no values; not
  written.
- No proposals; no models used, so no assumption reports.
