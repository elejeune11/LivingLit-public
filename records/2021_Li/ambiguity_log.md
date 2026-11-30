## Record reader

- **Pre-culture substrate after replating (F4ab, F4cl, F5, S4b, S5).** All groups sit on the flat plate when measured; they differ only in the substrate they were grown on before. No field holds a past culture condition. I wrote `substrate: flat non-scaffold substrate` with a qualifier `pre_culture: <substrate>` per group so that code sees one differing field. A field for prior culture history (or a `pre_culture` convention) would be cleaner.
- **Flat vs fibre is confounded by design.** The flat plate is "0.1% gelatin pre-coated"; whether the gelatin also applies to the nanofibre substrates is grammatically unclear ("seeded on 0.1% gelatin pre-coated flat bottom 96-well plate/random nanofiber substrate/aligned nanofiber substrate"). I wrote `replating_coating: gelatin` for flat and `not stated` for random/align instead of assuming it carries over. Fibre material (polycaprolactone, ~700 nm) is a substrate qualifier on the fibre groups only; the flat plate's material is not stated.
- **Cell line where unnamed.** Methods name 201B7 only. 253G1 appears only in the supplementary replications. I assigned 201B7 to every main-text unit, including RNA-seq (F6, S6), where no line is named. I applied the Methods culture conditions (M199 + 10% FBS, trypsin-EDTA, densities, day 30) to the 253G1 units as well, but not the hiPSC medium, which is stated only for 201B7, or the purity, which is stated only for the cells in S1.
- **M199 for the 24-well qPCR cultures.** The M199 sentence follows the 96-well sentence; I read "The cultures" as covering all pattern cultures, including the 24-well ones used for qPCR.
- **Replating phase conditions.** Medium, coating, density and dissociation reagent for the 7 days after replating are not stated, so I wrote `not stated` (rather than carrying over M199).
- **day_of_measurement wordings.** These are "post-seeding day 7", "one more week" (after replating) and "2 weeks post separation". None is a day of differentiation; I did not compute one (e.g. day 37).
- **cm_day_at_formation.** Methods say day 30 and Results say "day 28 − 30". I recorded "day 30" with a suspected_error.
- **differentiation_factors.** Only a commercial "cardiomyocyte differentiation kit (A2921201; Gibco)" is named, with no molecules. I wrote the kit as the value; the vocabulary agent may flag it.
- **Asterisk pairs read from bracket drawings.** Fig. 3A (MYH7, MYH7/MYH6, GJA1), Fig. 5 (MYL7, MYH7) and Supplementary Figure 4 have nested brackets. Their endpoints are hard to see at page resolution. I took outer brackets as align vs flat. Inner brackets I took as align vs random, except two cases read as random vs flat: Fig. 3A GJA1, matching the text "highly expressed in the fiber matrix pattern groups", and Supplementary Figure 4B MLC2. Fig. 1C's legend lists ** and ***, but the panel shows only ** marks.
- **"Did not vary significantly" without a printed P.** I wrote `p: not significant`, with a stated_direction `none` where no values are printed. The F2kl parallel-vs-perpendicular pairs have printed means but no P and no named test.
- **Fig. 6C pathway FDRs** are image text. I read them by eye from the page (30 values, anchored to the unit) and wrote them as `p: FDR <value>`. They are q-values, not P, and could be misread at page resolution.
- **Fig. 6B stars** (*FDR < 0.05 on TNNI3, TNNT2, MYH7, MYL7) do not name a pair, so I wrote them as omnibus. The text's "higher in align than flat" genes are pair items with stated_direction only.
- **Left out:** Fig. 6A PCA (variance percentages) as an analysis output. Also left out: the text's approximate "almost 90% and 70%" and "< 25%" for rod shape. "almost" is not in the approximate-word list, so they would be judged as exact against 86.99/72.76. Also left out: "values were both < 0.5" (a bound), and the KRT pathway statement, for which no data is shown.
- **Suspected errors written:**
  - F2kl n = 3 does not fit the means and SDs, which are granular to n = 4.
  - The text claims GJA1 align > random (S4A) and MYL2 align > random (S4B), but those pairs are not marked in the figures.
  - Results name DESeq2 but Methods name edgeR.
  - The day 30 vs 28–30 conflict.
- **Cross-reference:** Supplementary Figures 3A–D are cited for 253G1 calcium transients but show action potentials only.
- **Missing:** GEO GSE162707 (RNA-seq data) is not in the folder.

## Figures and data reader

- **F1ek (Fig. 1E–K, page 4, raster):** not read. E shows polar contraction-direction plots (one filled outline per group); F–K are bars of mean ± SD with no individual points. Marked `no_points` in `figures.yaml`; no script.
- **Data:** the paper has no released data tables (only the main PDF and Data_Sheet_1.pdf); no `data.yaml` rows.
- **Supplement:** the Supplementary Figure 1 legend prints means ± SD for the same six contractile parameters, but for 253G1 hiPS-CMs, not the 201B7 cells of Fig. 1, so they do not give F1ek values.
- **Text:** only beating rate (F) has printed means ± SD for Fig. 1 (already in the record); F1ek's contraction/relaxation velocity, acceleration and deformation means appear only as bars.
- **F2aj (Fig. 2A–J, page 6, raster):** not read. A and F are example AP and calcium traces; B–E (AP amplitude, rising slope, falling slope, APD80) and G–J (Ca amplitude, rising slope, falling slope, CaTD80) are bars of mean ± SD per pattern with no individual points. Marked `no_points`; no script. No table gives these values: the APD80 means ± SD in the Results text are already in the record. The Data_Sheet_1 legend prints rising/falling slope and APD80 means for Supplementary Figure 3 (253G1 hiPS-CMs), not the 201B7 cells of Fig. 2.
- **F3a (Fig. 3A, page 8, raster):** not read. Bars of mean relative expression (Flat = 1, normalised to 18S rDNA) with upward error bars for 12 genes/ratios across Flat, Random, Align; no individual points (n = 3 per group not plotted). Marked `no_points`; no script. No table, text or released data gives the per-gene values; the legend does not say whether error bars are SD or SEM.
- **F4cl (Fig. 4C–L, page 9, raster):** not read. C and H are example AP and calcium traces. D–G (AP amplitude, rising slope, falling slope, APD80) and I–L (Ca amplitude, rising slope, falling slope, CaTD80) are bars of mean with error bars for each pattern (Flat, Random, Align) after replating on the flat plate. No individual points are plotted (n = 3). Marked `no_points`; no script. No table, text or released data gives these values. The AP slope and APD80 means in the Data_Sheet_1 legend belong to a supplementary figure, not to Fig. 4.

## Vocabulary agent

- **Fibre substrates.** "randomized oriented fiber substrate" and "anisotropic aligned fiber substrate" map to *polycaprolactone* with new qualifiers `form` (nanofiber) and `fiber_orientation` (random / aligned). `fiber_diameter` is also declared, for the record's qualifier. No synonym was added: the words do not name a material. The record's `material` qualifier is not declared on the term, because the material is the term itself.
- **Platform of the fibre groups.** The record gives every group the platform "96-well plate", which code matches to *2D culture*. The fibres are NanoECM / NanoAligned nanofibre plates (Funakoshi). The vocabulary has *electrospun fibrous scaffold* as a platform, but the paper never says electrospun, so I left the record reader's choice. A reader may want to look again.
- **"flat non-scaffold substrate"** → *culture plate*, with no synonym, because the words would fit any flat surface.
- **CaTD80** → *calcium transient duration* with level CaTD80, not *calcium transient decay time*, although that term carries the synonym "CaTD". I read "duration at 80 % relaxation" as onset to 80 % decay. This is a judgement call.
- **"conduction activating time"** → *maximum activation time*. The paper does not define it; it is the activation across the well after point pacing. No synonym was added.
- **AP rising and falling slopes** → *upstroke velocity* and *action potential downstroke velocity*. These are optical (FluoVolt) signals, so their units will not be voltage per time. The exact phrases are not printed, so no synonyms were added.
- **qRT-PCR genes:** `expressed_as: fold` (flat = 1 ± 0). `normalised_to` is left to the values (18S rDNA and the flat group).
- **PGSEA pathways** → *pathway score* (one score per sample), with `gene_set` set to the pathway name. **Venn counts** → the parent *number of differentially expressed genes*, because the values mix exclusive and shared counts.
- **Differentiation kit:** ChEBI has no hit for "cardiomyocyte differentiation kit". I added an own term for Gibco A2921201, with no synonym, because the generic words would also match the STEMdiff kit.
- No flags and no split requests.

## Formula agent

- **Flat normalised to 1 is never stated.** Methods say only "normalized to that of 18S rDNA"; the S5 text prints flat(1 ± 0), which implies each experiment was normalised to its own flat sample (SD 0). Recorded as `normalized_to_own_control` with formula and anchor "not stated" (code: cannot check). Whether a printed "1 ± 0" should count as the stated form of this operation is open.
- **qPCR quantification method not stated** (ratio to 18S vs 2^-ΔΔCt with flat as calibrator). Mapped to `ratio_def` as the named operation ("normalized to"), with 2^-ΔΔCt as a labelled alternative; no `ddct_relative_expression` assumption report, since it is only an alternative.
- **MYH7/MYH6 ratio inputs.** Ratio items point at the MYH7 and MYH6 items of the same panel; where a panel has several pairwise MYH7 items, I picked the one sharing the most groups (input items carry no values, so this only affects n checks). Per-sample ratios vs ratio of means: not stated.
- **Roundness** is Harmony's software metric with no stated formula: `no_formula`, with circularity 4πA/P² only as a labelled alternative (it may not be Harmony's definition).
- **Calcium transient amplitude** "measured by the ratio of fluorescence intensity at 360 nm and 480 nm": written as the ratio as stated; whether the amplitude is the peak ratio or peak minus baseline is not stated.
- **Motion parameters** (velocities, acceleration, deformation distances) are SI8000C software outputs, method stated only by citation (Iseoka et al., 2018): `no_formula`, for the completeness list. Beating rate, APD80, slopes and activating time treated as measured, not derived.
- No suspected paper errors: every printed rod-shaped % and the purity pass `fraction_bounds`. No inputs are printed for any derivation, so none can be rebuilt.
