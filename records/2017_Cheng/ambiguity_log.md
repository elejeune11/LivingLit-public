## Record reader

- **A paper that is mostly not hiPSC-CM work.** Only Table 6 (with Figs 6 and 7) uses iPSC-CMs; Tables 3, 4, 5, 7 use
  HEK293 cells, and the genetics, autopsy, immunofluorescence and co-IP parts use human or mouse tissue. The spec gives
  no kind for a heterologous expression line, so HEK293 groups are written as ordinary (`engineered`) groups with
  `cell_line: HEK293 cells`, and the field set's hiPSC protocol fields are *not applicable* for them. Human cohorts,
  autopsy hearts, tissue sections and mouse heart lysates are `native tissue` groups (they inherit nothing); the ExAC
  population rows are `other study` groups citing the ExAC database, which has no numbered reference in the paper, so
  the citation key `exac` is anchored to the Methods sentence that names it.
- **The variants are transfected, so they are `transgene`, not `genotype`.** VCL-WT, VCL-D841H, SCN5A, SCN5A-H558R and
  the empty vector are written in `transgene` with the paper's own labels ("VCL-D841H+SCN5A", "SCN5A-H558R+VCL-WT").
  `genotype` is left *not stated* for the transfected cells (the host line's own genotype is never described), and
  `disease_model` is *not stated* throughout: the paper never calls these cells a SUNDS model, and writing "SUNDS" for
  the D841H groups would have invented a second differing field and so a confound in every pair.
- **pH is carried as a qualifier of `measurement_medium`.** No field holds bath pH. Putting it in `other_conditions`
  would have left WT at pH 7.4 and WT at pH 7.0 differing in nothing, so each group states
  `measurement_medium: {value: "bath solution", qualifiers: {pH: "7.4" | "7.0"}}`; the stated intracellular acidosis
  ("extracellular and intracellular pH 7.0") is an `other_condition` on the pH 7.0 groups.
- **Direction of peak INa.** Peak INa is printed as a negative current density, so the paper's "29% decrease in peak
  INa" is an increase in the printed numbers. Claims asserting loss of function therefore carry
  `asserts_direction: up`, with a note; two claims whose items point in opposite printed directions
  (c_abs_ipsc, c_res_vcl_increase) carry no asserted direction.
- **iPSC-CM provenance.** The cells were bought from Cellular Dynamics International and "previously and extensively
  characterized"<sup>20,21</sup>: no line name, medium, differentiation protocol or purity is stated. `cell_line` is
  written *by reference* to citation 20, and every other protocol field of unit T6 is *not stated*. Nifedipine
  (0.001 mmol/L in the iPSC bath) is written as a `treatment`, not as part of the medium.
- **Which test, and spreads.** Tables 4–7 state "1-way ANOVA followed by a Bonferroni test"; Table 3 states no test, so
  its two-group items carry the Methods' rule as "Student t test (Methods)". Asterisks are written with the footnote's
  own wording ("*P<0.05 vs WT at pH 7.4"). The demographic 31.1±7.6 years is labelled SEM only because the Methods say
  data points are means and SEM; it is flagged as a suspected error (a demographic SD is as likely).
- **Values whose ± the extractors drop.** pdftotext renders "−145±16" as "1458"-style runs; quotes are therefore worded
  without the ± and minus glyphs, while the recorded values keep the printed signs.
- **n above the bars in Figs 4B and 6B** is stated to be the number of tested cells, but the glyphs do not extract
  reliably (Fig. 6B appears to show 7, 6, 8, 8 where Table 6 prints n = 17, 16, 8, 8). Nothing was recorded from those
  labels; the table n is used. A figures reader could check them.
- **Table 5's AS column** is headed "AS, %" with values 0.16–0.21 while the footnote calls AS a fractional amplitude;
  recorded as printed with a `suspected_error`.
- **What was left out.** Figure 1 (Sanger traces and cross-species conservation), Figures 3 and 8 blots and traces, the
  in silico predictions (SIFT, Polyphen2, CONDEL) and the ACMG classification carry no measurement or test, so they are
  not evidence items; Figures 3 and 8 are kept as units because qualitative co-IP items rest on them, Figure 1 is not.
  "Data not shown" statements (heart weights of non-carrier SUNDS cases, recovery from inactivation in iPSC-CMs) are
  not recorded.

## Vocabulary agent

- **Transgene tree for VCL and SCN5A.** Following the caveolin-3 precedent, wild type and variant are sibling terms
  (VCL-WT / VCL-D841H; SCN5A-WT / SCN5A-H558R) under generic parents ("VCL", "SCN5A") rather than a `variant`
  qualifier, because a mapping's flat qualifiers cannot say which gene of "SCN5A-H558R+VCL-D841H" carries which
  variant. Bare "SCN5A" and "VCL" are synonyms of the generic parents (here they mean wild type, but the paper says so
  only in the Table 3 title); a later paper's bare "SCN5A" will match the generic term. All transgene values now match
  by code.
- **HEK293 as a cell type.** CL has no HEK293 class; mapped to CL:1000497 *kidney cell* with `no_ontology_term`, as for
  293FT earlier. `cell_line` "HEK293 cells" became a synonym of CVCL_0045.
- **Flags.** `replating_coating` "precoated coverslips": *placeholder*; the coating is never named (coverslips are
  already in platform). Measures "heart weight and ventricle thickness" and "gross autopsy findings of the heart":
  *several measures* (Table 2 holds age, height, heart weight, LV/RV thickness and four valve circumferences).
- **Split request.** preparation "heart tissue (HT) lysates": "heart tissue" belongs to platform (the F3 mouse group's
  platform is not stated).
- **Genotype "D841H" (Table 2)** groups heterozygous and homozygous carriers; zygosity is left out of the mapping.
- **Co-IP items** are qualitative (association present or unchanged), with reciprocal baits; mapped to
  *co-immunoprecipitated protein level* without `bait`. A presence-type child term may be wanted if more qualitative
  co-IPs arrive.
- **Existing key gap.** The value key of `measure:late_current` (from an earlier paper) does not require
  `measure.expressed_as` / `measure.normalised_to`, though this paper's late INa is a % of peak INa; left for the re-map
  checkpoint.
- **Population-genetics measures** (allele frequency, Hardy–Weinberg deviation, genotype counts in a cohort) are outside
  the field's usual scope; added as root measures with loose keys. The `variant` qualifier is written "VCL D841H" even
  where the paper says "H841" or "H allele", so the three wordings compare as one. "Death age" went to a new child of
  *donor age* (*age at death*), not to *donor age* itself, because a sudden-death cohort's age at death is a disease
  phenotype.
- **AS** (slow fraction of recovery) got its own root term beside the existing fast fraction; edits cannot add a common
  parent above the existing term.

## Formula agent

- **Hardy–Weinberg expected counts (observation for code).** The printed expected counts do not follow from the
  model with the sample's own allele frequency (SUNDS: 117.3 / 2.4 / 0.2 printed against 110.2 / 9.6 / 0.21; controls:
  888.7 / 18.6 / 1.8 against 894.1 / 14.9 / 0.06), and no single q reproduces each triple. Yet the printed χ² values
  are reproduced by Pearson's statistic from the *model* counts (SUNDS ≈ 16.8 vs 16.78; controls ≈ 0.063 vs 0.063),
  so the printed expected counts look mistyped while the tests used the right ones. χ² sits in `stats.statistic`, not
  in a value path, so a derivation cannot output it; no Pearson χ² entry was proposed. Which q the paper used is not
  stated; the sample's own MAF was taken.
- **Odds-ratio 95% CI.** Method not stated; Woolf logit limits from 10/230 vs 15/1803 reproduce 2.321 and 11.769.
  Recorded as `no_formula` with labelled alternatives (code does not evaluate alternatives yet), no proposal.
- **"5-fold increase in risk"** reads an odds ratio as a risk ratio; recorded as `no_formula`.
- **30 % increase (T3)**: (−145 − −113)/−113 = 28.3 % (27.3–29.3 at printed precision) against a printed 30 %; code
  calls it inconsistent. The paper may have averaged per-cell values or rounded loosely; not stated.
- **Allele counts from genotypes** (10 = 6 + 2·2; 112 + 6 + 2 = 120; 894 + 15 + 0 = 909) are consistent but no formula
  is stated, so no derivation was written (the spec wants a stated formula or `no_formula`).
- **Fits.** Boltzmann V1/2 and k were written as derivations against `boltzmann_activation` / `boltzmann_inactivation`
  with every input not stated and no output (fit parameters are not outputs of the equation); this gives a symbolic
  check of the stated Boltzmann forms and assumption reports. The two-exponential recovery fit (τf, τS, AS) has no
  library entry: `no_formula`. Unsure whether fit parameters should be derivations at all.
- **Per-item, not per-group**, for the not-rebuildable steps (current density I/Cm, late INa % of peak, fits): their
  inputs are all not stated, so groups' inputs do not differ; no output named.
- **Spec gap:** a derivation's output cannot point at `stats` (χ², P), and `<item>.n` resolves in `value_at` but N for
  the control HWE sample (909) had to be a printed input.
