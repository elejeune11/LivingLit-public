# 2018_Blinova

## Record reader

- **This paper has no engineered tissue and almost no per-group numbers.** It is a 10-site, 28-drug
  blinded screen; nearly every measured value lives in the plotted panels of Figures 2–4 and Data S1–S3,
  and the text reports counts of datasets ("13 of 15 datasets"). I recorded those counts as values of the
  underlying measures (`kind: count`, `unit: datasets`), rather than inventing a separate measure such as
  "number of datasets with a significant effect", so one measure maps once. The per-concentration
  ddFPDc/ddAPD90c values themselves are left to the figures reader.
- **Drugs as groups.** Each drug is a group with `treatment: <drug>`; concentration levels appear as a
  value's `x` ("100 μM") rather than as one group per level, because no test between concentrations is
  printed — the printed statements are counts of datasets at a named concentration.
- **The vehicle is not in the treatment set.** Every well carried 0.1% DMSO and the measure is already
  baseline- and vehicle-controlled, but no sentence names a drug and its vehicle together, so a combined
  value could not be anchored. Treatment holds the drug only; the vehicle is in the measure's method.
- **Conditions that vary by site (Table S1) are *not stated* at paper level.** Plating density, culture age
  on test day, antibiotics, recording medium and hours in recording medium differ across the 10 sites, and
  none of the record's units is per site, so these fields are "not stated" with a note naming Table S1.
  Splitting every unit by site would have multiplied the record without a per-site printed result.
- **Statistical-model outputs were recorded as evidence.** The spec excludes model and simulation outputs,
  which I read as finite-element and fitted-curve outputs; the logistic and ordinal regression results
  (Table S5, AUC, Somers' D, odds ratios, Wald P) are this paper's main results and carry printed statistics,
  so they are items. If that reading is wrong, units ST5 and TXT1 should be dropped.
- **Variability sources and sites as groups with no differing field.** ST3's groups (site/cell type/drug
  concentration, fixed or random) and ST6's ten sites differ in nothing the field set holds, so they carry
  only labels and, for ST3, an `other_conditions` line. All items on them are measurements, never contrasts.
- **Table S6's correlations are printed as decimals in the table and as percentages in the text** (0.69 vs
  69%). I recorded both under `_table` and `_text` names with their printed units; code will say "cannot
  check" on the unit difference rather than flag a disagreement.
- **Tables that hold no measurements are not units.** Table S1 (conditions by site), Table S2 (clinical Cmax
  and the four tested concentrations per drug) and Table S4 (definitions of the seven predictors) hold design
  inputs and definitions, not results. I did not force them into items; Table S2's Cmax values are literature
  values taken from the CiPA consensus, not measured here.
- **Figure 1 is not a unit.** It shows representative traces of the four arrhythmia-like event types; no
  measurement is reported from it. The classification it defines is recorded as the arrhythmia measure's
  `definition`, which the paper gives only by citation (Asakura et al., 2015).
- **Concentration ranges stated with a null result were not recorded as values** ("up to 20- to 140-fold
  clinical Cmax", "as high as 350-fold Cmax"). They state the exposure, not the measure, and there is no
  context field or value kind for a tested-concentration range attached to a null result.
- **Significance threshold.** No Methods sentence states a paper-wide threshold; Table S4 defines the
  predictors with "statistically significant (p≤0.05)". I wrote `P ≤ 0.05 (Table S4)` where the text says a
  result was statistically significant, and no test name, because none is printed for the per-concentration
  comparisons.
- **Conflicting printed values** are recorded twice and the second flagged: bepridil arrhythmia datasets
  (2 in the Results, 1 of 15 in the Discussion), model 2 AUC (0.826 in the Results, 0.819 in Table S5 and in
  Model Validation) and model 2 Somers' D (0.65 in the text, 0.637 in Table S5). The star in the Figure 3 and
  Figure 4 legends is defined as N < 5 and N ≤ 5 respectively, flagged on the dofetilide item.

### Added file: Blinova_etal_2018_data.xlsx (2026-11-28)

- **What it holds.** One sheet, 8,858 well rows: drug, cell type (CDI/AXG), risk (L/M/H), platform code, event type,
  concentration index 1–4, EAD (0/1), ddFPDc, site. Each drug has exactly 15 (cell type, site, platform) combinations,
  the 15 site/cell-line panels of Figures 2–4 and Data S1–S3. I read it as the raw data the paper says is on the CiPA
  website and took that entry off `source.missing`; the file does not name its source, so that is a guess.
- **Per-dataset groups.** To give the data rows somewhere to attach, I added one group per drug × site × cell line
  (`<drug>_s<site>_<icell2|cor4u>`, 420 groups) to F2 (verapamil), F3 (terfenadine), F4 (dofetilide) and S1–S3 (the
  other drugs), and two items per unit with no printed values: `<unit>_repol_data` (drug-induced change in
  repolarization duration) and `<unit>_events_data` (arrhythmic or quiescent events per well). Data S1–S3 also plot
  verapamil, terfenadine and dofetilide; I put those drugs' dataset groups only in the main-figure units, not twice.
- **Table S1 now applies per group, so three fields left `default_context`.** With groups per site, plating density,
  recording medium and maintenance-medium antibiotics are stated per group (`seeding_density`, `measurement_medium`,
  `supplements`). They moved out of `default_context` into every group of F2–F4/S1–S3 (the pooled drug groups say
  *not stated*, with a note that they pool sites) and into the unit context of the other units with the old notes.
  ST6's per-site groups could take the same values but the new file does not touch ST6, so I left it. `cell_line`
  moved from those six units' context into each group (pooled groups keep "iCell2 + Cor.4U").
- **Site 1 iCell2 antibiotics** print as "none/G/P-S/A" (alternatives); written *not stated* with a note.
- **Fields with no home** went to `other_conditions` per group: site, EP platform (AXN, CLY, ECR, AMD, MCS), cell lot,
  culture age on test day (days, unit not printed, and not clearly culture days, so not `day_of_measurement`), hours
  in recording media, dosing scheme (site 10 sequential). The platform is acquisition, but `method` is per item and
  one item spans all platforms.
- **For the figures-and-data reader.** (1) The file codes site 6's platform `ACA`; Table S1 and the Data S panel
  titles print "6:ECR". Probably ACEA's CardioECR under another code, but site 4 is coded `ECR`. (2) One row
  (`D,l,Sotalol`, risk blank, site 6) is spelled differently from the other 320 sotalol rows (`D,l Sotalol`).
  (3) The column is `ddFPDc` for every platform, but CLY (site 2) is VSO and the paper calls its measure ddAPD90c.
  (4) 2,067 ddFPDc cells are empty. The legend says ddFPDc was not calculated where ≥50% of wells were arrhythmic.
  (5) Event codes `T` (49 wells), `1AP` (2) and combinations with T are not defined in the paper; the legend defines
  A–D, combinations and Q. (6) The concentration is an index 1–4; each drug's molar values are in the Data S
  tables and Table S2. (7) `EAD` is 1 for quiescent (Q) wells as well, so it matches the "arrhythmic or quiescent"
  bars, not arrhythmia alone.

## Vocabulary agent

- **Dataset-count endpoints.** The paper's prolongation, arrhythmia and quiescence items are counts of
  datasets (site/cell-line combinations) showing a significant effect, not effect sizes. Arrhythmia-like
  events went to the existing *arrhythmia incidence* (outcome, counted); the other effects got a new root
  term *drug effect incidence* (effect, counted). Prolongation pools ddFPDc (MEA) and ddAPD90c (VSO) as the
  paper does; I read it as one endpoint, not *several measures*. The composite "prolongation or
  arrhythmia-like events" is mapped as one composite effect because its counts cannot be split; a stricter
  reading would flag it *several measures*.
- **Model statistics.** New terms under *assay predictivity*: AUC and Somers' D of a compound
  classification (no synonyms: "Somers' D" and the ROC wording are broader than a compound classification).
  `drug_class` is left out of the AUC mapping because the one wording covers model 1 (binary) and model 2
  (ordinal). Regression coefficients got a new root term *coefficient of a predictor in a risk
  classification model* (predictor, model). Low-risk and high/intermediate-risk "categorized correctly"
  shares were read as specificity and sensitivity of model 1.
- **SR MSE by source** went to a new child of *variability across samples*; its dimension is written
  "follows of_measure" (ms here) because the spec's dimension list has no "same as the measured quantity".
- **Flags.** `treatment: 28 drugs` (*several conditions*: a pooled set, not one treatment);
  `logistic regression model 1 prediction of TdP risk category` (*several measures*: item ST5_celltype_model1
  holds model 1's cell-type p = 0.089 and AIC values the finding attributes to model 2, and neither is a
  predicted category; I think the reader mixed two items); `specificity and sensitivity of model 1 at a risk
  threshold of 0.8` (*several measures*).
- **Ids.** All 11 new drugs had exact ChEBI labels; "D,L-sotalol" added as a synonym of sotalol
  (CHEBI:63622, racemate, as the clinical drug). No id missing.
- **Solubility count** (Table S7) is a property of the compound in each site's test solution, not of the
  cells; it got its own measure keyed on treatment and measurement medium.

## Formula agent

- **Few derived quantities, all statistical.** The ddFPDc/ddAPD90c values (Fridericia-corrected, baseline- and
  vehicle-controlled) are never printed as numbers, only counts of datasets, and there are no data or readings,
  so the Fridericia chain has nothing to check. Derivations written: odds ratio = exp(coefficient) (5), the
  cell-type Wald limits (2), Somers' D = 2c - 1 (4), Somers' D and c from the printed % concordant/discordant (4),
  and the Table S6 "Average" column from each printed row (10 + 10 alternatives + 2 for the text's 69%/70%).
- **Cell-type odds ratio (observation for code).** Table S5 prints estimate 0.2211 and odds ratio 1.556
  (Wald limits 1.013-2.389). exp(0.2211) = 1.247; 1.556 = exp(2 x 0.2211), and the limits match
  exp(2(b -/+ 1.96 x 0.1094)), i.e. effect (+1/-1) coding, SAS's default. But Figure S1 enters cell type as 0 in
  Formula (2), a 0/1 indicator under which the odds ratio is exp(b). I wrote the stated operation (exp(b)) and
  left effect coding as a labelled alternative; code evaluates only the main formula, so it reports inconsistent.
- **Table S6 "Average" includes the diagonal.** Each site's printed average matches the mean of the whole row
  including its self-correlation of 1 (site 1: 8.79/10 = 0.879 -> 0.88), not the mean of the nine cross-site
  coefficients (0.866). Which cells are averaged is not stated; both are written, the nine-value mean as
  `offdiagonal_mean_*`. Because the diagonal is printed as "1", its last-digit interval (0.5-1.5) makes the
  row-mean check weak; code also only corners the first 8 inputs (sites 9 and 10 get a narrow interval).
- **"Average Pearson coefficients of 78%-88%" for most sites** (Discussion): the eight sites other than 2 and 4
  have table averages 0.76-0.88 (site 3 is 0.76); no library entry for a minimum, so not written as a derivation.
- **Not recordable:** the Wald chi-squares ((b/SE)^2) and their P (chi2, 1 df) are in `stats`, not `values`, so a
  derivation has no output path; the ST8 percentages (e.g. 77.8 = 14/18) have unstated denominators; the text's
  37% vs table 0.37 is the same number (no identity entry).
- **Proposals:** odds_ratio_from_logit_coefficient (definition), wald_ci_odds_ratio (model),
  rank_concordance_indices (definition: D = pc - pd, c = pc + ties/2; cited to the SAS PROC LOGISTIC docs, URL
  not verified offline), somers_d_from_c, mean_of_nine, mean_of_ten (derived), correlation_coefficient_bounds
  (bound, applied to Pearson r and Somers' D). fraction_bounds applied to AUCs, sensitivity/specificity and ST8.

## Vocabulary agent (re-map 2026-11-28, after the added data file)

- **Recording media (Table S1).** CDI and AXG (each line's maintenance medium kept as the bath) went to *culture
  medium as bath* with the qualifier `medium`. I added no synonym, because a synonym would match without the medium's
  name. SF1 went to *DMEM* with `formulation` "Gibco #11966-025 + 10 mM galactose + 1 mM sodium pyruvate". Galactose
  and pyruvate are part of the bath's composition and not `supplements`, so I wrote no split request. SF2 got a new
  term *Serum-free Cor.4U medium (Ncardia)* under *assay or imaging medium*, with its synonym, so code now matches it.
  It is probably the same product as *BMCC Medium (Axiogenesis)*, but the paper does not say so, so I kept the two apart.
- **Flag: `drug-induced change in repolarization duration`** (*several measures*). The item holds ddFPDc from the MEA
  sites and ddAPD90c from VSO site 2:CLY. Each site group is one platform, so this value, unlike the dataset counts, can
  be split into a field potential duration item and a beat-rate corrected APD item (level APD90). The data file names its
  column ddFPDc even for CLY.
- **`drug-induced arrhythmic or quiescent events`** went to *drug effect incidence* as a composite effect (counted:
  wells), the same way as the earlier composite "prolongation or arrhythmia-like events". A stricter reading would flag
  it *several measures*, since the bars are drawn per event type.
- **Earlier flags remain open.** The record still has `treatment: 28 drugs`, `logistic regression model 1 prediction
  of TdP risk category` and `specificity and sensitivity of model 1 at a risk threshold of 0.8`.

## Figures and data reader

- **Blinova_etal_2018_data.xlsx (Sheet1) feeds values.** 15,651 `data.yaml` rows, one per cell, from all 8,859 well
  rows: column H (`ddFPDc`, unit ms) as `point`s of `<unit>_repol_data` (6,792 non-empty cells) and column G (`EAD`,
  0/1) as `point`s of `<unit>_events_data` (8,859 cells), for F2–F4 and S1–S3. Each row's group is
  `<drug>_s<site>_<icell2|cor4u>` (CDI = iCell2, AXG = Cor.4U); every sheet row mapped to exactly one group of one
  unit. `x` is `concentration index 1`–`4` as the sheet holds it; the molar concentrations are not in the file.
- **Empty ddFPDc cells** (2,067) get no repol row. All of `quinidine_s1_icell2` is empty, so `S3_repol_data` has no
  row for that group (its events rows are there).
- **Judgements.** The `D,l,Sotalol` row (site 6) went to the sotalol group like the other `D,l Sotalol` rows. CLY
  (site 2) cells are filed under the same item and unit (ms) although the paper calls that measure ddAPD90c (the
  vocabulary agent's *several measures* flag covers this). The site 6 platform code `ACA` against Table S1's `ECR`
  does not affect the group (site and cell type do). `EAD` is 1 for quiescent wells too, which fits the
  item's "arrhythmic or quiescent" wording; the event type column E (`Type_of_EADs`) is not a value and was not stored.
- **No cell marked suspect.** Values run from −550 to +1280 ms; the extremes are at high concentration indices of
  repolarization-prolonging or -shortening drugs, with no sign of a unit slip.
- No figure was read (F2, F3 already `no_points`). The data items have no printed values to check against, so they
  stay *cannot check*.
