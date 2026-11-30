# 2019_Burnett

## Record reader

- **Values printed only inside raster figure images.** Every main-text figure in both PDFs (author manuscript and
  journal version) is a single raster image, so the r and ρ in Fig. 3a–c, the n per allele group in Fig. 8c and the
  36 phenotype pairs of Supplemental Fig. 2 have no text layer. The spec allows image-only values anchored to their
  unit, but it also says values judged by eye are never results. I chose not to record any of them (the items exist
  with their text-stated findings and a note), and recorded only what the text, legends and the vector supplement
  print. Supplemental Fig. 3 is vector: its 252 batch-pair coefficients are in the text layer and are recorded.
- **Correlations between batches as values.** Supplemental Fig. 3 prints a Pearson and a Spearman coefficient for each
  of the 28 batch pairs, for nine phenotypes. Rather than 252 items, I wrote one item per phenotype over the eight
  batch groups, with each coefficient as a value carrying `between: [batch_a, batch_b]`. The schema fits, but a
  correlation is not a difference or ratio, so its `kind` is `value`.
- **Correlations are not group contrasts.** Fig. 3, Supplemental Fig. 2 and Supplemental Fig. 8 report agreement
  between replicate wells, plates, batches, phenotypes or between POD and magnitude of effect. These are measurements
  of reproducibility, not tests between conditions, so every such item is a `groups:` measurement and none is a pair.
- **Figures that show all 43 donors or all 134 chemicals.** Fig. 5 and Fig. 6 plot every chemical and every donor, but
  the text names values for only a few. I wrote groups only for the named ones (six chemicals, four donors); the rest
  of the box plots are not represented. A complete group list would mean 43 or 134 groups with no stated values.
- **Donor identity as `cell_line`.** The lines are commercial iCell/MyCell products identified by donor ID; I used the
  bare donor ID as the group's `cell_line` value, anchored to Supplemental Table 2, and the product names for the
  paper-wide value. `number_of_lines` differs by unit (43, 41 genotyped, 13 with replicate plates, 1 for the batch
  work), so both fields sit in unit or group contexts and not in the default.
- **Fields a commercial product leaves unstated.** Differentiation (factors, Wnt days, insulin day, purification,
  purity, hiPSC medium and coating, day at formation, dissociation reagent) is not described: the cells were bought
  differentiated and cryopreserved. The culture is said to follow "an established protocol as previously reported
  (Grimm et al., 2018; Blanchette et al., 2019)", but that sentence covers the culture the Methods then give in full,
  not the differentiation, so I wrote *not stated* rather than *by reference* for those fields.
- **`preparation` and `substrate`.** Cells are thawed and plated as a monolayer on gelatin in 384-well plates and
  measured alive; the paper never words the preparation (intact tissue, dissociated cells, fixed, lysate), so both are
  *not stated*. The gelatin coating is in `replating_coating`.
- **`genotype: healthy control line`.** The paper calls the donors "non-diseased" and later "healthy" individuals with
  no known cardiovascular disease, so I used the declared state. No variant is stated for any line.
- **Two printed P for the lisinopril association.** The Results give p = 1.67e-10 and the Fig. 8 legend "minimum
  p = 2.26e-10"; 2.26e-10 is also the experiment-wide Bonferroni threshold in Methods 2.9. Both are recorded (the
  second under `p_values`) with a suspected error, and neither is corrected.
- **Supplemental Table 1 is an empty shell.** The .docx holds Supplemental Table 2 (43 donors) in full, but
  Supplemental Table 1 has only its header row, and Supplemental Table 3 is named in Methods and absent. Both are in
  `source.missing`; the .docx itself is used, through the donor anchors.
- **Model outputs left out.** The robust linear mixed-effects variance decomposition (Fig. 4b, c), the four-parameter
  Hill fits behind every POD and the GWAS regressions are analyses, not groups. I kept the POD as a measure (it is
  reported per donor and chemical) and the variance contributions as measures, but wrote no groups for the model's
  factors; sex and ancestry appear only inside the measure wording of the Fig. 7 items.
- **A unit with no items.** Table 1 defines the nine phenotypes and prints no numbers. The spec says every table is a
  unit, so it is one, with no evidence items; its wordings are the items' `definition`.

## Figures and data reader

- **Fig. 8C read (raster, journal_version.pdf p. 11), `figures/f8c_lisinopril_pod.py`.** Decay/rise ratio POD (µM,
  log axis) of the 41 genotyped lines by rs1715386 genotype. The y axis is calibrated from the four major tick marks
  found in the image (labels 10^2…10^-1 as printed). No released data file holds per-line PODs; the supplements are
  PDFs and a .docx with the donor table only. Panels A and B (Manhattan and locus zoom) plot SNPs, not lines, and are
  not read.
- **Counts vs printed n.** Minor allele: 2 standalone markers = printed n=2, read (≈0.036 and 0.032 µM, both below the
  lowest labelled tick, 10^-1, so on the extrapolated axis). Heterozygous: 10 blobs, two of them merged (areas ≈1.7× and
  2× a single marker), consistent with n=12 but not every marker stands alone, so no points (countable: false). Major
  allele: 27 lines show as about four markers (most piled near 100 µM, the top of the tested range), so no points.
- **Groups.** The record has one group for the item (`lines`, 41 lines); the figure splits it by genotype. All three
  figure labels link to `lines`, so the two stored readings are 2 of the 41 lines, not the whole group. A record with
  genotype groups would let a check use them; I did not edit the record.
- **Not readable:** 39 of 41 line values (overlapping raster markers).

## Vocabulary agent

- **Medium names.** The paper only says that "cardiomyocyte plating and maintenance media were obtained from Cellular
  Dynamics International"; it never prints the product names. I mapped `cm_medium` to the two generic supplier terms
  (plating and maintenance, product not named) with the qualifier `supplier`, rather than to the iCell product terms,
  which would have inferred the catalogue item. The bath during the Ca2+ read is the same maintenance medium, so
  `measurement_medium` is *culture medium as bath* with the medium named in a qualifier.
- **Cell lines.** `iCell cardiomyocyte and MyCell cardiomyocyte` names two products, so it maps to a set: the existing
  iCell term plus a new own term for the MyCell family (the 42 donor products are not individually named here).
  Donors 1518, 1243, 1348 and 1308 are printed as numbers only; Cellosaurus has no CDIi entry for them (only unrelated
  AG/DA/GM/HG lines of the same digits), so each is an `adopt_own` with its lookup note. Donor 1434 did resolve:
  CVCL_VC63 (CDIi002-A, synonym 01434), and "donor 1434" is now a synonym of it.
- **A chemical ChEBI lacks.** tert-butylphenyl diphenyl phosphate (a triaryl phosphate flame retardant) has no ChEBI
  id in the pinned release; it is mapped to the nearest broader class, *aryl phosphate* (CHEBI:36943), with
  `no_ontology_term`. "Sodium saccharin hydrate" is mapped to *Saccharin sodium* (CHEBI:32112), with
  `no_ontology_term` for the hydrate.
- **Flags (3).**
  - `treatment` "134 test chemicals" — *several conditions*: one value standing for 134 chemicals at several
    concentrations each. Supplemental Table 1, which would name them, holds only a header row in the deposited file,
    so a re-read cannot fix this from the sources at hand.
  - `measure` "correlation between replicate treatment wells on the same plate" (Fig. 3A) — *several measures*: the
    single value > 0.90 covers three compounds whose phenotype of interest differs (beats per minute for isoproterenol
    and propranolol, decay/rise ratio for cisapride).
  - `measure` "correlation between corresponding wells on replicate plates" (Fig. 3B) — *several measures*: stated for
    four phenotypes at once.
- **Judgements I was least sure of.**
  - *Peak frequency vs beats per minute.* Both are the paper's one phenotype, read from the calcium flux trace. Code
    already matches "beats per minute" to *contraction frequency*, so I mapped "peak amplitude"-style wording
    consistently and sent "peak frequency" to *contraction frequency* too, rather than to *calcium transient
    frequency*. A later re-map may prefer the calcium term for both; the paper calls the signal a Ca2+ flux but reports
    it in BPM. I added no synonym for "peak frequency", because it would collide with spectral peak frequencies.
  - *Point of departure.* Added as a new measure (concentration) with a child *log point of departure* (dimensionless),
    following the IC50/logIC50 pattern, because every printed POD in this paper is log(POD) in µM. The stated measures
    therefore map to the log child.
  - *Supplemental Fig. 2* ("correlation among the phenotypes chosen for analysis") is strictly a matrix of 36 pairs. I
    mapped it to *correlation between two measures* with the pairs named in a qualifier instead of flagging it
    *several measures*, because the item's finding is one statement (most r < 0.5) and no per-pair value is recorded.
    This is the mapping I would most expect a re-map to change.
- **New measure terms (4):** decay-to-rise time ratio of the calcium transient; point of departure; log point of
  departure; correlation of a measure between replicates (with `of_measure`, `replicate_level`, `statistic`, used by
  the Fig. 3 and Supplemental Fig. 3 reproducibility items). Standing keys written for all four; the replicate
  correlation key follows *variability across samples* (no treatment/genotype requirement), since it is a
  reproducibility statistic, not a functional value.
- **Not a vocabulary matter, noted for the record reader:** Fig. 7's sex and ancestry factors live inside the measure
  wording rather than in groups, so those items can carry no contrast.

## Formula agent

- **F1 percentages (observation for code).** I took the denominator as the 41 genotyped donors (Fig. 1 legend: "donor
  pool of 41"), with 43 as a labelled alternative. No whole-number count out of 41 gives 69 % (28/41 = 68.3 %,
  29/41 = 70.7 %) or 52 % (21/41 = 51.2 %, 22/41 = 53.7 %). All six printed percentages fit 42 donors (29, 8, 2, 1 and
  22, 20). The ancestry percentages add up to 95 %. The per-category counts are not printed, so code can only say
  *cannot check*.
- **Bonferroni thresholds (flag to the record reader).** Methods 2.9 prints 2.81e-7 (= 0.05/177,908) and 2.26e-10
  (= 0.05/(177,908 × 1242)). Neither is a value in the record, so the two derivations have no `output`, and code
  rebuilds them (2.810e-7, 2.263e-10) without anything to judge them against. If the reader records them as values of
  F8_lisinopril_snp, these checks would run. The "220 million tests" also equals 177,908 × 1242.
- **F3D medians.** These are medians of the 28 pairwise Pearson r in Supplemental Fig. 3, which the record holds as
  S3_* values. The library has no median (order statistic) entry, and a median is not a closed-form equation, so these
  are `no_formula` with `item:` inputs. A median reduction would let code check 0.77, 0.71 and 0.78 directly.
- **Summary-only outputs.** The F4 ranges (lowest and highest per-donor medians), "< 7% in most cases", "exceeding 80%
  … for many phenotypes" and the F7 ranges are not the output of a single formula. I wrote the defining formula
  (decay/rise ratio, CV, variance share) without an `output`. The spec doesn't say whether to do that or to leave these
  out.
- **PODs (F5, F6).** These come from a Hill fit, with the method given by citation (Sirenko et al., 2017). They go on
  the completeness list as `no_formula` with a `by_reference` input. F5_inactive_decay has no values, so it got no
  derivation.
- **Proposal correlation_coefficient_bounds** (bound, -1 ≤ r ≤ 1). It cites Rodgers & Nicewander (1988) by DOI, without
  a quote. I applied it to 516 correlation values, mostly in Supplemental Fig. 3.
