## Record reader

- **Island size as a context field.** The paper's whole contrast is island edge length, and no field holds a
  geometry. I wrote it as a qualifier of `platform` (`patterned island`, `edge_length: 50 μm` … `1 mm`), so code
  sees the groups differ in one field's qualifier. The confluent arm is `platform: confluent monolayer`. If a
  geometry field is ever added, these groups should be re-mapped.
- **Fig. 5 regions.** The five patterns differ in which intercellular interactions are possible (paracrine,
  electrical, contact). No field holds that, so each region is `platform` + `region: region N` and the stated
  description of each region sits in the group's `other_conditions`. Fig. 5b's +/− chart is image-only.
- **Fig. 5 significance brackets.** The legend states the thresholds (`* p ≤ 0.05; ** p ≤ 0.01; *** p ≤ 0.001`)
  but the brackets that say *which* pair each asterisk belongs to are drawn inside the figure image only. Rather
  than guess the bracket endpoints by eye, I wrote one omnibus item per measure over the five regions, carrying
  the legend's threshold sentence as the printed P, and left the pairs to the figures reader.
- **`preparation` has no printed wording.** The paper never writes "intact tissue", "lysate" or "fixed". Since a
  stated context value needs a quote that holds its words, I used the paper's own wordings: `cells in culture`
  (optical imaging), `total RNA extracted` (RNA-seq), `immunostained` (S12). These will need vocabulary mapping.
- **Purchased cells leave most protocol fields unknown.** The line is iCell cardiomyocytes, "cultured following
  manufacturer instructions". That is a reference to a manufacturer, not to a cited paper, so it cannot be a
  `by_reference` value (which needs a citation key); differentiation factors, media composition, purification,
  purity and insulin day are all `not stated`. The record therefore has no by-reference values at all.
- **"~95% ventricular phenotype" is not purity.** The manufacturer specification quoted in Methods is about
  chamber phenotype, not cardiomyocyte content, so `purity` stays `not stated`.
- **`stromal_cell`, `endothelial_cell`, `maturation_strategy`, `mechanical_load` written as `not stated`, not
  `none`.** The paper describes a pure cardiomyocyte 2D culture but never states the absence of other cells, of a
  maturation regime or of a mechanical load. Under the open-world rule I left them unknown rather than asserting
  absence.
- **Substrate carried to the confluent dishes.** The methods describe one substrate (polyacrylamide, 40 μm, with
  stamped fibronectin) and the RNA-seq confluent dishes are called "matching dishes"; I kept `substrate` in
  `default_context` rather than marking it unknown for the confluent arm. This is the one place I carried a
  paper-wide value to a group the paper does not name explicitly.
- **S7 sub-region sizes.** The subdivision sizes (50–1000 μm) are row labels inside S7 Fig only. Writing them as
  group context would have needed an anchor the text cannot give, so S7 is a single group ("subdivided") with one
  measurement item and a `stated_direction: none`; the per-size panels are left to the figures reader.
- **Model and simulation outputs left out.** The Aliev-Panfilov simulations (beat period against island size, S9
  Fig, the coupling constant Φ ≈ 400, k = 10, a = 0.05, c_mean = 0.09, 22% leak-current spread, 52 runs per island
  size) are model outputs, so they are neither groups nor items. The claim that leans on them
  (`C_strong_coupling_model`) is judged *overstated* on presence for that reason.
- **Two island-count statements disagree.** The abstract says 970 islands; the Results print 65, 322, 211, 57 and
  31 per size; S6 Fig prints 55, 485, 332, 66 and 32 inside the image. I recorded all three (the S6 counts with an
  image anchor, `kind: unit`) and logged two suspected errors rather than choosing one.
- **Released DESeq2 table sign convention.** The S1 Table sheet is headed `"Large" vs. "Small" islands`, yet the
  genes the text calls higher in the confluent (large) culture carry negative log2 fold changes. Recorded as a
  suspected error on `ST1_TNNI3`, not corrected.
- **Fig. 3e names two quantities.** The legend calls panel e a rise time (20% to 80%), the axis calls it
  `V max rise rate d(ΔF/F0)/dt`, and the text calls it upstroke velocity. Logged as a suspected error; the
  1.51-fold item is written as the upstroke rate, the wording the text uses with the P value.
- **S3 Table and S2 Table in `not_used`.** The gene-symbol lists (S2 Table) hold no numbers, and the GOrilla
  enrichment tables (S3 Table) are statistics of gene sets, not measurements of the paper's groups. Both are
  listed with what they hold. I was unsure whether a GO enrichment P belongs in evidence; I left it out.
- **Spread of `6000±200` genes per sample** is printed without saying whether it is an SD, an SEM or a range;
  written as `spread: not stated` with the number as a separate `sd`-kind value.

## Figures and data reader (S6)
- S6 Fig (pone.0172671.s006.png, raster): recorded as `no_points`. Panel C, which item S6_island_counts rests on, is a histogram of V rise rate (10 s^-1 bins) with no y-axis, so bar heights carry no printed scale and no island is plotted as a point. Per-bin counts could only be inferred by scaling bar heights to the printed totals; not done.
- The island counts printed in panel C (55, 485, 332, 66, 32) are already in the record as n; they still differ from the Results counts (65, 322, 211, 57, 31), as the record's suspected_error notes.
- Panels D–F (means with error bars per edge length) give no individual points; no released data file holds S6 values.

## Figures and data reader (F4)
- Fig. 4b (pone.0172671.pdf p. 12, raster ~300 dpi): recorded as `no_points`, with no script. It plots one marker per library on two projection axes, but the markers overlap. A colour-mask blob count at 300 dpi finds 3 teal blobs for the n = 11 confluent replicates and 8 purple blobs (some twice a single marker's area) for the n = 10 small-island replicates. Raster counts need every marker to stand alone (02-audit), and the panel draws no mean or error bar, so it gives nothing to store.
- Fig. 4a is a z-scored heat map of the 149 genes, with no per-group value.
- Data: S1 Table (s016) is per-gene DESeq2 output and holds no per-sample projections. The per-sample expression files are in GEO GSE95296, which is not in the folder.
- Seen by eye only, not stored: the y gap between the clusters (~0.50 vs ~0.54) looks consistent with the printed 4.7% ± 0.1%. The printed 58% ± 18% (149 genes on the CP→Adult axis) is not either plotted axis, so the figure could not check it even if it were readable.

## Vocabulary agent
- **Optical voltage measures.** "Amplitude of the voltage transient" (QuasAr2 ΔF/F0) went to *action potential peak amplitude* as a synonym, and the ΔF/F0/dt upstroke to *upstroke velocity*, by analogy with ΔF/F0 calcium amplitudes (the spec's relative-measure rule). Their values are fold or % ΔF/F, not mV or V/s, so only the units keep them apart: the existing key for `measure:action_potential_amplitude` does not require `measure.expressed_as`. At the next re-map, consider adding `measure.expressed_as` to the value keys of AP amplitude and upstroke velocity.
- **CaViar** is a QuasAr2–GCaMP6f fusion, so it belongs under both the voltage and the calcium indicator. One parent per term, so I added it as a root transgene term (`transgene:caviar`). QuasAr2 went under *voltage indicator*.
- **"maintenance medium"** went to *supplier's maintenance medium, product not named*, with supplier "Cellular Dynamics International". The medium came with iCell cardiomyocytes, but the paper never names the product, so I did not infer iCell Maintenance Medium.
- **"immunostained"** went to preparation *fixed* without a synonym. Immunostaining implies fixation, but the paper does not say it.
- **Flags.** `day_of_measurement` "days post plating" (S10) is *several conditions*, because the unit spans 4–12 dpp. Four measures are *several measures*: "typical magnitude of the calcium and voltage transients" (TXT1), "distribution of calcium transient amplitude and voltage amplitude over pixels" (S6), "waveform parameters of synthetic sub-islands" (S7) and "action potential waveform parameters" (F5).
- **Possible record issues.** F4_mapping_rate puts genome (93 %) and transcriptome (63 %) mapping rates in one item, and these differ by reference, so they may need two items. F3_rise_time is mapped as the legend states (20–80 % rise time); its axis label disagrees, and the reader already marked this as a suspected error. "spontaneous beat rate at 12 dpp" repeats the day in the measure text.
- **Island counts** ("number of islands recorded", "in one field of view", "in the voltage rise rate histogram") went to *number of constructs* with a `criterion` qualifier. It is unclear whether a patterned island counts as a "construct". The other choice, *usable constructs per substrate*, is about a quality criterion.
- **AP wavelength** (λ = 32 mm, CV × APD) got a new term, `measure:excitation_wavelength`, apart from *spatial period of excitation waves* (spacing between wavefronts). The two could be merged if a later paper uses them interchangeably.
- **The 4.7 % and 58 % projections** both went to *transcriptomic maturation index*, with a new `gene_set` qualifier (3,463 versus 149 genes). One is a distance between groups and the other a share of the CP-to-Adult-CM difference, so the values carry the difference.

## Formula agent

- **970 islands (abstract).** Code finds 970 = 55 + 485 + 332 + 66 + 32, the island counts printed inside S6 Fig C; the Results counts "used in analysis" (65 + 322 + 211 + 57 + 31) sum to 686. Only the S6 sum is written as a derivation; the Results sum is a labelled alternative, since the paper does not say which islands 970 counts. Writing both as derivations made the item "inconsistent" over a choice the paper never makes, and the gate gives no way to mark two derivations as alternatives of one choice. Observation for the record reader: the S6 counts appear to be all recorded islands and the Results counts a filtered subset, which may settle the record's suspected error on TXT1_islands_total.
- **Perimeter percentages.** The printed 100/100/64/36/19 % match exactly 1 − (L − 2d)²/L² for a square island with a perimeter band one cell (d = 50 μm) wide, with the fraction set to 1 when L ≤ 2d. The paper does not state this, so the steps are `no_formula` and the geometry is only a labelled alternative. No library entry is proposed because there is no stated formula to map. Spec question: should an unstated but exactly fitting formula become a checkable alternative?
- **Alternatives are not run by code** (only `aggregation` is). The labelled alternatives for perimeter, the AP wavelength (λ = v·APD, which would put the unprinted APD at about 0.27 s) and "4.7% closer" are notes only.
- **ΔF/F0.** Mapped to `relative_change` from the S3 Fig legend ("baseline drift subtracted ... divided by baseline"). Whether the drift subtracted is the same F0 that divides is my reading, not stated outright.
- **"4.7% closer to Adult-CM".** The reference for the percentage is not stated. The parallel 149-gene sentence ("accounted for 58% of the difference between CP and Adult-CM") is mapped to `ratio_of_differences`; the 4.7% is left `no_formula`.
- **DESeq2 log2 fold changes** (ST1, 8 genes): stated only by citation [36], so they go on the completeness list. The record's suspected sign inversion cannot be checked without per-group normalised counts.
- **Conduction velocity** comes from a fit of activation time against position. A regression slope has no library entry (conduction_velocity_def uses two sites), so it is `no_formula`. The values 120 mm/s and 0.12 m/sec are one value in two units, not a derivation.
- No readings or data exist for this paper (F3, S6 and F4 have no points), so every Fig. 3 fold change is "cannot check".
