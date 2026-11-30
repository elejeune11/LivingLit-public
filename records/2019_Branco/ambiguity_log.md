## Record reader

- **RNA-seq differential expression as items.** No rule says how to record a transcriptomic paper. Chosen: one pair item for each gene the text names for a comparison (3D vs 2D on a day, 3D-D0 vs hiPSC seeding). Each carries the DESeq2 test and the padj < 0.05 threshold from the table captions. Where the Table S3 heat-map sheets list the gene, the item also carries its log2FC as a from-data value; otherwise it carries a `stated_direction`. Genes shown only in figures and not named in the text (volcano plot, heat maps, Fig. 2G) are not itemised.
- **Left out as analysis/model outputs:**
  - PCA (Fig. 2B, 3A; PC variance percentages)
  - GO enrichment (Fig. 2C, 2F, 3B; S2D; S3C)
  - Venn counts (S3A, S3C)
  - correlation plots (S2A)
  - glycolysis heat map (S2E)
  - the quadratic model of the factorial design (Fig. 1C; S1C, S1D; the optimum "289 ± 12 µm, 10.8 ± 0.5 µM, 50–66%")

  Claims that rest on them have no items (C_quadratic).
- **Not itemised because the comparison is unclear:**
  - CACNA1C and CXCR4 "upregulated in 3D-D0 aggregates": the reference group is not named.
  - MT genes "during the first days of 3D cardiac differentiation": no comparison given.
- **Table S2 (MOESM3) not used.** Its DE lists give Ensembl IDs only. Locating the named genes would need an outside ID mapping, so it is in `not_used`. Table S3's DE list has the same problem; only its heat-map sheets (which have gene names) feed values.
- **Table S1 (MOESM2)** is used only for:
  - the hiPSC-seeding group's anchor (its column header);
  - an n pointer (sample columns).

  The per-sample CPM could feed data rows for the figures/data reader.
- **Pre-differentiation period (1, 2 or 3 days of 3D hiPSC culture before D0)** is the paper's main manipulated variable in S1F and 4B, but no field holds it. Written as group `other_conditions`. Code will therefore see S1F as a contrast on seeding density only, and F4B as having no context difference. A field for "pre-differentiation/aggregation duration" is wanted.
- **ROCK inhibitor Y-27632 during 3D aggregate formation** is written as `other_conditions` on 3D groups and units. It is not a compared treatment or a routine medium supplement, and 2D is not said to get it.
- **2D vs 3D groups** differ in several stated fields (platform, substrate, confluency, seeding density, dissociation reagent, CHIR99021 concentration 6 vs 11 µM). They are written as stated, so code will flag these pairs as confounds. That is a property of the paper's design, not a reading choice.
- **Cell line.** Stated only for the factorial optimisation (DF6-9-9T.B, Fig. 1B, S1A) and the validation (Fig. 1D). For every other unit, including S1F and 4B (which may be "optimization experiments"), `cell_line` is "not stated". The paper never says which line was used for RNA-seq or Fig. 3–4.
- **Genotype "healthy control line"** is given to DF6-9-9T.B ("collected from healthy donors") and F002.1 A.13 ("healthy female donor"). iPSC6.2 is "not stated".
- **differentiation_factors "CHIR99021 + IWP-4"**: no quote of 30 words or fewer holds both names. The value is anchored on its own context object (an IWP-4 quote), and the CHIR99021 qualifier has its own context anchor.
- **Seeding densities as cells/aggregate** (S1A table, S1F schematic) appear only in images. Their context anchors are `kind: unit`.
- **Approximate values.** The paper uses "±" to mean "approximately" ("±70%", "±6%", "±20%", "±50%", "±1,456 µm2", "±0.45", "FC ± 2.7"). They are recorded as printed. Code will not treat them as approximate (it knows "~", "≈" and "about").
- **Significance marks.** Asterisks are never given a threshold; only the Fig. 1 legend defines n.s. as p > 0.05. Every asterisk pair is "significant, threshold not stated".
- **Fig. 2E marks** were read from a low-resolution page view (no crop render was allowed). Each panel shows three brackets with marks. The 2D-D0 vs hiPSC-seeding pairs are recorded as significant, but the text does not discuss them.
- **Fig. 4D** gives 2D CD90 and CALP values in the text without a day. Taken as D15 from the panel.
- **Fig. 4H–J**: the legend says "mean", yet the text prints 20.6 ± 1.6 and the bars have error bars. The spread is recorded as "not stated", with a suspected error.
- **Suspected errors recorded:**
  - Fig. 1D aggregate size printed as "290 µM"
  - text names TNNI3 as "TNN13"
  - Table S1 caption gives hiPSC-seeding triplicates, but n = 2 in the Fig. 2B legend and the sheet
  - Table S3 caption has "3D-D5 vs 3D-D5" and "3D-D9 vs 3D-D9"
  - ATP1A2 (D5) and COL9A1 (D20) are named in the text but absent from the heat-map sheets
  - patch-clamp day: 30–35 in the Fig. 4K legend, day 30 in Supplementary Methods
- **Not recorded as suspected errors (noted here):**
  - Fig. 2D and 2G legends say "Adjusted p-value > 0.05" where < 0.05 is meant elsewhere.
  - Main Methods give B-27 minus insulin "day 0 to day 6"; the supplement says "day 0 to day 7".
  - Main Methods give 3D CHIR99021 as "3–18 µM"; the factorial range is 4–18 µM.
- **Qualitative image observations** are items without values: CD31 (3H, 4E), Cx43 (4G), SMA prevalence (3I) and AP traces (4K). APD50/APD90 are said to be analysed, but no values are printed.
- **Fig. 3F and S1E time courses** have no printed values or tests. They are measurement items over day groups.

## Vocabulary agent

- **Flag, not a context:** `time_point` "hiPSC seeding" (Fig. 2E group hiPSC) is a group name, not a time; `time_point` holds numbers or *baseline*. The reader may want `day_of_measurement` (seeding is day −2) or *not applicable*.
- **purity_method** "cardiac troponin T (cTNT)" names a marker, not a method. It is mapped to *marker staining, read-out not stated* with marker cTNT, not filled with flow cytometry from the evidence methods. The reader may want to restate it as flow cytometry for cTNT.
- **Gene expression** (60 genes): each wording is mapped to *gene expression* with `gene`. `normalised_to` is left out, because one wording is qRT-PCR to GAPDH in some figures (S1E, F2E, F2H, F3F, S3B) and RNA-seq log2 fold against 2D in others (F2rna, F3rna); the values carry their own. Only TNNI3 (one item, "normalized to GAPDH and TNNT2") carries `normalised_to`. It could arguably be a ratio of two genes' expression (TNNI3/TNNT2); I kept it as one gene.
- **"Nodal signalling gene expression"** is mapped to *expression of a gene set* (gene_set: Nodal signalling). The paper does not list which genes it means.
- **"cardiomyocyte yield per plate"** (20–25 million CMs per AggreWell800 plate) is mapped to *cell number per differentiation batch*, reading one plate of many aggregates as one batch. *Cardiomyocyte yield per input hiPSC* does not fit, because it is a ratio.
- **"cell loss"** (±20 % from D15 to D30 in 3D; ±50 % in 2D) got a new root measure, *cell loss*, with a standing key. As a % change in cell number it would read with the wrong sign, and it is not cell death.
- **"SMA+ cell prevalence"** (Fig. 3I) is judged from images only. It is mapped to *marker-positive cells* (marker SMA), though no fraction is printed.
- **"sections"** is mapped to *cryosection*, because the Methods describe cryostat sections of gelatin/sucrose-embedded aggregates.
- **Cell lines:** iPSC6.2 is a synonym of CVCL_RM92 (CBiPSC6.2): the paper calls it the Gibco Human Episomal iPSC line (Burridge et al., 2011), already under that id. F002.1A.13 has no Cellosaurus entry, so it is an own term.
- **Record wording:** the record writes "DF6-9-9T.B" for every unit, while Fig. 1D prints "DF6.9.9 T.B". "roundness" is mapped to *cell roundness index* but not added as a synonym, because it is broader than that term (construct outline roundness also exists).

## Formula agent

- **Nothing can be rebuilt.** No `data.yaml` or `readings.yaml` exists and every derived item's inputs are unprinted, so all 97 derivations are *cannot check*; only the 30 bounds run (26 consistent, 4 cannot check because "±20", "±50", "±6" are printed with "±" meaning approximately).
- **qRT-PCR "normalized to GAPDH and relative to day 0"** is taken as a named operation, (x/g)/(x0/g0), mapped to `ratio_of_products`; 2^-ΔΔCt (`fold_change_from_ct`) is the usual route but not stated, so it is a labelled alternative with its two efficiency assumptions reported *not stated*. Fig. 2E/2H say only "normalized to GAPDH" (no reference group) → `ratio_def`. The Fig. 3F legend is split by a page break, so its anchor quote is the identical S3B wording, found elsewhere in the supplement.
- **TNNI3 "normalized to GAPDH and TNNT2"**: how two reference genes enter is not stated → no formula, two alternatives.
- **DESeq2 log2 fold changes** (F2rna, F3rna, 62 items): "Log2 FC" names a ratio, but the values are DESeq2's GLM estimates, not log2 of a ratio of printed means; written as *no formula* (software only, no DESeq2 citation in the record). If CPM data rows are added later, a log2 ratio of mean CPM would not equal them, so I did not map to a closed form.
- **Percentages of positive cells** (flow cytometry, Ki67+, binucleated) treated as measured fractions, given `fraction_bounds` only; they are count ratios, but no counts are printed.
- **Cell loss** mapped to `relative_decrease` from "decrease in total cell number (±20% of cell loss)"; for the 2D ±50 % the reference time is not stated.
- **Specific rates, CM yield per plate, roundness**: no formula stated; alternatives written (q = ΔC·V/(N·t), Ntot·f, ImageJ 4A/(π·major²)).
- **S2F yield** ΔLac/ΔGlc (`ratio_def`) has no printed value; a reading of S2F would make it checkable against the ratio of the two rate panels (an alternative).
