## Record reader

- **Day of measurement that the paper only implies.** Electrophysiology and calcium imaging say "differentiated
  for 30 days … used for measurement 3–8 days later", and the micro-pattern immunostaining "differentiated for
  40 days … 4 days later". Adding these gives a day, so by the *never compute a context value* rule I wrote
  `day_of_measurement: not stated` for TS1, TS2 and F1DE and kept the sentence as an `other_conditions` entry on
  each unit. Fig. 1F keeps `day 45` because the text prints it.
- **Levels of a number as groups vs. the printed comparison.** The western blots (F4AB, F4E, F7AB, F7C) print day
  labels (35/45/70, 35/60, 35/50, 35/45/55/70), so each day is its own group. The text's directions ("upregulation
  … beyond 35 days of differentiation", "diminished … when quantified at day 50") then have to be attached to
  particular days: I wrote one `stated_direction` item per measure at the days the sentence names (45 and 70 for
  "beyond 35 days"; 70 for CASQ2 "at later time points"; 50 for the corrected line). No pair the text does not
  support was written, but the choice of day is mine.
- **Tables S4 and S7 as omnibus items.** Each row prints a log2 fold-change for Fabry1 and for Fabry2 against the
  control mean and one adjusted P from a one-sample t test over all Fabry samples. That is neither a pair nor an
  ANOVA. I wrote `compares: [fabry1, fabry2, control]` with `test_of: omnibus`, the two fold-changes as
  `between: [fabryN, control]` values and the P in `stats`. A "per-line contrast against a pooled reference" form
  would fit better.
- **Fold-changes stated in the text for both lines at once** (GSTM1 7.9-fold; CTSF 30-fold; …) relate the Fabry
  cells to the controls but are printed for the two lines together. `between` takes exactly two groups and there
  is no pooled Fabry group, so I wrote them as `over: [fabry1, fabry2]` inside the same item as the table row
  (value name `fold_text`). Code will not compare them with the log2 values (different unit).
- **Western blots with no printed numbers.** Fig. 4B, 4D, 7B, S3B and S5B are quantified as bar charts without
  printed values or tests. I recorded one measurement item per measure listing every group (so the panel exists in
  the record) plus the direction items above. Their depth will be none.
- **One medium, two fields.** The CM base medium's additives (creatine, taurine, L-carnitine, BSA) and the
  maturation formula (T3, dexamethasone, palmitic acid, FBS) are printed in two different sentences, and a context
  value needs a single quote that holds all its words. I put the maturation molecules in `supplements` and the
  base-medium additives as qualifiers of `cm_medium`, and `maturation_strategy: maturation promoting formula`
  (the strategy's name only, so the molecules are not written twice).
- **Group wordings forced by the anchor rule.** Several values are worded oddly because the quote must hold every
  word: `cell_line: sequence-corrected clone` (the text writes "Correction of the GLA c.658C > T mutation"),
  `cell_line: a second clone of Fabry1`, `preparation: dissociated iPSC-CMs`, `time_point: caffeine injection`.
- **Figure-label days.** `day 55` (Fig. 7C) and `day 60` (Fig. 4E) are printed only inside the blot images, so
  their context anchors use `kind: unit` with the panel's printed day row as the quote.
- **GO tables and PPI networks as evidence.** Tables S5/S6 and Figs 3F/S4 are analyses of a protein list, not
  measurements of a group. I recorded them as items whose `groups` are the control and Fabry samples the list came
  from; the schema has no place for an analysis that belongs to a unit rather than to groups.
- **Secretome vs. proteome as groups.** The "50% versus 35%" and "24% versus 9%" comparisons are between the
  secretome and the cell proteome of the same cells, so unit F5B has two groups differing only in `preparation`.
- **293FT experiments (Fig. S5E, S5F).** These are not hiPSC-CMs. Rather than leave them out I wrote the unit with
  the hiPSC-CM fields overridden to *not applicable*; a "not a cardiac model" group kind would be clearer.
- **mmc2.xlsx (Table S3)** holds the per-sample log2 protein levels behind F3C, TS4, TS7 and F5B. I left it in
  `source.files` for the figures-and-data reader to turn into data rows; no printed value in this record is
  anchored to it.
- **Suspected errors recorded, not corrected:** the Fabry1 variant (Results c.458G > A vs. Experimental Procedures
  c.485G > A for clone GM00107); the Wnt C-59 dose (2 µM in the main text, 5 µM in the supplement); the captions
  of Tables S5 and S6 (swapped, biological process vs. cellular component); the main text's "days 35 and 70" vs.
  the supplement's "day 35 and day 60" for when CMs were analysed (noted here only, as it never became a value);
  and the cross-reference "Figure 3D shows the proteins with ≥2 fold-change in a heatmap" (Fig. 3D is the volcano
  plot; the heatmap is Fig. 3E).
- **Claim judgements I was least sure of.** "lack α-gal A activity" (comparison *does not follow*: GLA protein and
  peptides are shown, enzyme activity is not measured here); "Genetic correction reversed these changes" and
  "LIMP-2 … drives the secretion" (strength *overstated*: the supporting blots carry no test); the replication
  dimension generally, since most panels report two to four differentiations with no statistics.

## Figures and data reader (unit F1F)
- **Fig. 1F read (raster, means only).** main.pdf p. 3; the panel is part of a JPEG (no vector objects, no text layer).
  Log2 y axis calibrated from the seven tick marks found in the raster (values 256–16384 taken from the printed tick
  labels). Mean lines read: Con1 1447, Con2 1538, Con3 2658, Fabry1 1549, Fabry2 1740 μm².
- **No points read.** Each line has roughly 60–150 open circles (cells pooled over three differentiations). The circles
  are packed side by side, touch, and some are hidden under the mean line, so they do not each stand alone. Points set
  countable: false, with no count. No error bars are drawn. The legend's n (three differentiations) counts experiments,
  not the cells plotted, and the figure does not show which differentiation each cell came from.
- **Data groups vs figure groups.** No released data cover F1F; the figure's five lines match the item's five groups.
- **mmc2.xlsx → data.yaml (2,322 point rows, 115 protein items).** Per-sample log2 intensities (unit not printed in the
  file; "log2 intensity" assumed from values of about 20–30 and the MaxLFQ method). Column prefix gives the group:
  con → control, fab1/fab2 → fabry1/fabry2 (F3C: both → fabry). The proteome/secretome runs used were chosen to
  match each unit's printed n:
  F3C (10 proteins) uses proteome run 1 only ("three control lines in duplicate and the two Fabry lines in triplicate":
  6 + 6 columns). TS4 (≈70 proteins) uses runs 1+2 (5 per Fabry line, as printed; controls come to 8). TS7 (≈30
  secreted proteins) uses secretome runs 1–3 (7 per Fabry line, as printed).
- **con0 columns (secretome run 1) are marked suspect.** The paper says four control lines but names only Con1–Con3, so
  con0 may be a fourth line or another kind of control. Its cells are counted as control and marked suspect.
- **Protein groups.** These rows are MaxQuant protein groups, not single genes: GSTT2B;GSTT2, FAHD2A;FAHD2B (run 2),
  HIST1H2AC;HIST3H2A;HIST1H2AB, PRPS1;PRPS2;PRPS1L1. They are kept as the item's protein.
- **Not fed from mmc2:** F3C_lysosome_enrichment (not a single protein), F3B/F5B detection counts, S2B sarcomeric and
  mtDNA-encoded protein sets (which proteins they include is not stated per item), and sheets A and D (ranked
  protein lists with no values).

## Figures and data reader (unit S2C)

- **Fig. S2C not read (no points).** mmc1.pdf p. 3 (raster JPEG of Fig. S2) shows normalized TMRM fluorescence as five
  bars (Con1, Con2, Con3, Fabry1, Fabry2) with mean ± s.d. error bars for 5 biological replicates per line (legend);
  no individual replicates are plotted, so `no_points` is recorded and no script is written. Con3 is drawn at 1.0
  without an error bar, which suggests values were normalized to Con3 (not stated).
- **No released data.** mmc2.xlsx holds proteome/secretome sheets only; no TMRM values, so no data.yaml rows.

## Figures and data reader (unit F4E)

- **Fig. 4E not read (no points).** main.pdf p. 6 panel E is western blot images only. Its quantification, Fig. S3B
  (mmc1.pdf p. 4, raster), shows bars with mean ± s.d. (legend) for LIMP-2, HSP70-2, CASQ2, LAMP-2 and GBA at days 35
  and 60 (control, Fabry); no individual lysates are plotted, so `no_points` is recorded and no script is written.
- **Clone naming.** Fig. 4E and its legend say "a second clone of Fabry1 iPSCs" and the blot lane reads "(clone 2)",
  but the S3B panel titles read "Clone_3_…". The record's group id fab1c2 follows the main text; which clone S3B
  quantifies is ambiguous.
- **n not shown.** The S3 legend says each lysate came from an independent experiment but prints no number; several
  bars (e.g. Fabry day 35) have no visible error bar, which may mean n = 1 for those groups (not stated).
- **No released data.** mmc2.xlsx holds proteome/secretome sheets only; no band intensities.

## Figures and data reader (unit F7AB)

- **Fig. 7B read (vector, `figures/F7B.py`).** main.pdf p. 9, log2 axis calibrated from the six tick-mark lines
  (0.125–4). Eight columns (four markers × Fabry2_CMs/Corr_CMs), 3 open circles each = 24 points, plus mean line and
  upper SD cap per column. Each read mean equals the arithmetic mean of its three points, and mean + SD matches the upper
  cap (e.g. SCARB2 Fabry2: points 1.418, 1.069, 1.000; mean 1.162; cap 1.386).
- **Which day the points are.** The blot (Fig. 7A) has 4 lanes per line (day 35 ×1, day 50 ×3) and the legend says
  "two points from four independent differentiations". The plot shows 3 points per column, and Results says the
  markers were "quantified at day 50", so the points are taken as the three day-50 lanes (groups fab2_d50, corr_d50).
  The day-35 lane is not plotted: fab2_d35 and corr_d35 have no values from any figure. This day-50 reading is my
  judgement; the legend does not say it.
- **Normalisation.** In every marker one Fabry2 point is exactly 1 (two in GBA), so values look normalised to one
  Fabry2 day-50 lane (not stated). That point is not an independent measurement.
- **Record problem: F7AB_levels.** It pools all four markers into one item with groups fab2/corr × d35/d50. Its points
  cannot be pooled, so the readings are linked to the per-marker items (F7AB_limp2, F7AB_hsp702, F7AB_casq2, F7AB_gba;
  fab2_d50, corr_d50). `figures-needed` therefore still lists F7AB_levels; the record reader should split it per marker
  or drop it, and drop or flag its d35 groups (not plotted).
- **n.** 3 points per group, from "two points from four independent differentiations" (3 day-50 differentiations).
- **No released data.** mmc2.xlsx holds proteome/secretome only; no band intensities.

## Figures and data reader (unit F7C)

- **No points: F7C.** Fig. 7C (main.pdf p. 9) is a western blot image (SCARB2/LIMP-2, GAPDH; WT_CMs and GLA KO_CMs at
  days 35, 45, 55, 70) with no plot. The quantification the record cites, Fig. S5B (mmc1.pdf p. 6, raster), is four bar
  charts (LIMP-2, GBA, HSPA2, CASQ2) with one bar per genotype and day and no points or error bars. Recorded under
  `no_points`; no script.
- **Unsure: single-lane bars.** Each S5B bar is one lane of S5A (one differentiation), so each bar height is the single
  value for its group. Following the points-only rule I did not read them; they could be read by raster bar detection
  if a later rule accepts single-value bars.
- **Record problem: n.** The Fig. 7 legend prints "four independent differentiations" for 7C; the S5 legend prints
  "four timepoints from a single differentiation"; the record's F7C_markers n uses the S5 wording. The blot has one lane
  per genotype and day, which fits the S5 wording.
- **Record problem: F7C_markers** pools four markers in one item (as F7AB_levels does).
- **No released data.** mmc2.xlsx holds proteomics only; no band intensities.

## Vocabulary agent

Vocabulary version 76; instructions terms_v4. Gate passes.

- **Flags (11).** *Several measures* (6): `SCARB2/LIMP-2 and GBA band intensity`, `relative band intensity of SCARB2/LIMP-2,
  HSPA2/HSP70-2, LAMP-2 and GCase`, `... of the candidate Fabry biomarkers`, `... of the four validated biomarkers`,
  `secreted protein levels after LIMP-2 overexpression` and `cellular marker expression after LIMP-2 overexpression` each pool
  several proteins in one item; re-read as one item per protein. *Not a context* (4): `near confluence` (confluency),
  `single cell density` (seeding_density) and `caffeine injection` (time_point) are words in quantity fields, neither a
  number nor a declared state; `TMRM` in treatment is the measurement dye, not an exposure. *Two fields in one* (1): `glass coverslips micropatterned with 20 µm wide gelatin lines` (F1DE substrate) names
  micropatterning, which is platform content, while F1DE's platform reads `monolayer` (whose scope excludes micropatterned
  cells). That disagreement blocks, so the value is flagged; F1DE's substrate and platform need a re-read.
- **Split request (1).** `GL-3 level after removal of exogenous GL-3` (measure): the removal belongs to treatment, which the
  groups already hold (`exogenous GL-3 removed`); mapped as GL-3 metabolite abundance.
- **Unsure: quantity-field words.** No flag kind fits "near confluence" well (it is one context, just not a number or a
  declared state); I used *not a context*. A declared state such as *near confluent*, or a rule for qualitative words in
  quantity fields, would remove the guess.
- **Unsure: `SIRPA labeling` → flow cytometry.** The stated value names only the marker; Fig. 1A's FACS plots (96% after
  purification) show the read-out, so I mapped flow cytometry {marker SIRPA} rather than *read-out not stated*.
- **Unsure: `maturation promoting formula`** added as a synonym of *metabolic maturation medium* (it adds palmitic acid as
  well as T3 and dexamethasone). If the hormones should count as the main lever, the parent *maturation medium* fits better.
- **Unsure: own cell-line terms.** The two Fabry iPSC lines (from Coriell GM00107 and GM00881) and the healthy control lines
  Con1–Con3 have no Cellosaurus accession (only the parent fibroblasts, CVCL_0P99 and CVCL_7305). I added them with
  `adopt_own` under a panel term for the controls (four lines in the paper, Con4 never named) and mapped each wording
  rather than adding synonyms: `Con1`, `Fabry1` or `sequence-corrected clone` as global synonyms would mis-match other
  papers' lines. Clones are the qualifier `clone`; the corrected clone maps to Fabry2 (the paper corrects c.658C > T in
  Fabry2 iPSCs, Results and Fig. 6A), its correction to genotype `gene_corrected` {corrected_variant c.658C > T}.
- **Unsure: `control lines and Fabry lines`** (F5B) mapped to the set {control panel, Fabry1, Fabry2}: the secretome counts
  pool all lines, so it is not two arms. If read as arms it would be *several conditions*.
- **Ids not found.** GL-3 (globotriaosylceramide) is absent from the pinned ChEBI (only N-acyl *iso*globotriaosyl ceramides),
  so `treatment:globotriaosylceramide` is an own term. 293FT cells have no CL class: cell_types maps to CL:1000497 *kidney
  cell* with `no_ontology_term`; cell_line adopts Cellosaurus CVCL_6911 HEK293-FT. `induced pluripotent stem cells` added as
  a synonym of CL:0002248 *pluripotent stem cell* (CL has no iPSC class).
- **Typo kept as stated.** `CHIR991021` (the paper's spelling of CHIR99021) added as a synonym of CHEBI:91091.
- **New measure terms.** *Beat-rate corrected calcium transient duration* (corrected PWD-90%, Fridericia's formula; the key
  requires `measure.correction_formula`, since Bazett- and Fridericia-corrected values differ); *number of protein-protein
  interactions in a protein set* (STRING edges; key requires `method`, as databases differ); *gene-editing efficiency*
  (in-del share); *vacuole formation* (light microscopy). Each has a standing key.
- **Judgement calls on measures.** Western band intensities and LC-MS/MS levels both map to *protein level* with the gene
  symbol as `protein` (SCARB2 for "SCARB2/LIMP-2", HSPA2 for "HSPA2/HSP70-2", GLA for "GLA/α-gal A", LAMP2 for "LAMP-2"), so
  the two methods' items for one protein meet; method is not part of the measure. Secretome items map to *secreted protein
  level*, though some (HSPA2, CTSF) are intracellular proteins whose secretion the paper attributes to impaired lysosomal
  targeting, not damage. `normalised_to` is left off every protein mapping because the values carry different wordings
  ("the control mean", "controls"). Lysosome number by LAMP-2 immunocytochemistry maps to *protein puncta per cell*
  {LAMP2}; the per-cell basis is not printed. Organized myomesin-3 labeling maps to *share of cells at sarcomeric
  organisation levels* {level organized myomesin-3 labeling}.
- **Record problems (not fixed).** Fabry1's variant is `c.458G > A` in the Results but `c.485G > A (W162X)` in the
  Experimental Procedures; the record keeps the Results wording. F1DE's platform `monolayer` for single cells on
  micropatterned lines (see the flag). F1A's `preparation: dissociated iPSC-CMs` (from the patch-clamp methods) sits on a
  unit whose measure is flow cytometry of the differentiated population.

## Formula agent

- **Not recorded: TS4 per-line log2 fold changes (144 values).** The methods state each Fabry sample minus "the mean of all
  the control samples in that group", i.e. the control mean of its own mass-spectrometry run (sheets B and C: 6 + 2
  controls, 3 + 2 per Fabry line). A `data` input is `<item>/<group>` and pools both runs, so code would rebuild
  mean(Fabry) − mean(all controls), which is not the stated formula. Written that way all 144 would read inconsistent for a
  reason that is the input format, not the paper. Observation: subtracting each run's own control mean reproduces 143/144
  at printed precision (PIP4K2A Fabry2 0.635 vs 0.64); the pooled form reproduces none. The spec could let a data input
  select a sheet or run.
- **Not recorded: TS7 secretome log2FC.** Neither the per-run nor the pooled form reproduces the printed values from the
  released rows (7 per Fabry line over three runs, as Table S7 states; e.g. HSPB6 Fabry1 4.81 printed vs about 2.9 from
  the rows). Imputation of missing values ("mean of the minima of all data") may differ; I could not tell how they were
  built, so no derivation was written.
- **Not recorded: TS4/TS7 AvExp.** AvExp is the mean of all samples (8 controls + 5 + 5 for TS4 matches the pooled mean),
  a mean of three groups with unequal n. No library entry takes group means and counts; I did not propose one.
- **Fold changes in the text (TS4/TS7 `fold_text`).** Written as 2^(mean of the two lines' log2FC) ("by average in both
  lines"), with the mean of the two folds as a labelled alternative. Observation: GSTM1 7.9, GSTT2B 5.1, GSTM4 1.5 and
  CPT1B 2.4 equal the *sum* of the two log2FCs (3.84 + 4.05 = 7.89), not a fold; code flags GSTM1, GSTT2B, GSTM4 and NPPA
  inconsistent and CASQ2 and CPT1B close.
- **Fridericia (TS2 corrected PWD-90).** The paper names the formula but prints frequency, not interval: the interval is
  taken as 1/f in s (an unanchored intermediate step, `frequency_def`). Units for the correction are not stated (s for
  RR, ms for PWD assumed). Per-well correction or of means is not stated (`aggregation: not stated`).
- **Unsure: GO expected counts** use `proportional_amount` with the 72-protein set and the REFLIST size 21042 as printed
  inputs. That entry's assumption (the proportion holds for every part) is the test's null by construction, so I gave no
  assumption report. All 16 GO steps rebuild consistently, including the "> 100" and "< 0.2" folds.
- **Completeness entries with nothing to check:** INa density (peak current not printed), ΔF/F amplitudes (peak F not
  printed; the caffeine baseline not stated), GL-3/PC and its ~5-fold (Fig. 1B bars not read), and GAPDH-normalised band
  density for every western-blot item (densities and the reference lane not printed). Each is one `ratio_def` or
  `relative_change` with not-stated inputs.
- **Gate/spec gaps:** an intermediate derivation with no printed output (`rr_*`, `mean_log2fc`) shows as "cannot check"
  although its result feeds a checked step. Labelled alternatives with a formula are not evaluated by code.
