## Record reader

- **Per-bar significance marks in raster figures.** Every figure in this paper is a raster image, so no
  asterisk or bracket is extractable text, and the page renders I could look at do not resolve which bar
  carries which mark in Figs 4a, 4b, 6a and S4. I therefore recorded a pairwise item only where the text or
  the legend states the comparison in words (the L-NIO pairs of Fig. 4a, the co-culture and shRNA pairs of
  Fig. 6, the first significant dose of Fig. 4b), plus the Fig. 5b and Fig. 6a/6b marks that are large enough
  to read without doubt (anchored `kind: unit`). The remaining dose-by-dose comparisons of Figs 4a, 4b and S4
  are not recorded as items; their units carry the printed omnibus ANOVA instead. A figures reader may add
  them.
- **Fig. S4 has no printed pairwise result at all.** The two text statements about it ("L-NIO did not rescue
  DOX toxicity in pure cardiomyocyte spheroids", "2D monolayers ... showed a limited positive effect") name no
  concentration, and picking one would be my choice, not the paper's. Claim R11 therefore rests on the S4
  omnibus item only.
- **`cell_line` for a mixed construct.** hCSs contain primary adult human cardiomyocytes *and* Cor.4U
  iPSC-derived fibroblasts. The schema has one `cell_line` per group, so I put `Cor.4U` in the default context
  (the paper's only named cell source) and left the primary cells to `cell_types`, `donor_age: adult` and
  `dissociation_reagent`. A per-cell-type line field would fit this paper better.
- **`platform` for the 2D arm of Fig. S4.** I used the Discussion's wording "2D cardiomyocyte monolayer"
  rather than the figure's axis label "2D iCM", because the axis label is inside an image and cannot anchor.
- **Day of measurement is not recorded.** The paper states "1 day (hCSs) or 4 days (iCSs) in hanging drop
  cultures" before a 24 h treatment; a culture day would have to be computed from those, so
  `day_of_measurement` stays *not stated* and the pre-treatment time sits in `other_conditions`.
- **`preparation` for the live assays.** Live/Dead and DAF-FM were run on whole, living spheroids, but no
  sentence says so in words I could anchor ("intact" is never printed), so those units carry
  `preparation: not stated`.
- **Fig. 7 is a schematic** summarising a proposed mechanism; it is a model output, so it is neither a unit
  nor a group. Claim A5 (peroxynitrous acid) rests only on the NO items and is judged against those.
- **Videos S1 and S2** carry the only evidence of spontaneous contraction of iCSs. They are not in the
  folder, so they are listed in `source.missing` and claim R1 ("structural and functional characteristics")
  is judged without them.
- **"n = 6" / "n = 3" count what?** Neither the legends nor the Methods say whether n counts spheroids, wells
  or independent experiments (the Methods separately say "at least three independent experiments"), so every
  `n.counts` is *not stated*.
- **Two groups of printed inconsistencies** were recorded as `suspected_error`, not corrected: the iCS panel's
  F (df 10, 143) against n = 6 in 11 groups; Fig. 5b's omnibus F = 1.153 beside post-hoc marks; the iCS cell
  count given as 5000 in the Results and 6000 in the Methods (with "the number of hCSs contained within
  hCSs"); "above 10 μM" in the text against "10, 20 and 40 μM" in the legend; NO synthesis "starting at 5 μM
  in iCSs" against the panel's first mark; and 10 mM isoproterenol in the supplement.

## Vocabulary agent

- **Primary adult vs iPSC-derived cardiomyocytes.** CL has no class that separates donor-isolated adult
  cardiomyocytes from stem-cell-derived ones, so "human primary adult cardiomyocytes" maps to CL:0000746
  (the same id as iCMs) with `no_ontology_term`. As a result hCS and iCS groups carry the same `cell_types`
  set; they differ only in `donor_age` (adult vs not stated), composition and seeding density. I did not
  map them to CL:2000046 (ventricular): the value does not say ventricular; only the Methods say the source
  was left ventricular myocardium.
- **Caspase 3 measure.** Mapped to *stained area coverage* (protein: active caspase 3), not *caspase
  activation*: the Methods measure "active caspase 3-positive area over total area" by antibody staining,
  and the caspase-activation term is defined on a caspase-activated reporter signal.
- **Dead/live ratio normalisation.** The Methods normalise to cell number and to a control that changes by
  figure (untreated spheroids; iCSs at each DOX concentration "in case of comparing studies"), so the mapping
  carries neither `expressed_as` nor `normalised_to`; the values carry their own. For DAF-FM and caspase 3 I
  set `expressed_as: normalised` with the Methods' normalisation, a judgement (it could equally be *fold*;
  the figure axis was not checked).
- **MEA rate under pacing.** S1b's measure is "spontaneous electrical activity" while the group's `pacing`
  is "external field stimulation" (the supplement says field stimulation "was applied to trigger
  spontaneous activity"). Both mapped as stated (contraction frequency; field stimulation). A reader may
  want to check whether pacing applies to the recorded 1 Hz rhythm.
- **ECM "deposition" measures** (fibronectin, collagen IV, laminin) map to *protein staining* with a
  `protein` qualifier, not to the histological or biochemical matrix terms; no synonym was added because
  the wording names the protein.
- **Collagenase B and D** were added as terms under collagenase, following the existing type I / type II
  siblings, so the stated set matches by code. They are Roche product grades, not collagenase types.
- **New qualifier** `transduced_cells` on *shRNA knockdown*, for the Fig. 6b arms that silence NOS3 in one
  cell population before spheroid formation.
- **No synonym for the platform wording** "cardiac spheroid in hanging drop culture": it is not printed
  verbatim (the legend has the plural), so it is a stored mapping to *hanging drop microtissue*.
- No flags and no split requests. No new measure terms, so no standing keys were written.

## Formula agent

- **Only two printed derived values**: the 40 μM fold increases in Fig. 4a (hCS "two-fold", iCS "8-fold"),
  both mapped to `ratio_def`. Their inputs (bar means of d40 and ctl) are not printed, and no figure was
  digitized (`figures.yaml` is empty; Fig. 4a has no readings), so both are *cannot check*. A reading of
  Fig. 4a would make them checkable.
- **"n-fold increase" is ambiguous**: ratio n, or a rise of n times the control (ratio n + 1). Recorded the
  ratio as the stated formula and the relative-change reading as a labelled alternative.
- **Normalisations not written as derivations**: the dead/live ratio (645 nm / 530 nm), caspase 3
  black-to-white area ratio, and DAF-FM signal are each "normalized against the number of cells ... and
  against the control", but no normalised value is printed (only bars), so there is no output to check.
  The per-CM normalisation the Results invoke ("Data normalization against the number of CMs ... in Fig. 4a")
  is not shown at all.
- **Observation for code**: the Results give 1000 hCMs vs 5000 iCMs per spheroid and call it "six-fold";
  the Methods give 6000 iCMs. How a fold change is "normalised against the number of CMs" is not stated
  and no normalised value is printed, so the claim that the increase is similar after normalisation has
  no derivation to check.
- The cell-number normalisation is one constant per spheroid type, so it cancels in a fold against the
  same type's control; noted in each derivation's alternatives rather than as an input.
