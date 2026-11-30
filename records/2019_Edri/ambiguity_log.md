# 2019_Edri — ambiguity log

## Record reader

- **Material, immune and sequence units have no cell context.** Decellularized omenta, the acellular hydrogels, the
  PBMC proliferation assay, the in vivo mouse implants and the UniProt sequence comparison are not engineered
  constructs, so inheriting the paper's iPSC context would be wrong. I made every such group `kind: native tissue`, so
  it inherits nothing and states only what the paper says about it (species, preparation, treatment). "Native tissue"
  is a stretch for a processed hydrogel and for protein sequences, but the schema has no third kind that inherits
  nothing without citing another study.
- **Set values that span several sentences.** The cardiac `differentiation_factors` (CHIR-99021 at day 0, IWP-2 at
  day 4, retinoic acid at day 8) cannot be worded from one quote, which is what `context_anchors` demands. I wrote it
  as a `ContextObj` with an inline anchor on the IWP-2 sentence and a note naming where the other two members are
  stated. Every other set value is worded from a single sentence and anchored in `context_anchors`.
- **Wnt days.** The protocol gives dates, not durations. `wnt_activation_days: "day 2"` is the day CHIR-99021 was
  removed (with a note), not a count of days — a count would be computed, which the spec forbids. `insulin_day` is
  *not stated*: B27 minus insulin runs from day 0 and the day 8 switch to B27 minus retinoic acid only implies when
  insulin returns.
- **The cellular experiments used the pig hydrogel** ("for simplicity, the cellular experiments were performed in the
  pig hydrogels"), while every figure labels the arm "omentum hydrogel (OM)". I wrote `substrate: omentum hydrogel`
  with the qualifier `species: pig`.
- **Which pairs the figure brackets mark.** Fig. 2e prints `p= 0.02`, `p= 0.004` and `ns` over three donor bars and
  Fig. 2g prints `p= 0.005`, `p= 0.004` and `ns` over three implant groups. I read the brackets from the figure as
  donor 3 vs 1, donor 3 vs 2, donor 2 vs 1, and auto vs xeno, allo vs xeno, auto vs allo. The P values are printed
  only inside the images.
- **Significance claimed without a printed P.** For the TNNT2 FACS pair (Fig. 3d) the text asserts significance and no
  P or mark is printed; I wrote `P < 0.05 (Methods)` with the Methods threshold as its source. For "same level" /
  "similar" claims (Figs. 4c, 4k) nothing is printed at all, so those items carry `stated_direction: none` and no
  statistics.
- **Figure-label values.** Fig. 2b/S3 print a per-protein percentage beside each row, and Fig. S1a prints 411.9 and
  49.54 above its bars; these exist only inside the images, so they are recorded with `kind: unit` anchors. Bar
  heights (Figs. 2d, 2e, 2g, 3d, 4c, 4h, 4k, S7, S8) are left to the figures-and-data reader.
- **Representative FACS quadrant percentages** (Figs. S5, S10, S11) are printed inside the dot plots at a size I could
  not read reliably; I left them out rather than guess.
- **Norepinephrine and KCl traces** (Figs. 3f, 4d, 4g) show a beat-rate change but the paper states the direction only
  in the Methods, as the purpose of the drug ("was used to increase cardiomyocyte beating rate"). I recorded the
  measurement without a `stated_direction`, since a statement of intent is not a reported result.
- **Panels merged into one unit.** A supplementary FACS figure that quantifies the same experiment as a main panel
  (S5 with 3d, S7 with 3g, S8 with 3h,i, S10 with 4c, S11 with 4k) is one unit with the main panel, because it is one
  experiment as the paper presents it.
- **Day of measurement in Fig. S13** is given only in the figure key ("Cardiac implants D75", "Spinal cord implants
  D25"); I wrote `D75` / `D25` as printed, with figure-label anchors, rather than convert them to culture days.
- **Rheology temperature.** The Methods state 37 °C for the hydrogel rheology and "Cellular implants were treated in
  the same manner"; I kept `temperature: not stated` for the cellular implants (S13) rather than carry the value
  across that sentence.
- **Suspected error, not corrected:** the neural protocol prints "10 mM SB-431542" where dual-SMAD inhibition uses
  10 µM. It is flagged on the context value.
- **The three supplementary spreadsheets hold no values** — they are the gene and function name lists behind the heat
  maps and the enrichment bars — so they are in `source.not_used`. The RNA-seq values themselves live in GEO
  (GSE97341), which is not in the folder, and the five movies are named in the text but absent.
- **Reprogramming factors.** "Reprogrammed with OCT4, KLF4, c-MYC, and SOX2" is recorded under `transgene`, the only
  field for an introduced gene, although it describes how the line was made rather than a construct in these
  experiments.

## Figures and data reader

- **F3d (Fig. 3d; Fig. S5): no points.** Fig. 3d is a raster panel of bars with error bars (OM vs MG for NKX2.5 and
  TNNT2, % of positive cells) and no per-replicate markers; Fig. S5 shows one representative FACS dot plot per arm.
  The figure has no individual points, so no script was written and the panel is in `no_points`. The three spreadsheets
  (S6–S8) are gene lists already in `source.not_used`, so no released data gives these values. The bar means stay
  unread, so the TNNT2 OM > MG claim (`P < 0.05 (Methods)`, no printed P) has nothing to check it against.
- **F3g (Fig. 3g; Fig. S7): no points.** Fig. 3g is a CD31 micrograph. Fig. S7a is a vector panel (supplement p. 13)
  whose drawings are two bar rectangles (OM blue, MG gray), two error-bar caps, the axes, legend swatches and an `ns`
  bracket; there are no per-replicate markers, so no script was written and the unit is in `no_points`. Bar means
  stay unread. No released data holds CD31 values (S6–S8 are gene lists), so the OM ≈ MG claim has no numbers.
- **F3hi (Fig. 3h,i; Fig. S8): no points.** Fig. 3h (adiponectin) and 3i (Oil-Red-O) are micrographs. Fig. S8 is a
  vector panel (supplement printed p. 13) whose drawings are two bar rectangles (OM blue, MG gray), two error-bar caps,
  axes, legend swatches and an `ns` bracket; no per-replicate markers (legend: three biological replicates), so no
  script and the unit is in `no_points`. No released data holds adiponectin or lipid values (S6–S8 are gene/function
  lists, already in `not_used`), so the OM ≈ MG FACS claim (`ns`) and the F3h/F3i claims have no numbers.
- **F4ac (Fig. 4a–c; Figs. S9, S10): no points.** Fig. 4a,b and Fig. S9 are micrographs. Fig. 4c (main.pdf p. 6, inside
  the page's single raster image) is bars with error bars only (OM vs MG; TUJ1 and TBR1, % of positive cells); no
  per-replicate markers, so no script and the unit is in `no_points`. Fig. S10 prints quadrant percentages for one
  representative FACS run per arm; these are single-sample values, not bar means or replicates, and are not recorded
  here (if wanted, they are printed text for the record reader, not figure readings). S6–S8 are gene lists
  (`not_used`), so no released data gives these values. Record problems for the record reader: the F4ac unit `note`
  says "'ns' is printed over the two bars in Fig. S8", which belongs to F3hi (Fig. 4c prints no 'ns' or test); and
  `F4a_tuj1`, `F4a_tbr1`, `F4b_synapses` rest on micrographs only, so no figure reading can give them numbers.

- F4ik (Fig. 4i–k; Fig. S11): `no_points`, no script. The listed groups (F4i_hb9/om, F4j_synapses/om) rest on
  micrographs (Fig. 4i,j), so no figure reading can give them numbers. Fig. 4k (raster) is four bars with error bars
  (TUJ1, HB9; OM vs MG); a colour-component scan of the raster found only the bar bodies, no per-replicate markers
  (judged without viewing a render, because no /tmp folder could be written in this job). Fig. S11 shows one
  representative FACS dot plot per arm (gate percentages are single-sample values, not replicates) and an MG
  micrograph. S6–S8 are gene lists, so no released data covers this unit.

## Figures and data reader (S16)

- Fig. S16 (supplement p. 22) is one raster image. Recorded as `no_points`, no script.
  - Panel a is a heat map of relative RNA levels for 114 genes in 8 columns, one per group (MG and OM for each tissue). Its colour bar is labelled only "Low" and "High", with no numbers, so cell colours cannot be turned into values.
  - Panel b is a 3D PCA plot with no tick values. It has one marker per group (pooled samples from at least 2 replicates) and fetal-atlas stars for cardiac, spinal cord and cortex.
- Item S16_tissue_genes lists group `fetal`. Fetal profiles appear only in the PCA, not in the heat map, and no values are given for them.
- Released data: sup-0006-S6.xlsx (Table 3) holds gene names only and is already in `source.not_used`. No released file holds the RPKM values.

## Vocabulary agent

Vocabulary version 276, instructions terms_v4.

**Flags (7)**
- `time_point` has four values: "before administrating norepinephrine", "after administrating norepinephrine", "before administrating KCl" and "after administrating KCl". All are flagged *not a context*. time_point is a quantity field, and these are relative words, not a time or a declared state. The "before" recordings might be the state *baseline*. No time after either drug is printed.
- `preparation` "peripheral blood mononuclear cells" is flagged *not a context*, with a split request to `cell_types`. It names a cell type (CL:2000001 already matches it in cell_types), not how the sample was prepared.
- `measure` "storage and loss moduli during gelation" is flagged *several measures*. G′ and G″ each have their own term (storage modulus, loss modulus).
- `measure` "TUJ1 and HB9 positive cells" (F4k) is flagged *several measures*: two marker-positive fractions in one item. The cardiac FACS (F3d) and cortical FACS (F4c) were written one marker per item.

**Split request (1)**
- preparation "omentum hydrogel" → substrate. It is mapped to *material test specimen*, and the gel's identity belongs to `substrate`. That fits the rheology, which used cell-free gel. I chose this parent because no preparation term covers a gel that is loaded as solution and gels on the rheometer.

**Judgements I was unsure of**
- I mapped "dual SMAD inhibition + retinoic acid + purmorphamine" to SB 431542 + LDN-193189 + retinoic acid + purmorphamine. The main text says "dual SMAD inhibition", and the Supporting Information protocol for motor and cortical neurons names SB-431542 and LDN-193189. That protocol also adds CHIR-99021 at the start, which the reader's value leaves out.
- I mapped "norepinephrine bitartrate" to noradrenaline (CHEBI:33569) through a synonym, not to the exact salt id CHEBI:749807. The salt has a different ChEBI id, so it would never meet other papers' norepinephrine.
- I mapped "OCT4 and KI67 expression" to *pluripotency marker staining* with markers "OCT4, KI67", although KI67 is a proliferation marker. The other multi-marker staining values went to the cardiac and neural panel terms. I gave single-protein "X expression" values, which are immunostaining here, to *protein staining* with no synonym, because the wording would mis-match qPCR "expression" in other papers.
- "synaptic activity" and "electrical activity" (MEA recordings of neurons) were mapped to the broader *presence of electrical activity*, with no synonym.
- "functional enrichment score" (IPA, "functional enrichment values (log scaled)"). The statistic is not named, so I added *functional enrichment value, statistic not stated* instead of guessing that it is a −log p-value.
- "implant size" ("up to 1 cm") got a new term, *construct size, dimension not stated*.
- "3D implant" means the engineered construct measured in vitro, so I mapped it to *intact tissue*. I added no synonym because elsewhere "implant" usually means an in vivo implant.
- "decellularized hydrogel" (F2a): the Fig. 2 legend says decellularized omental *tissue* and the Results say *hydrogels*. I mapped it to *decellularized tissue*.
- The decellularized matrices given as `treatment` became an own term, *decellularized omentum matrix*, with qualifier `source` (pig, human, FVB mice, C57BL mice). The xeno/allo/auto contrast is in that qualifier.
- "40 mM KCl medium": the base medium is not stated, so I added *high-potassium depolarising medium* (qualifier potassium).
- "relative RNA level of tissue-specific genes": `expressed_as` is left out because the reference is not stated.

**Possible reader issues (record not changed)**
- F4ef/F4g, dopaminergic differentiation factors: the reader wrote "sonic hedgehog + FGF8". The Supporting Information protocol also uses SB-431542, LDN-193189 and CHIR-99021, and adds TGFβ to the day-12 medium; TGFβ is missing from the supplements value too.
- F4h: KCl is recorded both as `treatment` and inside `measurement_medium` ("40 mM KCl medium"). That is one exposure in two fields.
- `hipsc_coating` "omentum hydrogel": the cells are encapsulated in the gel for differentiation. The same gel is also the `substrate`, so the coating value may duplicate substrate.

**Ids not found**
- Sonic hedgehog and FGF8 are not in ChEBI, so I adopted own terms for them in differentiation_factors. The Edri omentum iPSC lines are not in Cellosaurus, so they got an own term too.

## Formula agent

- **Few derived quantities, and almost no inputs.** The paper prints values for few derived quantities, and their inputs
  are never printed. Bar heights are unread (`no_points`), and there are no data or readings files. So every derivation is
  *cannot check*. They are written so that the completeness list shows each normalisation and each unstated method.
- **Fig. 2d vs Fig. 2e normalisation.** The Methods describe a double normalisation, first to the negative control and then to
  the positive control, per donor. The Fig. 2d legend says the values are normalised to naive pig tissue, which is the same ratio.
  The Fig. 2e legend says "normalized to each individual cell number before exposure", which is a different denominator. I
  used each legend's wording as the formula, with the other version as a labelled alternative. The Fig. 2e donor-to-donor P
  compares groups that each have their own denominator, so the P is not invariant to the normalisation.
- **Conduction velocity as a named quantity.** I treated "conduction velocity" as naming `conduction_velocity_def`, the
  same way "fold change" names its formula. The paper gives no distance or times, only a heat map at 100 frames/s. The
  printed "up to 8.57" is a maximum, not a mean.
- **Methods not stated → no formula:** DNA per tissue mass (Fig. S1a; implied only by the unit, and wet or dry mass is not
  stated), % sequence variation (Fig. 2b/S3; the alignment and denominator are not stated) and the Alpha-Gal % of field (Fig. 2a).
  None of them has a printed method, so I made no proposals.
- **Not written:** the FACS % positive values (a count fraction, which is a measured output, not a stated calculation; given
  only a bound) and the RNA-seq "RPKM fold change" (Supplement; no values in the record; the data are in GEO).
- **Observation for code:** COL1A2 prints 6% in Fig. 2b, but the text says COL1A2 and COL3A1 have "more than 6%".
  The two printed values of one quantity disagree in their wording, and `fraction_bounds` passes both.
