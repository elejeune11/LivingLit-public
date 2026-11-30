## Record reader

- **Fig. 3B significance lines.** Each gene panel shows one asterisk above several horizontal lines from bar 1. I read every line as a printed significant pair (`*P ≤ 0.05`), giving 17 pairs, all against approach 1. No line is drawn between approaches 2, 3 and 4. Comparisons the text states without a line (2 vs 1 for five genes, 3 vs 2 for CNX43/RYR2/CACNA1C, 4 vs 3 for all genes) are separate items with `stated_direction` and `p: not stated`, or the text's "did not provide significant enhancement" for 4 vs 3. A missing line under ANOVA + Tukey probably means n.s., but the paper does not print that, so I did not write n.s.
- **Fig. 2C ANOVA across angle bins.** The test compares angle bins of one sarcomere-angle distribution, not conditions. I wrote one measurement item (`groups: [t225]`) with the six text percentages as values carrying `x` (angle bin), and put the ANOVA P on that item. The schema has no form for a test between bins of one measure.
- **Maturation approaches (F3).** I split the factors across fields: 2D vs pillar → `platform`; in-culture pacing (0.3 Hz every other day) → `maturation_strategy`, following the brief's "pacing = stimulation during measurement"; pre-seeding stretch → `mechanical_load`. "3D aligned culture" is also a maturation strategy by field scope, but it went to `platform` only, so it is not stated twice. Approach 1 (2D) also differs from the others in substrate, seeding density, dissociation and formation day, which code will report as confounds. Group 1's medium, substrate and day are not stated. Its day of RNA collection appears only on the schematic, aligned with "7 days after seeding".
- **Measurement pacing wording.** For force (F4abd, TXT1) the paper says only "paced at 0.3 Hz", so `pacing` is "paced" with qualifier frequency 0.3 Hz. The same tissues were also paced in culture (`maturation_strategy`).
- **Drug design (F4).** Controls are the same samples recorded before the drug (paired). Groups differ in `treatment` and in `time_point` ("before" vs "5 min"), so code will see these two fields aliased.
- **Cell line.** iPSCs were reprogrammed in-house from both HDF (adult) and BJ (perinatal) fibroblasts, and the paper never says which line(s) were used, so `cell_line`, `donor_age` and `number_of_lines` are not stated. Differentiation used a commercial kit with undisclosed molecules. The kit, ascorbic acid, the resuspension medium (20% FBS) with ROCK inhibitor, and the 40% PEGDA pillar material went to `other_conditions`, because no field fits them or one quote cannot hold a set (B27 + ascorbic acid are in different sentences).
- **Preparation wording.** No sentence says "intact tissue" or "lysate", so the wordings are "micro-tissue" (force) and "TRIzol" (RNA), taken from their quotes.
- **Thin vs thick pillar (F1F, F1G).** No field holds which pillar it is, so it is in group `other_conditions`. The cell-free pillar units resolve almost every field to *not applicable*.
- **"approximately 4 MPa over 14 days"** is written with `over:` all eight F1G groups. The plotted day-1 means (~5–6 MPa) are higher, so the check against each group may flag it.
- **"over 63.0%"** (OM force increase) is a lower bound printed as text. It is kept as printed; the number parser will read it as 63.0.
- **"1.8 (±0.06) µm"** sarcomere length: the ± spread is unlabelled (Methods' SEM statement covers graphs only), so the spread is *not stated*.
- **Other-study values** (Discussion: single cells [40,41], micro-EHT [34], tissue wire [10,13], unit force [10]) are other-study groups in TXT1. "Twice the width" is recorded as the printed word "twice".
- **Not recorded:**
  - qualitative observations: tissue band formation (Fig. 2A) and pillar deflection from day 3 (Supplementary Video 1);
  - the Eq. (1)–(3) beam model, which is left to the formula agent;
  - Supplementary Figs. 2, 3 and 5, which are representative images only.
- **Supplementary files.** Supplementary Videos 1–2 are not in the folder; no item rests on them. The TIFF supplements have no legends, so the S1 and S4 items are anchored to main text or to their unit.
- **n conflict (F4C).** The legend says n = 5 for all points. Methods say 12 samples at day 7. Logged as a suspected error.

## Vocabulary agent

- **Flag (not a context): time_point "before"** (F4abd controls). A relative word, neither a time nor a declared state. The paper says "recorded before (paired untreated control)". The reader should decide whether to write the declared state *baseline*.
- **Split requests: cell_types "neonatal mouse ventricular cardiomyocytes"** was mapped to CL:2000046. "neonatal" goes to donor_age and "mouse" to species. Both fields are already filled in S1 and agree, so these splits only tidy up the value.
- **New platform term `platform:printed_thin_thick_pillar_gauge`** under *tissue between two pillars*. The gauge has one thin cantilever pillar and one thick anchor pillar, while the parent's definition says "two flexible pillars". It is placed there anyway as the nearest parent. No synonym was added: "micro-pillar platform" and "micro-scale force gauge" are generic and could match other pillar formats.
- **New platform term `platform:single_cell_format_not_stated`** (root). Refs 40 and 41 are cited for single-cell force, but the value does not say how the cell was held.
- **"tissue wire"** was mapped to *3D engineered tissue*, not *tissue suspended between two parallel wires*. It cites refs 10 and 13, and ref 13 (Mannhardt 2016) is a two-post EHT, so the phrase covers more than one format.
- **"micro-scale EHT"** was mapped to *3D engineered tissue* (synonym added). It cites ref 34 (Boudou 2012, µTUG), but that format is not in the value itself.
- **"dark medium"** was mapped to the set {DMEM, Medium 199} because the paper defines it as 75 % DMEM and 25 % M199. Its sera are already in supplements.
- **"electrical pacing" (maturation)**: a synonym was added to *electrical stimulation*, and the qualifiers frequency and schedule were added to it. Pacing at 0.3 Hz every other day is intermittent, so it was not put under *constant stimulation*.
- **"unidirectional stretch"** was mapped to *cyclic stretch* (5 %, 0.5 Hz, 7 days, before seeding). No synonym was added because elsewhere the phrase could mean static stretch. The record names its qualifier `elongation`, but the term declares `amplitude`.
- **"paced"** became a synonym of *pacing, stimulus not stated*. Methods describe platinum electrodes only for in-culture pacing, not for the measurement.
- **Measures:** "fraction of cardiomyocytes with sarcomeres aligned…" was mapped to *orientation index* (structure: sarcomere). This is the nearest summary of a directionality histogram, and the item has no value. Two new measures were added: *pillar or post dimension* and *post deflection* (thin pillar displacement). Force per unit tissue area became a synonym of *twitch stress*. "percentage force increase" was mapped to *twitch force*, expressed as % change of the paired untreated control.
- **Gene names are kept as printed** (TNNT, MLC2C, CNX43). MLC2C is probably MYL7 (MLC2a) or a misprint for MLC2v. The record reader should not correct it.
- **Gene normalisation:** every F3 item is normalised to GAPDH and given as fold relative to iPSC-CM d10, so `normalised_to` is written in the mapping.

## Formula agent

- **Eq. (3) F = 6EIw/2a³** is the tip-load cantilever (3EIw/a³) with deflection read at the load point. No entry joined Hooke and the tip stiffness, so I proposed the derived entry `cantilever_tip_force` (F = 3EId/L³ from `hooke_spring` + `cantilever_tip_stiffness`). Until it is applied, the audit says "not in the library" for the four force derivations.
- **Nothing in the force chain can be rebuilt.** No readings.yaml exists: F4A, F4B, F4C and F4D bars and the S4 width and thickness bars were not read. I (second moment) and a (tissue height) are never printed. F1F gives 60 × 135 µm, but the bending direction is not stated, so both orientations are labelled alternatives. Reading F4 and S4 would let code check 8.4 µN → 1.7 mN/mm² (that implies about 0.0049 mm²), and F4B against F4D.
- **TXT1_force (8.4 µN):** which displacement it uses (the F4A untreated controls?) is not stated. E is the F4C day-7 modulus by the text. The record holds two moduli (F1G about 4 MPa without cells; F4C with cells). The paper says the final force uses F4C.
- **F4D % increase:** the input is one item at two groups (trt vs ctrl). The Input schema has no `group`, so the groups are in notes. Code cannot tell x from x0 by item alone. The aggregation is not stated ("an average of 52.0% increase").
- **F3 fold changes (33 items):** "fold change" relative to iPSC-CM d10 is mapped to `ratio_def`. The Ct arithmetic (2^-ΔΔCt) is not named, so it is only a labelled alternative and I wrote no ddCt assumption report. No values are printed.
- **"10 times" (wire vs micro tissue):** 100/8.4 = 11.9 (code: inconsistent); 150/8.4 = 17.9. The paper's "10 times" is loose rhetoric or uses a different base. That is an observation for code.
- **Moduli (F1G, F4C):** "calculated from the force and displacement data" with no formula, so `no_formula`.
- **F2C bins:** the six text percentages sum to 100.0. `fraction_bounds` applies to each (code: consistent). No entry checks a sum of six parts.
