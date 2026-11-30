## Record reader

- **mmc2.pdf** is the main article followed by the Supporting Material (the same text as main.pdf + mmc1.pdf). Listed in `not_used` as a duplicate; anchors point to main.pdf and mmc1.pdf.
- **Fig. 1** shows example images and traces only (no values, no test). Not made a unit.
- **Gaussian-fit R2 values** (Fig. 2 A, C, E): a goodness-of-fit of a curve the paper fits, close to the spec's "fitted curves … not measures". Recorded as group measurement items because the paper's main claims (normal distribution, no subpopulations) rest on them; an orchestrator may prefer to drop them as model outputs.
- **Regression R2** (Fig. 2 G, H): relations between two measures in the same cells; recorded one item per group with the R2, no contrast. No P or slope is printed.
- **Confluent R2 = 0.167 printed for both G and H**: labelled a suspected error on the H value (two different regressions with identical R2).
- **F-tests of variance**: each is an item `compares: [sparse, confluent]` with measure "APD90" (etc.) and the means/SDs. The test is on variance, not on means; the schema has no way to say which moment a test is of. The K-S tests are separate items with measure "… distribution".
- **No test of mean APD90 sparse vs confluent** is printed, although the text says sparse cells had "longer APs". Judged support *overstated* on claim R1.
- **Significance stars in Fig. 2 B, D, F** (***, **, *): the text and legend print the P; the Methods' threshold went in `p_values` only for 2B. Stars on D and F were not recorded separately.
- **Blebbistatin** (4 μM, added before every recording) applies to every group. Put in each unit's `other_conditions` rather than `treatment`, because a complete treatment set "blebbistatin + carbenoxolone" could not be anchored by one quote of ≤ 30 words. `treatment` is therefore "none" for F2 and for the F3 baseline group, which reads blebbistatin as not a treatment.
- **F3 baseline vs carbenoxolone** is "before and after the application" yet n differs (112 vs 133), so not clearly paired. `time_point` left "not stated" (writing "baseline" vs "after carbenoxolone" would copy the treatment's words into a second field and create a confound).
- **F3 seeding density** written as "60,000 cells/well" from "confluently-seeded preparations" plus the Methods' definition "60,000 cells/well (confluent monolayer)". Close to carrying a value across; the stated words are also kept as an other_condition.
- **Platform vs substrate**: "14 mm glass-bottomed dishes" put in `platform`; `substrate` left "not stated" so as not to fill it from the platform's words ("glass").
- **cell_line** written as "iCell Cardiomyocytes" (a commercial product, not a named hiPSC line). Differentiation, purity and medium are all "not stated" (plated "as per manufacturer's protocol", no citation, so not by reference).
- **Preparation** left "not stated": live cells on a dish, but no phrase names a preparation.
- **Replication**: n counts cardiomyocytes from 6 dishes (confluent), 2 dishes (sparse), 4 dishes (carbenoxolone). There is no schema slot for the higher-level replicate count; judged replication *cannot judge* throughout.
- **Main-text "="** is extracted as "¼", so quotes avoid "n = …"; n values were taken from the same sentences.

## Vocabulary agent

- **"X distribution" measures** (APD90, time in repolarization, fraction in repolarization; K-S tests) were mapped to the base measure, not to a distribution term: the per-cell quantity is the measure and the K-S test is the item's statistic. Under the base measure's key these items sit beside mean comparisons; they carry no values, so no direction is computed from them.
- **F-test (variance) items** carry group means and SDs, so code will compute a direction from the means although the printed test compares variances (e.g. F2_apd90_variance: sparse mean > confluent, p < 0.001 is the F-test p). The record reader may want to mark these as tests of spread; not changed here.
- **Gaussian goodness-of-fit R2** mapped to `curve_fit_r_squared` (fit: Gaussian, of_measure as text) rather than `distribution_normality`, since an R2 of a fitted curve is printed, not a normality test result.
- **Time in repolarization** (APD90 − APD50) mapped to `action_potential_repolarisation_time` with level "APD90 − APD50" and no synonym (a synonym would drop the level). `repolarisation_fraction` has no level qualifier, so a (APD90 − APD50)/APD90 value cannot be told from another level pair; its definition names this exact form, so the synonym "fraction in repolarization" was added.
- F2H_confluent R2 = 0.167 is already labelled a suspected error by the reader; nothing to add.
- No flags, no split requests, no new terms, no standing keys (no new measures).

## Formula agent

- **Derivations**: time in repolarization (APD90 − APD50) via `difference_from_reference`, fraction in repolarization ((APD90 − APD50)/APD90) via `difference_over_quantity` (x1 and y both mapped to APD90), one per group. APD50 is measured per cell but never printed, so all four are *cannot check*; code finds the library match consistent.
- **Aggregation**: written *mean of per-sample* because per-cell values are plotted (Fig. 2 C, E) and their variances tested. This is inferred from the figures rather than stated in words. The ratio of the printed means (TR/APD90) is kept as a labelled alternative only, since it need not equal a mean of per-cell ratios.
- **Anchors**: the PDF text layer encodes the minus sign in "APD90 − APD50" as a control character (\x02), so the anchors are quoted without it ("calculated as APD90 APD50").
- **F-tests of variance** (F = s1²/s2²; four printed F-statistics): there is no variance-ratio F entry in the shared statistical library, and a statistic has no value path an `output` can point at, so no derivation was written. The audit reports "F-test not in the library for this check". Not proposed, because shared statistical entries are written by the build (stats_library.py), not by a paper's agent. For code to check: the printed SDs appear to reproduce the printed F values (e.g. 128²/66.8²).
- **Bounds**: `fraction_bounds` is applied to the fraction means and to the linear-regression R² (Fig. 2 G, H), since R² with an intercept is explained variance over total variance. It is not applied to the Gaussian-fit R², because a nonlinear fit's R² can be negative.
- Gaussian-fit R² and regression R² are model outputs from per-cell data that is not released, so they have no derivation.
- No models are used, so there are no assumption reports and no proposals.
