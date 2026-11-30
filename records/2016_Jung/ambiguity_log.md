## Record reader

- **Reference of the asterisks.** Fig. 1 defines them as "vs. each hiPSC group"; Supplemental Figs. S2B and S4C name no reference. Read as versus iPSC (F1, S2B) or D0 (S4C), with a note on each item. The S2B axis is "vs D30", but D30 itself is marked, so D30 cannot be the reference. Fig. 1C marks on FH and LV are also read as versus iPSC.
- **Significance marks come from page images.** Marks and brackets in Figs. 1–4, 6, S1, S2, S4 and S5 were read from pages rendered at screen resolution, not zoomed (no `/tmp` renders: `mkdir` and `pdftoppm` there were not permitted). Least certain: Fig. 3B p-TnI d 30 CGP ("*", small, but a second "*" is in the extracted text) and which groups the mouse p-TnI † bracket spans (read as CGP–ICI).
- **Unmarked bars.** Written as tests only where the text states an outcome (F6A d 30, `stated_direction: none`); otherwise kept as measurements (F6A_D60_low, F6B_unmarked).
- **cAMP at d 30 (F2A).** Text prints 31 ± 1.7 for ISO; the bar near 31 in Fig. 2A is the control. Suspected error, kept as printed. The abstract's 9-fold agrees with 294/31.
- **"Increased by 123% / 161%" (F2E).** The figure plots control at 100 and ISO near these numbers. Kept as printed, suspected error.
- **β1 share at d 90.** 36% (text) and 35% (Fig. 1 legend): both recorded under `_text` / `_legend`.
- **β1-AR signaling share (0, 56.8, 15.7, 49.8, 71.0%).** Called "CGP-dependent inhibition" but printed as a share; attached to the ISO + CGP group, not as ISO-against-CGP differences.
- **cAMP stimulation time.** Methods and Fig. 2A say 10 min; Fig. 3 says 15 min for the whole figure. Each unit keeps its own; F3A is 15 min.
- **5% vs. 55% cell death.** Only in the abstract, dose not given: own unit TXT1, not attached to the 100 µM groups of F6A.
- **iPSC groups.** An undifferentiated group would inherit the differentiation fields, so these are *not applicable* for iPSC and repeated for the CM groups. `D0` in Table S1 and S4C is treated as iPSC because Fig. 6E labels the same column iPSC.
- **Mouse adult CMs and HEK293 cells.** Primary or other cells in the paper's own experiment, so `kind: engineered` in their own units (F3Bm, F5A) with the hiPSC fields overridden. Mouse n is only "from duplicate".
- **Human heart groups.** `platform` holds the tissue as worded. "10.5 and 12 wk" is a qualifier of `donor_age: fetal`.
- **Day ranges** (±5 d, +0–20 d) are qualifiers of `day_of_measurement`. Fig. 5 labels its late group ">D90", text and legend "d 90"; d 90 used.
- **Alignment.** Written once, as `maturation_strategy: topographic alignment` (groove sizes as qualifiers); `platform` is "2D-culture" for both groups.
- **F7/S5 seeding density** "5 × 104/cm2" is printed with a superscript that extraction drops. Methods name replating at "30 or 40 d".
- **Fig. 2D/7 legends.** The `ƒ` marks are the paper's third symbol for Student's t test against d 30.
- **MTT or MTS.** Fig. S4D axis says MTT; Methods describe only MTS. Suspected error on those items.
- **Not recorded.** iPSC lane of the Fig. 2B blot (no ISO time course); Cav1.2 ("not shown"); Fig. 6E bars (1/ΔCt of Table S1); Fig. S6 (scheme); the Ca2+ transient method, which no result uses; 37 °C of the 1 h ISO incubation in Fig. 5 (a treatment, not a measurement temperature); Y27632 at replating (no field); reprogramming by Sendai virus.
- **n and spread.** n is not stated for Figs. 2D, 4C–D, 5A, 6C–D, 7, S1, S2, S3, S4 and S5; SEM comes from Methods or the legends.
- **Table S1 FPKM columns.** Column order read from the page image (rotated headers); blank cells are not recorded. GRM1 at d 30 is "Undetected" (note, no value).

## Vocabulary agent

- **No flags.** Two split requests: "adult" of "adult murine CMs" (→ donor_age) and "human embryonic kidney 293" (→ cell_line; HEK293 is CVCL_0045, the field is not stated there).
- **Phosphoproteins without a ratio** go to `protein_level` with protein "phospho-X" (site in `epitope`), because the key matches `protein` only; phospho/total ratios go to `phosphorylated_protein_fraction` with protein "X". "Relative amount" in Fig. 3B may already be over total protein; the paper does not say.
- **CaMKII site** is S287 in Fig. 2B and T287 in Fig. 6D; kept as printed.
- **β-AR proportions** use `transcript_isoform_fraction`, although the receptor subtypes are separate genes (as MYH6/MYH7 are); no new term made.
- **ΔCt** falls as expression rises; it sits on `gene_expression` with `scale: ΔCt`, and the key does not match `scale`. A direction computed from these values would be inverted.
- **Change of beating rate** is contraction frequency with `expressed_as: % change`, as worded; the figures plot control at 100, so "% of baseline" may be meant (record: suspected error). `chronotropic_response` not used: the wording also covers ICI without agonist.
- **MTS/MTT viability** → `metabolic_viability` (assay qualifier); `tetrazolium_salt_reduction` overlaps it (near-duplicate terms). `expressed_as` left to the values. The other wording, "cell death", is matched by code.
- **cAMP**: the term's label says cytosolic and its dimension is dimensionless; here it is a whole-cell immunoassay in pmol/mg protein.
- **Left ventricular and atrial tissues** → native heart tissue with `region`; the value does not say adult (donor_age does), so `adult_heart_tissue` was not inferred.
- **Receptor internalization** (Fig. 5A) → protein subcellular localisation, protein "Flag-tagged β-AR"; the subtype is in `transgene`. Fig. 5B counts and percentages share one new term with `receptor` left out, since it differs by group.
- **Alignment of PLN and SERCA2** names two proteins in one finding; mapped once as printed to co-localisation, not flagged.
- **Chronic β-AR stimulation** → the ChEBI role beta-adrenergic agonist; the abstract names no compound.
- **Lines**: Line 1 and Line 2 are own terms without synonyms (the words are too generic); the main control line is not stated.
- **Ids not found in ChEBI**: PP1 (analogues only), 8CTP-2Me-cAMP (probably a misprint of 8-CPT-2Me-cAMP; kept as printed). Gene and protein names as printed, except CAVIN4 for "MURC/Cavin4".

## Formula agent

- **One derivation per gene, protein or panel** for qPCR, blots, cAMP and viability; not repeated for every compared pair.
- **β-AR qPCR (Fig. 1B–D).** Methods give "(DDCT/slope)" for expression between β-ARs; written as the quotient printed, mapped to `ratio_def`, with 2^-ΔΔCT and a power of ten as alternatives. Which panel uses which method, and any slope, are not stated. Fig. 1A is taken as 2^-ΔΔCT although its axis is the same.
- **ΔΔCT assumptions.** Not stated, except Fig. 1A, where the standard-curve sentence is reported (no slope or efficiency value).
- **β1 share of cAMP and PLN (Fig. 3).** "CGP-dependent inhibition" names no reference (ISO, or ISO minus control): `no_formula`, two alternatives.
- **β1 share, d 90.** 36% (text) is the output; 35% (legend) is only bounded.
- **Beating rate.** "Increased by 123%" is written as a relative change, as worded; "% of control" is an alternative (Fig. 2E plots control at 100). The ISO rate is not printed.
- **cAMP fold.** 294/31 = 9.48 is consistent with the printed 9, but its denominator is the value the reader suspects is the control's, so agreement does not confirm that value.
- **Fig. 5B counts** are in the image only: anchored to the legend, label given in `where`. Counts are exact, but the gate gives them last-digit intervals, so 59/65 = 90.8% against 90% and 8/59 = 13.56% against 13.5% read as consistent only through that interval. Pooled over 2 experiments.
- **Viability axis "% of Control"** (Fig. 6A, B) is in the image only, so `anchor: not stated`. Cell death (5%, 55%) has no stated formula: `no_formula`, alternative 100% minus viability.
- **Standard curve for cAMP**: form not stated, `no_formula`. FPKM columns are borrowed values, not derived. Fig. 6E (1/ΔCt) has no item.
- **ΔCt of Table S1** maps to `difference_from_reference`; raw Ct are not printed. Not used as inputs to the Fig. 1 folds (TaqMan array, not the SYBR assay): observation only, 2^-ΔΔCt from Table S1, d 90 and d 60 vs d 30, gives 13.1 and 9.6 for ADRB1 (printed 15, 10) and 5.9 and 3.6 for ADRB2 (printed 3, 2).
- **GAPDH** is called a loading control, not a denominator, so no blot derivation divides by it.
- **Proposals**: none needed.
