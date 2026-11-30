# 2021_Lauschke — ambiguity log

## Record reader

- **Concentration levels that only the figures show.** The spec makes each level of a dose its own group. The Methods
  print the full thalidomide series (0.1–36 µM), but never say which concentrations are in Fig. 3 (the "high" ones) and
  which in Fig. 4 (the "lower" ones), and the figure axes are images, so they are not extractable. I enumerated
  concentration groups only for valproic acid (the Methods list all five) and for the two thalidomide concentrations the
  text names (0.3 µM for #44.37, 0.1 µM for #73.59); for the rest I wrote one lumped group per line
  (`treatment: thalidomide`, qualifier `0.1–36 µM` in F3cd, `lower concentrations` in F4). F4 therefore holds both a
  lumped group and a named-concentration group for the same line; no item pairs them.
- **Dunnett's and Dunn's pairs are printed only as stars in the figures.** The Methods give the paper-wide thresholds
  (*p < 0.05 …), but which bars carry stars cannot be read from the text. Where the text states significance I wrote
  `significant, threshold not stated`; where it states the absence of an effect I wrote `p: not stated` with a
  `stated_direction`. For the Fig. 2c time course I wrote one omnibus item per clone rather than invent Dunn's pairs.
- **Days of the time courses.** Fig. 2b's days (−1, 0, 1, 6, 7) are named in the text; Fig. 2c and 2d are described only
  as "from days 1 to 7" with Dunn's comparison "to day 0". I wrote groups for the days the text names (0, 1, 7 for the
  luminescence; 1 and 7 for NKX2.5) and no others, rather than guess the full series.
- **Media components that no one quote holds.** A context value needs one quote holding all its words. The
  cardiomyocyte media are a table of blocks (Supplementary table 4), so `differentiation_factors` is written as
  "CHIR + Activin A + BMP4 + FGF2" (the D0 medium block) and `supplements` as "PSG + TS + Asc" (the TS medium block);
  the Wnt medium's component, printed only as "Wnt (2mM, Tocris Cat.-No. 5148)", and the D0 additions ITS and Y are in
  each cardiomyocyte unit's `other_conditions`. The schema has no way to anchor one set value to several quotes.
- **Germ-layer media have no field.** `cm_medium` is the cardiomyocyte medium, so the ectoderm/mesoderm/endoderm base
  media (DMEM/F12 + Neurobasel, STEMdiff APEL2, MCDC131-1) are group `other_conditions` in F1f.
- **`genotype` vs `transgene`.** The knock-in is written once, as `transgene: NKX2.5-T2A-Nluc` (qualifier
  `zygosity: homozygous`); `genotype` is `healthy control line` for BIONi010-C (the paper calls it the wild-type line
  with normal disease status) and `not stated` for the clones. #73.59's point mutation in the 3′UTR is that group's
  `other_conditions`, because it is a feature of the construct, not of a gene variant the paper names.
- **`preparation` is never named.** The paper gives no preparation term, so I used its own words per item: "fixed"
  (immunocytochemistry, karyotyping), "detached using Accutase" (flow cytometry), "cell pellet" (genotyping),
  "extracted RNA" (qRT-PCR), and `not stated` for the beat score and luminescence, where only "EBs" is stated — using
  "EBs" there would copy the `platform` value into another field.
- **Quantities that would have to be computed are `not stated`**: `insulin_day` (ITS is in the day-0 medium but insulin
  is never named), `wnt_activation_days`, `wnt_inhibition_days`, `cm_day_at_formation` (`not applicable`: EBs are
  aggregated from undifferentiated hiPSC), `purification`, `purity`.
- **A comparison between measures, not groups.** "the decrease of luminescence intensities ... were less pronounced in
  #44.37 than in #73.59" and the potency comparison of the two readouts are stated comparisons with no test; I recorded
  them as claims (D4, R5) and not as items.
- **Suppl. Fig. 1B** is a four-parameter curve fit (a model output), so it is not an item; the IC50 values it produced
  are values of T1.
- **Before/after beat score in the NanoLuc study.** The Methods assert the beat score was the same before and after the
  medium change. I modelled it as two extra S1 groups differing in `time_point` (`treatment: not stated` for the group
  measured after, because the sentence covers both the thalidomide and the control EBs).
- **n is ambiguous for every test.** "32 EBs per condition" in "biological triplicates" is printed, and the
  luminescence ANOVA is run on "the normalized luminescence intensity for each concentration" without saying whether
  the replicate is the EB or the experiment. I wrote `printed` and `counts` as stated and left the unit of replication
  to the checks; it is why most claims' replication dimension is judged `follows` only where three experiments are
  named.
- **`number_of_lines`** is written only where a count is printed ("two", "three"); for the exposure experiments, which
  use the wild type and one or two clones, no count is printed, so it is `not stated`.

## Figures and data reader

- **F1ae (Fig. 1b–e): no points.** The listed item groups are the karyotype (`F1ae_karyotype`, c44 and c73), which Fig. 1c
  shows as one karyogram image per line: a qualitative image with no axis or plotted values. The flow cytometry dots of
  Fig. 1e are single-cell events in gated quadrants, not samples or replicates, and their items have printed percentages
  in the text. Recorded under `no_points`; no script.
- **Supplement (.docx)** holds no group values for this unit: its tables are primers, antibodies, media and TaqMan assays.

## Vocabulary agent

- **The beat score is the vocabulary's *beating uniformity*.** That term is defined as a visual grade of how much of a
  construct beats (none / regional / uniform), which is exactly this paper's 0–2 criteria, so "beat score" became a
  synonym of it rather than a new term. The vocabulary gives the term dimension *categorical* while this paper averages
  the score over 32 EBs and prints a mean with SD; the values are numeric under a categorical measure.
- **"Absolute IC50" was added as a term, not a synonym of IC50.** The paper fits with the limits fixed at 0 and 1 and
  F = 50, which gives a different number from a relative IC50 of the same curve, and nothing in the key would
  distinguish them, so a child of `measure:ic50` seemed safer than one shared term. This is the judgement I am least
  sure of: a single synonym would have been cheaper.
- **LOEC is a new top-level measure** (`measure:loec`, concentration, qualifier `response`), with scope against IC50,
  absolute IC50, logIC50 and compound potency. Its standing keys require the readout (`measure.response`), the compound
  (`treatment`), platform at level 1, genotype and disease model, and let the cell line vary.
- **The knock-in reporter is the generic luciferase reporter term plus qualifiers** (`luciferase: NanoLuc`,
  `promoter: the endogenous NKX2.5 locus`, `insert: T2A-Nluc …`). I did not add a term for this construct, and I did not
  add "NKX2.5-T2A-Nluc" as a synonym, because a synonym would make code match the value and the qualifiers would be lost.
- **"Integration of the NKX2.5-T2A-Nluc construct" maps to *detection of a genomic variant*** (gene NKX2.5, region the
  integration sites and the 3′UTR). The term is written for a sequence variant; a knock-in integration check is close
  but not identical, and I chose the existing term over a new one. Worth revisiting at a re-map.
- **"TS medium" maps to KnockOut DMEM.** Supplementary table 4 gives it as KO-DMEM plus PSG, TS and Asc, and
  `cm_medium`'s scope keeps additions out of the medium term; its own name is not added as a synonym, since another
  paper's "TS medium" need not be the same formulation. PSG, TS and Asc are mapped as the set
  {Pen-Strep, L-glutamine, transferrin, disodium selenite, ascorbic acid} from the same table.
- **Flag, *several measures*:** `expression of the cardiac marker genes TNNT2 and MYH7` (the two-way ANOVA for a cell
  line difference runs over both genes at once; the measure qualifier `gene` takes one gene). The per-gene items of the
  same figure are mapped.
- **Flag, *not a context*:** `time_point: before medium change`. `time_point` is a quantity field, and this value is a
  time named only relative to the medium change, with no number and no declared state; the paired group of the same
  sentence is written as a quantity ("after medium change and 1-h incubation"). If the paper means the pre-exposure
  reading, the field's declared state *baseline* would fit — but the vocabulary may not fill a field, so it is flagged.
- **"EBs" could not become a platform synonym.** It is already a synonym of `preparation:intact_tissue`, and a synonym
  belongs to one term, so `platform: EBs` is mapped to *embryoid body* and will need mapping again in the next paper
  that writes the platform that way. Worth a person's decision at a checkpoint (the two fields' synonym spaces are
  checked per field, but the same word in two fields is a near-duplicate risk).
- **No synonym where no quote holds the words.** `2% BSA in DPBS` (every printout has "(Biofac)" inside it) and
  `extracted RNA` (the paper writes "RNA extracted with …") are mapped without synonyms, so identical wordings in later
  papers will come back to an agent.
- **Normalisation of the luminescence.** `normalized luminescence intensity` is the reporter activity
  `expressed_as: normalised`, `normalised_to: the average of the control EBs of the same experiment`; the raw readout is
  `expressed_as: absolute`. No value is printed for the normalised items, so nothing fixes the scale (ratio or per cent).
- **N2 is an own term in an adopted field** (`supplements:n2_supplement`): ChEBI has no entry for the N-2 mixture,
  as it has none for B27.

## Formula agent

- **Almost nothing can be rebuilt.** There are no readings or data, and only the beat score of Fig. 2a and the IC50s have
  printed values on a derivation; the other derivations carry `not_stated` inputs and no output.
- **The IC50 is a fitted parameter**, which no explicit equation outputs. It is written as the input `c` of the logistic
  (no `output`), with the limits printed and the slope, concentrations and responses not stated. The schema has no form
  for "parameter of a fit". The paper never prints the logistic's equation: the form is the textbook one it names.
  The proposed `four_parameter_logistic_inhibition` cites Neubig et al. 2003 from general knowledge; the citation was not
  looked up in this run and deserves a person's check. The record's `IC50 (lo–hi)` bracket is not labelled; no CI formula
  is mapped to it.
- **Observation.** With the limits fixed at 0 and 1 and F = 50, the absolute and relative IC50 of this fit coincide
  (y = 0.5 at x = c); the paper calls it absolute.
- **LOEC** is a selection rule on Dunnett's test: `no_formula`.
- **2^-ΔΔCt.** The calibrator is not stated, nor whether the GAPDH/ACTB average is of Ct values or of relative
  quantities (written as alternatives). The PCR-efficiency assumptions are not stated ("monitored to be constant"
  concerns the reference genes, not efficiency). Whether `F2b_line_effect` and `F2d_line_effect` need their own
  derivations, being tests on the same values, was a guess; they have one.
- **Normalised luminescence** is written `of means` (average of the concentration over average of the controls); per
  experiment or pooled is not stated. `F3d` and `F4b_lum_c44_trend` use the lumped concentration groups of the record.
- **Beat score and time-course means** are written as `mean_def` on the stated averages; F2a's printed value is
  "almost 2", pooled over three lines, so its output is not a number code can judge. n = 32 is the stated n per
  experiment; Fig. 3c states "> 90 EBs from three independent experiments".
- **Flow cytometry percentages** have no stated formula: bounds only, no derivations.
