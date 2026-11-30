## Record reader

- **Before-and-after drug units differ in two fields.** Every drug experiment compares a baseline recording with a
  recording made 15 min after the drug (60–90 min for nilotinib). I wrote `treatment` *and* `time_point` in the two
  groups, because the field set names "30 min after isoprenaline" as a `time_point`. Code will therefore read every
  drug pair as differing in two fields (a confound), although the design is a paired before/after. If that is not
  wanted, the spec should say that the time of a drug reading belongs to the treatment.
- **The test is named only in the Methods.** No item prints its test. The Methods state a paired Student's t test for
  drug studies, an unpaired Student's t test for differences between group means and a chi-square test for categorical
  variables. I wrote these with their source ("paired Student's t test (Methods)"), by analogy with the spec's rule for
  a paper-wide P threshold. The assignment of unpaired to the GCaMP5G-against-Rhod-3 and ArcLight-against-di-8-ANEPPS
  items is mine: those recordings are from the same cells, so a paired test would be the natural one.
- **Indicator comparisons are not condition comparisons.** ArcLight against di-8-ANEPPS (F3E, F3F, S3A) and GCaMP5G
  against Rhod-3 (F6D–F6F) compare two ways of measuring, not two culture conditions. I wrote them as groups differing
  in `transgene` (ArcLight or GCaMP5G against *not stated*) and `treatment` (the dye). The paper does not say whether
  the dye-only recordings were made in reporter-expressing cells, so the dye groups carry `transgene: not stated`.
  F3D (R² = 0.98 between the two methods in the same cells) is one group with one value, noted as a method comparison.
- **Pacing rates and beating-rate bins are not groups.** The pacing rates of Fig. 3G (0.5, 1, 1.5 Hz), the restitution
  cycle lengths of Fig. 3H and the ten beating-rate bins of Fig. 5C appear only as labels inside the figures, so no
  quote can anchor them. The spec says a level of a number is its own group; I wrote one group for F3GH ("paced at
  different rates") and two groups for F5C (healthy, LQTS2) instead, with the stated direction, and left the per-rate
  values to the figures reader. A figures reader who reads those panels will need groups the record does not have.
- **`pacing: none` is an inference.** Only Fig. 3G/3H state pacing; everywhere else the cells beat spontaneously (the
  paper measures their beating rate and cycle length). I wrote `pacing: none` for the other units rather than
  *not stated*. If that counts as inferring a value, they should all be *not stated*.
- **The undifferentiated reference bars of the qPCR panels are not groups.** Fig. 2D, Fig. 7B and Fig. S1g plot
  cardiomyocyte expression beside undifferentiated hiPSCs. An engineered group inherits the paper's default context, so
  an "Undif" group would inherit the cardiomyocyte differentiation protocol it never saw. I recorded only the
  cardiomyocyte group (one item per gene, no printed values) and left the reference bars out.
- **Qualitative panels left out.** Fig. 1D (three AP morphologies), Fig. 2A–C, Fig. 2E–F, Fig. 5A, Fig. 6A–C, 6I, 6J,
  Fig. 7A, Fig. S1a–f, S1h, S2a–e, S3b, S4 (karyotypes, teratomas, immunostaining, transgene silencing and endogenous
  pluripotency qPCR of the hiPSC lines, dual-indicator tracings) show no measurement of cardiomyocyte function and no
  printed values, so they are not units. The transgene-silencing and endogenous-pluripotency qPCR panels do measure
  something; I left them out because their samples are fibroblasts, HEK cells and undifferentiated hiPSCs, which the
  paper's cardiomyocyte context does not fit.
- **Two printed values disagree.** EADs after erythromycin are 14% in the text and 12% in the Figure 4 legend: two
  items (`F4B_ead_text`, `F4B_ead_legend`) with a `suspected_error`, since the spec's "written twice" rule is for
  values of one item that should agree. The n of the simultaneous GCaMP5G/Rhod-3 recordings is 18 in the text and 16 in
  the legend; I kept the text's n on the rise-time item with a `suspected_error` and the legend's n elsewhere.
- **Values without a unit or a test.** The decay constants "757 ± 49 and 695 ± 64" are printed without a unit (recorded
  as `unit: not stated`), and "not significantly different", "No significant differences were noted" and "more than
  20%" are recorded as printed, not converted.
- **mmc7.pdf is the article and supplement in one file.** It duplicates main.pdf plus mmc1.pdf. I listed it in
  `source.files` (anchors resolve in it too) and said so in `version_note`. The five .jpg files are still frames of the
  supplementary movies and are in `source.not_used`.
- **`lab` and `cell_line`.** The paper names no hiPSC line for the healthy control, so `cell_line` is *not stated* and
  the line's status is carried by the declared genotype state *healthy control line*. The LQTS2 line's genotype is
  *by reference* to Itzhaki et al. 2011a, which the paper cites for it.

## Vocabulary agent

- **Dyes in `treatment`.** The reader put di-8-ANEPPS and Rhod-3 in `treatment` while the genetically encoded
  reporters (ArcLight, GCaMP5G) are in `transgene`. So the reporter comparisons (F3E, F3F, F6D–F6F, S3A) vary two
  fields at once and code will see confounds. No field holds "optical indicator", and the spec does not say where a
  loaded dye goes. I adopted the dyes in `treatment` as recorded (CHEBI:52014; own `treatment:rhod_3`, not in ChEBI).
- **Patient lines.** The paper names neither patient line. I added own terms `cell_line:shinnawi_lqts2_patient_ipsc`
  and `cell_line:shinnawi_cpvt2_patient_ipsc` and did not map them to the existing Goldfracht 2019 Gepstein-lab terms
  or to Cellosaurus ITXi010-A (synonym CPVT249). They may be the same lines, but identity would be inferred. A
  person should check this at the re-map checkpoint. I added no "LQTS2-hiPSCs"/"CPVT2-hiPSCs" synonyms because they
  would match other labs' lines.
- **Flags.** `time_point` "before FACS enrichment" / "after FACS enrichment" were flagged *not a context*. They are
  not times: they are a selection step of the ArcLight hiPSC line (S2F, TXT2). No field fits well (`purification`
  is cardiomyocyte enrichment); `transgene` with a selection qualifier is the nearest.
- **Split requests.** `cm_medium` "RPMI/B27" → B27 to `supplements`; `platform` "matrigel-coated coverslips" →
  coating to `replating_coating`; `preparation` "dissociated using TrypLE" → reagent to `dissociation_reagent`. The
  target fields already hold these values, so there is no contradiction.
- **ΔF/F0.** F6F's measure is printed "ΔF/F0", but the Methods define the signal as F/F0. Following the brief, I
  mapped it `expressed_as: % change`. No values are printed, so nothing depends on it yet.
- **Correlation R2 (F3D).** It correlates one measure (APD90) read by two reporters, a method-agreement check. I
  mapped it to `between_measure_correlation`, whose scope says "two different measures". This is the nearest term.
- **Arrhythmia shares.** Seven different wordings (EADs; EADs and triggered beats; arrhythmogenic activity; abnormal
  calcium handling; arrhythmias) map to `arrhythmia_incidence` with `counted: cells` and the paper's own `outcome`.
  The value key requires `measure.outcome`, so only the same wording will compare.
- **Possible record issue.** The healthy-control `cell_line` is *not stated*, but the paper says the purity was
  "in the different hiPSC lines used", so the control may be several lines. I did not change it.

## Formula agent

- **No printed inputs anywhere.** Every derived value (SNR, % attenuation, % per minute, isoproterenol % changes, shares
  of cells) is printed without its inputs, there are no data or readings (all panels bars with SEM), so every
  derivation is *cannot check*; only the bounds run.
- **SNR.** The supplement defines SNR as (signal power − noise power)/noise power, which maps exactly to
  `relative_change` (x = mean square at the peak, x0 = noise power). Note this is a power ratio, not an amplitude
  ratio; other papers' SNR may not be comparable.
- **"% per minute" (F6F photostability).** No entry covered a relative decrease per unit time; I proposed the derived
  `relative_decrease_rate` (relative_decrease ÷ t). Linear vs compounded per-minute fall is not stated (alternatives).
  The Rhod-3 value is printed as a bound ("more than 20%").
- **Named operations.** "attenuated by", "reduced by", "decrease … by 61%", "shortening … by 12%" read as relative
  decreases from the start or baseline value. The F6G values have no group (`between`), so those derivations carry
  no group.
- **ΔF/F0 vs F/F0.** Methods state F/F0 (ratio_def, as written); Results print ΔF/F0 (alternative, differs by 1).
- **qPCR.** "corrected for … GAPDH" read as a ratio (ratio_def). F2D/F7B/S1G never say which calibrator sample the bars
  are relative to (the S1 legends name HEK293T or fibroblasts for other panels); alternative recorded.
- **Share denominators.** For the drug EAD shares (F1E–F4D) the paper prints no n beside the percentage; I used the
  APD90 n of the same drug (alternative: not stated). Observations for code (integer granularity, not checked by any
  entry): 54% of n = 9 is not a whole number of cells (5/9 = 56%, 4/9 = 44%); 97.7% of 121 and 67.4% of 70 (S3A) are
  not either (possibly means of per-experiment shares); the erythromycin legend's 12% of 29 is not, while the text's
  14% (4/29) is.
- **F6G cycle length −61%** means a 2.6-fold rate increase with isoproterenol; recorded as stated.
- **Not written:** APD90, rise and decay times are intervals read from traces (measured, not derived from other
  values); F3D R² has no library entry (correlation over per-cell pairs, no pairs available); TXT1 purity range ends
  are bounded only (no derivation: its inputs and n are not stated).
