## Record reader

- **Acellular units push every field into the units.** S1BC, S1E, S1H and S1I measure bare nanofibers. Their cell fields are *not applicable* (cell_types *none*), so almost every field differs between units and only `temperature` is left in `default_context`. The by-reference differentiation fields therefore repeat in every cell unit. The alternative was to let acellular units inherit culture context, which would be false.
- **Cell line in most units.** Methods: "hiPSCs (253G1, 201B7 [as noted in the legend])". Only Fig. S2E–G name a line, and the Results tie the 91.16% purity to 253G1. Every other unit has `cell_line: not stated` and `purity: not stated`. I did not carry 253G1 into figures that do not name it.
- **Significance brackets read from the figures** (unsure where the image resolution limits me):
  - Fig. 3C day 10: the bracket ends at Flat, but its left end runs on as a line towards H-ANFs. I recorded L-ANFs vs Flat with a note.
  - Fig. 3F day 10: the long bracket's right end is read as RNFs.
  - Fig. 3F day 14: the bracket starts at H-ANFs and runs past Flat. I read it as H-ANFs vs Flat.
  - Fig. 2C, 3G, 3J, S2F, S4D, S5C and 6D–G were clearer. Each pair carries a note saying it was read from brackets.
- **Text P not tied to a pair.** "transplantation with CTLC also improved the fractional shortening (p < 0.001)" could mean CTLC 4 wk vs 0 wk or vs control at 4 wk. Fig. 6E marks both. I put the text P as a second `p_values` entry on CTLC vs control at 4 wk (in parallel with the EF sentence) and left the 4 wk vs 0 wk pair with the legend P only. The LVESD and LVEDD text P values match single brackets.
- **Implicit baselines.** Fig. 3G and S4D plot "% of baseline" without baseline bars. The text claims effects against baseline ("prolongation … after E4031", "isoproterenol increased the beat rate"). I added baseline groups (`treatment: none`) per substrate × day so these can be main-effect items with `stated_direction`. In 3J and S5C the baseline is a printed bar.
- **"all three samples"** (E4031 prolongation): four substrates are plotted; which three is not stated. I recorded it over all E4031 groups, with a note.
- **Ranges printed without groups.** Two ranges are recorded with `over` across the groups they plausibly span, and the choice is logged:
  - "36 ± 5 µm … to 160 ± 13 µm" (F1M) is over all three densities.
  - "thickness at 1.5–12 µm" (S1E) is over the two sheets the paper uses (L-ANFs 40 s, H-ANFs 10 min). Over all spin times, the 10 s and 15 min bars would fall outside the range.
  - The Discussion's "12 µm" sheet thickness is recorded as a second printing for H-ANFs (Methods print 11.3 ± 1.2 µm).
- **Species in vivo.** F5 measures the human graft: `species: human`. F6C, F6DG and S7F measure the rat heart: `species: rat`. The recipient rats (8-week-old male nude; MI by ligation) are `other_conditions`, not `donor_age`.
- **Fig. 3J vs S5A verapamil units.** Fig. 3J prints 0.03µM and 0.1µM, the text prints 0.03 µM, and the S5A keys print "0.03nM" and "0.1nM". This is recorded as a `suspected_error` on the verapamil treatment values.
- **Suspected errors** (others):
  - EF "37.50% ± 5.15%, n = 17" is given for CTLC rats at week 0, but the CTLC group has n = 12; 17 is the control group's size.
  - Fig. 6D–G legend says "means ± SD", but the panels are box plots.
  - Fig. 2C legend describes an FPKM/Z-score heatmap (an RNA-seq unit), while the Methods describe only a qPCR array.
- **cm−2 lost in extraction.** pdftotext/PyMuPDF render "cm−2" as "cm\x022", so seeding-density quotes are written "cm2". The context values keep "cm−2" as printed.
- **Values inside images.** These are anchored with `kind: unit` and the item says so:
  - contact angles (Fig. S1I)
  - Δt 40 ms and 34.4 ms (Fig. S3E)
  - arrhythmia N labels (Fig. 3I)
  - drug concentrations 50 nM, 0.1 µM, 0.2 µM / 1 µM and 1 µM (figure keys)
- **Fig. S5C "ANF"** is shown beside "HANF" (probably L-ANFs). I recorded it as `aligned nanofibers` without a density qualifier.
- **Platform qualifiers.** I used `fiber_density` (high-density / low-density) and `spin_time` as platform qualifiers. Both describe how the scaffold is made, not mechanical load.
- **Supplements.** This is the seeding medium as listed. FBS is removed from day 2 on (serum-free medium every 4 days), which is kept in a `note`. The schema has no way to give a set per culture phase. BMP4 is listed with the supplements because the paper adds it to the plating medium, not to the differentiation.
- **Fig. S7A** (an image table) gives the conditions used for transplantation: 7 weeks of differentiation, laminin/collagen coating, and others. These are image-only and were not turned into context; `cm_day_at_formation` stays at the Methods' "1–2 months".
- **Movies.** Movies S6 and S7 are listed as missing; items T1_spiral_rnf and TXT1_spiral_induction rest on them. Movie S4/S5 results are also printed in Table 1.
- **mmc9.pdf** is the article and the supplement combined; it is listed in `not_used`.
- **Claims with another study's number.** "2-fold higher than rat CM tissue (Haraguchi et al., 2006)" uses an other-study group in T1 and is judged *cannot judge* on comparison and support.

## Figures and data reader (F3G)

- **Fig. 3G** (main.pdf p. 5; the whole Figure 3 is one embedded raster image) plots cQT interval (% of baseline) as bars (open = 50 nM, hatched = 100 nM E4031) with SD error bars for H-ANFs, L-ANFs, RNFs and Flat on days 6 and 14. No individual points are drawn, so nothing was read; recorded as `no_points: F3G`. The baseline groups (`*_base`) are the 100% dotted line, not plotted bars.
- **Fig. S4B** (mmc1.pdf) shows representative FP traces after E4031; no values to read.
- No released data file covers this unit (sources are PDFs only).

## Figures and data reader (F3J)

- **Fig. 3J** (main.pdf p. 5, part of the one raster image of Figure 3) plots cQT interval (% of baseline) as bars (open = baseline, dotted hatch = 0.03µM, line hatch = 0.1µM verapamil) with SD error bars for HANF, L-ANF, RNF and Flat, plus significance brackets. No individual points are drawn, so nothing was read; recorded as `no_points: F3J`. Baseline bars sit at about 100% (normalised), not independent values.
- **Fig. S5A** (mmc1.pdf p. 14) shows representative FP traces only; no values to read. Its keys print "nM" where Fig. 3J prints "µM" (already flagged in the record).
- No released data file covers this unit (sources are PDFs only).

## Vocabulary agent

- **Acellular scaffolds as a platform.** "acellular nanofiber sheet/scaffold" (TXT1, F5, F6 controls) map to *electrospun fibrous scaffold*, whose scope reads "cells on an electrospun fiber mesh". The S1 material-only units also use "aligned nanofibers" with cell_types *none*. So the platform term now names the fibre format, and cell_types says whether cells are present. The scope could say so at the re-map checkpoint. I did not use *cell-free material sample* or *cell-free control*: the same wording ("aligned nanofibers") covers both cellular and cell-free groups.
- **Orientation, density, spin time.** ANF/RNF become the qualifier `orientation` (aligned/random), not synonyms. I declared `fiber_density` and `spin_time` on the scaffold term because the record carries them as platform qualifiers.
- **Flag (several measures):** "orientation of nuclei, nanofibers and cTnT-positive filaments" (F2AB_orientation) is three orientation distributions in one value. It needs one item per structure.
- **disease_model "re-entrant tachyarrhythmia"**: MONDO has no reentry class (searched tachyarrhythmia, reentr, tachycardia, arrhythmia), so it is mapped to MONDO:0007263 *cardiac rhythm disease* with `no_ontology_term`. This is also an in vitro scarred-sheet arrhythmia model, not a disease of the cells' donor. The reader may want it in other_conditions rather than disease_model.
- **BMP4 in supplements.** The seeding medium ("serum-supplemented cardiac differentiation medium") contains BMP4. BMP4 is already a supplements term, so the value now matches by code and I wrote no split request. It may belong to differentiation_factors, which is by reference here.
- **"corrected QT interval"** is the Fridericia-corrected QT of an MEA field potential, so I mapped it to *field potential duration* (correction: Fridericia), not the in vivo ECG *QT interval*. expressed_as is left to the values: F3G and F3J are % of baseline, and I did not confirm S5C.
- **Channel percentages.** "channels with T wave" and "channels with signal" are percentages of MEA channels. I mapped them to *number of electrodes recording a signal* with expressed_as *normalised* (normalised_to "all channels") and did not add a fraction term.
- **Heatmap.** "gene expression profile (Z score heatmap)" is mapped to *expression of a gene set* (normalised, Z score). The finding is a sample clustering (*clustering of samples* might fit better). The reader already flags FPKM vs the qPCR methods.
- **β-MHC** is mapped to *protein staining* (qualitative). The text says "significantly higher" but shows no quantification.
- **Possible record issue (not mine to fix):** "fractional shortening" (echocardiography, F6E) is matched by code to *contractile shortening* through an earlier synonym. In vivo LV fractional shortening may deserve its own term at the re-map checkpoint.
- **CTLC thickness** covers both in vitro histology (F1M) and one in vivo statement (F5_ctlc_thickness, 400 µm). The in vivo graft gets the new child *graft thickness* only for "graft cluster thickness".

## Formula agent

- **cQT formula: cube root, not square root.** The extracted text reads "cQT interval = QT interval/√RR interval", and the record's `definition` copies it. The PDF sets a small "3" over the radical (its bbox sits on the √ of "interval/√RR"), so the printed formula is Fridericia's cube root, matching the name. I wrote `cQT = QT/RR**(1/3)` mapped to `fridericia_rate_correction`, with Bazett as a labelled alternative. The record reader may want to correct the `definition` text on the cQT items.
- **"% of baseline" is only in the figure images.** Figs. 3G, 3J, S4D and S5C say so only on their y axes ("cQT interval (% of Baseline)", "Beat rate (% of Baseline)"), which are raster text. The gate needs a quote it can find, so each % of baseline derivation is anchored on its legend, and a note names the axis label.
- **Fig. 3I N labels** (N=7/10/13/11) are inside the image. They are recorded as `printed` inputs anchored on the legend, with `where` naming the in-image label. Without this, "N=7" alone would be found by chance elsewhere in the text.
- **Fractional shortening** has no formula in the paper. I treated the name as a named operation, FS = (LVEDD − LVESD)/LVEDD (`relative_decrease`). If named echo indices do not count as stated, this should be `formula: not stated`.
- **EF × 100.** The paper prints "EF (%) = (LVEDD3 − LVESD3)/LVEDD3 × 100 (%)". I wrote it as the fraction, following the percent convention. Written literally, the × 100 would make the symbolic check report a factor of 100 against `ejection_fraction_cube`.
- **EF at week 0, and n.** No evidence item covers LVESD at week 0 (Fig. 6F has only the ctlc_4 vs ctrl_4 bracket), so LVESD is `not_stated` for those groups. Code's same-n check flags `F6D_ef_c4_c0.ef_ctlc_0`: n 17 against LVEDD's 12. This is the reader's suspected n = 17 error.
- **Channel percentages: which denominator?** "Percentage of channels that recorded a T wave" could be over all MEA electrodes or over the channels recording a signal (Fig. S3F). Both are given as labelled alternatives.
- **Heatmap Z score.** I proposed a derived `z_score` entry, (x − m)/sd from `difference_from_reference` and `ratio_def`. The legend's FPKM vs qPCR conflict is the reader's suspected error, and I left it as is.
- **Not derived:** FP amplitude, activation delay Δt (S3E), contact angles, thicknesses and coupling times are measured directly. Beat rate (S3G) and viability (S2CD) are derived, but the paper does not say how, so both are `no_formula` (on the completeness list).
- **One derivation per evidence item.** The comparison items (one per significance bracket) repeat their panel's derivation, which gives 105 derivations. Almost all are *cannot check*: every figure is bars or boxes without points, and nothing was read.
