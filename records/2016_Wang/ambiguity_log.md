## Record reader

- **In vivo rat units.** Most of this paper's evidence is animal work (Fig. 6–9): rat hearts treated with a patch,
  with ECM, or untreated. The field set is built for hiPSC-CM culture, so for these units every cell-culture field is
  *not applicable* and the arms differ only in `treatment` (`engineered human cardiac patch`, `natural heart ECM`,
  `none`) and `disease_model`. The patch itself is a cultured construct, so its culture context is lost at the point
  where it is transplanted; nothing in the schema links the in vivo `treatment` value back to the F3/F4 patch units.
  I chose to keep the in vivo units self-contained and to record the patch's preparation in the patch groups'
  `other_conditions` (fibrin patch-based method, cellular side toward the infarct).
- **Weeks as groups.** Fig. 6 reports EF, FS, LVIDd and LVIDs weekly in the same animals. I made each arm × week its
  own group (12 groups plus Sham) with `time_point: week 1…4`, following "a level of a number inside one experiment
  is its own group". Code then labels F6 *factorial* (treatment × time_point), which overstates the design: the weeks
  are repeated measures on the same rats, not a crossed factor. The schema has no way to say "repeated measures".
- **Sham.** The sham arm is drawn in Fig. 6 as a dashed reference bar with no test. It is an engineered-kind group in
  my record (it is a rat, not a benchmark tissue in the spec's sense), its n (8) comes from Methods 2.12 and not from
  the figure, and I recorded one measurement item per measure for it. `kind: native tissue` would have suited it
  better in spirit, but it is not tissue data.
- **Figure-text values.** The flow-cytometry percentages (93.3 % ± 0.73 % cTnT, 42.73 % ± 2.07 % CD90) are printed
  inside the Fig. 2C image only and are not extractable, so F2_cd90 is anchored with `kind: unit`. The ± is not
  labelled in the panel; I read it as SEM from the Methods' paper-wide "mean ± SEM" and set `spread_source: methods`.
  I first named these values `ctnt_figure`/`ctnt_text`, which code read as the same value printed twice and called
  inconsistent (">90" against "93.3"); they are a bound and a mean, so I renamed the panel values (`flow_mean`,
  `flow_sem`). The naming rule for "the same value printed twice" gives no way to mark two values of one measure that
  are *not* restatements.
- **Which test for the three-arm comparisons.** Methods state t-test for two groups and one-way ANOVA for more than
  two, and the figures mark Patch vs MI (*) and Patch vs ECM (#) without naming a post-hoc test. I wrote
  `test: one-way analysis of variance (ANOVA) (Methods); pairwise test not stated` on every in vivo pair. The
  alternative was `not stated`; I chose to carry the Methods' sentence because the spec treats a paper-wide Methods
  statement as stated.
- **ANF and BNP as maturation markers.** Fig. 4A is titled as maturation and includes ANF/BNP, which are usually
  stress markers. I recorded them as printed and marked the maturation claims' comparison dimension *overstated*
  rather than judging the biology.
- **Conflicting statements recorded, not resolved.** Three: first beating on day 8 (Results 3.2) against day 7
  (Video S1 legend); Fig. 1E/legend show fibronectin while Results 3.1 says fibrinogen; Fig. 6E/F mark week-1 LVID
  differences while the Supplementary Fig. 4 legend says LVIDs and LVIDd were comparable at week 1. Each is a
  `suspected_error` on the item; for the week-1 case I also lowered the LVID claim's support judgement.
- **CHIR window.** Methods say CHIR-99021 on day 0–1 with IWR-1 after 24 h; Fig. 2A's timeline shows CHIR at day 0 and
  IWR-1 at day 3. I wrote the Methods wording as `wnt_activation_days` with a `suspected_error`, and left
  `wnt_inhibition_days` *not stated* because neither source states a duration.
- **Supplementary figure images.** `mmc3.docx` holds only the supplementary legends and two tables (antibodies, qPCR
  primers); the supplementary figure images and both videos are not in the folder, so S1, S2, S3 and S5 items rest on
  legend and main-text sentences alone. They are listed in `source.missing`. The two tables are reagent lists, not
  group values, so no value is anchored to them; the file is in `source.files` because the supplementary legends and
  the Video S1 day-7 statement are anchored to it.
- **Panel lettering in Fig. 8.** The legend calls the quantification panel E; the figure labels it D. Recorded as a
  cross-reference and a note, not corrected.

## Vocabulary agent

- **Synonyms the gate already matched.** LVIDd and LVIDs got synonyms on the existing end-diastolic/end-systolic
  dimension terms; the gate then refused stored mappings for them (code matches), so they are synonyms only.
- **Engineered human cardiac patch.** As a `treatment` it is a synonym of *engineered cardiac tissue implantation*; as a
  `platform` it maps to *recellularized decellularized matrix* without a synonym, because other papers call hydrogel
  patches by the same name. Pieces of rat heart ECM are not stated to be thin slices; *decellularized myocardium* was
  still the closest substrate (species rat as a qualifier).
- **Unnamed cell lines.** The two donor lines (18 and 30 years) are one `adopt_own` term; Cellosaurus has no accession
  the paper names. If the reader later separates the donors this term is too coarse.
- **CD90+ cells.** CL has no CD90/Thy-1-defined stromal class: mapped to *stromal cell* (CL:0000499), `no_ontology_term`.
- **"in vivo"** (preparation) maps to *heart in a living animal* with no synonym: the words are broader than the term.
- **"Matrigel-coated plates"** (platform): mapped to 2D culture with a split request (Matrigel → substrate).
- **Flags (several measures, 3):** "pluripotency markers and alkaline phosphatase"; "Cx43, α-SMA and CD31 protein
  (western blot)"; "α-actinin/CX43, SMA/cTnT and CD31/cTnT immunostaining". Each should be one item per measure/pair.
- **Gene expression `normalised_to: GAPDH`** is put in the mapping because every Fig. 4A wording uses GAPDH; ANF/BNP are
  mapped as gene expression as printed (the record reader's note that they are stress markers is not a vocabulary matter).
- **Onset of beating**: the reference event differs between items (differentiation vs. co-culture), so no `reference`
  qualifier in the mapping; the values' units must carry it.

## Formula agent

- **No printed inputs or outputs for any chain.** EF, FS, LVIDd/s, the qPCR values and the ratios appear only as bar
  charts. There is no `readings.yaml` or `data.yaml`, so every derivation is checked against the formula only
  (symbolically) and no value is rebuilt. Readings of Fig. 4A and Fig. 6C–F would let code check EF/FS against the LVIDs
  at group-mean level (the cube is nonlinear, so the `of means` alternative only approximates).
- **"× 100%" dropped from the stated EF and FS equations.** 100% = 1, so I wrote `EF = (LVIDd**3 - LVIDs**3)/LVIDd**3`
  with `output_unit: '%'`. The spec's percent rule supports this, but the gate does not say whether a literal `*100`
  would also pass the symbolic library check.
- **EF week 1 is one item over three groups, but the LVID week-1 items are split by comparison** (vsMI, vsECM). I wrote
  per-group derivations: mi_w1 and patch_w1 take inputs from the `_vsMI` LVID items, ecm_w1 from the `_vsECM` items.
  Taking patch_w1 from `_vsMI` was an arbitrary choice.
- **The cube EF assumes no regional wall-motion abnormality.** For the MI groups I reported the paper's quote "a
  transmural MI was present in heart samples of all the three groups" against that assumption. The paper does not state
  the assumption, but a transmural infarct bears on it directly. Code says "reported" because no numeric limit applies.
  The prolate-ellipsoid assumption is not stated.
- **"Normalized to GAPDH expression" is mapped to `ratio_def`** (target/GAPDH, both not stated). The quantification
  (2^-ΔCt, 2^-ΔΔCt against the aggregates, or a standard curve) is not stated; the first two are listed as alternatives.
- **Infarct size is stated by citation only** ([22]). It is `no_formula`, with the printed group means as outputs.
  fraction_bounds is applied to them and to the flow-cytometry percentages.
- **Vascular density is "the number of vWF-positive vascular structures"**, and the area counted over is not stated, so
  it is `no_formula`. **dsDNA per mg tissue** is implied only by the axis unit, so it is `no_formula` with anchor "not
  stated". Including either may be over-inclusive.
- **Not written as derivations:** contraction rate from the MEA recordings (no rate or period formula is stated), and
  Z-line width and wall thickness (both measured directly). The FPD items have no values.
- **No paper errors observed from the formulas:** the stated EF (cube) and FS formulas both agree with the library.
