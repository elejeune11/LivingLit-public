## Record reader

- **Group kind for cultured heart slices (the biggest judgement here).** Every experiment except Fig. 1 is a cultured
  300 μm slice of an adult pig or human heart. By the spec's definition that is `kind: native tissue` (adult heart), and
  the brief forbids choosing a kind to control inheritance, so I wrote `native tissue` for all slice groups and gave each
  group its own stated context. The consequence is that code labels all 30 slice pairs *against benchmark*: the paper's
  drug-against-control contrasts (its whole content) produce no contrast and no computed direction (`directions: stated 6,
  not available 29`). The spec's rationale for the benchmark rule is a pair of an engineered group with a native one; a pair
  of two native groups from the same source, each stating its own context, is a case it does not cover. Worth a decision:
  either treat a drug contrast between two benchmark groups of one unit as a contrast, or add a kind for native tissue that
  this paper itself cultures and treats.
- **Fig. 2a asterisks.** The legend prints "One-Way ANOVA test ... *P < 0.05 compared to the control", so the asterisks mark
  post-hoc pairs. Fig. 2a is a raster image, no bar value is printed, and which bars carry an asterisk can only be judged by
  eye, which is not a result. I wrote one omnibus item over the ten groups rather than invent the printed pairs. If the
  figures reader can resolve the asterisks, this should become one item per marked pair.
- **One unit per figure, except Fig. 7.** Fig. 2 (MTT + immunofluorescence) and Fig. 3 (calcium + impedance) each mix two
  measurements of the same treated slices, so I kept them as one unit each. Fig. 7 mixes two experiments with different
  durations and n (optical mapping at ~24 h, n = 7; CAGE, n = 3), so it is split into `F7bc` and `F7df`.
- **Fig. 7a (donor table) is not a unit.** It is a table of donor characteristics inside a figure, with no measurement, so I
  carried it as context (`donor_age: "28 and 70 years"`, from the text sentence) rather than as a table unit. The per-donor
  sex, age and cause of death are inside the image and are not recorded.
- **`default_context` is empty.** The only unit with engineered groups is Fig. 1; every other group is native tissue and
  inherits nothing, so nothing holds "for the whole paper". All hiPSC-CM fields sit in unit `F1`.
- **α-MHC-blasticidin cassette: `purification` or `transgene`?** The sentence describes how cardiomyocytes were enriched, so
  I put it in `purification` and left `transgene` not stated. It is also literally an introduced construct; one stated fact,
  two candidate fields.
- **`pacing` carries two different things.** Slices are stimulated at 1.2 Hz/10 V throughout culture and at 1 Hz (20 V for
  calcium) during recording. I used the culture value for units with no stimulated measurement (F2, F4-F6) and the recording
  value for F3 and F7bc, with the voltage as a qualifier. The field cannot hold both at once.
- **`platform` vs `preparation` for slices.** I wrote `platform: "heart slice biomimetic culture system"` and
  `preparation: "300 μm thick heart tissue slices"` (human: "human cardiac organotypic slices"). The two wordings overlap;
  no other pair of fields fits a tissue slice better.
- **hiPSC-CM `platform: "plates"`** is thin, but the paper says only "seeded on fibronectin-coated plates"; "fibronectin"
  is in `replating_coating`, so the platform keeps only the word that is left.
- **Trastuzumab doses are printed two ways**: "1 μg, 10 μg and 100 μg" (Methods, figure labels) and "1 μg/mL, 10 μg/mL and
  100 μg/mL" (Introduction). I used the Methods/figure wording for the group qualifiers and left the Introduction wording in
  the citation anchor; neither is corrected.
- **Qualitative items.** Several Fig. 2 and Fig. 3 items have no test, no n and no printed value ("disrupted connexin-43
  localization", "severely disrupted calcium homeostasis"). "Disruption" is not a direction, so those items carry no
  `stated_direction`; only the ones worded as a decrease or an abolition do.
- **Gene counts in volcano plots** (264/419, 335/137, 182/46) are text inside raster images: recorded as values with a
  `kind: unit` anchor. The 1433/2172 CAGE counts are printed in the running text as well, so they are written twice.
- **GO term P values** are plotted (-log10 P) inside the bar charts only; no GO item carries statistics, which is why the
  gene-expression claims are judged *cannot judge* on support.
- **Model outputs**: none in this paper.
- **Supplementary movies 1-10** are named by the text and are not in the folder; the calcium items rest partly on them, so
  they are in `source.missing`.

## Figures and data reader

- **F7bc → Fig. 7c (`figures/F7c.py`, raster, journal_version.pdf p. 11).** No released data; the only data-like file is
  the supplementary-methods .docx (methods text). Each group's points are drawn over its box plot, but no dot stands
  alone. Control's 7 dots sit on or touch the box, whisker and cap lines. DOX shows only 3 dots for the legend's n = 7, so
  at least 4 are hidden in the box band. Under the raster rule, no points were returned and both groups are
  `countable: false`. Counted points vs printed n: none counted. As a result F7_cv stays *cannot check*: no check can be
  run from box-plot lines.
- **What was read.** Box-plot lines, in m/s, calibrated from the 4 y-axis tick marks (0.0–0.3): Control median 0.1945,
  q1 0.1647, q3 0.2241, whiskers 0.1391–0.2498; DOX median 0.0897, q1 0.089, q3 0.0904, whiskers 0.0601–0.1391.
- **DOX drawn as a box plot (judgement).** DOX has no visible box. It shows one thick red band about 8 px tall at
  300 dpi; every single line is about 5 px. Its caps have the same width as Control's (62 px). I read the band as a
  collapsed box (q3 at its top, q1 at its bottom, median inside) and not as a mean ± error bar. The legend says
  "Average transverse conduction velocity", which could instead suggest a mean, so this is uncertain.
- **Whiskers.** What the whiskers mean (min–max or something else) is not stated. Several dots lie on the caps, which is
  consistent with min–max.
- **Shared parts.** The tick labels are raster text, so `tick_marks()` finds no words. Tick values are hard-coded in
  the script from the printed labels, and their positions are found from the tick strokes.

## Vocabulary agent

- **"contractile force amplitude" is an impedance signal.** The paper calls the Fig. 3c readout contractile force amplitude,
  but it is the amplitude of a CardioExcyte 96 impedance recording, not a force. It is mapped to a new measure,
  *impedance contraction amplitude* (dimension resistance), and not to *twitch force*. It is not flagged: the stated
  measure is one thing, but its name does not match what was recorded. A reviewer might prefer *twitch force*.
- **"cardiomyocyte structure"** is mapped to *protein staining* with protein "connexin 43 and troponin T", which is the
  item's method. This is one judgement of two stains read by eye, so *several measures* was a possible flag.
- **"calcium homeostasis"** names no quantity. A new measure, *calcium handling, quantity not stated*, was added for it,
  like *contractility, quantity not stated*.
- **"downregulated genes" (F5) and "downregulated angiogenesis-related genes" (F6)** are mapped to *functional enrichment
  p-value* (GO, downregulated genes), because Figs. 5b and 6b are GO term bar graphs. The measure wordings on their own
  sound like gene-set expression.
- **"hierarchical clustering of differentially expressed genes"** is mapped to *clustering of samples*, because the
  finding is that the sample groups cluster apart. The heat map also clusters genes.
- **"recovery solution"** has a recipe that contains 10 mM BDM, an excitation–contraction uncoupler that matters for
  comparisons. A new term, *slice recovery solution with BDM*, was added. No synonym was added, because other papers'
  "recovery solutions" may have other recipes.
- **"maintenance medium"** (iCell cells, "following vendor recommendations") is mapped to *hiPSC-CM supplier's
  maintenance medium, product not named*, not to *iCell Cardiomyocytes Maintenance Medium*, because the product is not
  named.
- **Platform.** "heart slice biomimetic culture system" → *native heart tissue* with the format qualifier. The same text
  covers pig slices (age not stated) and adult human slices, so the age child terms could not be used.
- **Split request.** In "human cardiac organotypic slices" (preparation), the word "human" belongs to species. It agrees
  with the group's species, so it is a split request and not a contradiction.
- **Supplements.** The per-component amounts (1×, 10 %, 5 ng/mL, 10 ng/mL, 2×) cannot go in the flat mapping qualifiers
  of a five-term set, so they remain only in the stated text. ITS was not found in ChEBI and was added as an own term.
  "FGF-basic" was added as a synonym of CHEBI:760509 (human basic FGF), although the paper does not state the species of
  the FGF.
- **Possible record issues (not fixed).** Trastuzumab doses are recorded as `concentration: "1 μg"` (and 10 μg,
  100 μg). These are masses, not concentrations, so no concentration qualifier was declared on CHEBI:231601. The F7_cage
  values give 1433 and 2172 genes as per-group counts ("Control-specific" / "DOX-specific"), which fits the measure
  *number of differentially expressed genes* poorly. In F3, the impedance items have `temperature: "37 °C"` but the
  calcium items do not.

## Formula agent

- **Nothing can be rebuilt.** No derived value is printed and every input (F, F0, OD, tissue weight, interpixel distance,
  activation times) is unprinted, so all four derivations are *cannot check*. The F7c box-plot readings are the CV output,
  not inputs; `output:` only takes a value path, so readings of an output have nowhere to go in a derivation.
- **Fig. 2a percent.** The text gives OD/mg tissue only; the raster axis says "% change" while the control sits at ~100.
  Written as `no_formula` with two labelled alternatives (% of control, % change); the anchor cannot be the axis label
  because it is raster text.
- **MTT dilution correction.** "normalized to their dilution factor" does not say multiply or divide; left in a note.
- **Calcium amplitude chain.** Per-beat F/F0 (ratio_def), then a per-cell mean of 10 beats (mean_def). The F3 "calcium
  homeostasis" and "calcium transients" items also cite F/F0, but their measures name no quantity (or presence), so no
  derivation was written for them.
- **CV.** "using activation times and known interpixel resolution" is mapped to conduction_velocity_def; the actual
  method (two-site difference or gradient fit) is not stated; noted as an alternative without a formula.
- **Caspase "total integrated intensity"** (Fig. 1) is an instrument sum, not a stated formula; no derivation.
- No models used, so no assumption reports; no bounds (no printed fraction or percent value).
