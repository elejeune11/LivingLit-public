## Record reader

- **Two cell lines in one coculture.** hiPSC-CM come from DF19-9-11T.H and hiPSC-EC from K2-iPSCs. No single sentence names both, so no context anchor's quote can hold "DF19-9-11T.H + K2-iPSCs". I wrote the coculture's `cell_line` as a ContextObj with its own anchor (the K2 sentence) and a note naming both Methods sections.
- **CM-differentiation fields in a CM + EC coculture.** The fields `differentiation_factors`, `hipsc_medium`, `hipsc_coating`, Wnt days, `insulin_day`, `confluency`, `purification`, `purity_method` and `purity` describe one differentiation. For coculture groups I filled them with the CM protocol: by reference to Correia et al. 2018, plus mTeSR1, Matrigel and 90% confluence. The EC differentiation (BMP-4, FGF-β, VEGF 165, Tβ4, CD31 bead sorting, EGM2 + SB431542) is written only in the EC-only units (S1b, S4c). The schema has no slot for the differentiation of an added cell type. These fields differ between CM and EC units, so each unit carries them, not `default_context`.
- **Proteomics compares CD31neg cells from the coculture with whole monocultures.** I wrote this as an `other_conditions` on the coculture group ("CD31neg cells resulting from separation of the coculture"), not as `purification`. Putting it in `purification` would break the by-reference CM purification set. Code therefore does not see the sorting step as a group difference.
- **Bars without a significance mark** (MYH7/MYH6, GJA1, COL4A1/2, MMP2, TIMP1, NPPA, PAI2, HDGF, AGRIN, MYDGF, monoculture pairs in Fig. 1d and Supplementary Fig. 2). I recorded each as a pair with `p: not stated` and a note. Where the text says "not statistically significant" or "did not change significantly", that wording is under `p_values`.
- **Supplementary Fig. 2.** The legend's panel letters do not match the panels: it says "(B-H)", and the A–E order differs from the panel titles. I took the measures from the EMF panel titles. I assigned the significance marks to pairs by their x position relative to the −/+ labels, assuming the same coculture-then-monoculture order as Fig. 1d–e. The text's "shortening" of amplitude, upstroke and decay velocities is recorded as `stated_direction: down`.
- **Fig. 1b beating rate** is recorded as a pair (text: "similar"), but no test result is printed. Student's t test is the paper-wide test from Methods 2.5.
- **IPA tables (ST1–ST4).** Each row is one item, `compares: [co, mono]`, with the −log(p) and z-score as `between` values. ST4 rows rank how strongly pathways are represented and give no direction; I modelled them the same way for lack of a better form.
- **Fig. 1g–h** (sarcomere length, angle dispersion): no preparation, day or method is stated. TEM is likely but not stated, so these are left *not stated*.
- **Supplementary Fig. 4c** group labels "D0" and "D12" appear only inside the EMF figure. The D0 group's `day_of_measurement` is *not stated*. D12 is anchored as day 12.
- **Supplementary Methods** say z < 2 means inhibition; this probably should read z < −2. There is no item for it to attach to, so it is logged here only.
- **Representative images and traces** (Figs. 1a, 1c, 1f, 3b; Supplementary Figs. 1c, 3, 4b, 4d) are recorded as group measurements without values, so that claims can rest on them.
- **Judgements:** wherever n counts sarcomeres (> 264), fields (> 12) or 2 culture replicates, I marked `replication` as *overstated*. C22 (collagen IV higher "although not statistically significant") is *overstated* on support. C24 and C38 compare with human myocardium, which this paper never measured, so their `comparison` is *does not follow*.

## Figures and data reader (F1ce)
- Fig. 1c–e (page 3, raster image): 1c is one representative ΔF/F0 trace per condition; 1d (cycle length) and 1e (time to 80% decay) are bar charts (mean + upper error bar) for co/mono × −/+ norepinephrine, with no individual points. Recorded as `no_points: F1ce`; no script, no readings.
- No released data file; the supplementary .docx tables (IPA pathways, functions, metabolic pathways) hold no values for these groups.
- Printed n is "n > 3 independent experiments", so a bar read would give no countable n in any case.

## Figures and data reader (S2)
- Supplementary Fig. 2 (supplement .docx, `word/media/image2.emf`, vector EMF with EMF+ records): five panels (amplitude, rise time, Vmax upstroke, time to 50% decay, Vmax decay), each with 4 bars (co/mono × −/+ norepinephrine; 10 rectangles + 10 polygons in all), SEM error bars and significance marks. The EMF and its EMF+ records hold no ellipses or small marker objects, so the figure plots no individual points. I recorded it as `no_points: S2`, with no script and no readings. I inspected the figure's object list in memory; no render was written.
- No released data file. The supplement's tables (IPA pathways, functions, metabolic pathways) hold no values for these groups. Printed n is "n>3 independent measurements", so no countable n would come from a bar read.
- FigureSource reads only PDFs. An EMF panel with points would need conversion (no LibreOffice or Inkscape on this machine) or a bespoke parser in `figures/_util.py`.

## Figures and data reader (F1gh)
- Fig. 1g (sarcomere length) and 1h (angle dispersion) are box plots (min-to-max whiskers) in the raster Fig. 1 image on page 3; no individual points are plotted, so no script was written (`no_points: F1gh`). Box medians/quartiles were not read: no check uses them for these items.
- No table in the main text or the supplementary .docx (4 tables) gives sarcomere length or angle dispersion; the paper has no released data file.
- `figures-needed` listed F1gh as point-readable; it is not.

## Figures and data reader (F2)
- Fig. 2a–c (page 4, raster image): 2a normalized protein expression ratios (MYH7/MYH6, MYL2/MYL7, TNNI3/TNNI1), 2b GJA1 and ZO1, 2c MYH9 and MYL6 (relative intensity, log axes). All are bar charts (mean + upper SEM error bar) for coculture and monoculture, with no individual points. Recorded as `no_points: F2`; no script, no readings.
- No released data file. The supplementary .docx tables (IPA pathways, functions, metabolic pathways) hold no values for these groups.
- Printed n is "n = 2 independent experiments"; bars give no countable n.
- By eye, in 2a MYH7/MYH6 is near 2.4 (no mark), MYL2/MYL7 near 5.1 (**) and TNNI3/TNNI1 near 5.2 (**). This agrees with the record reader's suspected swap of the text's 2.4 and 5.1 between troponin I and myosin heavy chain. It is a visual check only, not a result.
- `figures-needed` listed F2 as point-readable; it is not.

## Figures and data reader (F3acde)
- Fig. 3a, c–e (page 5, raster image; 26 proteins × coculture/monoculture): bar charts on log axes, mean with upper SEM error bar, no individual points (n = 2 independent experiments). Recorded as `no_points: F3acde`; no script, no readings.
- No released data file. The supplement's 4 tables are IPA pathway/function enrichments and hold no per-protein intensities.
- `figures-needed` listed F3acde as point-readable; it is not.

## Figures and data reader (S1a)
- Supplementary Fig. 1A (embedded PNG in the supplement .docx): red bars, mean with upper SEM error bar for SIRPA, VCAM and cTnT; no individual points (legend: mean±SEM, n=3 separate experiments). Recorded as `no_points: S1a`; no script, no readings.
- CD31 has an x-axis label but no visible bar or error bar (presumably ~0 %); not read by eye.
- No released data file; no supplement table gives these percentages. `figures-needed` listed S1a as point-readable; it is not.

## Vocabulary agent

- **maximal upstroke velocity**: code matches it to `measure:upstroke_velocity` (action potential) through an existing synonym, but here it is the upstroke of the calcium transient (Fluo-4, Suppl. Fig. 2). I stored a mapping to `measure:calcium_transient_rise_rate` (statistic: maximal), which replaces the match. The synonym on the action-potential term will mis-match other calcium papers; a re-map should look at it.
- **IPA tables ST1–ST3 (82 values)** flagged *several measures*: each item holds an activation z-score and an over-representation −log(p). The reader should split each into two items (activation z-score; enrichment p-value), with the pathway or function as a qualifier. ST4 items (−log(p) only) map to `measure:enrichment_p_value`, with the pathway as `annotation`.
- **supplements "without supplements"** flagged *not a context*: the paper uses the 1:1 CM-/EC-medium mixture "without supplements" but does not say which were left out (EC-medium is EGM2 + SB431542 + VEGF; CM-medium is by reference). The reader should write `none` or name what was omitted.
- **K2-iPSCs** is not in Cellosaurus under that name. The Haase 2009 cord blood lines are listed as hCBiPSC/MHHi009-A, none named K2. I added the own term `cell_line:k2_ipsc` and did not guess that it is hCBiPSC2.
- **VEGF 165** is not in ChEBI (no VEGF protein entry), so I added the own term `differentiation_factors:vegf165`. Thymosin β4 is adopted as CHEBI:80288 for differentiation_factors. BMP-4 already matches CHEBI:758024 after normalization.
- **four-well µ-slides**: the substrate material is not stated (Ibidi µ-slide bottoms may be polymer or glass). I added `substrate:chamber_slide_material_not_stated` with the qualifiers format and brand.
- **preparation "monolayers"** is mapped to live cells without a synonym, because the paper also uses "Monolayers" for the cultures later detached for proteomics.
- **Protein expression items (Figs. 2, 3)** map to `measure:protein_level` (ratios to `protein_level_ratio`), with the protein as printed (SPRC and FETUA kept as printed). `expressed_as` and `normalised_to` are left to the values (unit "fold"), because the legends say only "normalized"/"relative intensity".
- **S4e_ecm** combines the count of ECM proteins identified (93) with the up and down percentages. I mapped it to the differentially expressed protein count with the new qualifier `protein_class` (extracellular matrix). The reader may want the 93 as its own item, as was done in S4a.
- **"proteins quantified"** is mapped to `identified_protein_count` (all quantified proteins). The record has 2,266 vs 2269 (already labelled as a suspected error).

## Formula agent

- Percentages of differentially expressed proteins (S4a_de: 20/12/8 %) are judged against 2266 proteins (text and Supp. Fig. 4a legend); the Supplementary Methods print 2269. Both give the same rounded percentages, so the 2269 denominator is kept only as a labelled alternative.
- S4e_ecm percentages (20 %, 4 %) use the counts 19 and 4 printed only in the Supp. Fig. 4e legend; the text prints only the percentages and the total of 93.
- Fold changes in Fig. 2a/2b (2.4, 5.1, five, two, 3.5) are ratios of coculture to monoculture means, but the bars have no points and no readings were recorded, so their inputs are marked not stated (they are plotted, not printed); the schema has no "plotted, not read" input. Whether the fold is a ratio of means or a mean of per-replicate ratios is not stated. The record already flags 2.4 and 5.1 as possibly swapped between TNNI3/TNNI1 and MYH7/MYH6; code cannot check this without readings.
- Not written: the fold-change thresholds (1.5, 0.67; log2(FC) > 0.58) defining differentially expressed proteins are classification cut-offs, not derived values (0.67 ≈ 1/1.5 and 2^0.58 ≈ 1.49 are consistent). IPA z-scores and -log(p) values (ST1–ST4) come from software by reference with no printed inputs. Calcium ΔF/F0 normalisation and angle dispersion (SD of sarcomere angles) have no printed values.
