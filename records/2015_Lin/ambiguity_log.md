## Record reader

- **Supplement is image-only.** Every page of `supp_8.5.457_DMM019505.pdf` is an image, except for the movie captions. Items and context values that rest on it (S1–S6 legends, the S2b CTNT+ gate labels, the S3 Q1-LL percentages) are anchored `kind: unit` with `file`, so code cannot check their quotes. Supplementary Table S1 lists primers only and holds no values.
- **Fig. 4B brackets.** I read the significance marks from a low-resolution page render, because renders to /tmp were blocked: ns S3–Y1, ** S3–DMD-iPS1, * S3–DMD15, ns DMD-iPS1–DMD15. The * and ** could be swapped between the two DMD pairs. The figures reader should confirm.
- **Group-level comparisons stated without a test.** Fig. 2A says "significantly increased amount of cell debris" with no test or n. I wrote this as a main effect, {DMD-iPS1, DMD15} against {Y1, S3}, with `p: not stated`. A main effect is the only schema form for "DMD EBs vs control EBs", but no ANOVA was run.
- **Text directions without marks.** Fig. 2D: the text claims an increase against Y1 as well as S3, but only S3–DMD-iPS1 carries a mark, so I gave the Y1 pair `p: not stated`. Fig. 3B NPPA and S4 UC-CASP3, whole DIABLO and whole CYCS carry no mark, so they are `not stated`. I did not write them as n.s.
- **L-type Ca2+ current (F5A).** The text says "reduction", which I recorded as `stated_direction: down`. The current is plotted as negative pA/pF, so the numbers rise. I left `asserts_direction` unset on res_ICaL for this reason and added a note on the item.
- **Fig. 3B DMD line.** The legend says only "DMD CMs". I assigned DMD-iPS1 because Fig. 3 and the Methods compare DMD-iPS1 with S3 (S3 is set as 1).
- **Purity as a group field.** Purity differs by line: S3 and DMD-iPS1 "over 75%", DMD15 "∼26%", and Y1 is not stated. I put it in each line group, so DMD15 pairs also differ in purity. "over 75" (a bound) and "∼26" (with the U+223C tilde) may not be read as a bound or as approximate by the number parser.
- **wnt_inhibition_days.** I wrote "day 4-8 and day 8-22" as printed for XAV 939, rather than a computed "day 4-22". wnt_activation_days is `not applicable` because the protocol uses BMP4/activin A and has no Wnt activator.
- **preparation wording.** There is no "lysate" in the text. Westerns are "total proteins" or a named fraction, and RNA and PCR units are `not stated`. Immunostaining units are `not stated` because only the PI, TEM and MitoTracker methods say "fixed".
- **Cell-line citations.** Park 2008, Dick 2013 and Carvajal-Vergara 2010 are the sources of the lines. I gave them the purpose `borrows_method`, because no purpose fits "borrows material".
- **No by_reference values.** The protocol cites Lin 2012 but also states the factors, and the patch clamp method cites Han 2014 but states its protocol.
- **Fig. 2C n.** The legend gives cell counts per group (DMD15 n=53) together with "mean±s.d. of four independent experiments". I recorded both in `n.printed`. It is not clear which unit the t-test used.
- **Fig. 2D vs S2b.** The text says PI was compared "only among iPSCs with similar CM generation efficiencies (Fig. S2b)", but S2b shows no Y1 purity. I did not flag this as an error.
- **Translational Impact box.** It repeats the abstract's claims, so I did not record them a second time.
- **Fig. 3A heat map.** The legend says "mean±s.d." for a heat map, which cannot show an s.d. I did not record this. The heat-map genes are a single item, plus CASP3, DIABLO and XIAP items with the directions the text states.
- **Schematics** (Fig. 1B, 1C, 4E, 6D, S2a) are not evidence and are left out.

## Figures and data reader (S4)

- **S4 not read: no points.** The supplement page holding Fig. S4 (p. 4) is one raster image. All ten panels are bars: Control is drawn at 1 with no error bar, and DMD has an s.d. error bar of triplicate experiments. No individual points are plotted, so I wrote `no_points` and no script. No table or released data file gives these values. The paper releases no .xlsx or .csv, and Supplementary Table S1 lists primers only.
- **Caspase8 has no stated direction.** By eye, the DMD bar is about 3.8 against the control's 1, an increase marked *. The record gives no `stated_direction` for S4_CASP8. That is consistent with the text, which does not describe CASP8, so this is not a record error.

## Figures and data reader (S6)

- **S6 not read: no points.** Supplementary Fig. S6 (supplement p. 6, one raster image) has two bar panels, (a) Diablo and (b) XIAP. The untreated DMD iPSC1 CMs bar is drawn at 1 with no error bar, and the DMD+P188 bar has an s.d. error bar of triplicate experiments. No individual points are plotted, so I wrote `no_points` and no script. No table or released data file gives these values. The paper releases no data files.
- **Untreated fixed at 1.** The untreated group is normalised to 1 and has no spread. The legend's n=3 counts experiments.

## Vocabulary agent

- **DMD-iPS1 is Becker in Cellosaurus.** CVCL_C990 (Park et al. 2008, 6Y male; the paper's source) lists Becker muscular dystrophy, and the paper says Duchenne. I adopted CVCL_C990 for the line and MONDO:0010679 (Duchenne) for `disease_model`, as each source states. Two other Cellosaurus lines are also called DMD-iPS1 (CVCL_RV20, CVCL_C991). I chose the Boston line because of the citation.
- **No Cellosaurus entry** for DMD15, Y1 or the BMD1 fibroblasts, so they are `adopt_own`. Cellosaurus has a "BMD1" synonym, but it belongs to CCMi002-A, an iPSC line. The paper's BMD1 are fibroblasts with no source given, so I did not adopt that id.
- **Fibroblasts in `cell_line`** (S1 group `fib`): the field is for hiPSC lines. The record puts the somatic source of a positive control there. I mapped it as stated and did not fix it.
- **Poloxamer 188 is not in ChEBI**, only the class Poloxamer (CHEBI:32026). It is `adopt_own` (`treatment:poloxamer_188`) with an xref to the class.
- **"human ESC medium"** was mapped to `hipsc_medium:ksr_medium` (Methods: DMEM/F12 + 20% KSR + bFGF). I added no synonym, because other papers' "human ESC medium" may be another formulation.
- **Flag (several measures):** "gene expression (log2 FPKM) of representative genes" is a heat map of many genes in one value.
- **One measure for a set of genes or antibodies.** "retroviral transgene expression" (four transgenes) and "dystrophin band size (NT and Rod antibodies)" were each mapped as one measure. I did not flag them. The reader could split them per gene or per antibody.
- **New measures.** `genomic_variant_detection`, `apoptotic_cell_fraction` (PI/FACS of DNA fragmentation; sub-G1 is not stated, so I did not use cell-cycle phase), `depolarised_mitochondria_cell_fraction` (JC-1 green) and `protein_subcellular_localisation`. I added the qualifier `epitope` on `protein_level` for the NT, Rod and CT dystrophin antibodies.
- **References of "relative" values not stated:** relative C-CASP3+ CM ratio, the PI apoptosis ratio, the JC-1 green fold change and relative resting Ca2+. I wrote `expressed_as` without `normalised_to`. "relative expression of cleaved Caspase3" and "of XIAP" are normalised differently in S4 and in Fig. 6B/S6, so `normalised_to` is left to the values.
- **Q1-LL gate.** The reader wrote "cells negative for red JC-1 (Q1-LL)". A lower-left quadrant is usually negative for both channels. I mapped it to the depolarised-cell fraction as worded. The reader could check the plot's axes.
- **Collagenase B + Trypsin.** The mapping qualifier `type: B` belongs to the collagenase only. The mapping format cannot attach a qualifier to one term of a set.

## Formula agent

- **Nothing to rebuild.** No derived value is printed, and no figure was read (every bar panel is `no_points`; no data files). All 34 derivations therefore have no `output` and are *cannot check*. They record the stated formula so that a later reading or data request can be checked.
- **Image-only supplement legends (S4, S6).** "Normalized to GAPDH, control (untreated) set as 1" is stated only inside the image-only supplementary legends, which code cannot search. I wrote the formula from those legends (via `ratio_of_products`) and anchored it to the main-text "The intensity of bands was quantified using ImageJ". The normalisation part of the anchor is therefore not checked by code.
- **q-RT-PCR (F3B).** The paper states the CYPG internal control and "control S3 … set as 1", but not 2^-ΔΔCt. I mapped the stated double normalisation to `ratio_of_products` and gave ΔΔCt as a labelled alternative. Because I did not map to `fold_change_from_ct`, there is no assumption report for that model's efficiency assumptions. Note that neither efficiency assumption is stated.
- **"Relative" with no reference** (F2C/F6C C-CASP3+ ratio, F2D PI ratio, F4B JC-1, F6A resting Ca2+). Each axis says "relative", but the paper never names the reference group. I recorded the stated fraction (C-CASP3+ CTNT+ / CTNT+; JC-1 green ratio) where the words give one, and wrote `no_formula` for F2D and F6A. F4B's legend says "relative change", but its axis says "relative fold change". I took the ratio as primary and relative change as an alternative.
- **F6B normalisation.** Fig. 6B gives only "band intensity", whereas the S6 legend for the same experiment says GAPDH-normalised. I wrote `no_formula` and gave both readings as alternatives.
- **F2C n.** The per-group cell counts (n=657 …) may be the summed denominators (CTNT+ cells) of the fraction. That is not stated, so they are not inputs.
- **Fig. S3 Q1-LL percentages** are single representative FACS plots. I did not use them as inputs to the Fig. 4B means. I applied `fraction_bounds` to them and to the S2b CTNT+ percentages ("over 75" and "∼26" included).
- No proposals: the library already covers every stated step.
