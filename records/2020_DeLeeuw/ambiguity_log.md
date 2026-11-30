# 2020_DeLeeuw

## Record reader

- **A paper that is mostly not about cardiomyocytes.** This is a reprogramming/differentiation methods paper: one
  cardiac unit (Fig. 2, immunostaining only) and six neural units. The field set has no field for a neuronal
  differentiation medium, so the two media compared in Figs. 4 and 5 (Pistollato and Gunhanlar) are written as
  `other_conditions` of each group, with their components in `supplements` and CNTF in `treatment`. I did not force
  them into `cm_medium`, which is declared as the cardiomyocyte medium.
- **µ and × are lost in this PDF's font.** Both extractors read "µg/mL" as "lg/mL" and "×" as "·", so no quote
  containing µ or × can be found. Quotes for the seeding densities and for the two media therefore carry the
  extracted glyphs ("1 · 105 to 1 · 106 cells", "5000 lg/mL Streptomycin") while the values keep the printed form
  ("1 × 105 to 1 × 106 cells"). Flagging this rather than silently rewording the paper.
- **The sign of a printed difference.** Supplementary Data S1 prints, for each gene, a matrix whose upper right half
  holds a difference and whose lower left half holds the Tukey-adjusted P. The difference is row minus column, that
  is earlier stage minus later stage, while each item is written condition (later stage) first, reference (earlier
  stage) second. I kept the printed sign and wrote `between: [row group, column group]`, so the value's pair order
  is not the item's `compares` order. The schema does not say which order `between` carries.
- **"Mean difference" or "fold change"?** The header row of every table in Supplementary Data S1 says "Mean
  difference"; the caption calls the same half "fold change differences between two groups". Recorded as a
  `suspected_error` on `F3E_POU5F1` (it is a property of the whole supplement, and the schema has no place for a
  unit-level suspected error). The unit of every difference is written "not stated" for the same reason.
- **One item per Tukey pair.** Supplementary Data S1 prints all 15 pairs for each of 11 genes, so the record holds
  165 pair items. I also wrote one measurement item per gene (`F3E_<gene>`, all six groups, no values) so that the
  figures reader has somewhere to attach points read from Fig. 3E, which plots the per-sample values.
- **Qualitative items.** Figs. 1B/1E/1F, 2C, 3C, 3D, 4 and 5 report only what was seen in images. I recorded them as
  items with a finding and, where the text states a direction with no numbers, a `stated_direction`. Whether an
  immunostaining "present/absent" statement is a measurement at all is left open by the spec; I treated it as one.
- **Tables 1-3 are reagent lists.** The spec says every table is a unit, so T1, T2 and T3 are units with a `where`,
  a title and no groups or items. They hold primers, antibodies and assay IDs, not measurements.
- **Passage number has no field.** Fig. 1D separates PBMC+pEV, iPSC passage 1 and iPSC passage 5-13, and Fig. 1F is
  "after five passages". The groups differ only in `cell_types` (PBMC against iPSC) plus the passage, which is
  written as an `other_condition`; code will therefore find no contrast between the two iPSC groups.
- **Fields I left "not stated" rather than inferring.** `number_of_lines` (the paper says "the iPSC clone" but never
  gives a count), the cardiac differentiation's factors and days (a Gibco kit, composition not printed), the medium
  behind Fig. 3D/3E (the paper does not say which of the four protocols those cultures received), and
  `day_of_measurement` for the iPSC and NPC samples of Fig. 3E.
- **`differentiation_factors: SMADi`.** The only differentiation molecule named for the neural path is the SMAD
  inhibitor in "STEMdiff Neural Induction Medium+SMADi". It is a medium name, not a molecule name; I used it
  because the field asks for the molecules of the differentiation and nothing else is printed.
- **The abstract's "five weeks".** The abstract says the neuron-astrocyte culture matured "within the course of five
  weeks", while the printed protocol is about 26 days plus up to four weeks. Judged as `scope: overstated` on C3
  rather than recorded as a suspected error, because it is a claim about this paper's own culture.
- **Claims that compare with another paper.** C20 and C21 compare these cultures with the authors' hESC cultures
  (de Leeuw et al., 2020). The other side is not shown here, so their comparison dimension is *cannot judge*.

## Figures and data reader

- **F3E: no points.** Fig. 3E (page 7, a raster image) shows, for each of 11 genes, one bar per group (mean) with an
  error bar; no individual sample points are plotted. Written as `no_points` in `figures.yaml`; no script, no readings.
  Means and error bars were not read, as no check uses a mean and error bar read from a bar.
- **No released data.** `Supp_Data.docx` (Supplementary Data S1) holds only the Tukey pair matrices (difference and
  adjusted P) per gene, already recorded as the S1 pair items with table-cell anchors; it gives no per-group or
  per-sample values, so no `data.yaml` rows were written. The record lists no .xlsx/.csv files.
- **Per-gene measurement items `F3E_<gene>` stay without values.** The record reader created them for points from
  Fig. 3E; since the figure has none, they have nothing to attach.

## Vocabulary agent

- **Off-field paper.** Most of the paper is about iPSC reprogramming and neuron-astrocyte cultures, not hiPSC-CMs. Neural
  cell types were adopted from CL (`CL:0011020`, `CL:0000540`, `CL:0000127`, `CL:2000001`). A new measure,
  `measure:neural_marker_panel_staining`, sits beside the cardiac and pluripotency panels.
- **Marker panels vs *several measures*.** Values such as "immunostaining for TUBB3, NeuN, TAU, MAP2, SYNPR and GFAP"
  name several proteins. They were mapped to panel terms (qualifier `markers`) and not flagged, because the paper judges
  each panel together as one finding. A stricter reading would flag them *several measures*.
- **"fixed in QIAzol"** (preparation, F3E) was mapped to `preparation:rna_extract`. QIAzol lyses cells for RNA
  isolation and does not fix them, so the wording "fixed" looks like a misreading. No synonym was added.
- **"effect of CNTF addition"** was flagged *not a context*. It names an interaction effect, not what was measured. The
  reader should name the measured quantity, probably the astrocyte to neuron ratio or the amount of astrocytes.
- **Supplements of the Gunhanlar medium.** The record lists "dibutyryl cyclic adenosine monophosphate, ascorbic acid and
  laminin" under a qualifier `also` instead of in the supplements value, so they are not mapped. "B-27-retinoic acid
  supplement" is read as B-27 without retinoic acid and kept as the B27 `formulation` qualifier.
- **"SMADi"** (Stemcell supplement, components not stated) is an own term with no synonym, because the bare word would
  match generic SMAD inhibition elsewhere. ChEBI has no entry for it. "episomal vectors" also got no synonym, for the
  same reason; only "oriP/EBNA1-based episomal vectors" was added.
- **Cell line.** The pinned Cellosaurus has no entry ('RIVM', 'de Leeuw'), so the line is an own term for this study's
  unnamed clone.
- **By-eye measures.** "cell growth", "amount of astrocytes", "astrocyte to neuron ratio", "cell colony size" and
  "network morphology" are all judged from images. They were mapped to `cell_proliferation`, the new
  `cell_type_abundance`, `marker_positive_ratio` and `cell_network_formation` (new qualifier `feature`). These are
  judgement calls between near siblings.
- **Gene expression** was mapped with `expressed_as: fold` (2-ΔΔCt) and `normalised_to: HPRT1, GUSB and POLR2A`. The
  S1 tables print "Mean difference" (see the reader's suspected error), so the S1 differences may not be in fold units.

## Formula agent

- **Nothing can be rebuilt.** No Ct values, no group means, no readings (Fig. 3E has bars only, not read) and no data
  rows. All 189 derivations (11 × ΔΔCt, 11 × 2^-ΔΔCt, 165 × Tukey mean difference, 2 × copy number) have only `not_stated` inputs, so
  every chain is *cannot check*. They are written so the method is on record and the completeness list is right.
- **Which quantity the S1 difference is taken of.** The text never says log2; only the figures reader's description of
  the Fig. 3E axis ("log2 expression relative to iPSC") does. The S1 caption says "fold change differences", the
  header says "Mean difference". I mapped to `difference_from_reference` (row mean minus column mean, Prism's Tukey
  output) and listed three labelled alternatives: difference of mean log2 values, difference of mean linear values,
  and a ratio (the caption's wording). Negative printed values (e.g. −0.7995) are not possible for a ratio; left for code.
- **Inputs that are group means of another item.** Each difference's two inputs are means of `F3E_<gene>` for two
  groups. An `item` input resolves to a single `group`, so a two-group difference cannot point at the item; I wrote
  `not_stated` with a note naming the item and group. The spec could allow `item` + `group` per input.
- **ΔΔCt step with three reference genes.** How HPRT1, GUSB and POLR2A were combined into one reference Ct (mean Ct,
  geometric mean of quantities) is not stated, nor is the calibrator group in the text. Written as `not_stated`
  inputs on `delta_delta_ct`; both assumptions of `ddct_relative_expression` reported `not stated` (no efficiency
  or standard curve is reported for the gene-expression assays).
- **Episomal copy number (F1D)** is from a standard curve normalised to ACTB; with only "<0.01" / "<0.0001" printed and
  no formula beyond "matched with the copy numbers of the standard curve", I wrote `F1D_ev_p1.copies` and
  `F1D_ev_p5.copies` as `no_formula` (curve interpolation is not a closed-form entry). The printed values are
  detection limits ("<"), which a chain cannot judge as point values anyway.
