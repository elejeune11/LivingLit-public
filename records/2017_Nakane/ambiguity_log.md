## Record reader

- **In vivo units (F5, F6, F7) and the cell fields.** The measured sample is a rat heart; the ECT is what the Implant arm receives. Choice: every hiPSC/culture field is `not applicable` in these units, `species: rat`, `disease_model: myocardial infarction`, and the arms differ only in `treatment` ("ME-ECT implantation" with timing and ECT-culture qualifiers, against "sham operation"). Because these fields differ between in vitro and in vivo units, almost nothing could stay in `default_context` (only `donor_age`); every in vitro unit repeats the culture context. The athymic nude host ("NIH-Foxn1rnu") went to `other_conditions`, not `genotype`, since genotype is scoped to hiPSC lines.
- **Two seeding densities, one field.** `seeding_density` holds the construct seeding (cells per construct, with volume and cell density as qualifiers), the variable of Fig. 3. The differentiation seeding density (1,000 cells/mm2) has no field left and no unit-level `other_conditions` home that fits all units; not recorded as context.
- **F1/F2 seeding = 6 M.** The geometry experiments are tied to 6 M only by "the original 6 M maximal seeding number"; I took that as stated for F1/F2. XLF-ECT `day_of_measurement` left `not stated` although the Methods' generic "analysed at day14" could cover it; I applied that sentence to F1–F3.
- **cell_types / stromal_cell / endothelial_cell.** To keep one fact in one field: `cell_types: cardiomyocytes`, `endothelial_cell: endothelial cells`, `stromal_cell: mural cells` (vascular mural cells, PDGFRβ+). Purity (CM 44.2 ± 0.6%) in `purity`; EC and MC fractions in `composition`.
- **differentiation_factors** is the union of the CM+EC and MC protocols (the MC protocol has no VEGF); the cells are a mixture of both. The differentiation medium (RPMI+B27 without insulin; RPMI+10% FBS) has no field; `cm_medium` holds the ECT medium (αMEM).
- **measurement_calcium_mM 2.5 mM** comes from the Tyrode's composition printed for the cold BDM preservation solution; the measurement bath is "BDM-free warmed Tyrode's", assumed the same apart from BDM.
- **Statistical test names.** Most items print no test; I wrote the Methods' generic sentence ("one-way or two-way repeated ANOVA followed by Tukey's test (Methods)" for >2 groups, "unpaired t-test (Methods)" for two). Which ANOVA applies to which panel is not stated.
- **Asterisks with a range threshold** (Fig. 4e, 4g, 4h legends: "*P < 0.05 to ***P < 0.001") — p written as "<mark>; *P < 0.05 to ***P < 0.001 (legend)", with the mark read off the figure. Fig. 4e asterisk counts per frequency are small raster marks read by eye: *,*,**,***,***,*** for 2–4.5 Hz; worth a check by the figures reader.
- **Absent marks.** Fig. 4g MLC2v/cTnT and Fig. 5c LVAd (Implant vs Sham at W4) show no mark; recorded as pairs with `p: not stated` and a note rather than as n.s.
- **FFR unit (F4e)**: one group per day × pacing frequency (pacing in group context). The text's p = 0.067/0.068/0.067 trend (D28 vs D28 1.5 Hz) does not say whether it refers to Fig. 4e (fold) or Supplementary Figure 4b (absolute).
- **F5 LVAd "increased in both groups"**: the time points compared are not named; recorded as W4 vs W-1 per arm with `stated_direction: up`. Fig. 5g Sham compensatory pairs (‡, ‡‡ "versus W0 Sham") assumed to be W4 vs W0 from the panel's W0/W4 overlay.
- **Longitudinal strain sign**: increased shortening is a more negative value; claims mixing radial and longitudinal strain have no `asserts_direction`.
- **Ratios printed in words** ("more than three-fold", "more than four times") recorded as `kind: ratio` values with the words as printed; they are lower bounds, which the schema cannot mark.
- **Fig. 1i ML vs PS** bracket (***) is shown in the figure but not named in the legend; recorded with a unit anchor.
- **Qualitative results** (Fig. 3c CM distribution, Fig. 7 retention/co-staining, Supplementary Figure 6 lectin perfusion, vWF+/HNA−) are not measurements: kept only as claims with no `rests_on`. Supplementary Video 1 (named for Fig. 3c) is not in the folder; listed in `missing`.
- **Not recorded as items**: Supplementary Figure 1a protocol counts (n=53 each), Fig. 4a averaged force traces, Supplementary Figure 2 alternative mold geometries (PL4 designs shown only as images), the CSA axis ratio 0.65 ("no significant difference among all groups", a derivation parameter for active stress — left for the formula agent).
- **Discrepancies flagged**: Fig. 4b legend "***P < 0.01" (figure shows **); text n = 3 (day 14) vs Supplementary Figure 5e legend n=4 for CM percentage; main Methods section interval 50 μm vs Supplementary Methods 400–500 μm (suspected_error on the F6 preparation value); abstract p < 0.001 for ME lowest dead cells vs legend *P < 0.05 for ME vs ML (written as `p_values`); "cardiac output" in text for a cardiac index panel (claim judgement).
- **No by-reference values**: every "as previously described" method is also described in the paper's own Methods, so no field was marked `by_reference`.

## Figures and data reader (F4)

- **Panels looked at**: Fig. 4b, c, d, f, g, h (srep45641.pdf p. 6, one embedded raster image) and Supplementary Figure 5e (srep45641-s1.pdf p. 16). Every panel is a bar chart of group means with an upper error bar; no panel plots individual samples. Recorded as `no_points: F4` in `figures.yaml`; no script, no readings.
- **Data**: the paper folder holds only the two PDFs; no released data file, so no `data.yaml` rows.
- **Not read**: bar heights and error bars (no check uses a bar mean read from a figure). Printed means already in the record (F4d 6.9 Hz, F4g cTnT 0.53/1.12, Supplementary Figure 5e 30.9/56.8 and 31.1/33.0 %) stay text-only. Fig. 4b, c, f and the g/h ratio pairs other than cTnT therefore have no numeric values.
- **Counts vs printed n**: not checkable (no points).

## Figures and data reader (F4e)

- **Panels looked at**: Fig. 4e (srep45641.pdf p. 6, raster; active stress as fold increase over 1.5 Hz, D14 and D28) and Supplementary Figure 4b, c (srep45641-s1.pdf p. 15, raster; absolute active stress in mN/mm2, and D28 relaxation time 90%). All three are mean lines with one-sided error bars (n=6); no individual samples are plotted. Recorded as `no_points: F4e` in `figures.yaml`; no script, no readings.
- **Data**: no released data file; no `data.yaml` rows.
- **Record note**: the F4e_D28_*_f1p5 items name the measure "active stress" (mN/mm2) but the text does not say whether the p-values refer to Fig. 4e (fold increase) or Supplementary Figure 4b (absolute); the record already notes this.
- **Counts vs printed n**: not checkable (no points).

## Vocabulary agent

- **LF-ECT platform family.** No existing platform fit cleanly: the closest, *tissue patch on flexible poles*, needs flexible poles of a holder, and the paper never says its PDMS mould posts are flexible (the tissues are released and float). I added *tissue cast in a post mould* (synonym LF-ECT) under *3D engineered tissue*, with three children for ME-, ML- and PS-ECT. Post length, post spacing and final width are qualifiers on the parent. The re-map may decide this family belongs under *patch on flexible poles*.
- **XLF-ECT** went to the mesh term with `final_width: 3 cm` and no synonym, because a synonym would drop the size.
- **"tissue area"** is printed as "cross-sectional tissue area", but 89.5–165.9 mm² for centimetre-scale sheets can only be the area seen from above, so I mapped it to *tissue projected area*. The record reader may want to check the wording.
- **"cardiac index"** (mL/min/kg) went to *cardiac output* with `expressed_as: normalised` and `normalised_to: body weight`, under the rule against adding new relative terms. The text calls the same panel "cardiac output".
- **mRNA ratios** (X/cTnT) went to *gene expression* with `gene: X` and `normalised_to: cTnT`. The 18S endogenous control is left out.
- **"homogenised"** went to *RNA extract* without a synonym, because "homogenized" is already a synonym of *lysate*. Here it means homogenised for RNA isolation.
- **Penicillin-Streptomycin.** ChEBI has CHEBI:201577 "Penicillin-Streptomycin Solution (100X)". I mapped the two antibiotic ids instead, to stay consistent with earlier papers.
- **Flags:** time_point "prior to generating ECTs" (words, not a quantity), and "W0", "W2", "W4" (axis labels code cannot parse). Code parses "W-1" as a bare −1 with no unit, which is wrong, but it is matched as a quantity, so I could not flag it. The reader should write these as "week −1", "week 0" and so on. The measure "survival and tumour formation" is flagged as several measures.
- **Synonym "strip"** was added to *intact tissue* in the preparation field (a 15 mm strip cut from the ECT). It is generic, but in preparation it always means a tissue strip.

## Formula agent

- **No data or readings exist for this paper**, so of 72 derivations only one chain has numbers: the CSA of ME and ML bundles (π·0.65·w²/4 with the printed 0.49 mm width, about 0.12 mm²). No active force is printed, so no stress can be rebuilt (TXT1's 0.61 mN/mm² included). All derivations are *cannot check*.
- **CSA width is per construct, not the group mean.** "From the mean bundle width" means each construct's own mean width. I fed it the Fig. 1f group mean (n = 10 ME), but Fig. 2g has n = 11 ME, so the samples may not be the same set. Aggregation is *not stated*. I took the width as the full major axis and 0.65 as minor/major. The Methods give the elliptical shape only for ME and ML, so the PS-ECT CSA has no stated shape (A not stated).
- **XLF stress:** the XLF bundle width is not printed. The "3 cm final width" is the whole construct's width, not a bundle's, so I did not use it.
- **Fig. 4e "fold increase":** the reference is not printed. The Results describe an increase "from 1.5 Hz", and Supp. Fig. 4b gives the actual values against a 1.5 Hz baseline. That suggests each construct is normalised to its own 1.5 Hz value, but a D14-mean reference is also possible. I recorded both as alternatives. If each construct is normalised to its own 1.5 Hz value, the 1.5 Hz point is 1 for both D14 and D28, while F4e_D28_D14_f1p5 is a comparison in absolute stress.
- **qPCR:** the relative quantification method is not stated (no 2^-ΔΔCt). The cTnT D14 mean is 1.12, not 1, so the calibrator is unknown. "Normalised to cTnT expression level of each group" could mean each sample's own cTnT or the group mean. I recorded both as alternatives.
- **Viable myocardium (% of risk area):** how viable area is defined is not stated. I added "risk minus scar" as an alternative.
- **EF** is mapped to relative_decrease as a named operation. The area-length volume model is not in the library, and I did not propose it because no volumes or areas are printed.
- **S1 "calculated composition":** the word "calculated" suggests the composition was computed from the two protocols' mixes, but no calculation is stated. I wrote it as no formula.
- **Proposals:** `ellipse_area_axis_ratio` (derived from elliptical_cross_section_area) and `product_over_quotient` (derived from ratio_def, used for CI = SV·HR/BW).
