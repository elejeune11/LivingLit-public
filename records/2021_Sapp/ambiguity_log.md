## Record reader

- **A set spanning several sentences cannot carry one anchor.** `supplements` for the cardiomyocyte units is
  B27 minus insulin (day 0–7), B27 supplement (day 7–15), 5.5 mM lactate (day 15–25) and penicillin/streptomycin, and no
  single quote holds all of those words, so no composite value can pass the context-anchor check. I wrote the value as
  `penicillin/streptomycin` (the one addition the paper states for all cells) and put the other members in
  `qualifiers`, each anchored by its own sentence (`B27 minus insulin: day 0-7 of differentiation`,
  `lactate: 5.5 mM`). The same for polybrene in the infection units and FBS/insulin in the BT549 and HEK units. The set
  is complete, but its members sit in qualifier keys rather than in the value; the spec does not say what to do here.
- **Dose levels of a dose–response curve are not groups here.** The brief says a level of a number is its own group. The
  dose-response panels (Fig. 3a, 4a, 4b, 4c, S2d, S7a, S8a) print only an axis of concentrations and asterisks whose
  dose I cannot assign from text, so one group per level would have forced me to invent which pair each mark belongs to.
  I used one group per condition (scramble/sh1/sh2, control/naringin, control/dox) and wrote the concentration the text
  states for the result as an item-level `treatment` qualifier (`0.1–3 μM`, `higher concentrations`, `0.1–0.3 μM`). The
  figures reader can give the per-dose points an `x`.
- **No field holds a differentiation stage.** Fig. 2d/2e and Supplementary Fig. 4 compare the plasmid library, the iPS
  stage and the cardiomyocyte stage. I made these groups with full contexts (unit context empty) and separated them by
  `cell_types` (iPS cells / cardiomyocytes / not applicable). The plasmid-library group is `engineered` with every field
  *not applicable* and an `other_conditions` line, because it is this paper's reagent, not another study's data.
- **Non-directional claims.** For a claim that asserts no direction ("markers are unchanged", "protein was expressed"),
  I judged the direction dimension *follows* (nothing to contradict) rather than *cannot judge*, so that the verdict is
  not dragged down by a dimension the claim never uses. The spec does not say which.
- **Cells and media with no field.** BT549 and HEK293T are kept in RPMI + FBS + insulin and DMEM + FBS; `cm_medium` and
  `hipsc_medium` do not fit them, so the medium is a unit `other_conditions` entry.
- **Reverse transduction has no field.** The condition that Fig. 1b and 1c vary (infecting during plating rather than
  after attachment) is a group `other_conditions`, so code will find no contrast for those pairs. Likewise "standard
  infection protocols" and the flow "No Ab Control".
- **Gene-ontology clusters are not groups.** Supplementary Fig. 4b and 5 print an enrichment score per annotation
  cluster. I wrote one item per cluster with the cluster in the measure ("enrichment score for the Iron Metabolism
  annotation cluster"), since a cluster is neither a group nor an `x` on a curve.
- **Western-blot molecular weights not recorded.** The "(80 kDa)", "(64 kDa)", "(45 kDa)" labels and the ladder in
  Fig. 3e/f are expected sizes annotating the blot, not measurements, so they are not values.
- **Left out and logged:** Fig. 1a (schematic), Fig. 1d and Supplementary Fig. 1a (bright-field and fluorescence
  images, no measurement), Supplementary Fig. 10 (full-length blots of data already in Fig. 3e/f and S8b), the library's
  composition ("~ 75,000 total sgRNAs targeting ~ 19,000 human genes", a property of the cited Brunello library, not a
  measurement here), and the fitted bell-shape dose-response curve (a model output).
- **p = 0.0012 against the released data.** The text prints p = 0.0012 for SLCO1B3; the gene-level source data
  (MOESM2, D40) holds 0.001289, which rounds to 0.0013. I recorded the printed p only and left the released value to
  the figures-and-data reader, so code reports the disagreement rather than me choosing.
- **Missing file.** Supplementary Video 1 is not in the folder; the discussion claim about contraction/relaxation rests
  on it, which is why that claim's presence dimension is *overstated*.

## Vocabulary agent

- **Flow-cytometry "protein expression".** Fig. 2c and Supplementary Fig. 2c call the cTNT and MLC2 read-outs "protein
  expression", but the method is flow cytometry, so I mapped them to *marker-positive cells* with `marker` cTNT/MLC2
  rather than to *protein level* (a western-blot amount against a loading reference). If the panels are intensity
  histograms rather than positive fractions, this is the wrong measure; the mapping carries a note saying why.
- **No MONDO class for doxorubicin cardiotoxicity.** Searched MONDO for "cardiotoxicity", "drug-induced cardiomyopathy"
  and "toxic cardiomyopathy": MONDO has drug-induced myopathy and drug-induced liver injury but nothing for
  anthracycline or drug-induced cardiac injury. I used `adopt_own` (`disease_model:doxorubicin_cardiotoxicity`), as the
  field already holds own terms (cardiac hypertrophy, cardiac fibrosis), rather than mapping to the broader
  *cardiomyopathy* with `no_ontology_term`. The spec allows either reading; a decision would help.
- **No CL class for breast cancer cells.** `cell_types: breast cancer cells` (BT549) maps to CL:0001064 *malignant
  cell* with `no_ontology_term` naming the missing breast carcinoma class. I deliberately did **not** add "breast
  cancer cells" as a synonym of *malignant cell*: it would silently drop "breast" for every later paper.
- **IPSL1 has no accession.** Searched Cellosaurus for IPSL1 and iPS-L1; the hits are unrelated LUEi/ZZU lines. Adopted
  as the own term `cell_line:ipsl1` (the paper names it only as a gift from Eric Adler).
- **thiazovivin is not in ChEBI.** Adopted as `treatment:thiazovivin`; the field `supplements` already holds an own
  term for it, so the same compound now has two own ids in two fields, which a later merge may want to reconcile.
- **"half density" is flagged (*placeholder*).** `seeding_density` is a quantity and the paper gives the low-density arm
  only as half of a standard density it never prints, so no number can be recorded. Flagged, not inferred.
- **Transient vs stable over-expression.** The two wordings differ only in that dimension, so I added the qualifier
  `expression_mode` to `transgene:overexpressed_gene` and set it to *stable* only where the paper says stable; I did not
  write *transient* for the bare wording, even though that unit's methods say transfection.
- **New measures for the screen.** The pooled-screen read-outs had no terms: I added
  `measure:crispr_screen_readout` with children for sgRNA abundance, sgRNA enrichment score, and three library-coverage
  measures (fraction of sgRNAs, fraction of genes, number of genes), because the same figure reports coverage over
  guides and over genes, as a percentage and as a count. Thresholds ("10 read-counts or higher") are the field-wide
  `level` qualifier, not terms. Their standing keys name `transgene`, since what a screen recovers depends on the
  library carried; `sgrna_score` also names `method`, as the score is algorithm-dependent (RIGER/Mageck, KS test).
- **"Cell Count" and "Cell Number (in Millions)"** both map to *cell number per well* (nuclei per well of a 96-well
  plate; cells per well of a 6-well plate). "Normalized Cell Count" is the same measure `expressed_as: normalised`;
  what it is normalised to is not stated in the legends, so `normalised_to` is left out.
- **Measure wordings that name a gene.** "POU5F1 gene expression", "sgRNA Score for SLCO1A2" and the per-cluster
  enrichment scores carry the gene, the target or the annotation as qualifiers. For the enrichment scores I also had to
  supply `gene_set` from the unit (genes lost at the iPS stage / at the cardiomyocyte stage / top 100 enriched after
  doxorubicin), which is not in the measure's own wording.
