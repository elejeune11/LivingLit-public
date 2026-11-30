## Record reader

- **Drug groups: baseline and drug-treated groups differ in time as well as treatment.** The MEA design measures the same wells at baseline, then 5 min after each drug, with no vehicle control. I wrote `time_point` for every MEA group (`baseline` / `5 min after the addition of drugs`). Code will likely flag treatment and time point as *aliased*, so drug-against-baseline pairs may drop out of direction comparisons. That reflects the design, but it is a strong consequence. The DMSO vehicle is a unit `other_conditions`, not a treatment member, so the treatment set does not gain a second differing member.
- **2D and 3D differ in many fields** (platform, substrate, coating, seeding density, dissociation reagent). For the 2D MEA groups, coating, density and dissociation are `by_reference` to Kumar 2019 ("as described previously"). Every 2D-against-3D pair is therefore a confound. I wrote what the paper states and did not reduce it to a single "2D vs 3D" field.
- **Acellular units** (F1, TXT1, TXT2, F2ab, F2ce, F3ac): cell fields are `not applicable`. Because they differ from the cell units, nearly every field sits in unit contexts; `default_context` holds only `measurement_calcium_mM: not stated`.
- **Degradation days** (Fig. 3C): `day_of_measurement` is "beginning of the experiment" / "7 days" / "14 days". The text never says "day 0", and the axis labels are image text.
- **Fig. 2E elongation:** the text states "no significant difference" between PCL and coaxial, and that gelatin had the highest elongation. The figure shows one curve per material with no values or test. I wrote the PCL-vs-coaxial pair with p "no significant difference" (which the P parser does not read as n.s.) and the gelatin pairs with `stated_direction: up`.
- **Beat period (ISO):** the text prints means ± SD but no P per pair, only "significant". I used the Methods' threshold "P < 0.05 (Methods)" and n from the Methods ("n = 3"). The Fig. 6F/I and 7C/F legends print n = 8 from three cultures; I flagged that as a suspected n error on the FPDc and spike-amplitude items.
- **Beat-rate items from heat maps** (Figs. 6A–C, 7A,B): the text gives a direction without a dose. I wrote one pair per culture at the dose the representative panel (6B, 6C, 7B) shows, and noted it.
- **E4031 3D 50 nM against baseline:** "a significant increase … in 3D only after 100 nM" implies non-significance at 50 nM. No P or mark is printed, so I wrote no item (noted in claim C24b).
- **Fig. 7G arrhythmia:** the "n = 4/8/6/6" figure labels are counts of arrhythmic samples, not n. I recorded them as count values (`_fig`) beside the text counts. Denominators are 24 (2D) and 10 (3D). The text's 60% (6/10) has no dose, so it is written `over` both 3D doses.
- **PIV P values:** the text prints p < 0.0004 and the Fig. 5F label prints "* p < 0.05 vs Baseline". Both are recorded (`p_values`, anchored to the unit because the label is image text). The figure says "vs Baseline" but the text describes separate control cultures. I used separate control/ISO groups.
- **Suspected errors:** ISO beat frequency 1.497 Hz does not match the Fig. 5F peak (~0.6 BPS). LDH n (legend 3, Methods 4). MEA n (legend 8, Methods 3). Fluo-3 (Methods) vs Fluo-4 (Fig. 5A). 2D calcium platform: coverslips (Methods) vs tissue culture plates (Results). Fig. 7G legend gives mean ± SD for single percentages. Text cites Fig. 6I for beat period, but 6I plots FPDc. The Fig. 2C legend describes arrows that are in Fig. 2B.
- **Fig. 3F "fold change … as compared control"**: the control is unnamed; `normalised_to` is left out.
- **Qualitative image findings** (alignment, marker expression, synchrony, morphology) are measurement items without values. The schema has no field for "representative image only", so this is said in claim notes (replication: cannot judge).
- **Claims judged on dimensions with no test** (variability, arrhythmia, "four-times greater response"): I set support to *cannot judge* where no test exists, and to *does not follow* where nothing in the paper supports the assertion.

## Figures and data reader (F3ac)
- Fig. 3C (% scaffold weight at days 0, 7 and 14; page 8, raster image) plots bars with upper error bars only, with no individual points. Recorded as `no_points: F3ac` in figures.yaml, with no script and no readings.
- No table or released data file gives these values (the source lists only the PDF), so there are no data.yaml rows.
- The printed n of 4 per time point (Methods) cannot be checked against the figure, which shows no points.
- Fig. 3A–B are SEM images (F3AB_morphology) and hold no numbers.

## Figures and data reader (F3f)
- Fig. 3F (LDH release, 2D vs 3D; page 8, raster image) plots two bars with upper error bars only, with no individual points. Recorded as `no_points: F3f` in figures.yaml, with no script and no readings.
- No table or released data file gives these values (the source lists only the PDF), so there are no data.yaml rows.
- The y axis is labelled only "LDH release" (0 to 0.12), not a fold change, although the legend calls the values a fold change compared with an unnamed control.
- The conflict between the printed n (legend n = 3, Methods quadruplicate) cannot be settled from the figure, because it shows no points.

## Figures and data reader (F6ISO)
- Fig. 6F (FPDc fold change; 2D and 3D at Baseline, 10 nM and 100 nM ISO; page 12) plots bars with upper SD error bars only, with no individual points. I recorded it as `no_points: F6ISO` in figures.yaml, with no script and no readings.
- No table or released data file gives these values (the source lists only the PDF), so there are no data.yaml rows.
- Fig. 6A shows beat-rate heat maps of one representative well per condition, with a colour bar (top label 90 only). It gives no group values for the beat-rate items. Fig. 6B, D and E are representative traces.
- The printed n (legend n = 8 from three cultures, Methods n = 3) cannot be checked against the figure, because it shows no points.
- The baseline bars are 1 by construction (fold change to each culture's own baseline).

## Figures and data reader (F6VER)
- Fig. 6I (FPDc fold change; 2D and 3D at Baseline, 0.1 µM and 0.3 µM VER; page 12) plots bars with upper SD error bars only, with no individual points. Recorded as `no_points: F6VER` in figures.yaml, with no script and no readings.
- No table or released data file gives these values (the source lists only the PDF), so there are no data.yaml rows.
- The unit's beat-period items (F6I_beat_period_*) have no plotted values anywhere: Fig. 6G,H are single representative traces and 6I plots FPDc, not beat period (the record already flags the panel citation). The beat-rate items rest on Fig. 6A heat maps of one representative well per condition (colour bar labelled 90 only), which give no group values.
- The printed n (legend n = 8 from three cultures, Methods n = 3) cannot be checked against the figure, because it shows no points.

## Figures and data reader (F7)
- Fig. 7 (E4031; page 13, one raster image) holds no individual points. 7C (FPDc fold change) and 7F (spike amplitude, unlabelled y axis 0 to 1.2) plot bars with upper SD error bars only. 7G plots arrhythmia-rate bars (%) with no error bars. Recorded as `no_points: F7` in figures.yaml, with no script and no readings.
- The beat-period items (F7DE_*) rest on 7D,E, which are single representative traces (one per condition, FPD arrows) and give no group values. The beat-rate items rest on 7A heat maps of one representative well per condition (colour bar 0 to 90).
- No table or released data file gives these values (the source lists only the PDF), so there are no data.yaml rows.
- The printed n (legend n = 8 from three cultures, Methods n = 3) cannot be checked, because no points are plotted. The 7G bar heights (about 17, 33, 60, 60 %) agree by eye with the text's 4/24, 8/24 and 6/10, but by-eye values are not results.
- The 7F y axis has no label or unit; the legend calls it "change in spike amplitude" (it looks like a fold change to baseline).

## Vocabulary agent

- **Cell line.** The paper names only the supplier (CDI) and "Cat# R 1007", not the product (iCell, iCell2, MyCell) or a donor line. Cellosaurus has no entry for "Cellular Dynamics", "R1007" or "iCell Cardiomyocytes". To avoid inferring the product from the catalogue number, I added the own term `cell_line:fcdi_cardiomyocytes_product_not_named` (synonym "CDI hiPSC-CMs"). It will not match iCell cardiomyocytes (CDI) even if it is the same product; the re-map checkpoint may want to refine it.
- **Medium.** "CDI hiPSC-CMs maintenance medium" was added as a synonym of iCell Cardiomyocytes Maintenance Medium (an earlier paper's "CDI Maintenance Medium" sits on that term). CDI sells one maintenance medium for its cardiomyocyte products, so this is not tied to the cell-product question above.
- **Flags.** day_of_measurement "beginning of the experiment" (*placeholder*: words in a quantity field; write the day, e.g. day 0, if stated, or time_point baseline). Measure "cell distribution and attachment" (*several measures*). Measure "GATA4 and Nkx2.5 expression" (*several measures*: one item per protein, since protein_staining keys on `measure.protein`). By contrast, "sarcomere organization (α-SA, TnT)" is one measure seen with two markers, so it is mapped with qualifier marker.
- **Preparation "following hydration"** (TXT2, confocal fibre diameter) is mapped to hydrated porous scaffold specimen. That term's parent is the mechanical test specimen, and no generic "hydrated material imaged wet" term exists. This is the nearest fit, not an exact one.
- **LDH release** is mapped to released protein level (protein LDH, fold vs control) and not to enzyme activity, although the TOX7 kit reads LDH activity. The paper frames it as LDH released, a damage marker.
- **Beat amplitude (displacement)** is mapped to the parent image-based contraction amplitude, because the PIV displacement units are not printed.
- **New measures:** FTIR absorption spectrum (categorical) with the child FTIR band position (wavenumber), and depth of cell infiltration into a scaffold (length), each with a loose standing key. "FTIR peak wavenumber" carries no band qualifier because the band differs between items.
- **Possible reader issue (not fixed).** Unit F5a group g2D has platform "glass coverslips" (Methods, calcium cycling), but the Results say the 2D calcium imaging was on "tissue culture plates (2D)". Methods and Results disagree.

## Formula agent

- **Only Fig. 7G can be rebuilt.** 4/24, 8/24 and 6/10 give 16.67 %, 33 % and 60 %, matching the printed values (code: consistent; fraction_bounds consistent). Every other derived quantity (FPDc, fold changes, UTS, Young's modulus, LDH, % weight) has no printed or released inputs, so code says *cannot check*. They are still written, for completeness and so the library match is on record.
- **FPDc chains: two steps per item.** Each FPDc item gets Fridericia's correction (named, not written: "the Fredericia's correction was applied to the FPD") followed by a fold change to the same well's baseline. Fig. 6's legend says only "change in FPDc". The fold change rests on the Fig. 6F/I y-axis label "FPDc (Fold-change)", which is figure text and cannot be anchored. The 3D-vs-2D FPDc items compare two fold changes, each against its own baseline.
- **Spike amplitude (Fig. 7F):** the legend says "change in spike amplitude", and the record calls it a fold change. I wrote `no_formula` with fold and relative-change alternatives, because the paper names neither.
- **% scaffold weight (Fig. 3C):** the Methods say "weight loss", while the axis (figure text) says "% scaffold weight". No formula and no reference weight are stated, so I wrote `no_formula` with two alternatives (W/W0 and (W0 − W)/W0).
- **UTS mapped to stress_rect_section.** "Stress" is named but the equation is not written. I took the cross-section as the 3 mm gauge width × caliper thickness. Per-sample thicknesses are not printed. TXT1 (patch mean thickness 115 µm) is given only as a labelled alternative, because it may not be the tested samples' thickness.
- **Young's modulus mapped to linear_elastic_stress_strain** (regression slope). I reported "first linear region" as evidence for linearity, which code rates *reported*. Small strain is *not stated*. No strain range is printed.
- **LDH:** the background subtraction maps to difference_from_reference. The fold-change denominator ("control") is unnamed. The Fig. 3F axis reads "LDH release", not a fold change.
- **Units "samples"** on the Fig. 7G count inputs are not in code's unit table ("used as printed"). This is harmless, but a dimensionless/count unit alias would remove the note.
- **Not written:** beat rate (bpm) against beat period (no stated relation, no values); PIV beat frequency (a Fourier peak, not a formula over other items).
