# 2015_Ma — ambiguity log

## Record reader

- **Centre against perimeter has no field.** Most of this paper's comparisons are between the centre and the perimeter
  of one patterned colony (Fig. 1n–r, Fig. 2a,b,d,e, Supplementary Figs 4, 6, 8). No field of `fields/hipsc_cm` holds a
  region within a construct, so each such group carries only an `other_conditions` quote ("cells in the centre of the
  patterns" / "the cells at the perimeter"). Code therefore reports "identical context: no field differs" for 26 pairs.
  I preferred that to squeezing region into `platform` or `treatment`. A field for *region of the construct* would fix it.
- **Pattern size is written as a `platform` qualifier** (`PEG-patterned circle`, `diameter: 200 μm`), since no field holds
  construct geometry. Seeding density was optimised per diameter, so platform and seeding_density vary together and code
  labels the size pairs *aliased confounds*; that is what the paper did.
- **Seeding density for the 600-μm patterns is written "not stated".** The Methods sentence lists three densities but
  names only the 200- and 400-μm patterns ("400 μm with 0.8 million cells per ml and 1.2 million cells per ml"). Taking
  1.2 million for 600 μm would be inference, so I left it unstated rather than flag a suspected error in the sentence.
- **`differentiation_factors` for the cardiac units spans two sentences.** The set is CHIR99021 + IWP-4, but no single
  quote holds both, so that value carries its own anchor (the IWP-4 Methods sentence) and a note instead of a
  `context_anchors` entry. A set value anchored by one quote per member is not expressible in the schema.
- **Figure 1r appears to contradict the text.** The text and Fig. 1q state a higher cell density at the perimeter after
  CHIR; the treatment bars of Fig. 1r are drawn lower at the perimeter. Recorded as `suspected_error` on
  `F1r_density_chir`, with the stated direction kept as printed. The judgement rests on the drawn bars, not on numbers.
- **Post-hoc brackets that cannot be read as pairs.** Supplementary Fig. 10a–c prints an ANOVA with Tukey and several
  significance brackets whose endpoints are not legible from the panel; I wrote one omnibus item per measure rather than
  guess pairs. For Fig. 1w,x the legend names the pairs in words ("200-μm ... compared with 400- and 600-μm"), so those
  are written as two printed pairs per measure.
- **Fitted curves left out.** The power-function fits and their R² (Supplementary Fig. 6c–e, R² = 0.6484, 0.8533,
  0.8250; Supplementary Fig. 8f, R² = 0.6975) are outputs the paper computes, not measures, so by 02-audit they are not
  evidence items and are logged here. The underlying statements (narrow area higher, RhoA higher at the perimeter) are
  recorded as items with stated directions.
- **Heat maps hold no extractable values.** The cell-density heat map (Fig. 1s) and the gene-expression heat maps
  (Fig. 2c, Supplementary Fig. 12) print values only as colour. For Fig. 2c I recorded the text's own grouped
  statements as items (one per gene family it names, with the direction it states); Fig. 1s and Supplementary Fig. 12
  are not units. Those measures are several genes in one wording; the vocabulary agent will likely flag them.
- **Marker localisation written as two items,** "cardiomyocyte marker expression (cardiac troponin T, sarcomeric
  α-actinin and myosin heavy chain)" and the myofibroblast equivalent (Fig. 3c–f), because the paper words them that
  way; strictly they are six measures.
- **`number_of_lines` is "not stated"** everywhere: the paper names its lines but never counts them, and counting them
  would be a value a rule computes from `cell_line`.
- **`preparation` for live recordings is "not stated"** (contraction, migration): fixation is stated for immunostaining
  and lysis for qPCR, but nothing is stated about the live samples. `pacing: none` is written paper-wide although the
  paper only reports spontaneous beating.
- **Supplementary Movies 1–6 are named but not in the folder.** No item rests on a movie (every result is also in a
  figure or the text), so `source.missing` is empty per the brief; noting it here instead.
- **Claim strength.** Ten of twelve stated claims are judged *overstated* on strength alone ("promotes ... via",
  "forcing", "synergistically induce", "directly affected", "significantly damaged"): the paper shows association
  between geometry and spatial differentiation but tests no mechanism, and all values for these items are plotted only.

## Figures and data reader

- **F1qr (Fig. 1q,r): no points.** Fig. 1r (page 3) plots four bars with s.d. error bars (Centre/Perimeter by
  Treatment/No treatment; legend: n = 20 individual patterns) and no individual points; Fig. 1q is a confocal image.
  No script is written; the unit is listed in `figures.yaml: no_points`. The paper has no released data file.
- Looking at the render confirms the record's `suspected_error` on F1r_density_chir: the Treatment bar is lower at
  the Perimeter (~0.006) than at the Centre (~0.009), while the text says density is higher at the perimeter.
  These values are by eye and are not recorded.
- **F1tx (Fig. 1t–x): no points.** Fig. 1w (cell density, cell μm⁻²) and Fig. 1x (OCT4+ cell percentage) on page 3
  plot one bar per pattern diameter (200, 400, 600 μm) with s.d. error bars (legend: n = 20 individual patterns) and
  no individual points; Fig. 1t–v are confocal images and intensity profiles. The supplement's four tables hold
  modulators, chemicals, antibodies and primers, not these values. No script is written; the unit is listed in
  `figures.yaml: no_points`. The drawn bars agree with the stated directions (200 μm highest in both panels).
- **S10 (Supplementary Fig. 10a–c; Fig. 2f): no points.** Supplementary Fig. 10 (ncomms8413-s1.pdf p. 10, one raster
  image) plots one horizontal bar per condition with s.d. error bars (legend: n = 20 individual patterns) and no
  individual points, in all three panels (nuclei shape index, spatial cell density ratio, % OCT4+ cells). Fig. 2f
  (ncomms8413.pdf p. 5) is confocal images only. No table or released data holds these values (the paper releases no
  data files; Supplementary Table 1 gives only the modulators' concentrations). No script is written; the unit is listed
  in `figures.yaml: no_points`. Note for the record: the figure labels the groups CHIR+ROCK, CHIR+Bleb, CHIR+Rac,
  CHIR+WNT5A, CHIR+Noc, CHIR, while the record's labels use compound names (CHIR+Y27632, CHIR+NSC23766, ...);
  the mapping follows Supplementary Table 1 (Y27632 = ROCK inhibitor, NSC23766 = Rac1 inhibitor).

## Vocabulary agent

- **Flags.** `maturation_strategy: geometric confinement` is flagged *not a context*. It comes from the title. The paper
  uses PEG-patterned islands to organise hiPSC differentiation, not to mature cardiomyocytes, and the confinement is
  already the platform. `cell_line: H9 hESC and WTC hiPSC` (unit F3cf) is flagged *several conditions*: Fig. 3c (H9) and
  Fig. 3a,d–f (WTC) are separate samples. Both marker-set measures of F3cf (cTnT/α-actinin/MHC; SM22/calponin/SMA) are
  flagged *several measures*: protein staining takes one protein.
- **Platform.** I added `platform:micropatterned_colony` under micropatterned culture for large stem-cell colonies on
  one island. The island shape (circle, triangle, asymmetric donut) is the `island` qualifier and `diameter` was added.
  The record's group qualifier `leg length` (triangle) has the same meaning as the parent's existing `edge_length`. The
  reader may want to use that name.
- **One wording, two meanings.** `E-cadherin expression` is qualitative in S4 (images) but quantified as line-trace
  intensity in S6 (R² = 0.6484). I mapped it once, to protein staining. If S6 is reworded as
  `E-cadherin fluorescent intensity`, it would map to protein fluorescence intensity. Likewise, `OCT4+ cells` (S6) is
  "more OCT4+ cells" in an image. I mapped it to marker-positive cells, but it is not a stated fraction.
- **Normalisation.** The F2c gene sets are mapped to gene-set expression, `expressed_as: fold`, normalised to the 400-μm
  patterns. For the polarity (WNT5A/DAAM1/DVL2) and mechanotransduction (RAC1/CDC42/RHOA/ROCK2) sets, `normalised_to` is
  left out. Their finding ("increased after CHIR") may rest on the Methods' before-CHIR normalisation (log10).
- **Printed typo.** The paper prints "POUSF1", which is POU5F1. It is kept as printed in the gene_set qualifier.
- **Judgement calls.** Microchamber height → tissue thickness (synonym). Half width half maximum → tissue width,
  portion "half width at half maximum". "Cardiac differentiation success" is a per-pattern yes/no, mapped to
  differentiation success fraction. "% beating microchamber per plate" → beating construct fraction. Beating onset is
  counted from Day 0 = seeding on the patterns (Methods).
- **Ids not found.** No Cellosaurus entry for WTC H2B-mCherry, so I used `adopt_own cell_line:wtc_h2b_mcherry`. No
  ChEBI entry for WNT5A protein, so I used `adopt_own treatment:wnt5a_recombinant_protein`. NSC23766 was adopted as the
  free base CHEBI:144984, because the salt is not named.
- **New measures and keys.** Cell density in a culture region (cells/μm²), cell motility coefficient, migration
  persistence time and biased migration fraction were added, each with a loose key. The density key requires
  `measure.expressed_as` and `measure.normalised_to` (the perimeter/centre ratio is its fold form) but not
  `measure.level`, because density has no level.

## Formula agent

- **Nothing can be rebuilt.** The record holds no printed values for any derived item (bars, heat maps only; no data,
  no readings), so every derivation is *cannot check*; the checks that run are the symbolic ones (paper formula against
  library) and the assumption reports. 35 derivations: 28 with a library formula (`ratio_def` ×18,
  `ddct_relative_expression` ×9, `persistent_random_walk_motility_2d` ×1), 7 with `no_formula`.
- **Percentages written as fractions** (`p = n_oct4/n_dapi`, `output_unit: "%"`), relying on 04-formulas *Percent*;
  writing `100*a/b` would read as inconsistent with `ratio_def`. The paper names the operation ("percentage ...
  calculated on the basis of the nuclei counting") but prints no formula, so the formula is my reading of the name.
- **2^-ΔCt mapped to `ddct_relative_expression`** with `ddct → dct`. The paper's step is relative to the housekeeping
  gene only (a single difference); the calibration to the 400-μm patterns is a second `ratio_def` step. The two steps
  together are `fold_change_from_ct`, but the paper states them separately, so I kept two. The housekeeping gene is
  not named.
- **Motility coefficient: which quantity is derived is unclear.** The Methods say μ and P are obtained by fitting eq. (2)
  to the MSD, then define μ = S²P/2 (eq. 4) with S "the cell migration velocity". So either S is fitted (eq. 3) and μ
  derived, or μ fitted and S derived. Written as μ derived from items F2b_velocity and F2b_persistence, with the other
  direction as an alternative; same relation either way. Plotted units are S in μm h⁻¹ and P in min, and μ carries no
  unit, so a numeric check would need P converted to hours.
- **'Biased' has two definitions in the Methods.** Cells "whose experimental displacement data fit the theoretical
  persistence random walk model" are biased; then "we set a threshold on μ higher than 5". These need not agree. Also,
  cells that "did not fit the theoretical curve" (the 'random' cells, mostly at the perimeter) still have a fitted μ and
  P plotted: the model's own assumption is reported by the paper as failing for those cells. I put that quote under the
  persistent-random-walk assumption; code calls it *reported* (no numeric limit applies).
- **Percentage of biased migration with n = 50 cells and an s.d.** A percentage of classified cells is one number per
  group of cells, so the s.d. must be over patterns (n = 5) or something else; not stated. Logged as an observation.
- **Cell density has no stated formula.** Nuclei are counted and the axis is "cell μm⁻²" (Fig. 1r,w) or "cell per
  1,000 μm²", so it is a count over an area, but no area or region boundary is given: written `no_formula`, formula
  "not stated", for the five density items. Fig. 1 prints density in two different units across panels.
- **Not written:** beat frequency, contraction velocity (in-house motion-tracking software, method by citation 37),
  microchamber height and HWHM (measured from Z-stack reconstructions). These are measured by software, not derived
  from other items in the record.
- **Proposals:** `persistent_random_walk` (model; MSD and μ = S²P/n_d; cites Stokes, Lauffenburger & Williams 1991) and
  `persistent_random_walk_motility_2d` (derived, with `nd = 2`). I cited the paper from memory by DOI URL, without
  a quote; a person may want to check the citation states μ = S²P/n_d in that form.
