## Record reader

- **A paper that is mostly in vivo, read against an in vitro field set.** Almost every unit measures a rat or
  swine heart, not an engineered tissue. I wrote `species` as the species of the tissue measured (rat, swine for
  the in vivo units; human for the two in vitro units), and used `platform` for the form of the graft
  (cardiac spheroid / single CMs / gelatin hydrogel / none). No field holds "what was transplanted", so the dose,
  the device, the cryoinjury model and the polyglycolic acid felt are `other_conditions`.
- **Control groups that received no cells.** The GH and sham groups have no hiPSC-CMs, yet `cell_line`,
  `purification`, `purity`, `cell_types`, `differentiation_factors` etc. resolve for them through the default and
  the unit. I kept those fields at unit level (they describe the study's cells) rather than writing them per group
  as "not applicable", because the latter would make every CS-vs-GH pair differ in a dozen fields and so be a
  confound, when the paper's contrast is the graft alone. The schema's `kind` (engineered / native tissue /
  other study) has no value for a vehicle-only or sham animal group.
- **`disease_model` for an animal model.** The field is scoped to the disease modelled; the cells are from a
  healthy line but the recipients are cryoinjury heart-failure animals. I wrote `disease_model: heart failure`
  on the in vivo units and `none` on the in vitro ones. If the field is meant to describe the cell line only,
  these should all be `none`.
- **`preparation` in vivo.** Echocardiography, CMR and hemodynamics measure a beating heart in an animal; none of
  the field's examples (intact tissue, dissociated cells, fixed, lysate) fits. I wrote `not applicable` there and
  `paraffinized and frozen sections` / `supernatant` for the histology and cytokine units.
- **Table 1 and Table 2 were not made their own units.** Each table reports the means of the experiment its figure
  tests (Fig. 2C/2D, Fig. 5E–G), so I attached their numbers as values of those units' items. Making them separate
  units would put the values and the tests in different units, where code may not compare them.
- **The micro sign is lost in extraction.** Both extractors render µ as m ("0.5-m M isoproterenol", "w200 mm"), and
  `holds()` has no µ variant, so the isoproterenol dose could not be written as a qualifier without either
  misreporting it as mM or failing the gate. It is in a `note` on the group's `treatment` instead.
- **"=" and "+" are lost too.** pdftotext and PyMuPDF render "=" as "¼", "+dp/dt" as "þdp/dt" and drop "±" and "~"
  (as "w"). Quotes were shortened to avoid those characters; the printed values keep "±" and "~" as printed.
- **Levels of time as groups.** Baseline / 1 month / 2 months are groups, as the brief requires, so Fig. 2C has
  nine groups. The printed omnibus p of a 2-way repeated-measures ANOVA is recorded as one omnibus item over all
  nine, with the printed Tukey pairs as separate items at 2 months.
- **Omnibus and pairs both recorded.** The brief says to write one item per printed pair and an omnibus only when
  no pairs are printed; here the paper prints both the overall p and the pairs, so I recorded both rather than
  drop a printed test.
- **Supplemental Figure 1 (the culture protocol) is an image**, so Wnt activation / inhibition days, insulin day
  and confluency could not be read; the differentiation protocol is cited to reference (7) and is recorded
  `by_reference`.
- **Per-animal supplemental tables were left to the figures-and-data job.** Supplemental Tables 1, 2, 4, 5 and 6
  hold individual animal values (not group values); they are in mmc5.pdf, which is in `source.files`.
- **Supplemental Videos 1–4 are named but absent** from the folder. No item rests on them, so following the brief
  I did not list them in `source.missing`.
- **Fig. 7E remote zone.** The methods say vessels were counted in the remote area as well as the border zone, but
  only the border-zone comparison is printed; the remote count is recorded as an `other_condition`, not an item.
- **Fig. 7F cytokines** has an item with no values: the amounts appear only in the plot.
- **Fig. 5's title repeats "Swine"** ("Improved Swine Cardiac Function in Swine Heart Failure"); recorded as the
  paper words it and not flagged as a suspected error, since it is a wording slip and no value depends on it.

## Figures and data reader

- **F1G (Fig. 1G, beating rate, g_beat_rate: cs_control vs cs_iso)**: not read. The panel (raster image, page 4) is a
  bar chart of beats per minute, Pre vs Post isoproterenol, with one mean bar and one upper error bar per group and no
  individual spheroid points; the motion-speed traces beside it are single example recordings. Recorded under
  `no_points` in `figures.yaml`; no script, no readings.
- No table in main.pdf or mmc5.pdf gives the beat rates, and the paper releases no data file, so no `data.yaml` rows.
- Legend says "p < 0.001" and "(n = 5)" but the bar's stars are glossed "** p < 0.01"; the record keeps the printed
  p < 0.001. Whether n = 5 means spheroids or experiments is not stated.
- **F7E (Fig. 7E, vessels per high power field, vwf_border: cs vs gh)**: not read. The panel (raster image, page 12)
  is a bar chart, GH vs CS in Remote Zone and Border Zone, with one mean bar and one error bar per group and no
  individual pig or field points. Recorded under `no_points` in `figures.yaml`; no script, no readings. mmc5.pdf
  (Supplemental methods) describes the count (50 places per zone, N = 15) but gives no values; no data file.
- F7E: the legend prints "(p < 0.001)" while the bar's "**" is glossed "**p < 0.01"; the record keeps p < 0.001.
  The plot's y label is "Number of circular vessels / one high power field", while the item's measure says
  "number of von Willebrand factor-positive cells".
- Record problem (not edited): unit F7E's `finding`, `compares: [cs, gh, sham]`, `test_of`, `n`, `stats` and
  `stated_direction` describe CM size (Fig. 6, p = 0.769), not angiogenesis; its `groups` hold only gh and cs.

## Figures and data reader (F7F)

- Fig. 7F (page 12, raster) is a bar chart of cytokine release (x10^3 pg) from hiPSC-derived CSs: one mean bar with an upper error bar per cytokine, no individual well points (N=3 wells). Recorded as `no_points`; no script written.
- No released data file; the supplement (mmc5.pdf) describes the assay (Measurement of human cytokines) but gives no values table.
- The legend does not say whether the error bar is SD or SEM; the y-axis is total pg ("x10^3 pg") although the methods say values were normalized by protein amount.

## Figures and data reader (F4C)

- Fig. 4C (page 8, raster) plots Proportion of Radiance (%) at weeks 1-8 after transplantation: one mean per week joined by a line, with error bars (none at week 2, which is 100%, apparently the normalisation point). No individual rat points (n = 3 XSCID rats). Recorded as `no_points`; no script written.
- Fig. 4B is representative bioluminescence images (1, 4, 8 weeks) with a colour bar; images of single rats, not per-group values.
- The record's groups m1/m2 ("1 month", "2 months") are not printed on the axis, which is in weeks (1-8); they would correspond to weeks 4 and 8 only by inference.
- Normalisation is to week 2 (100%, no error bar), not week 1 (about 90%); the legend does not say which, nor whether the error bar is SD or SEM.
- No released data file; the supplement (mmc5.pdf) describes the imaging (N = 3, luciferin 150 mg/kg) but gives no values table.

## Vocabulary agent

- **`-dp/dtmax` is matched by code to the wrong measure (code issue, not recorded).** `normalize` drops a leading
  "-", so "-dp/dtmax" becomes "dp/dtmax" and matches the synonym "dP/dt max" of
  `measure:lv_pressure_rise_rate_max`. Item `dpdt_down_omnibus` is the rate of pressure *decline*
  (`measure:lv_pressure_decline_rate_max`). The gate refuses a stored mapping for a value code matches, and a
  synonym "-dp/dtmax" on the decline term would collide after normalisation, so I could not correct it here. The
  normaliser should keep a leading minus sign (or treat "+"/"-" before dp/dt as part of the word).
- **"heart rate" is matched to `measure:contraction_frequency`** (an existing synonym). For swine telemetry ECG this
  is the in vivo heart rate; the key needs `pacing` and `platform@1`, so it will not meet in vitro beat rates
  unless platform is unknown on both sides. Left as matched.
- **Graft form as `platform`.** Following the reader's choice, I added two platform terms: `cell_free_hydrogel_vehicle`
  (under cell-free control, for the GH vehicle-only group) and `dissociated_single_cell_graft` (a new root, for the
  sCM group). No synonym on either: "gelatin hydrogel" is already a substrate synonym, and "single cardiomyocyte"
  elsewhere means one isolated cell studied on its own. A field for "what was transplanted" (graft form, dose,
  delivery) would fit these units better than `platform`; it is a design question for a person.
- **Flag, several conditions:** `preparation: "paraffinized and frozen sections"` (F6D, F6F, F7E) names two
  preparations used for different stains. F6D is TTC staining of fresh 1-cm slices, which is neither.
- **CM size in remote area** → `measure:cell_area`, not cross-sectional cell area: the paper does not say the
  sections were transverse. Population qualifier carries "remote area"; `cell_area` has no `region` qualifier.
- **vWF count** → `vessel_count_density` (marker vWF, region border zone): the supplement counts vWF-positive
  *vessels*, and the record's own method says so; the stated measure says "cells" (the main text's words).
- **Cytokines** → `secreted_protein_level` with protein "human cytokines (multiplex panel)". One item spans several
  proteins; I did not flag *several measures* because the value names one kind of measure, but no cross-paper
  match on a single protein is possible. `normalised_to` left out: methods say normalised by protein, the plot's
  axis is total pg.
- **Far-red signal** → `whole_tissue_fluorescence` (label DiR): explanted, sliced hearts imaged for fluorescence,
  although the method calls it bioluminescence. Record issue (not fixed): S2 has `preparation: not applicable`,
  but the measure is on explanted heart slices.
- **L-lactic acid** has no exact ChEBI label; adopted CHEBI:422 "(S)-lactic acid" (the L enantiomer) for
  `supplements`, apart from the existing generic `CHEBI:24996` lactate.
- **Proportion of scar area** became a synonym of `infarct_size`; the same wording covers LGE (F6B) and TTC (F6D),
  so the method stays on each item, not in the mapping.

## Formula agent

- **Per-animal data not in data.yaml.** Supplemental Tables 1 (rat EF, FS, FAC), 2 (rat ±dp/dtmax), 4 (swine EF,
  LVESV, LVEDV, LVSV) and 6 (TTC scar) print one row per animal, but the record has no `data.yaml`, so the swine EF
  and SV chains stay *cannot check* (mean of per-sample needs the rows). Flagged back to the figures and data reader.
- **Observation for code (Suppl. Table 4):** per-pig LVSV is not always LVEDV - LVESV: CS-6 baseline 26.04 - 17.55 =
  8.49 against a printed 11.47; CS-7 baseline 19.90 - 12.42 = 7.48 against 6.67. Most other rows agree. Code can judge
  this once the rows are in data.yaml.
- **Aggregation of a linear step.** SV = EDV - ESV is linear, so mean of per-sample equals the difference of the
  printed means; I wrote "mean of per-sample" (what the supplement shows), which makes code say *cannot check*. From
  the means by hand: CS baseline 21.5 - 13.2 = 8.3 against 8.6, CS 1 month 22.0 - 10.1 = 11.9 against 12.2. The spec
  could let code check linear formulas from means whatever the aggregation.
- **"Calculated with the Teichholz formula"** is applied in the paper to EF, FS and FAC. Teichholz defines a volume
  from a diameter: it bears on EF only; FS is (dd - ds)/dd and FAC uses areas the paper never mentions. I mapped FS
  and FAC to `relative_decrease` by their names and EF to a proposed `ejection_fraction_teichholz` (from a proposed
  `teichholz_lv_volume` model). The Teichholz constants (7.0 cm, 2.4 cm) are fixed by the name but not printed; I
  wrote them as not stated, constant. No rat diameter or area is printed, so every rat step is *cannot check*.
- **Stroke volume and LVEF as named operations.** The paper never writes either formula; I took "stroke volume" as
  EDV - ESV and "LVEF" as (EDV - ESV)/EDV, anchored on the sentences naming them. EF = SV/EDV is a labelled
  alternative.
- **LGE proportion of scar area** written as scar/(scar + normal myocardial area) from the methods naming both
  areas; scar over a separately measured LV area is the alternative. TTC "rate" is infarct size over LV surface
  area, as printed.
- **Cytokine normalisation** "by the amount of protein (1000μg)": unclear whether 1000 μg is one constant or the
  unit the values are scaled to; no value of the item is printed, so the derivation has no output.
- Not written: heart rate "average at days 5 to 20" (a time average; no per-day input printed), and the Fig. 4C
  "proportion of radiance" normalised to week 2 (no value in the record).
