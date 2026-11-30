## Record reader

- **Matrix-only units and the cell context fields.** Fig. 1B–F measures the matrices themselves, with no cells
  present. Every cell field there is *not applicable*, which differs from the cell units, so almost no field could
  sit in `default_context` (only `species: human`) and each unit repeats a full context block. The spec does not
  say whether a cell-free characterisation panel should be a unit at all; I kept it, because its values are printed
  measurements the paper's first claims rest on.
- **The ECM coating: `substrate` or `replating_coating`.** The compared matrices (Matrix Plus, CELLvo Matrix,
  Matrigel) are coatings onto which thawed cardiomyocytes are plated, so both fields fit. I put them in `substrate`
  (the material the cells sit on, and the field a cross-paper stiffness comparison would use) and wrote
  `replating_coating: not applicable`, rather than state one fact in two fields.
- **`maturation_strategy`.** The paper's maturation intervention *is* the ECM, already recorded as `substrate`;
  writing it again as a maturation strategy would double-code one fact, and writing `none` would assert an absence
  the paper does not state. I wrote *not stated* for every cell unit. A field-level link (`substrate ~
  maturation_strategy`) would be the clean fix, like `genotype ~ disease_model`.
- **Paper-wide test and spread.** The supplement says only "Student's T test or ANOVA followed by Tukey's test …
  as appropriate" and "Data was expressed as mean±SEM". No item names its own test except Fig. 5D (unpaired
  t-test), so I wrote `test: not stated` and `spread: SEM, spread_source: methods` throughout. Where the text calls
  an effect significant but prints no P, I used the Methods' threshold, written as `P < 0.05 (Methods)`.
- **Fig. 1D is an image-only table of 51 proteins.** I recorded one item per gene symbol (measure
  "<GENE> relative abundance"), anchored `kind: unit`, so the vocabulary agent can map one measure with a `level`
  qualifier. Cells printed "-" gave no value; TIMP3's MatrixPlus cell is blank rather than "-", which I logged as a
  suspected error.
- **Per-drug numbers in Fig. 3C.** Making one group per drug (25 groups) seemed out of proportion, so the groups are
  the three risk classes and the per-drug numbers (dofetilide 83%, disopyramide 66%, clozapine 1 well) sit as values
  with the drug in `x`. `x` is documented for dose, frequency and time; using it for a drug identity is a stretch.
- **Bounds as values.** "coefficient of variance … well below 10%" (text) against "variation below 6%" (legend) are
  bounds, not point values. I wrote them as `< 10` and `< 6` so the reported-twice check sees both; the schema has no
  kind for a bound.
- **Drug risk classes as `treatment`.** "high / intermediate / low risk drugs at 10 × ETPC" is a set of molecules
  named only in the supplemental tables, so the stated treatment value is a class name, not a molecule; the
  vocabulary agent will have to flag it.
- **Supplemental Tables 1–3** (drug, risk class, four doses, Cmax) are the design of the screen, not measurements of
  the groups, so they feed no values. They are image tables inside the .docx; the .docx is used for the
  Supplemental figure 3 and 7 anchors.
- **Left out and logged:** Fig. 1E heat map (clustering of composition, a computed analysis), Supplemental figure 1
  (principal component analysis — a model output, and the only support for the batch-reproducibility claim),
  Supplemental figures 2, 4, 5, 6 and 7 (images with no measurement), and Figs. 4, 5A–C, 6A–H, 7A–E, G–L (images).
- **Two directions for one result.** The Results say Matrix Plus has *lower* adhesion than CELLvo Matrix; the
  Discussion and Fig. 1C say *higher*. I took the Results sentence as the stated direction of the item, because it
  is the sentence that reports the panel, and recorded the conflict as a suspected error rather than choosing the
  figure.

## Figures and data reader

- **F1BC (Fig. 1B,C, page 4, raster image): recorded as `no_points`.** Fig. 1C has violin plots (adhesion, pN;
  Young's modulus, kPa) with a median line and quartile lines only. No individual points are plotted, so no script
  was written. Fig. 1B shows representative AFM maps with colour bars only. Roughness has no plotted values.
- No released data or supplement table holds the AFM values. The supplement .docx has one table, which lists
  antibodies.
- Seen in passing (not stored): the adhesion violin for Matrix Plus sits above the one for CELLvo Matrix, with
  medians of about 120 and 60 pN. This fits the suspected error the record reader logged for F1BC_adhesion.
- **F1D (Fig. 1D, page 4, raster image): recorded as `no_points`.** The panel is a table embedded as an image, not a
  plot: one printed mean relative abundance (% total spectra, averaged over n = 3 biologic replicates) per protein and
  matrix, with '-' where not detected. It has no individual points or error bars, so no script was written. The printed
  values are already in the record's F1D items.
- No released data holds per-replicate abundances. Per-lot values (MP-1..3, CM-1..3) appear only in the Fig. 1E heat
  map, which is row-centred and unit-variance scaled, so absolute % total spectra cannot be recovered from it.
- The gene symbols in the Fig. 1D table are not in the PDF text layer, because the table is an image.
- **F2AB (Fig. 2A,B, page 6, raster image): recorded as `no_points`.** Fig. 2B shows bar charts (beat rate, Hz;
  APD80, ms; conduction velocity, cm/s), with one mean and one error bar per group for baseline and E-4031 on each
  matrix. No individual monolayer values are plotted, so no script was written. Fig. 2A shows representative traces;
  its TdP occurrence labels (6/6, 0/6, 1/6) are already in the record.
- No released data or supplement table holds the Fig. 2 values. The supplement .docx has only the antibody table.
- Seen in passing (not stored): the bars match the stated directions. Beat rate falls with E-4031 on CELLvo Matrix
  as well as on Matrigel, which the record has no item for. On Matrix Plus the beat-rate bar rises slightly
  (Δ + 0.22 Hz is consistent), and conduction velocity drops from about 30 to about 9 cm/s.
- **F2CD (Fig. 2C,D, page 6, raster image): recorded as `no_points`.** Fig. 2D shows bar charts (beat rate, Hz;
  APD80, ms; conduction velocity, cm/s), with one mean and one error bar per group for baseline and ranolazine
  (100 µM) on each matrix. No individual monolayer values are plotted (n = 6 per the legend), so no script was
  written. Fig. 2C shows representative traces only; no TdP-like activity is visible, consistent with F2CD_tdp.
- No released data or supplement table holds the Fig. 2C,D values; the paper's only data-like file is the supplement
  .docx, whose one table lists antibodies.
- Seen in passing (not stored): the bars fit the printed deltas (CELLvo beat rate about 0.88 → 0.78 Hz; APD80 rises
  on all three matrices). The Matrigel baseline APD80 bar shows no visible error bar.

## Vocabulary agent

- **Treatment "low / intermediate / high risk drugs"** (F3B, F3C groups): each group pools wells given different drugs
  of one CiPA risk class. I treated the class as one context and mapped it to the broader ChEBI `drug` (CHEBI:23888) with
  a new qualifier `risk_category`, reported as *no ontology term*. Flagging *several conditions* was the alternative; the
  paper only gives statistics per class, so a re-read could not split it.
- **Genotype "R403Q"**: the paper names the variant but never the gene (it is classically MYH7). Mapped to
  `genotype:gene_variant` with variant R403Q, not to `genotype:myh7_variant`, so that the gene is not inferred.
- **Cell line "MyCell Cardiomyocytes"**: not in Cellosaurus. Added the own term `cell_line:block_mycell_hcm_r403q`, with
  a study-specific label, because "MyCell" is a custom-line service and not one line. Its anchor (a panel heading in
  the supplement figure) is not in the docx text layer, so I added no synonym.
- **Substrates**: added `substrate:cell_derived_ecm` with Matrix Plus and CELLvo Matrix under it. Their labels equal the
  stated text, so code matches them.
- **"action potential conduction velocity"** was matched by code to {action_potential, conduction_velocity}, a set of
  two measures. I added it as a synonym of `measure:conduction_velocity`, so that the multi-word match now gives
  conduction velocity alone. Earlier papers with the same wording are affected the same way.
- **"maximal diastolic potential"** and **"isolated myocytes"** are not verbatim in the text layer (Fig. 2E table;
  "Isolated murine myocytes"), so I mapped them without synonyms.
- **Proteomics**: the per-protein "relative abundance" (% of total spectra) is mapped to `protein_spectral_count` with
  `expressed_as: normalised` and `normalised_to: total spectra`. The protein qualifier is the printed gene symbol.
  "69% similarity in biomolecular composition" has no stated formula, so I added `measure:proteome_similarity` instead
  of forcing it into proteome overlap.
- **"number of compounds screened"** describes the study design more than it measures anything. I mapped it to a new
  `measure:screened_compound_count` and did not flag it. The reader's suspected error (24 in the text vs 25 in the
  legend) stands.
- **"baseline beat rate variation"**: mapped to between-sample variability, with statistic "coefficient of variation"
  taken from the text ("coefficient of variance"). The legend says only "variation".
- **Reader issue, already labelled**: the Results and the Discussion contradict each other on the direction of the
  adhesion difference (F1BC_adhesion). The record already labels this as a suspected error, so the vocabulary has
  nothing to add.

## Formula agent

- **Fig. 1F class totals as sums of Fig. 1D rows.** The legend says only "broken down by type of matrix component". I
  read each class total as the sum of the Fig. 1D rows under that class heading for the matrix, with "-" (not detected)
  counted as 0. Nine of the ten sums agree at printed precision. **Observation for code:** CELLvo Matrix glycoproteins
  (FN1 … FBN2, 10 rows) sum to 56.6 %, but Fig. 1F prints 48.8 %. The printed Fig. 1F CELLvo column sums to 100.0 %,
  while the CELLvo rows of Fig. 1D sum to about 107.9 %, so the printed 48.8 % looks like the remainder to 100.
- **CELLvo laminins** has one detected row (LAMC1), so its total is that row. I wrote `t = lamc1` with `no_formula`, and
  code fails to evaluate a one-symbol formula ("'float' object has no attribute 'evalf'"). This is a code issue, not
  the paper's.
- **Fig. 3C high-risk mean (81.25 %)**: rebuilt as the mean over 8 drugs. Five drugs are "arrhythmias in all treated
  wells" (entered as printed 100 %), bepridil "did not yield arrhythmic responses" (0 %), and dofetilide and
  disopyramide are 83 % and 66 %. These are values stated in words, entered as printed numbers with the words as
  anchor; please check this is acceptable. With 83.33 and 66.67 the mean is exactly 81.25 and the SEM 12.37, which
  matches the printed ± 12.37. That confirms the mean is over drugs, not wells. There is no sum-of-8 SEM entry, so the
  SEM is not checked by code. The printed n = 8 carries a ±0.5 interval as a printed number, which widens the rebuilt
  interval a lot. Counts should be exact.
- **Counts in figure text cannot be anchored.** Fig. 2A labels print 6/6, 0/6 and 1/6 beside the TdP percentages, but
  they are not in the PDF text layer, so the gate cannot find them. The TdP fractions are left `not_stated` and are
  *cannot check*. The legend's "16%" against 1/6 = 16.7 % stays with the reader's suspected error.
- **Fig. 3B percentages (29.17 %, 4.7 %, 91.3 %)**: whether these are pooled wells or means of per-drug percentages is
  not stated, so both are given as labelled alternatives. 29.17 % = 7/24 fits pooled wells. Counts are not printed.
- **"~ 3X greater" cTnI** is taken as a fold (ratio of means, 1.66/0.58 = 2.86), with "relative change" as an
  alternative.
- **Circularity index**: the paper names it but prints no formula or software. I took 4πA/P² (`circularity_def`) with
  the square-root form as an alternative. Is a named index enough to count as a stated formula?
- **Fig. 1D % of total spectra** (66 values): a named operation, but spectra are not printed, so all are *cannot
  check*. Whether the replicate percentages are averaged or the spectra pooled is not stated (`aggregation: not
  stated`).
- **F2E conduction velocity** (microelectrode unit): no method is given for Fig. 2E. The only CV method is "as described
  before" (refs 22, 24, 25) for optical mapping, so I marked it `no_formula` with c22 by reference.
- **Sum proposals**: sums of 5, 6, 8, 9, 10 and 11 parts are proposed as derived entries, built from sum_of_parts and
  sum_of_four_parts and from each other in order. A single general n-part sum would avoid this one-entry-per-n growth
  (the library already has 13 and 41).
