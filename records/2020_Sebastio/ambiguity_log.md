## Record reader

- **How to field the I/R exposure.** The paper models acute myocardial infarction with an exposure (ischemic mimetic solution plus pO2 below 0.4 %, then reperfusion), not with a line or a patient. I wrote it as `treatment: simulated I/R injury` (CTL `none`) and set `disease_model: not applicable` paper-wide. That way the groups don't differ in two aliased fields. The medium change and the hypoxia are part of that one treatment. They are not repeated in `incubator_atmosphere` (the unit holds the bioreactor's stated control atmosphere, "5% CO2, pO2 of 3% in O2") or in `supplements`. The steps are written out under `other_conditions`.
- **Conditioned media as treatment.** The HUVEC (F6) and hCPC (F7, T1, ST3) units measure cells exposed to hiPSC-CM conditioned media. I wrote the medium as `treatment` ("hiPSC-CM I/R injury conditioned media", "hiPSC-CM CTL conditioned media", "basal CM001-R medium", "ECGM2", "DMEM"). The hiPSC differentiation fields are `not applicable` in these units, because the measured cells are not hiPSC-CMs. With this design, the hiPSC-CM source of the medium appears only in the treatment wording.
- **CM medium supplements.** CM001-R had 3 % FBS before ischemia and no FBS in CTL and reperfusion. No single set holds for the whole unit, so I set `supplements: not stated` and put the medium steps in `other_conditions`.
- **F4 time point.** The legend gives "16 hour post reperfusion" for I/R and only "control (CTL) conditions" for CTL. I put the time point at unit level, on the reading that CTL ran in parallel.
- **Fig. 3C is absent.** The legend and text cite panel C for diameters, but the figure shows only A and B. I made a unit F3c from the text values (two pairs against the start diameter, "not significant", test taken from the Methods' paper-wide sentence) and recorded a cross-reference.
- **Fig. 5 heat map.** Each starred cytokine is one pair item. The P comes from the legend's threshold for its stars, and the direction is the text's "increased secretion" (stated_direction), because values exist only as heat-map colours. TNF-α post ischemia is in the text list but has no star in Fig. 5A. I recorded it as an item with a suspected error and set it as opposing the ischemia claim. EGF is starred in 5A but missing from the Results list. Its stated direction comes from the Discussion.
- **Fig. 7C against Supplementary File 2.** Fig. 7C lists 23 down and 63 up, matching the text. Supplementary File 2 lists 30 down and 51 up, and the two lists only partly overlap. I wrote one item per protein in either list. Fold changes come from the file as data. Proteins in only one list carry a suspected error, and Fig. 7C-only proteins get a stated direction. Supplementary File 1 has 591 protein rows against the stated 714.
- **Printed DE criteria.** The Results print "P value ≥0.05" and "fold change ≥0.67" (down), and the Fig. 7B legend prints "−log(P value) ≤ 1.3". The Methods say P < 0.05. I logged this as a suspected error on F7_up/F7_down and used "P < 0.05 (Methods)" as the per-protein P.
- **Supplementary File 3 is a different comparison.** The text cites it as the full I/R-vs-CTL z-score list. Its title says basal medium vs hiPSC-CM control conditioned medium, and its values differ from Table 1 (RhoGDI z 1.667 vs −2.71; EIF2 −log p 26.6 vs 34.00). I recorded it as its title states (unit ST3, basal vs CTL; condition/reference order follows the title's wording, which is itself ambiguous) and added a cross-reference.
- **Table 1 is an image.** Its −log(P) values are anchored `kind: unit`. z-scores are bars, so direction comes from bar colour (red activation, green inhibition) as a stated direction. PAK Signaling is printed in two rows (2.46 both) and written twice in one item.
- **Pathway, protein and IPA rows as items.** I treated these as evidence items because the brief says table rows are recorded. This adds about 200 measures for the vocabulary agent. IPA z-scores are an analysis output that sits between a model output and a measurement.
- **Not recorded.** The PCA (Supp. Fig. 2), the hierarchical clustering (Fig. 7A) and the volcano plot are model or analysis outputs. Supp. Figs 1 and 4–6 are a workflow diagram and pathway diagrams, with no values beyond Table 1.
- **Supp. Fig. 3.** The legend gives asterisk thresholds and Fisher's LSD, but no marks are drawn, and it calls CXCL6 panel "(C)". I wrote one omnibus item per measure with `p: not stated`, because no pair is printed.
- **Lost × in quotes.** pdftotext extracts × as "£" and normalization drops it, so "5.5 × 10⁴" can only be matched as "5.5 104". The seeding-density anchor quotes are written in that form. The code could add a "× dropped" quote variant.
- **IWR-1 anchor.** No quote of 30 words or fewer holds CHIR99021, Activin A and IWR-1 together. The `differentiation_factors` value carries its own anchor plus a note quoting the IWR-1 sentence.
- **mmc2.xlsx (Supplementary File 1).** This file holds per-sample SWATH intensities for hCPC03 and hCPC04 only (the excluded hCPC01 has no columns), each with basal, CTL and I/R arms and 3 technical runs. It feeds no value in the record, so it is left for the figures-and-data reader (data rows for the F7 protein items). The figures gate fails on it until that is done.

## Figures and data reader

### SF7 (Supplementary Fig. 7, PI-positive nuclei ratio)
- **Source.** The panel is a PNG embedded in mmc1.docx (word/media/image7.png, 1056 x 610 px, 150 dpi), not a PDF page. FigureSource opens the .docx only as text, so `figures/sf7_pi_ratio.py` reads the image bytes from the .docx itself. `crop` is the image's pixel box, and reading positions are image pixels (page 2 is where the legend falls when PyMuPDF paginates the .docx). The y axis is calibrated on its 5 tick marks (0–20). The image is 150 dpi, so the 0.6 px raster uncertainty is applied in native pixels, which is conservative per value unit.
- **No released data.** mmc2–mmc4 are proteomics tables, and none holds SF7 values.
- **Points read.** Only I/R 1 h has points: 14 red markers, each standing alone once the black error-bar lines cutting them are bridged. The legend gives n as "at least 10", and 14 is consistent with that. The mean of the points is 6.513 against 6.518 for the plotted mean line, and their SD is 3.796 against 3.802 for the bar's upper end minus the mean. Two markers partly hidden under a cap get extra uncertainty.
- **Bar only (countable false).** I/R post ischemia (10 markers by eye, one overlapping pair) and I/R 16 h (11 by eye, one overlapping pair, under the upper cap) give bars only. This follows the rule that a group is countable only if every marker stands alone. A two-circle split would recover them, but it was not done. All three CTL groups give bars only: their black markers lie on black mean lines and error bars, and the 16 h CTL markers (about 30) pile on each other.
- **Bars read.** For each group, the mean line and the upper end of the SD bar.
- **Out of scope.** mmc2.xlsx still fails the figures gate (see above). It belongs to the F7 protein items, not SF7.

### mmc2.xlsx (Supplementary File 1, SWATH-MS full protein list)
- **Rows written.** `data.yaml` has 1212 point rows: 101 F7_prot_* items × 12 samples. The item's protein is matched exactly to column C (Entry name), rows 7–597.
- **Columns used.** The `ctl` group is the "hiPSC-CM CondM CTL (A/B/C)" columns G–I (hCPC03) and P–R (hCPC04). The `ir` group is the "hiPSC-CM CondM Insult (A/B/C)" columns J–L and S–U.
- **Columns not used.** The "basal CTL" columns (D–F and M–O) are not a group of F7.
- **Unit.** No unit is printed, so the rows say "SWATH-MS intensity (no unit printed)".
- **Replicates.** A/B/C look like technical runs within a donor, so the 12 points are not independent samples.
- **Not in mmc2.** 7 items' proteins do not appear: RL9, SFXN3, BGH3, GNAQ, IST1, PLXB2 and PSME2. They appear only in mmc3, so they get no rows.

## Vocabulary agent

Vocabulary v278; instructions terms_v4. 289 unmapped values: 6 are matched by code once the new synonyms are added, 279 are mapped and 4 are flagged.

**Judgements I was unsure of**
- **hCPCs → CL:0002664 cardioblast** (synonym added). The vocabulary already maps "cardiac progenitor cells" to cardioblast. But these hCPCs are adult cells taken from the right atrial appendage of donors aged 17–78, not embryonic cardioblasts. CL has no adult cardiac stem or progenitor cell class (searched "cardiac progenitor" and "cardiac stem cell"). A re-map could move them to CL:0000723 somatic stem cell and record a missing ontology term.
- **"triiodothyronine hormone rich medium" → maturation_strategy:pluricyte_medium**. The same sentence names the product ("Pluricyte Medium, NCardia"). I did not add the generic wording as a synonym. The record's qualifier `duration: 10 days` has no matching declared qualifier on the term.
- **IPA items (T1, ST3) → activation_z_score**, with `pathway` and `analysis` qualifiers ("IPA canonical pathway" or "IPA diseases and bio functions"). For ST3, the kind comes from the evidence id (cp_ or fn_). For T1, I assigned it from the name, which is a guess: Migration of cells, Cell movement (both), Migration of tumor cell lines and Apoptosis are functions, and the rest are pathways.
- **Cytokine-array rows ("X secretion") and ELISA concentrations → secreted_protein_level.** Array rows use `expressed_as: normalised`; ELISA values (pg/mL) use `absolute`, so the key keeps them apart. Another fit was spent_medium_concentration, which overlaps with this term in the vocabulary (a near-duplicate pair for the re-map checkpoint).
- **"DMEM" (CTL−) → treatment:medium_alone.** DMEM is a different base from the CM001-R conditioned media, not the "same medium without factors". "basal CM001-R medium" fits medium_alone well.
- **"lacunae in aggregate core" → histological_organisation** (seen in cryosections). TEM sarcomere disruption → ultrastructure. Mitochondrial cristae → mitochondrial_morphology. All are qualitative.
- **Tube network:** three lengths → tube_length with a new qualifier `network_element` (master segments, segments, branches). Nodes and junctions → the new term tube_network_branch_point_count. I rewrote the standing keys for tube_length and differentially_expressed_protein_count (new qualifier `regulation`) so that they require the new qualifiers.
- **"aggregates" as a synonym of preparation:intact_tissue.** The aggregates were stained or imaged live and whole.

**Flags (4, all `not a context`).** These time_point values are stage names, not times or the declared state *baseline*: "before insult", "post ischemia", "beginning of the experiments" and "after I/R bioreactor setup experiments". The reader should give a time (5 h ischemia, 16 h reperfusion are printed) or *baseline*.

**Values the record reader may have recorded wrongly (not fixed)**
- **T1 items:** the measure reads "(IPA z-score)", but the only value recorded is −log(P value), so the item's measure and its value disagree. The ST3 items carry both a z-score and a −log(p) value under one z-score measure.
- **F6 platform "96-well plates".** Matched by code to 2D culture. The HUVECs sit on a Matrigel layer, which is recorded in `substrate`, so this is fine.
- **CM001-R as cm_medium for the hiPSC-CM bioreactors.** The cells are in CM001-R without FBS during I/R. The FBS state is only in other_conditions.

## Formula agent

Library v104; instructions formulas_v3. 365 derivations (330 with a library formula, 35 no formula), no proposals, no assumption reports (no model used), no bounds.

- **Fold change direction and aggregation.** "Fold change" is named, but its formula and direction are not stated. I wrote fc = mean(I/R)/mean(CTL) of the Supplementary File 1 intensities. I set the aggregation to "of means" because the groups are unpaired and have no per-sample ratio. Code rebuilds all 81 printed Supplementary File 2 fold changes as consistent. The pooling of 2 donors × 3 SWATH runs as 6 points is the data reader's choice.
- **IPA −log(P) and z-scores (T1, ST3).** I wrote −log(P) with `negative_log10_p` and P not stated. The minus sign is lost in the text layer, and base 10 is taken from the 1.3 ↔ 0.05 threshold. The z-scores are no formula: the IPA software's own method. All are cannot check. They are written for completeness, but whether software-computed statistics belong in derived.yaml at all is a spec question.
- **Cytokine array (Fig. 5A/B).** Basal-medium subtraction is stated, but IMS-based medium "dismissed similar normalization". So for post ischemia I wrote the subtraction for the CTL group only (`ctl_isch`, 30 items); for F5B it applies to both groups. The basal medium is CM001-R *without* FBS, while the CTL medium carries FBS. The manufacturer's normalization step is unstated. Values are heat-map colours only, so there is no output.
- **SF7 normalization to BI.** It is not stated whether CTL and I/R each use their own BI. Raw counts are not given and no value is printed, so there is no output.
- **Not written.** F6 network lengths and counts are sums made by the ImageJ Angiogenesis Analyzer, with no values printed. F7_quantified is a count of identified proteins. The 20 proteins with data rows but no printed fold change are also not written.
- **F7_up / F7_down counts.** Written as no formula, since a threshold count is not a closed-form entry. They could be rebuilt from the data rows (fold change plus a per-protein t test). The record's suspected error (63/23 printed vs 51/30 in Supplementary File 2) stands.
