## Record reader

- **Which field holds the matrix design.** The groups differ by fiber layout (S-K single thick, S-N single thin, DH thick/thin, TH-K thick/thin/thick, TH-N thin/thick/thin). The paper frames this as mechanical load ("Different levels of mechanical load were achieved by fabricating the matrices with different fiber thickness"), so I put it in `mechanical_load`, using the paper's labels. Thick fibers are 10 µm and thin fibers 5 µm, with the same modulus. Those diameters sit in each unit's `other_conditions` and not as a stiffness qualifier, because they hold for every group.
- **Region within a tissue.** DH-K and DH-N are the two sides of one DH tissue. Edge, center, mismatch thick and mismatch thin are ROIs within one tissue. No field holds a measurement region, so I wrote them as `mechanical_load` qualifiers (`side`, `region`). Code then sees DH-K vs DH-N, and edge vs center, as contrasts on mechanical_load. They are paired regions of the same tissues, which the schema cannot say.
- **Asterisks above a single box (Fig. 2b, c, e, f, g).** No pair is drawn. The legend says which groups the mark sets apart (DH vs all, thick-edge vs thin-edge, S-N vs all). I wrote these as `compares: {condition, reference}` with `test_of: main effect`, which is the only pooled form the schema has. They are not factorial main effects: they are Tukey results summarised by the legend.
- **Fig. 2d brackets.** One bracket runs from S-K and one from DH, each to a sub-bracket joining TH-K and TH-N. I wrote each as a pooled {TH-K, TH-N} vs S-K (or DH) item and did not split them into pairs. No bracket to S-N is printed, although the text says "single and DH".
- **Fig. 4h bracket.** It has legs at S-K, DH-K and TH-K. I read p=0.0046 as S-K–DH-K and p=0.0068 as DH-K–TH-K (adjacent segments). It could also mean S-K vs TH-K.
- **Untested statements of direction.** Force and power (Fig. 4c, d, i, j) are mean curves with no significance marks, so their items carry `stated_direction` from the text with `p: not stated`. The same goes for "similar"/"comparable" statements about pairs without marks. The Fig. 4 legend says "no differences" in power for thin-dominant matrices, but the text says "sequential increase". I logged this as a `suspected_error` on those items, because an item has only one `stated_direction`.
- **p = 0.1107 (Fig. 3c)** is printed for "contractile velocities", so it is ambiguous between contraction and relaxation. I attached it to contraction velocity.
- **Table S2 decay rate and half-life** are fit parameters (one-phase decay; TH-K was fitted with a cubic and is not given). I recorded them as table values because every table is a unit. They could also be read as model outputs. Units are not stated, so I wrote "not stated".
- **The Discussion's order "S-N ≈ DH-N > TH-N > DH-K ≈ S-K"** runs opposite to the Table S2 decay rates. I marked it as a suspected error on ST2_contr_rate.
- **Table S1 energy** gives single values, with no n, spread or test.
- **Fiber elastic modulus 183.9 ± 11.7 MPa [21]** is a parameter of Equation 1, cited from [21]. It is not an evidence item. I kept it for the formula agent (c21 borrows_value).
- **By reference.** "The differentiation, purification, and cryopreservation … described in our previous publications.[21,24,45]" cites three papers, but `by_reference` takes one citation, so I used c21. I left hiPSC maintenance (medium, coating), purity and the cell line as "not stated", because that sentence does not cover them.
- **Things I did not infer.** The paper never says beating was spontaneous (unpaced), so pacing is "not stated". It never says what n counts, so replication is "cannot judge" on every claim. "Healthy wild-type (WT)" maps to the declared state `healthy control line`, with disease_model `none`.
- **Y-27632** was given at seeding and withdrawn the next day. It is in `other_conditions` and not in `supplements`, because it is not a routine addition.
- **Statistics mismatch.** The Methods say "One-way ANOVA with multiple t-test", while the legends say Tukey (Fig. 2, 4) or two-tailed Student t-test (Fig. 1, 3, S5). I used each legend's test. The Methods also say n is "more than 3 (n ≥ 3)", which is inconsistent with itself.
- **Fig. 4 legend** is garbled: the panel letters are misassigned and τ75 is described as "an increased trend of time decay for S-K compared to TH-K", which reverses the panel. I recorded this as cross-references and claims and corrected nothing.
- **Not units.** Fig. 2a, 4a, S1 and S3 are images. I made Fig. 2a, 4a and S1 into qualitative measurement items because claims rest on them. Fig. S2 (waveforms) and S3 (X/Y heatmaps) have no claim beyond illustration, so they are not units. Movies S1–S6 are not in the folder.

## Figures and data reader

**Unit F1 (Fig. 1d–f).** No released data and no table give these values; the paper's files are two PDFs.

- Read: Fig. 1d (S-K, S-N) and 1e (DH-K, DH-N) by `figures/fig1de_tissue_size.py`. The figure is one raster image
  (about 300 dpi), not vector. Each group is a dot plot (blue = thick, red = thin) with a mean line of the same colour
  and no error bar. Dots touch the mean line but not each other (closest centres 14.7 px apart; dot diameter about
  12.7 px), so they are counted. Each dot is found as a core that survives erosion wider than the line, and its centre
  is fitted as a disk with the mean-line rows left out. The y axis is calibrated from the six tick marks (0.0–2.5).
- Counts against the printed "n ≥ 4": S-K 5, S-N 4, DH-K 4, DH-N 4. The means of the read dots agree with the drawn
  mean lines (S-K 1.048 vs 1.049; S-N 0.964 vs 0.966; DH-K 1.423 vs 1.422; DH-N 0.645 vs 0.645).
- Printed p values: DH-K vs DH-N comes back from the readings at p 0.0022–0.0026 (printed p=0.0023). S-K vs S-N
  comes back at p 0.07–0.23 with a pooled t test (printed p=0.0254, *p < 0.05). The dots are read cleanly, so the gap
  is not a reading problem. It is left as the audit reports it.
- Not read: Fig. 1f (TH-K, TH-N). `figures-needed` does not list its groups for this job (the item has no printed
  p), and two TH-N dots near 1.15 overlap, so TH-N would not be countable. TH-K (4 dots) stands alone.
- Fig. S5 (unit S5, supplement p. 7): not read, recorded as `no_points`. It is one 96-dpi raster of box plots
  (min, max, median, quartiles) with dots overlaid in the box's own colour. In each edge–center pair, the dots of at
  least one group touch each other or the box outline and whisker ends. TH-K edge is a single merged blob, and
  several groups show fewer separate dots than the printed n ≥ 4 (e.g. 3 for DH-K edge in a). TH-K center, and
  DH-K edge in b, have dots that look separate, but their partner groups do not, so no item could be tested from
  points. Box statistics were not read (no check uses them). The supplement has no table and the paper releases
  no data for these velocities.

## Figures and data reader (F3)

- Read `fig3_local_velocity` (journal p. 5, vector): Fig. 3b contraction and relaxation, 3c contraction, 3d
  contraction and relaxation, 3g relaxation, the panels whose groups `figures-needed` listed. Each group is a box
  plot with one filled vector circle per point, so every point is counted exactly (no overlap problem in vector).
  Box statistics (median, quartiles, whisker ends) are read too; every median equals the middle point and every
  whisker end equals the lowest or highest point, as a min–max box plot should.
- Points per group (Thick / Thin): b contraction 6/5, b relaxation 6/5, c contraction 5/5, d contraction 5/7,
  d relaxation 5/7, g relaxation 7/7. All meet the legend's printed n ≥ 5.
- Not read: 3c relaxation, 3e, 3f, 3g contraction (their items print no P, so no check uses points).
- Record note: the F3 unit's n reads "n ≥ 4" while the Fig. 3 legend and the items print "n ≥ 5".
- F3g_relax_THN: P from the read points spans [0.032, 0.054] against the printed p=0.0416 / *p < 0.05, so the
  audit gives "close" (the interval straddles 0.05); the reading was not adjusted.
- No released data or table holds these velocities.

## Figures and data reader (F4cj)

- Fig. 4f (dF/dtmax) and 4h (τ75), journal p. 6: not read, recorded as `no_points`. All of Fig. 4 is one 300-dpi
  JPEG raster (no vector objects). Each group is a dot plot with mean ± s.d. lines. The dots lie on the error-bar
  stem and the mean and cap lines, and they touch each other. In 4h the three TH-K dots and the mean line merge
  into one blob, so F4h_tau_THK_DHK could not be tested from points even if the other groups were readable. S-K and
  DH-K dots in 4h overlap along their mean lines, and two DH-K dots in 4f touch. Means and s.d. were not read
  (no check uses them).
- No table in the main text or the supplement (Tables S1 and S2 cover energy and velocity decay fits) and no
  released data give upstroke velocity or τ75.

## Vocabulary agent

- Fibre matrices as mechanical load: the reader put the matrix designs (single thick/thin, hybrids) in `mechanical_load`.
  I kept them there: uniform matrices map to *auxotonic* with `fibre_diameter` (10 µm thick, 5 µm thin, from the
  Introduction's definitions), and hybrids to a new child *contraction against fibres of mixed stiffness* with the
  arrangement as a qualifier. Mapping the diameters from the Introduction's definition is a judgement.
- `double-hybrid` (Fig. S1) and `thick/thin` (Fig. 1 onwards) name the same design in two wordings; both map to the
  same term and arrangement, not flagged. `triple-hybrid` (Fig. S1) pools TH-K and TH-N, so it has no arrangement.
- `region` (edge, center, mismatch regions) is recorded as a `mechanical_load` qualifier; it is where in the tissue the
  measure was taken rather than a load, so the reader may want to move it (no field holds a measurement location).
  Declared `region` on *auxotonic* and the new term so the qualifier is kept.
- S4a–c (`normalized relaxation velocity from edge to center`): the record's method text says "contraction velocity";
  probably copied from F2i–k. Not fixed.
- Table S2 decay rate and half life: new measures *spatial decay rate* / *spatial half-decay distance of motion velocity*
  (dimensionless; the table prints no unit; "half life" is a distance along normalised segments, not a time). Their
  keys require `method`, since the fit model (one-phase decay; TH-K by cubic polynomial) sets the value.
- τ75 mapped to *relaxation time* with level `τ75` as printed (75 % decrease from maximal force).
- `C–C interval` → *inter-beat interval*; no synonym, as the paper prints "C–C time intervals", not the stated wording.
- No flags, no split requests, no adopted ids.

## Formula agent

- **Equation 1 is a clamped–clamped beam with a central load.** F′ = 3π·Ef·D⁴·d/L³ equals 192·E·I·d/L³ with I = πD⁴/64.
  The library had only the off-centre form (`fixed_beam_point_force_circular`), so I proposed
  `fixed_beam_central_point_force_circular` (derived, with a = L/2). Code proved it and checks the stated equation against it.
- **Fibre length L is not printed.** The 500 µm coverslip spacer and "fixed at two ends to the glass slides" suggest
  L ≈ 500 µm. I recorded that as a labelled alternative, not an input. Neither d nor force values are printed, and Fig. 4c,d
  are mean curves that were not read. So no force, power or energy is rebuilt, and slender beam and small deflection are
  "not stated".
- **"Deflection taken at its maximum"**: the paper's d is "the average displacement of the fibers at the matrix edge",
  not explicitly the fibre midpoint. I reported the quote; code calls it *reported*.
- **Which item carries each force derivation.** The force and power items are pairwise comparisons with no values. I wrote one
  derivation per group, each on one item that contains that group. The same derivation applies to the other items with that group.
- **Energy (Table S1)** is the area under the power curve, a time integral. That is not closed-form algebra, so I marked it
  `no_formula`, with the stated words as anchor. The six printed energies cannot be checked from the paper.
- **Half life from decay rate (Table S2)** is a named operation of the one-phase decay fit, h = ln 2 / k. The fit runs over
  normalised position, not time, so I proposed `exponential_half_decay_constant` (generic dimension D, derived from
  `half_time_rate`). Its inherited assumption is still named "monoexponential time course", although here it is a spatial decay.
  Code rebuilds all ten half lives from the printed rates and finds them consistent at printed precision.
- **dF/dtmax** (maximum derivative of a Gaussian fit) is `no_formula`. **τ75** maps to `difference_from_reference`. The
  relative tissue size, X/Y velocity ratio and normalised velocities map to `ratio_def` and have no printed inputs or outputs.
  Relative tissue size could be each edge over the centre, or the mean of two edges over the centre: both are written as alternatives.
- **Not written:** averaging the two edges and two mismatch regions of TH matrices (mean_of_two), because the read points are already averaged
  and no per-edge values exist; beat rate vs C–C interval, because the paper does not say either one is derived from the other.
