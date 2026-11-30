## Record reader

- **Fig. 3 significance conflict.** The legend says "No significant differences were detected" (paired Student's t test), the Discussion says the qPCR "lacks significance", but asterisks are drawn over the NKX2-5 and MYH6 panels. I wrote `p: n.s.` from the legend and added the Discussion's n.s. and the asterisk (anchored to the figure, `kind: unit`) under `p_values`, with a suspected error on those two items. I did not pick one.
- **Comparisons without a test.** Most results (Fig. 1 gel, Fig. 2C, Fig. 4A–E, Fig. 5A–B, Supplementary Fig. 2) state a direction between two groups without any test. I wrote them as `compares: [condition, reference]` with `stats` left as *not stated* plus a `stated_direction`, because `groups: [a, b]` cannot carry a direction. Code may read these as pairwise tests. The schema has no "comparison stated, no test" form.
- **"Paired" t test** for CMs/hAM against CMs/Mat (Fig. 3): the cultures are not obviously paired. Recorded as printed.
- **Early time point, Fig. 2C:** the text says day 25 and the legend and panel label say day 20. I used day 20 (printed twice) in the group context with a `suspected_error`, and flagged the item too.
- **MYL7 vs MYL2 (Fig. 1):** the text cites Fig. 1 for MYL7 (myosin light chain 2a), but the gel lane is labelled MYL2. Recorded both as a suspected error and as a cross-reference.
- **Fig. 5B cited for the flow cytometry,** which is Fig. 5C: recorded as a cross-reference.
- **Platform vs substrate:** CMs/Mat sit on "coated culture dishes" and CMs/hAM on floating "1-cm2 hAM sheets". I wrote both `substrate` and `platform` per group, so code will report the hAM/Matrigel pairs as a confound. I think that is accurate, because the hAM sheets float (the paper itself suggests a stiffness effect). `mechanical_load` is *not stated*.
- **Fig. 4E day 55:** the Fig. 4E legend says the same RNA samples as the Fig. 3 gene analysis were used, so I carried "day 55" to F4e. This is a judgement call and is noted on the unit.
- **Supplementary Fig. 2 (fresh vs cryopreserved hAM):** these are membranes with no cells. I set them to `kind: native tissue` (human placental tissue, not heart). Fresh vs cryopreserved is in `other_conditions` because no field holds a storage state. The gel lanes 1–4 in panel C are not identified anywhere.
- **Fig. 5C values** (38.8 % and 71.9 %, "percentage cells") are printed only inside the image's bars, so they are anchored to the unit. The gate behind "percentage cells" and the meaning of the error bars are not stated. No n or test.
- **Calcium imaging** sampled every 3 s, yet the paper claims "faster"/"accelerated" transients. I judged the abstract's claim overstated on *comparison*: only oscillation frequency in example ROI traces is shown. The Matrigel ΔF/F traces rise monotonically.
- **Videos 1–3** are not in the folder (listed in `missing`). Units V1–V3 rest only on the citing sentences.
- **number_of_lines** is *not stated*: the paper says "a hiPSC line", and no quote holds a number.
- **differentiation_factors:** the two 4-day phases (BMP4/activin A/FGF2, then + VEGF) are one set with concentrations as qualifiers. The phase durations have no field and went unrecorded. `other_conditions` exist only on units and groups, not on the default context.
- **cm_day_at_formation:** the spheres are collapsed after 4 + 4 days, but that day is never printed, so it is *not stated* (not computed).
- **hiPSC-stage groups** (S1, F1b `hipsc`) have CM-culture fields set to *not applicable* or *none* in their own context. Differentiation conditions for the trilineage derivatives are *not stated*.

## Vocabulary agent

- **Semi-quantitative PCR (Fig. 1, F1b_*)** was mapped to *presence of an RT-PCR product band* (gene qualifier). The paper reads band strength (up or down), not just presence or absence. No term exists for gel-band intensity. I did not add one because only this paper needs it.
- **qPCR normalisation:** `normalised_to` is set per wording. OCT4 and NANOG use placental mesenchymal cells as calibrator; the other genes use undifferentiated hiPSCs. Beta actin is the reference gene in both cases.
- **hAM sheets** got a new platform term, *free-floating membrane sheet culture* (under 2D culture), because the Results say the sheets "floated in culture medium throughout the process". So the Matrigel-vs-hAM contrast varies both platform and substrate, and code will report it as a confound. If floating is not meant as a format, mapping hAM sheets to 2D culture would leave substrate as the only varied field.
- **New terms:** substrate *amniotic membrane* (qualifiers preparation, species), cm_medium *serum-free medium, base not named*, measurement_medium *HEPES-buffered saline*, measure *RNA integrity of an extract* (with a standing key), and an own cell line (no Cellosaurus entry; the paper names no line).
- **Flags:**
  - `time_point` "next day": not a quantity. The Methods say "re-attachment for 1 day", so the reader could record `1 day`.
  - measure "sheet floating": a culture condition, not a measurement. It belongs in platform or other_conditions.
  - "smooth muscle actin and myosin ventricular heavy chain α/β staining" (F2c): two measures in one item. It should be split per protein.
- **Uncertain measure choices:**
  - "percentage cells (MitoTracker Red CMXRos versus side scatter)" → marker-positive cells. The paper never defines the gate.
  - "mitochondrial density" → mitochondrial area fraction. It was judged by eye from images; it could instead be number density.
  - "cell spreading over membrane" → cell coverage of a culture surface.
  - "propidium iodide staining" of hAM epithelium → cell death.
- **Synonyms not added:** "KnockOut DMEM" (printed as KnockOut™ DMEM), "germ layer marker staining", "calcium oscillation frequency" and "spontaneous calcium transients". None of these wordings appears verbatim in the paper.
- **Record conflict, not fixed:** TXT2 says CMs/hAM cannot contract spontaneously, while V1 shows beating CMs on Matrigel. These are different groups, but readers comparing beating presence should know.

## Formula agent

- qPCR (F3, F4e): "The CT value of target genes as normalized to CT of reference gene Beta actin" was read as a subtraction (ΔCt = Ct target − Ct reference), which is what the comparative CT method means; mapped to `fold_change_from_ct`. Fold changes are printed only as bars, and no readings or data exist, so every fold change is *cannot check*. The calibrator differs by gene (placental mesenchymal cells for OCT4/NANOG, undifferentiated hiPSCs for the rest), so these fold changes are not on a common scale across genes.
- F4e has no formula of its own: its legend says the Fig. 3 "calculation methods" were used. I treated that as the same stated 2^-ΔΔCt formula (in-paper cross-reference), not a citation-only method.
- Amplification efficiencies are not reported, so both `ddct_relative_expression` assumptions are *not stated*.
- The paper names a paired Student's t test for Mat against hAM. Whether paired samples exist (same differentiation batch split across matrices) is not stated. I did not record this as a derivation: no values exist for code to check.
- ΔF/F (F4bcd_peak): mapped to `relative_change`. The paper does not say how F0 was chosen, so two choices are logged as alternatives. There are no values.
- Oscillation frequency (F4bcd_freq): the method is not stated, so it is recorded as `no_formula`.
- F5c percentages (38.8 %, 71.9 %): the gate and denominator are not stated (all 20,000 events or gated cells), so they are recorded as `no_formula`. `fraction_bounds` is applied to both values and holds. The error bars on these single-acquisition bars are undefined (see the record note).
