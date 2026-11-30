## Record reader

- **Scope of a methods paper.** This is a Raman imaging methods paper. Only Fig. 2 involves cardiomyocytes. I recorded every unit with measurements (F2, F3, S1, F4, S2) as the brief says. For the THP-1 and hMSC units I set the hiPSC-specific fields (cell_line, hipsc_medium, wnt days, purification, cm_medium…) to `not applicable`. The base media of those cells (RPMI 1640, αMEM) went to `other_conditions`, because `cm_medium` is scoped to cardiomyocytes. `supplements` (FBS, L-glutamine, A/A) I treated as generic.
- **Fig. 1 left out.** Fig. 1 is a schematic with illustrative bars for "Cell A" and "Cell B", not data. Supplementary Fig. 3 (pre-processing steps on one spectrum) and the VCA endmember spectra (Figs 3b and 4b) are model or processing outputs. None of these became units or items.
- **Comparisons stated without a test.** F2 items (glycogen in hiPSC and hiPSC-CM vs adult rat CM; protein alignment; F4 cell shape) are stated in the text with no numbers and no test. I wrote them as `compares` pairs with `stated_direction` and stats `not stated`, because the schema has no "observed, not tested" form. F3 cytoplasm and nucleus ("similar amounts") are the same: `stated_direction: none`, no P.
- **Adult rat CMs as `native tissue`.** They are freshly isolated adult rat ventricular myocytes, plated and fixed within 24 h. Primary isolated cells are not quite "tissue", but they are the native benchmark, so I used that kind. Their context holds only what the Methods state about them.
- **THP-1 `differentiation_factors: none`.** The paper says macrophages were made by adding PMA to the THP-1 medium. It never says in so many words that the THP-1 group got no PMA, so I chose `none` because the group is defined as undifferentiated. I put PMA in `differentiation_factors` rather than `treatment`, because it is the molecule that drives the differentiation.
- **Substrate in F3/S1.** "Glass or MgF2 slides were used as substrates", then THP-1 specifically on MgF2 with Cell-Tak. Which slide the macrophages sat on is not clear, so the macrophage value is the alternative "Glass or MgF2 slides" (the vocabulary may flag it).
- **Species of THP-1 and hMSCs: `not stated`.** No sentence says "human" for them. "hMSC" is never expanded, and the anchor rule needs the word in a quote.
- **Two set values anchored across sentences.** `differentiation_factors: CHIR99021 + IWP4` and `dissociation_reagent: EDTA + TrypLE Express` each span two Methods sentences. Both extractors drop the "×" in "1 × B27" between them, so no single quote holds both. I used a ContextObj `anchor` with a `note` naming the second sentence. The CHIR99021 and IWP4 qualifier anchors are in `context_anchors`.
- **Extraction garbles quotes.** In both extractors "=" comes out as "¼", "<" as "o", ">" as "4", "∼" as "B" and φ as "j". Quotes therefore stop before "P <" or "n =" and avoid "Mφ". The ∼3 µm height value is anchored to the rest of its sentence, which leaves out the number.
- **S2 s/n values** are printed only inside the image, so the anchor is `kind: unit`. Each z layer is an `x` on one group (one representative MSC), not a group, because no test runs along z.
- **F4 one P for four items.** The text gives one "P > 0.05" for all components; I wrote it on each of the four items with the same anchor.
- **F3 P printed twice** (text and legend, both P < 0.001). I put the legend's P in `p_values`.
- **Suspected errors:** (1) the Fig. 2 legend gives the glycogen band as 485 cm−1, while the panel and the spectrum say 938 cm−1. (2) In the Fig. 3c PLPs panel the top y-axis tick reads 1.0, above a 0.05 tick (probably 0.1); I saw this on the page render. The y-axis label "Rel. abundance (%)" runs 0–1 throughout, which I noted but did not flag.
- **Day of measurement for hiPSC-CMs: `not stated`.** The day can only be computed from protocol durations; no sentence states it. `insulin_day` is `not stated` for the same reason.
- **Missing files.** The Supplementary Movie (cited for MSC morphology) and the raw data on Zenodo are not in the folder.

## Figures and data reader

- **S1 (Supplementary Fig. 1c), not read.** Page 1 of ncomms14843-s1.pdf is two raster images. Panel c has three small bar charts (cytoplasm, nucleus, lipids) for THP-1 and Mφ: mean bars with one-SD error bars, and no per-cell markers. I wrote `no_points: S1` in `figures.yaml` and no script. Panels a (abundance maps) and b (endmember spectra) hold no group values.
- **No released data.** The record lists no data or table files; the Zenodo raw data is missing, so no `data.yaml` rows.
- **n not printed for S1.** The legend gives no n. The record's C02 note ("the same 8 cells") is not something I could check on this page.
- **Axis label.** The S1c y-axes say "Rel. Abundance (%)" but run 0–1, the same pattern the record reader noted for Fig. 3c.

## Vocabulary agent

- **THP-1 has a Cellosaurus id but the record says no cell line.** The F3 cells are THP-1 (CVCL_0006), yet `units.F3.context.cell_line` is *not applicable*. I think the record reader got this wrong. I left the record alone and mapped `cell_types` monocytes to CL:0000576 and macrophages to CL:0000235.
- **Flag, alternatives: 'Glass or MgF2 slides'** (macrophage substrate). The paper names both substrates and never says which one each measurement used.
- **Flag, several measures: F2_volumes.** One item covers the intensity distributions of four Raman bands (cytoplasm, nucleus, lipids, glycogen).
- **'colonies'** is mapped to `platform:stem_cell_colony`. I added the synonym "hiPSC colonies", not "colonies" alone, because a bare synonym would also cover micropatterned colonies, which makes it broader than its term.
- **'MSC FBS'** is a screened lot of FBS. I added it as a synonym of FBS (Q2: the same thing), which drops the "MSC-qualified" detail.
- **Carnitine** is adopted as CHEBI:17126 (unspecified carnitine), not (R)-carnitine, because the paper does not give the stereoisomer.
- **PMA** is CHEBI:37537 (phorbol 13-acetate 12-myristate), the same compound under ChEBI's naming.
- **'PEG-MMP + RGD'** is mapped to the set {MMP-degradable PEG (new), RGD-modified PEG}. It is one gel with two modifications, not two gels.
- **New measures.** I added `raman_spectrum_bands` (categorical, qualifier band), `intracellular_protein_alignment` (categorical, qualifier band) and `raman_component_volume_fraction` (qualifier component). The spec does not say whether a Raman protein-band alignment counts as qualitative cell alignment or sarcomere organisation. I judged it to be neither.
- **Value key requires `method`** for `raman_component_volume_fraction`. The voxel share depends on the isosurface threshold, so values from different methods should not be compared. This goes beyond "keys start loose".
- **Possible passage mismatch.** The record quotes "passage 4 cells at confluence". The pdftotext output I saw read "after reaching passage 5, following trypsinization of". The reader may want to check this.

## Formula agent

- **Percentage written as a fraction.** The Methods call the abundance "the percentage to the total number of voxels". I wrote `ra = n_iso/n_tot` (ratio_def), following the spec's rule that "%" is a fraction ×100. A literal `100*n_iso/n_tot` would be inconsistent with ratio_def symbolically. The axes say "Rel. abundance (%)" yet run 0–1, so the plotted values look like fractions despite the % label. I record this as an observation for code, not a verdict.
- **Denominator unclear.** "the total number of voxels for that component" could mean all voxels of the imaged volume (each component's abundance map has the same size) or something component-specific. I marked both counts `not_stated`, per sample.
- **Aggregation `not stated`.** Bars are "mean abundance values" with SD over n cells. That suggests the mean of per-cell fractions, but the paper does not say so.
- **Nothing to rebuild.** No values are printed, no data are released (Zenodo is missing), and no readings exist (Fig. 3c/4c were not read; S1 has no points). Every chain is *cannot check*. A `fraction_bounds` bound needs a value path, and the record holds none for these items.
- **S/N (S2_sn).** "S/N ratio was calculated using the 1449cm-1 CH2 band" names a ratio. I mapped it to ratio_def with signal and noise `not_stated`; how the noise was measured is not given. One derivation covers all ten layer values (one group, x = layer). I gave it no single `output`, because ten printed values share one formula.
- **Normality pre-check.** The Methods say "Data were checked with two sample variance tests to be normally distributed". A variance test checks equal variances, not normality. That bears on the t-tests' assumptions (t_distribution: normality; pooled t: equal variances), but no derivation uses a model, so the derived.yaml `assumptions` block has no place for it.
- **No proposals.** Every step maps to ratio_def.
