## Record reader

- **Mouse experiments as benchmark groups.** Figures 4B, 5A and 5B measure mouse myocardium (TUNEL, vascular
  density, EF/FS), not the engineered tissue. I wrote every animal group as `kind: native tissue` so that it states
  its own context (species mouse, 12-week-old, treatment, zone) and inherits none of the hiPSC culture context.
  The cost is that code will label MI+Cell against MI *against benchmark*, so the cell-sheet treatment contrast is
  not computed, even though it is the paper's main comparison. The engineered groups of Fig. 4A and 4C–F (the graft
  itself) are left `engineered`. The schema offers no third kind for "host tissue in a treated animal".
- **`differentiation_factors` could not be anchored as one value.** No sentence names Activin A, BMP4 and bFGF
  together (Activin A on day 0, BMP4 and bFGF on day 1, in two sentences; Fig. 2A's timeline is an image). I wrote
  `value: "Activin A + BMP4"` with `qualifiers: {bFGF: "7.5 ng/mL bFGF"}`, which splits one set across a value and a
  qualifier. A context value that needs two quotes has no home in the schema.
- **`insulin_day: day 5`** rests on the Methods ("on day 5 of differentiation, the cells were cultured in RPMI basal
  medium with normal B27") together with the Fig. 2A timeline label "RPMI/B27 with insulin" from day 5, which is
  inside an image. The anchor quote therefore holds "day 5" but not the word insulin.
- **Figure-label P values.** Figures 1F, 3, 5A and 5B print their P values inside the image; only Fig. 4B's
  "p<0.001" and its "(n=8)" are in the extracted text. The image-only ones are anchored `kind: unit`, read from the
  author manuscript (nihms-644803.pdf), whose figures are larger. I could not re-render crops (the sandbox refused
  `pdftoppm`), so Fig. 1F's P values (0.31, 0.61, 0.83) are read from a whole-page render; the journal version's
  copies of the same panel were too small for me to confirm, and I did not record a second, uncertain reading.
- **Two versions of the same article.** The journal version and the NIH author manuscript differ in wording
  ("4 days later" / "four days later", ">92%" / "greater than 92%"). Anchors are quoted from whichever version I
  read the sentence in, with `file` set when it matters; `version_note` says so. The schema has no field for "the
  same sentence in two versions".
- **Fig. 3 n.** The panels print "n=4, each bar" and the legend "Data were collected from 6 clusters of iPSCs from
  each group". I recorded n as printed in the panels and flagged the pair as a suspected error on every Fig. 3 item.
- **Fig. 2B–D P.** The legend prints "(**P<0.01)" but no asterisk is visible on any bar, and the text states
  significance only for day 5 against before. I attached the legend's P to the day-5-against-before pairs and set
  `stated_direction` from the text. Any other pair of time points would have been my inference.
- **Fig. S1 quadrants.** The axes are cASA-PE (y) and cTnT-APC (x), so I read the upper-right number as double
  positive, the lower-right as cTnT+/cASA− and the upper-left as cTnT−/cASA+. The panel labels name no quadrant.
- **`preparation` for echocardiography** (Fig. 5B, a living animal) is written "not applicable"; the field describes
  how a sample is prepared for measurement and no wording in the paper fits.
- **Table S1 mean of 50.** The hUCBiPSC beating-cluster batches are 70, 30 and 20 but the Mean row prints 50
  (their mean is 40, and the printed SEM 15.3 matches 70/30/20). Recorded as printed with a suspected error.
- **Group sizes.** The Results give hciPSC-CM n=11, MI n=9, NORMAL n=5; Fig. 5A prints n=8/8/4 and Fig. 5B n=7/7/4.
  I recorded the figure n per group and flagged the difference on the Fig. 5B items.
- **Claims split.** The abstract's "significant improvements in cardiac function, vascularity, and reduction in
  apoptosis" became three claims with the same quote (C5a–C5c), each resting on its own items.

## Vocabulary agent

- **hciPSC matched to an older term whose definition may not fit.** Code matches `hciPSC` to `cell_line:zhang_hcipsc`,
  defined (from an earlier paper) as a GFP line from left-atrial fibroblasts of one adult male. This paper's hciPSCs come
  from cardiac fibroblasts of patients with ischaemic cardiomyopathy, with 3 clones from each patient. They may be
  different lines that share a name. A re-map checkpoint should check this.
- **hdiPSC is PCBC16.** The supplement says the hdiPSCs are "the PCBC16 iPSC line", so `hdiPSC` and `PCBC 16iPSC` both
  map to CVCL_0H60 (UMNi001-B, synonym PCBC16iPS). Cellosaurus has three UMNi001 clones (A/B/C) from the PCBC16 donor.
  I took B because it is the exact synonym match for the printed "PCBC16iPS". I added no synonym for "hdiPSC" because the
  name is generic. hUCBiPSC is not named; I made it an own term and did not assume UCBiPS7 (CVCL_0H61).
- **Flags.** hipsc_medium "mTeSR or DMEM-F12 with 15% KO-SR" is *alternatives*: the paper names two media and does not
  say which cells used which. cell_types "untransduced cardiac fibroblasts" is *two fields in one*: in unit F1 the CF
  group inherits the unit's transgene (Sendai KOSM) and cell_line hciPSC, which contradict "untransduced". The cell type
  alone is CL:0002548. day_of_measurement "before differentiation" and number_of_lines "the same hciPSC clone" are
  quantity fields with no number, flagged *not a context*. The spec has no flag kind for "a quantity without a number".
- **Possible record errors (not fixed).** default_context disease_model is "none", but the hciPSC donors had ischaemic
  cardiomyopathy and the MI groups (F4B, F5A, F5B) are infarcted mice; the MI groups inherit "none". The CF groups in F1
  inherit cell_line, genotype and transgene from the hciPSC unit context. The measure "rate of Ca2+ rise" is not verbatim:
  the paper prints "rate of Ca2+ increase", so I added no synonym.
- **Judgement calls.** "contiguous sheet" → 2D culture (format qualifier), not monolayer (the number of layers is not
  stated) and not cell sheet (no temperature-responsive surface). The same text covers the in-dish sheet (F2) and the
  transplanted sheet (F4). "sections" → new `preparation:tissue_section_embedding_not_stated`: the hearts were split
  between cryo and paraffin sections, and no existing term covers both. "clusters" → live cells. "beating clusters" →
  fraction of cells beating; the results text calls this "proportion of beating CM sheets", which could instead be
  fraction of constructs beating. "duration of beating" (≥ 60 days) → time to cessation of beating, with no reference
  event stated. "vascular density" (CD31+ cells per field) → marker-positive cells per field, not vessel count density.
  Treatment "fibrin gel" (the MI vehicle) → ChEBI Fibrin. Cell-sheet transplantation is a new own term under engineered
  cardiac tissue implantation.
- **No standing keys written.** Every measure here was already in the vocabulary with a key.

## Formula agent

- **Table S1 checked from its own batch values.** Means and SEMs of the three batches are rebuilt with two proposed
  derived entries (`mean_of_three`, `sem_of_three`, proved from `sum_of_three_parts`, `mean_def`, `sd_def`, `sem_def`).
  For hUCBiPSC beating clusters, the batches 70, 30, 20 give a mean of 40, but 50 is printed. The printed SEM 15.3 matches
  those batches (15.28), so the batch values look right and the mean looks like the typo. Code flags it; I corrected nothing.
- **EF equation.** The journal prints EF%=(LVIDed2−LVIDes)2/LVIDed2×100%. That has a misplaced superscript and wrong
  dimensions. The author manuscript prints (LVIDed2-LVIDes2)/LVIDed2, so I used the manuscript and anchored it there.
  The library had only the cube method. I proposed `quinones_ejection_fraction` (model, Quinones 1981) and
  `ejection_fraction_squared_diameter` (derived, with long-axis shortening l = 0). The paper cites ref. 22 (Nakamura 2007),
  not a method paper, so the "l = 0" assumption is my reading. Its three assumptions are not stated. A reviewer may prefer
  to file the squared-diameter EF as its own cited model. FS maps to `relative_decrease`.
- **Engraftment count (no formula).** "(mean cell density)3/2 × volume" is a stereological N_A^(3/2) estimate. The textbook
  form (Weibel–Gomez) has a shape coefficient β and the volume fraction, and the paper drops both. I did not propose
  Weibel–Gomez, because mapping onto it would make code judge the paper's simplification. The step is no_formula and is
  logged here. Cells administered are printed only as a range (0.6–1.0×10^6 per sheet), so that input is not_stated: a
  range is not one value. The engraftment rate cannot be checked.
- **"45% more common".** I mapped it to relative_change against the cell-sheet group, with alternatives relative to MI and
  in percentage points. The denominator of the TUNEL fraction differs in three places: "cTnT+ cells" in the legend, "total
  number of cells" in the methods, "TUNEL/DAPI (%)" on the axis. Fig. 4B has no readings, so it cannot be checked.
- **Named operations with no printed value.** "Normalized to GAPDH" (12 qPCR items) → ratio_def, with 2^-ΔCt and 2^-ΔΔCt as
  alternatives. "fura2 ratio (340/380)" (peak/resting Ca2+, 6 items) → ratio_def. Rates of Ca2+ rise/decline (6 items) and
  vascular density (3 items, also by citation to ref. 23) are no_formula, because how they were computed is not stated.
  These are on record for completeness only; none has a value to rebuild.
- **Statistics (observation for code).** Methods say the Wilcoxon rank-sum test was used. Table S1 says t test, and with
  n = 3 per group a rank-sum test cannot reach P = 0.03 (its minimum two-sided P is 0.10).
- **Gate/spec guesses.** Spec gives no way to enter a printed range as an input. A per-sample formula with only
  not_stated inputs still gets `aggregation: not stated`; I set it anyway.
