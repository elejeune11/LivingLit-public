## Record reader

- **What the Fig. 1B, 1E–G asterisks compare.** The Methods say repeated measures 1-way ANOVAs were used for
  datasets with multiple parameters (beating frequency, force), which would compare treatment days within a
  group, but the panels plot two curves (control, arrhythmic) and the Results sentence reads as a comparison
  with time-matched controls ("When compared to time-matched controls..."). I recorded each asterisked day as
  a pair of the arrhythmic against the time-matched control group, with the day in the item's context.
- **`disease_model` for a drug-induced model.** The spec asks for each group's own disease status (a control
  is `none`), but here the arrhythmia is produced by the medium that the `treatment` field already records, and
  the arrhythmic phenotype only exists from about day 2. Writing it per group would both duplicate the
  treatment fact and make every control-against-arrhythmic pair a confound. I put
  `disease_model: acquired cardiac arrhythmia` in `default_context` (the study's model) and left the per-group
  difference entirely to `treatment`.
- **Time is in item context, not in groups.** Levels of a number are meant to be groups, but every printed test
  here is between the two arms at one matched day (not along time), so I kept groups as the arms and put
  `day_of_measurement` on each pair item, with the day as the `x` of the figure points the figures reader will
  read. Fig. 1I is the exception: its letters compare treatment days, so there the days are groups.
- **Media and supplements across two phases.** The paper gives a remodelling medium (StemPro-34 with five
  supplements) and a treatment medium (DMEM no glucose with B-27 minus insulin, HEPES, carnitine, creatine,
  taurine, NEAA, ITS, glutamine, antibiotic-antimycotic). `cm_medium` holds the remodelling medium (with a note)
  and `supplements` holds both lists in one set, because the field has one value per record and both are
  stated; no single ≤30-word quote covers the whole set, so that value carries its own anchor (the StemPro
  sentence) rather than a `context_anchors` entry whose quote must hold every word.
- **Composite treatments.** For the drug and reversal groups no one quote holds every member of the set
  (arrhythmogenic medium + drug), so those values carry their own anchor on the context object instead of a
  `context_anchors` entry. Their doses are anchored individually.
- **Glucose and galactose as `treatment`.** They are energy substrates, which would normally be `supplements`,
  but they differ between the compared arms, so I put them in `treatment` with their doses as qualifiers. The
  arms therefore differ in MBCD, fatty acids and sugar at once, which is what the paper varied.
- **Day wording.** All days in this paper count from the start of treatment (day 0 = day 8 post-seeding, after
  7 days of remodelling), so I wrote `day 5 post-treatment` rather than `day 5` to keep it apart from a day of
  culture. Days read off an axis carry a `unit`-kind anchor.
- **`>50%` in Fig. 5.** The sentence puts "(>50%)" after "connexin 43, and N-cadherin expression"; whether it
  applies to N-cadherin alone or to both is not stated. I attached it to the N-cadherin item with a note rather
  than copying it to both.
- **Fig. 6 legend letters.** The legend letters D–I differently from the printed panels (legend (D) beating
  frequency, printed (D) mean wavefronts per frame); the Results text follows the printed panels. Recorded as a
  cross-reference and as a suspected error on one item, with a note on each affected unit. Nothing was
  corrected.
- **Fig. 1I n.** The legend prints N=3, n=3 and the panel prints n = 6; both are recorded, the disagreement as
  a suspected error.
- **Second cell line.** The hESC-CM (cell line 2) results live in Supplemental Fig. 3, which is not in the
  paper's folder, and the Discussion cites Fig. 1B and C for them although that legend says cell line 1. I made
  no unit for them; the two claims that rest on them are judged "cannot judge" on presence.
- **Fig. 2B and C left out.** The monolayer isochrone maps validate the two-camera set-up rather than measure
  the tissues, and including them would have forced `platform`, `substrate` and the cell fields out of
  `default_context` into every unit. Logged here instead.
- **Asterisks in Fig. 1.** That legend states no threshold, so the Methods' paper-wide threshold is written with
  its source ("*p<0.05 (Methods)"), including where the panel shows "**". Figs. 3, 5 and 6 state their own
  thresholds and are recorded as printed.
- **Not recorded.** The iCell plating medium (48 h) and the female sex of both lines have no field and did not
  fit `other_conditions` of any single unit; the Methods' "Y-27632 (10nm)" looks like a unit error for a ROCK
  inhibitor concentration but is kept as printed as a `substrate` qualifier.

## Figures and data reader

- **Fig. 3B (unit F3B) not read.** Released data: none (the only supplementary file, mmc1.zip, holds videos and
  is in `source.not_used`). The figure is one raster image on main.pdf p. 7 (embedded JPEG at about 300 dpi,
  no vector objects). Each panel (wavefronts per frame, conduction velocity, cycle length) plots each tissue as
  a marker joined by lines across Baseline, Lidocaine and Lidocaine + Isoproterenol. In every group the markers
  overlap each other and are crossed by the paired lines: the CV baseline (about 0.55–0.75) and the CL Baseline
  and Lidocaine + Isoproterenol groups are solid stacks. No mean or error bar is drawn. Under the raster rule
  (points only when every marker stands alone, otherwise the bar only), the panel gives neither, so I wrote no
  script and recorded it under `no_points` with this reason. Points *are* plotted, so `no_points` is a stretch of
  its meaning; a `not_readable` slot would be more accurate (shared-part gap).
- **n looks inconsistent (by eye only, not a result).** The legend prints N=3, n=3 (9 tissues?), but the
  wavefronts panel seems to show about 14 baseline lines and only about 6 Lidocaine + Isoproterenol markers, so
  not every tissue may have received isoproterenol. The record's n for the iso items may not hold; worth a
  look from the record reader.
- **Fig. 3C (unit F3C, flecainide) not read.** No released data or table gives these values (mmc1.zip: videos
  only). Same raster image as 3B: three panels of paired Baseline–Flecainide lines per tissue; markers overlap
  each other and the lines (CV Flecainide shows about 4 distinct markers, CL Baseline one merged cluster) and no
  mean or error bar is drawn. Recorded under `no_points` (same `not_readable` gap as F3B); no script written.
  By eye only (not a result): marker counts per column look below the legend's 9 tissues, so the printed n
  cannot be checked from the figure.
- **Fig. 3D (unit F3D, propranolol) not read.** No released data or table gives these values (mmc1.zip: videos
  only). Same embedded raster JPEG as 3B/3C (p. 7): three panels of paired Baseline–Propranolol lines per tissue;
  markers overlap each other and the lines (CV Baseline and Propranolol and CL Baseline are merged clusters) and
  no mean or error bar is drawn. Recorded under `no_points` (same `not_readable` gap as F3B); no script written.
  By eye only (not a result): the wavefront panel seems to show about 10 lines against the legend's N=3, n=3
  (9 tissues?), so the printed n cannot be checked from the figure.
- **Supplemental Fig. 5A–B (unit S5, apoptosis and BNP) not read: the figure is not available.** The record lists
  Supplemental Fig. 5 under `source.missing`; main.pdf (13 pages) has no supplement and mmc1.zip holds only the 11
  .avi videos. No released data or table gives the S5_bnp arr/ctrl values either. Recorded under `no_points` so the
  unit is not dispatched again; whether the figure plots individual points is unknown, so this is the same
  `not_readable` gap as F3B (a missing-source reason, not a "no points" finding). Re-open S5 if the supplement is
  obtained. No script, readings or data rows written.

## Vocabulary agent

- **`platform` "heart-on-a-chip" mapped to *microwell chip with two flexible PDMS rods*.** The paper cites
  Mastikhina et al. (2019) for the device and describes microwells with two deflectable 1:30 PDMS rods, which is that
  term's definition. "heart-on-a-chip" was deliberately not added as a synonym: other papers use the phrase for quite
  different devices, so a synonym would be broader than the term.
- **`time_point` "endpoint" flagged *placeholder*.** The reversal panels say "at endpoint" and the record leaves
  `day_of_measurement` "not stated" for those groups, so no time can be read. Nothing was inferred from the 5+5-day
  or 5+9-day protocols. The re-read job may find the day in Fig. 6A's timeline.
- **The reversal group's sequential treatment was mapped, not flagged.** "MBCD + … + galactose for 5 days, then MBCD
  + glucose for 5 days" is one group with one exposure history, so it is mapped to the union of both media with a
  note; the order is not carried by terms. The spec's *several conditions* flag is for a value naming several groups,
  which this is not — but a sequential exposure has no form of its own, and the union reads as if both media were
  given at once. Worth a decision.
- **`treatment` "… + anti-arrhythmic drugs" flagged *several conditions*.** Supplemental Fig. 4D pools lidocaine,
  flecainide, propranolol and amiodarone, and the record notes which drug each point comes from is not stated. The
  flag drops the MBCD/fatty-acid part of that value too, which is the rule (a flagged value carries no terms).
- **"dose-response of the anti-arrhythmic drugs" flagged *several measures*.** Four drugs and two readouts (visual
  synchronicity and contractile force) in one stated measure; the supplement is missing, so neither dose axis nor
  response can be named.
- **BSA has no `treatment` term.** "BSA-ligated fatty acids" is mapped (through a new synonym) to ChEBI *fatty acid*
  (CHEBI:35366) alone. Bovine serum albumin exists only as the own term `supplements:bovine_serum_albumin`, and own
  terms cannot be given a second field (only ontology ids can), so the carrier is recorded in the ambiguity log
  rather than in the mapping. A ChEBI id for BSA was searched for ("bovine serum albumin", "serum albumin") and none
  fits.
- **"relative expression" of Collagen I/III, Cx43 and N-Cad.** Mapped to *protein fluorescence intensity* with
  `expressed_as: normalised` and no `normalised_to`: the axis says "relative expression" and the method gives
  intensity per µm², but what the values are divided by is never printed.
- **"colocalization of Cx43 and N-Cad" needed a new term.** The method is a count of overlapping pixels, which is
  neither the by-eye parent (*co-localisation of two immunostained proteins*) nor a fraction coefficient
  (*co-localisation coefficient*), so `measure:colocalised_pixel_count` was added under the parent.
- **GSEA results needed a new categorical term.** The four Fig. 4 items report that named gene sets "were enriched",
  with no score; `measure:gene_set_enrichment_call` was added, with the printed set names as the `gene_set`
  qualifier. Each item names several gene sets; they were kept as one mapping (one analysis, several sets) rather
  than flagged *several measures*. The KEGG item is *functional enrichment p-value* because the panel plots
  −log10(adjusted p-value) of KEGG terms.
- **Fig. 2D–E mapped to *arrhythmia incidence*.** "fraction of tissues with a difference in wave propagation signal
  between top and bottom surfaces" is a fraction of tissues with a stated outcome, which fits that term's definition,
  but the outcome is a transmural propagation difference rather than an arrhythmia as such. If a *transmural
  propagation difference* measure is wanted, this mapping should be revisited at the next checkpoint.
- **"apoptosis" (TUNEL) mapped to *marker-positive cells*** with `marker: TUNEL`, following the scope note of
  *cell death*, which sends apoptosis read from a marker stain there. No number is printed in the main text.
- Nothing in the record looked wrongly recorded to this agent; the suspected errors it already labels (Fig. 6 panel
  letters, the F1I n) are not vocabulary matters.

## Formula agent

- **The active-force equation written as two steps.** Methods 2.3 prints one equation, Active Contractile Force
  (nN mm-2) = [rod calibration f(xa+xp) - f(xp)] / CSA. I wrote it as `F6H_force.rod_force` (the numerator,
  no formula: an empirical calibration cited to [16] whose coefficients have unstated units) and
  `F6H_force.stress` (s = F/CSA, `stress_def`, library-consistent), so the division could be checked. The brief
  asks for the paper's formula as one equation; a one-step version would have had to be `no_formula` and lost the
  stress_def check. How CSA is obtained from the measured width is not stated (a circular CSA is a labelled
  alternative only). A quantity named "force" printed in nN mm-2 is a stress; noted, not corrected.
- **Inputs on the derivation's own item resolve to its output.** For between-group ratios (pt_fold, drop_ncad)
  an `item:` input pointing at the same item picked up the printed output itself (rebuilt 1.0 fold, 0 %,
  and a spurious *inconsistent*). There is no input form for "item X, group g" without data or readings, so the
  group means are `not_stated` with the group named in a note. The spec could allow `item` + `group` on an input.
- **"2-fold higher".** Recorded as ratio arr/ctrl = 2 (`ratio_def`), with the relative-increase reading
  (arr = 3 x ctrl) as a labelled alternative.
- **14.3 ± 2.6 % of n = 7 tissues.** 1/7 = 14.29 %, matching the mean, but the ± says the percentage is averaged
  over replicates (N=3); the count is not stated, so the step is f = k/n with k not stated and aggregation not
  stated. I did not enter k = 1 as an alternative because it would be read back from the printed value.
- **Passive tension / passive force formula not stated.** Only the active equation is given; the calibration at
  xp alone (with and without /CSA) is a labelled alternative.
- **Conduction velocity mapped to `conduction_velocity_def` with every input not stated** (BrainVision computes
  it); mean wavefronts per frame, cycle length, beat rate, capture range and the colocalised-pixel count are
  treated as measured, not derived. Relative expression (intensity per μm2, relative to an unstated reference)
  is `no_formula` per item.
- Nothing printed allows a rebuild: there are no readings or data for this paper, so every derivation is
  *cannot check* apart from symbolic library consistency and three fraction bounds (all consistent).
