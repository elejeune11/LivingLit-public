## Record reader

- **Nanowires as `treatment`.** e-SiNWs are a material added to the spheroid, and no field is named for them. I wrote them as `treatment` ("phosphorus doped silicon nanowires" / "undoped silicon nanowires" / NC "none"), with conductivity and the 1:1 cell:nanowire ratio as qualifiers. Another option was `substrate`. I used one wording for WCD everywhere, although the legends say "e-SiNWs" (Figs. 2–4) and "doped SiNWs" (Figs. 6–8).
- **Cells per spheroid as `seeding_density`.** I chose it because its scope covers "cells per construct at the start of tissue formation". The paper prints "∼0.5k … ∼7k"; I wrote the value without the "∼" ("3k cells/spheroid"), because the schema has no approximate marker on context values.
- **Fig. 6A Day 0, 2 and 6 brackets** join NC-3k and WCD-3k against WCN-3k with one asterisk. I wrote each as `test_of: main effect` with condition [WCN] and reference [NC, WCD], which is literal to the bracket. The other reading is two pairs that the figure does not print.
- **Pair order WCD vs WCN.** In WCD–WCN pairs I put WCD as the condition and the undoped wire as the reference, because conductivity is the contrast.
- **Fig. 4C OCR** has an asterisk over WCD-3k only, and the text says only "highest OCR". I wrote it as an omnibus, not two pairs. Fig. 4B has the same marking, but there the text names both pairs (vs WCD-7k and WCD-1k), so I wrote those as pairs.
- **Tests.** No panel says which test it used. The Methods list "independent Student T-tests, one-way or two-way ANOVA followed by Tukey's post hoc test", so `test` is "not stated" everywhere. P is the legend's "*p < 0.05".
- **n conflict.** The Fig. 2C and Fig. 6A legends say n = 7; Methods 2.3 says videos of 6 spheroids per group. I recorded this as a suspected error on those items. For OCR the n is not stated: 30–60 spheroids per measurement, and the number of measurements is not given. Fig. S6 shows runs labelled _30 and _60.
- **Fig. 8 H zones.** The axis label reads "H zones (per Z disc)", while the legend and text say per sarcomere. I recorded this as a suspected error and used "per sarcomere" as the measure.
- **Time to peak.** The text cites Fig. 6B–D for an accelerated time to peak, but no panel shows it (6D is calcium release duration). I recorded a stated-direction item, a cross-reference and a suspected error.
- **Left out as model outputs:** the Fig. 5A finite-element oxygen profiles (with D, Vmax and Km borrowed from refs 27–29) and the Fig. 5B/5C volume-to-surface ratios (33.8, 47.5, 66.0). The ratios are geometric, computed from radii, and the paper cites [45] for them. The claim "explained with a semiquantitative theory" therefore rests on no item.
- **Supplements are bare images (S1–S7) with no legends**, so spread and n for Fig. S1B and Fig. S5 are unknown. In Fig. S5 the two leftmost points are both labelled 32 °C; I kept them as two groups. Its temperature context values are anchored to the unit (axis text in the image). Fig. S5 does not say which spheroid group it shows.
- **Fig. S6** (raw pO2 traces) was not made a unit: it holds no printed values, and its curves differ by spheroid count (30/60), which no field holds. It is listed in `not_used`.
- **Culture context.** `cm_medium` "maintenance medium" is from the 2D pre-culture; the medium in the spheroid molds is just "additional media". The 4-day monolayer pre-culture and the 75 μl seeding volume go in `other_conditions` of each unit. `cell_line` is not stated (a commercial CDI product). `cm_day_at_formation` is not stated.
- **TXT1** (day 7 against day 0 sarcomere structure) is images only. Group d7 is all groups of Fig. 3A (NC and WCD), so its treatment is written "not stated". I am unsure this is right; the schema has no "mixed" state.
- **Fig. 2B radius and Fig. S1B viability** print no tests, so each is a measurement item only.
- **Added file `supplementary_figure_legends_S1-S7.txt` (2026-11-28 re-read).** The bullet above about bare images is superseded: the legends now exist. What they added: S1 viability definition (blue area / total area); S5 title (now the unit title and claim `sup_s5`) and "spontaneous contraction", so S5 `pacing` went from *not stated* to "spontaneous beating"; "Instech Oxygen Consumption Chamber" appended to the F4C OCR methods; a new image-only unit S3 (WCD-3k sections) with item `S3_localization` and claims `res_s3` (Results) / `sup_s3` (legend, restates). `missing` is now empty. Nothing removed.
- **F7 day of measurement.** The S7 legend says the NC/WCD/WCN-3k staining was "performed after 7 days cell culture"; Fig. 7's own legend gives no day. Because unit F7 already spans Fig. 7 and Fig. S7 (the text cites "Figs. 7 and S7" together), I changed F7 `day_of_measurement` from *not stated* to "7 days". Unsure: this assumes the Fig. 7 quantification used the same sections as the S7 images.
- **SD in S1B and S5.** Both legends say error bars are SD, but neither item has printed values, so there is no value to carry `spread`. I wrote it as a note on `S5_beatrate`; for S1B the only printed value is the text's ">90%" (spread none). The figures reader should take SD for any points read from S1B or S5. Neither legend prints n.
- **S5 still does not say which spheroids** (group, size) are shown, so treatment and seeding density stay *not stated*. "medium temperature" confirms temperature is the bath temperature.
- **S6 legend** names runs of 30 or 60 spheroids (WCD1k_30, WCD1k_60, WCD3k_30, WCD3k_60, WCD7k_30) but still prints no values, so it stays in `not_used`. Spheroid count per run has no field; it is already in F4C `other_conditions`.
- **S2, S4 not made units.** S2 is a staining-specificity control in 2D cells. S4 states only co-localization of Cx-43 with N-Cad (images), and the main text draws the conclusion from it with citation [43]; I added no item or claim for it. S3 got a unit because its legend makes a definite negative statement and the Results cite it for a conclusion. Judgements on `res_s3`/`sup_s3` are mostly *cannot judge*: images only, no quantification or test.

## Figures and data reader

- **F7 (Fig. 7A–B; Fig. S7):** not read. Fig. 7A (α-SA) and 7B (Cx-43) are raster bar charts (means normalized to NC-3k, SD error bars, asterisks), with no per-sample markers; Fig. S7 holds micrographs only. Recorded as `no_points: F7` in `figures.yaml`. The paper has no released data files, so no `data.yaml` rows were written. The printed n = 3 (picture regions) cannot be checked against counted points.

## Vocabulary agent

- **Nanowires.** ChEBI has only the class *nanowire* (CHEBI:52593), with nothing for silicon or doped and undoped nanowires. I added two own treatment terms (`adopt_own`), each with an xref to CHEBI:52593, so the WCD vs WCN contrast stays visible. *No ontology term*: silicon nanowire (phosphorus doped / undoped). I kept the reader's `treatment` field, but `maturation_strategy` could also hold these, so this needs a cross-field check at re-map.
- **"maintenance medium"** (Cellular Dynamics International) maps to *iCell Cardiomyocytes Maintenance Medium*. I added no synonym, because the bare words are broader than that product.
- **"high glucose DMEM"** got a new child term under measurement_medium *DMEM*. The bath was also "without FBS" (a reader qualifier), and DMEM's scope sends serum-free DMEM to *serum-free DMEM*. I mapped on the stated text only, so glucose wins over serum; the serum state stays in the qualifier.
- **"calcium release duration"** (Fig. 6D) is not defined in the paper. The text reports time to peak, so it may be a rise time. I added a separate measure, *calcium release duration*, and did not guess between rise time and transient duration.
- **"spheroid radius"** got a new measure, *cell aggregate radius*, because a radius is not a diameter.
- **"desmosomes per 10^3 μm2"** got a new measure, *desmosomes per area* (number_per_area). The legend's printed "103 um2" is read as 10^3 μm².
- **H zones per sarcomere** maps to *sarcomeric bands per sarcomere* (band H zone). The reader's suspected error (axis reads "per Z disc") stands; it is not fixed here.
- **F/F0** is normalised to *background* fluorescence (legend), not to diastolic F0. It is mapped `expressed_as: fold`, `normalised_to: background fluorescence intensity`.
- No flags and no split requests.

## Formula agent

- No values are printed for any derived measure except OCR (0.34, 0.51, 0.21 pmol/h/cell), and the record has no data.yaml or readings.yaml, so every derivation is *cannot check*. Reading Fig. 2C, 3, 4B, 6A, 6C–D, 7, 8B would let code rebuild the normalisations (e.g. NC-1k = 1) and the Fig. 6A averages.
- "Fractional area change" is named, not written; mapped to relative_decrease as (A_rest − A_contracted)/A_rest. The paper never defines which areas.
- Fig. 2C "Average fractional area change from Day 1 to Day 7": unclear whether this is also averaged over days; no derivation written for that average.
- Fig. 6A "their averages": read as the mean of the four day means (mean_of_four); a mean over all spheroid-days is the labelled alternative. Written for NC_Avg, WCD_Avg, WCN_Avg.
- Area per nuclei then normalised to NC-1k / NC-3k / WCD-1k: written as a two-step chain (ratio_def twice). Whether the reference is the reference group's mean (one constant) is not stated.
- OCR: conversion of the pO2 slope to mol O2/time (chamber volume 175 μl, oxygen solubility) is stated only by citation [30] → no_formula, completeness list. Per-cell normalisation uses the cell count per run (30–60 spheroids × nominal cells), which is not printed.
- F/F0: F0 is "background fluorescence intensity"; unclear whether that is off-cell background or the diastolic baseline (the usual F0). Recorded as stated.
- Fig. 8: the journal legend prints "desmosomes per 103 lm2" (10^3 μm2 garbled); anchor quote stops before it. Hzone axis label vs legend conflict is already flagged by the reader.
- Fig. 2B radius may be computed from the projected area (r = sqrt(A/π)); not stated, no derivation written.
- Bound: S1 viability '>90%' checked against fraction_bounds.

## Vocabulary agent (re-map after the 2026-11-28 supplement re-read, vocabulary v326)

- Only two values were new (unit S3); the earlier edits and mappings are kept unchanged. No new edits, flags or split requests.
- **"spheroid sections"** (S3 preparation) maps to *cryosection*. Methods 2.4 cryosectioned the spheroids (7 μm) for immunohistochemistry, and S3 is a confocal immunostain. I added no synonym, because the paper also calls its 70 nm resin TEM sections "spheroid sections" (Methods 2.7). Unsure: the S3 legend itself does not name the embedding; the alternative was *tissue section, embedding not stated*.
- **"localization of α-SA and Cx-43 relative to e-SiNWs"** maps to *spatial distribution of an added material* (material e-SiNWs, aspect "proximity to α-SA and Cx-43 structures"). I read it as one image judgement, so I did not flag it as several measures (two proteins). *Co-localisation of two immunostained proteins* does not fit, because it is about two proteins, not a protein and a material.
