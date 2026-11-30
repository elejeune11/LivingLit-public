## Record reader

- **Which pairs the figure panels mark.** Every figure legend states thresholds ("*p < 0.05", "**p < 0.01", "***p < 0.001") but no P, test or marked pair is printed in the text, and page renders were not available in this session. I therefore wrote `stats.p: not stated` on every item and put the legend's threshold sentence in the unit's `note`. Nothing was invented about which bars carry a star.

- **Verbal comparisons with no test.** The paper states comparisons ("both expressing < 50% of the FXN levels observed in the healthy hESC and hiPSC lines") without naming a test. I recorded them as items: `compares: {condition, reference}` with `test_of: main effect` for the two-FRDA-lines-against-two-healthy-lines statements of Fig. 1c, and `test_of: omnibus` where one sentence covers three groups (Fig. 2a (i), Fig. 2c, Fig. 2d, Fig. 3a). Both forms carry `test: not stated`; neither is an ANOVA in the paper.

- **A value printed for two groups at once.** "~ 50% reduced", "75–80% lower", "about 70% less", "> 3 times slower" are each printed once for two groups. I used `over: [g1, g2]` with `expressed_as` and `normalised_to` from the same sentence, rather than splitting the value between pairs the paper does not print.

- **Days as groups.** Fig. 2c measures on days 7, 9 and 12, so the unit has nine groups (three transgenes × three days), and the "progressively increased / failed to increase over time" statements are omnibus items across one transgene's three days. The day-12 kinetics (Fig. 2d) is a separate unit with three groups, which duplicates the transgene groups of F2c.

- **Abstract against Results.** The attenuation is printed as 70–80% in the abstract and 75–80% in the Results; the correlation as ρ > 0.9 in the abstract and Pearson's coefficient of 0.96 in the Results. Both are recorded, the abstract value with a `suspected_error` rather than a choice between them. I gave the two correlation values names that are not a source-suffix pair, because they are not the same statistic (ρ usually means Spearman's).

- **IWR-1 at 5 mM.** Recorded as printed with a `suspected_error` on the `differentiation_factors` context value; every other small molecule is given in μg/ml or μM.

- **Wnt days.** The protocol names no Wnt activator and does not call IWR-1 a Wnt inhibitor, so `wnt_activation_days` and `wnt_inhibition_days` are *not stated* rather than filled from what IWR-1 is known to do.

- **Pacing of the hvCAS.** Only "programmed electrical stimulation to test for reentrant arrhythmias" is stated, which is a different step from the APD and MCF measurements, so `pacing` is *not stated* for the hvCAS units even though maximum capture frequency is itself a pacing measure.

- **Supplements are stage-specific.** I wrote the medium additions of the stage each unit measures (ascorbic acid for the cardiomyocyte stage, newborn calf serum for hvCTS culture). The differentiation-stage additions Y-27632 and GlutaMAX therefore appear in no unit's `supplements`; the schema has no place for a per-stage set.

- **Table S1 spreads.** The table prints "0.023 ± 0.001" with no n, no spread label and no test. `Value` has no field for an unlabelled ± magnitude, and `kind: sd`/`sem` would assert what the paper does not say, so only the means are written, with `spread: not stated`. The ± figures are therefore not in the record.

- **Methods for the expression assays.** qPCR and Western blot are never described (no Methods section, no antibody, no software), so every FXN expression item has `method: not stated` and `preparation: not stated`.

- **Which force rig.** The Methods offer two systems ("either a custom-designed post-tracking force measurement system ... or in a commercial isometric muscle bath system ... as specified in the Results"), and the Results specify it only for Fig. 6. The other force items carry both options in `method` rather than a guess.

- **number_of_lines.** The count is printed in words ("one healthy hESC, one healthy hiPSC"), never as a numeral, so the stated value is "one"; a quantity field would normally hold a digit, but the anchor rule requires the quote to hold the value's words.

- **Fig. 1c measures undifferentiated hPSCs**, not cardiomyocytes, so its platform, medium, purity and differentiation fields are *not applicable* while the same fields are filled in every other unit.

- **Fig. 3b is a correlation**, not a group contrast. The item carries `groups: [all four]` and a value with no group attached, because Pearson's coefficient belongs to the plot, not to a group. The unit of replication for it is not stated.

- **F6 strain levels.** Only the values at Lmax are printed, so the strain levels are not groups; they are an `x` on the values and the stretching protocol is an `other_conditions` entry on the unit. The significance "at strains greater than 90% Lmax" is recorded in the item's finding only.

- **No by-reference context values.** The paper cites earlier work for its protocols ("as previously described [18]", "[20, 21]", "[22]") but then describes each one, so no context field is marked `by_reference`.

## Figures and data reader (F6)

- **F6 not read: no individual points.** Fig. 6c (i–iii) (developed force, contractile rate, relaxation rate against % Lmax) shows one marker per group per strain step: a group mean with SEM bars, joined by a line (the n = 16 and 11 hvCTS are not plotted individually). Fig. 6a (i–ii) are bars with error bars. Recorded as `no_points: F6` in `figures.yaml`; no script.
- **No released data.** The paper releases no data files; Additional file 1 holds only Fig. S1 and Table S1, neither of which covers Fig. 6. The per-strain means of `F6b_force_length` (rescue, control) are therefore only in the figure and are not recorded; only the Lmax means printed in the Results (135/79 μN, 1.04/0.64 μN/ms, −0.61/−0.35 μN/ms) are in the record.
- **Stars visible in the render, not in the text.** Fig. 6c marks * at 90 and 100% Lmax (force), 100% (contractile rate) and 80, 90, 100% (relaxation rate); Fig. 6a marks ** on both expression panels. Seen by eye only, so not recorded as values; noted for the record reader (items carry `p: not stated`).

## Vocabulary agent

- **hvCAS is micro-grooved, not nanopatterned.** The paper's anisotropic sheet sits on grooves 15 μm wide and 5 μm deep, so `platform` maps to *grooved surface* and the synonyms *human ventricular cardiac anisotropic sheet* and *hvCAS* were added there. The vocabulary already carries *human cardiac anisotropic sheet* as a synonym of *nanopatterned surface* (another source). Both are children of *2D culture*, so `platform@1` still matches, but the two sheets are near-duplicates and should be looked at when near-duplicate terms are reviewed.

- **Patient lines are not in Cellosaurus as iPSCs.** FRDA68 (CVCL_ZC08) and GM03665 (CVCL_U732) are the patients' parent fibroblast lines; the derived clones iPS FRDA68 Pi1/Pi2 (CVCL_ZC10/ZC11) are named clones this paper does not claim. PB02 has no Cellosaurus entry at all. All three are `adopt_own` terms with lookup notes, rather than a guess at an accession.

- **"control hiPSC" and "FRDA-hiPSC" name no line.** Fig. 4, Fig. 5 and Fig. 3b give only these generic names. The Methods say the control hiPSC line is PB02, but filling `cell_line` from another part of the text is forbidden, so each got an own term for an unnamed line (the control one carries the qualifier `called`). If the reader can tie these units to PB02 and to one FRDA line from the paper's own words, re-reading that field would make them compare.

- **`incubator_atmosphere: normoxic` is flagged.** The field is a quantity (O2 and CO2 levels) with no declared states, so a word in it can be neither mapped nor matched. Flagged *not a context* for want of a better kind: the value is a real condition, but the field cannot hold it. Either the reader states the O2 percentage, or *normoxic*/*hypoxic* should be declared states of the field. The same paper's `5% CO2` parses as a quantity, so only the word fails.

- **`cell_line: hESC and hiPSC lines`** (Fig. S1 and the Methods yield sentence) is flagged *several conditions*: it names every line of the study at once, and Fig. S1 plots each line separately, so the lines belong in groups.

- **"contractile rate" and "relaxation rate" are force rates here** (μN/ms), mapped to *maximal rate of force rise* and *maximal rate of force decline*. No synonym was added: in another paper the same two words can mean a beat rate, and a synonym would mis-match it.

- **"decay velocity" and "anisotropic ratio"** (Supplemental Table 1) were mapped to *action potential downstroke velocity* and *conduction velocity anisotropy ratio* without synonyms, for the same reason: both wordings are used for calcium decay and for elastic anisotropy elsewhere.

- **Automaticity and reentry as incidences.** "Preparations with spontaneous action potential firing" and "preparations with spiral reentrance" are percentages of preparations, mapped to *arrhythmia incidence* with the outcome as a qualifier. Spontaneous firing is automaticity rather than an arrhythmia proper; the broader term was taken (question 6) because nothing narrower exists.

- **Two shRNA constructs, one term.** Lv-shFXN1, Lv-shFXN2 and Lv-shFXN all map to *shRNA knockdown* with `target: FXN`; the vocabulary cannot tell the constructs apart, and the record keeps their names and MOI.

- **`purity_method`.** "Percentage of cardiac troponin T-positive cells" names the marker but not the read-out (flow or staining), so it maps to *marker staining, read-out not stated* with `marker: cardiac troponin T`.

## Formula agent

- **Anisotropic ratio (Table S1).** Mapped to `ratio_def` (CVL/CVT) with `aggregation: not stated`. Only the ratio of the printed mean velocities can be rebuilt (2.28, 2.39, 2.91, 2.11 against printed 2.49, 2.62, 2.95, 2.40), so code reports all four as inconsistent. The printed ratio is higher than the ratio of means in every group, which fits a mean of per-sheet ratios. This is an observation for code, not an error in the paper: with no per-sheet values, the mean-of-per-sample alternative cannot run.
- **Table S1 percentages.** No counts or n are printed. The values match k/n with the Fig. 4b MCF n (1/32 = 3.1, 6/33 = 18.2, 12/20 = 60.0, 4/30 = 13.3; 2/32 = 6.3, 3/33 = 9.1, 8/20 = 40.0, 1/30 = 3.3), but I did not use those n as inputs: Table S1 does not say it uses the same preparations (flag, never infer).
- **Ranges printed over two groups** (F2c day-12 force 75–80% lower, Abstract 70–80%; F3a protein 40–60% less). I wrote one derivation per group and named no output, because neither end of the range belongs to one group. The spec does not say how a per-group derivation should point at a range printed over several groups.
- **Force from post displacement** (F2c Lv-shNT medians). Marked `no_formula`: the Methods say only that the system "records displacement of the cantilever posts", with the platform given by citation [20, 21]. That Fig. 2c used the post-tracking system rather than the muscle bath is read from the Methods ("at the end of the study"). F5c force has no derivation, because the Results do not say which system measured it.
- **Pearson's coefficient (F3b).** `no_formula`: there is no Pearson entry in the shared statistical library, and agents do not propose statistical entries. Fig. 3b was not read.
- **Transcript quantification** (2^-ddCt or otherwise) is not stated anywhere, so only the % reduction and fold steps are derived. Their inputs are figure bars with no readings, so all are cannot check.
- **"> 3 times slower"** taken as control rate / knockdown rate.
