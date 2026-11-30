# 2016_Vaidyanathan

## Record reader

- **Where the Table 1 / Fig. 2 / Fig. 7 tests live.** Table 1 prints the AP values *and* the significance marks
  (*, †, ‡) for the same comparisons that Fig. 2D and Fig. 7C/F/I mark with asterisks. "Tables before figures" says
  a figure is read only for what no table prints, so every AP measurement and every printed pairwise AP test is an
  item of unit `T1`; unit `F2` keeps only what the table does not print (dV/dtmax and the resting-potential
  rate-independence statements, the ventricular-like fraction) and unit `F7` keeps only the EADs at 0.33 Hz and the
  failure to pace at 2 Hz. The alternative (repeating each test in the figure unit) would double-count one test.
- **n for the Table 1 items.** Table 1 prints no n. The number of cells and APs is printed in the Fig. 2 legend
  (IK1-enhanced) and the Fig. 7 legend (the CAV3 groups) for the same recordings, so I wrote it as `n.per_group`
  with a note. `N` (cells) is used as the per-group n; `n` in the paper is the number of APs (5 per cell), and which
  one the error bars use is not stated.
- **F97C-CAV3 is a transgene, not a genotype.** The mutation is expressed from an adenovirus in a wild-type line,
  so it sits in `transgene` and the group carries `disease_model: long QT syndrome type 9`. Because the field
  `linked` pair is `genotype ~ disease_model`, code labels the 13 F97C-vs-WT pairs *confound* (transgene +
  disease_model). A person may want `transgene ~ disease_model` linked too.
- **Kir2.1 enhancement and `maturation_strategy`.** The paper frames IK1 enhancement as a maturation intervention.
  I left `maturation_strategy: not stated` and recorded the Kir2.1 construct once, in `transgene`, rather than
  writing the same fact into two fields.
- **Barium and cadmium.** BaCl2 (500 µmol/l) is used to subtract IK1 and CdCl2 is a component of the INa bath
  solution. I treated both as part of the measurement method / bath composition rather than as `treatment`
  entries, and kept only nifedipine (F1), fura-2AM (F3) and BrdU (F5) as treatments. A combined value such as
  "nifedipine + BaCl2" could not be anchored anyway: no single sentence holds both words.
- **Two conflicting P for one test.** Fig. 3's legend says *P < 0.01 while the text gives P = 0.036 and P = 0.040;
  Fig. 4B's legend says *P < 0.01 while the text gives P < 0.05. Both are written, the first in `p` and the second
  in `p_values`; I did not pick one and added no extra flag because code reports this as *reported twice*.
- **Conflicting resting potentials.** For Kir2.1 + WT-CAV3 at 2 Hz the text gives −77.5 ± 0.9 mV and Table 1 gives
  −78.5 ± 1.0 mV (and the spreads at 0.5 and 1 Hz differ between text and table). Both are recorded with `_text`
  and `_table` suffixes; the 2 Hz pair also carries a `suspected_error`.
- **Asterisks without a threshold.** Neither the Methods nor the legends state a paper-wide significance level, so
  every mark whose legend only says "Significant difference between the 2 groups" or the Table 1 footnotes is
  written as `significant, threshold not stated`.
- **Which capacitance pair the asterisk belongs to.** Fig. 4A draws one asterisk, on the Kir2.1 bar, and the text
  compares it with three controls at once ("approximately three times that of ... WT-CAV3, F97C-CAV3, or
  uninfected"). I wrote three pairwise items, each with the same ratio value and the legend's P, and noted that the
  paper does not say which pair the mark names.
- **Benchmark groups.** Three comparisons are against other sources: previously reported endogenous IK1 in iCell
  cardiomyocytes (ref. 18), adult human IK1 reported by Koumi et al. (ref. 12), and previous iPS-CM capacitance
  reports (ref. 18). They are `other study` / `native tissue` groups with only what this paper states about them.
- **The second cell line.** "A second transgene and vector free human iPS-CM line (19-9-11) was used to compare
  Kir2.1 protein levels", but no result for it is shown, so it is no group and no item; `number_of_lines` stays
  *not stated* rather than being computed as 2.
- **Context left out.** The paper's serial-infection schedule (second infection 24 h after the first) has no field
  and did not fit a group, so it is not recorded; the paper-wide "3–5 days" infection window and the ~100 % GFP
  infection efficiency are written as `other_conditions` on every unit. The `preparation` of patch-clamped single
  plated cells is *not stated*: no sentence calls them dissociated or isolated cells.
- **Fig. 4B's methods conflict.** The Methods describe live confocal imaging 48 h after infection; the Results say
  the areas were measured on immunolabeled cells. I left `preparation: not stated` for that unit rather than
  choosing, and recorded a `suspected_error` for the axis label "Cell Size (μm)" of an area.
- **Schema wishes.** (i) A ratio printed against several references at once ("three times that of A, B, or C") has
  no form: `between` takes exactly two groups, so I wrote one ratio value per pair from one sentence. (ii) A value
  that a sentence asserts for two frequencies at once ("twofold ... at both the 0.5- and 1-Hz pacing frequency")
  likewise became two values, one per item. (iii) An item measuring something qualitative (EADs, staircase
  pattern, MLC2V staining) carries no value at all; `finding` is the only place it is recorded.

## Vocabulary agent

- **IRES GFP constructs.** Every infected group carries GFP (bicistronic adenovirus), so each transgene value maps to
  the set {gene, GFP} and the "GFP viral control" to {GFP}; the Kir2.1-vs-control contrast then varies only the
  Kir2.1 term. No synonym was added for the "X IRES GFP" strings, since one synonym can name only one term.
- **F97C-CAV3 as a sibling of WT-CAV3**, not its child, so a WT vs F97C contrast reads *differ*, not *narrower*.
- **disease_model "long QT syndrome type 9"** (adopted MONDO:0012736) is set on groups because they express the
  LQT9 mutant CAV3 in iCells; the disease is modelled by the transgene, not by a patient line. The reader may want to
  check that this is not a field filled from the transgene's text.
- **fura-2AM**: ChEBI has no AM ester; mapped to CHEBI:52081 "fura-2 dye" with `no_ontology_term`. A loaded indicator
  dye sits in `treatment` as earlier papers did (Rhod-3, di-8-ANEPPS); the spec does not say whether dyes belong there.
- **"maintenance media"** mapped to the supplier's unnamed maintenance medium (Cellular Dynamics International): the
  paper says the iCells were handled to manufacturer specifications but does not name the product.
- **Counts as fractions.** "number of binucleated/trinucleated cells" are printed as counts out of stated totals; mapped
  to the fraction terms. Added `trinucleated_cell_fraction` under multinucleated (exactly three vs more than two).
- **"IK1 current density at depolarized voltages"**: no test potential printed, so the range went to `component` as text.
- **INa-L/INa-P** mapped to late current, `expressed_as: normalised`, `normalised_to: peak sodium current (INa-P)`;
  none of the fixed `expressed_as` values says "% of another current" exactly.
- **Calcium transient amplitude (Δ fura ratio)**: `expressed_as` left out; the values carry fold (between groups).
- New measure `calcium_frequency_relationship` (positive staircase), root level, keyed without pacing since it spans
  pacing rates.
- No flags; no split requests.

## Formula agent

- **Counts as inputs carry ±0.5.** `F2_ventricular.pct`: 17/18 = 94.4 %, printed "95%". Code widens the stated counts
  17 and 18 to their last-digit interval (89–100 %), so it judges this consistent. Counts of cells are exact, and with
  exact counts 94.4 % rounds to 94 %, not 95 %. Observation for code: should stated counts be treated as exact?
- **"Approximately three times" against the uninfected group.** The rebuilt ratios of means are 3.01 (WT-CAV3) and 2.88
  (F97C-CAV3), but 4.02 against uninfected iPS-CMs (177.9/44.3), which the same sentence also calls approximately three
  times. Code gives no verdict because the word-only fold has no single value. The record reader split the sentence into
  three items that share the one printed fold.
- **Word-only folds** ("approximately fivefold", "twofold", "nearly twofold") have no number code can parse. Those
  derivations stay *cannot check*, even where both inputs are printed.
- **F1_ik1_vs_prev**: the voltages meant by "depolarized voltages" are not stated, and the reference value is only by
  citation (c18). I left the numerator as not stated rather than picking the −50 mV outward peak.
- **Current density (pA/pF)** is mapped to ratio_def as current over capacitance. The unit names the operation, but
  the methods never state the division. This is a judgement; drop it if a unit alone should not count as a stated formula.
- **Capacitance (C = Q/V)**: proposed `capacitance_def` (definition, OpenStax citation). Until it is applied, the
  four capacitance derivations read "capacitance_def is not in the library". The per-cell charge is not printed, so
  these derivations stay cannot check either way.
- Not written (no printed output, or not a closed-form step): the classification of cells as ventricular by the
  APD30–40/APD70–80 ratio (> 1.5), the Δ fura ratio amplitude (peak minus basal is not stated), and the time constant
  of calcium reuptake (a fit). The INa-L/INa-P ratio is written without an output because its values appear only in Fig. 6D.
- No readings or data exist for this paper, so every figure-only fold (F3 amplitude, F6 INa-P) is cannot check.
