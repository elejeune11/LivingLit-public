## Record reader

- **Device characterisations are not evidence items.** Figure 1C (light intensity of the custom LED lid,
  1.4 mW/mm2, maximum reached in less than 40 µs) and Figure 8C (2.0 mW/mm2 on each electrode, 1–50 ms pulses,
  rise time <40 µs) are measurements of the instrument, not of cells, and no group of the field's kind fits them.
  I left them out of `evidence` and record them here. Figure 1A,B and Figure 8A,B,D,E are pictures, sketches and
  software screenshots, so they are not units either.
- **Per-frequency drug tests are printed only as asterisks in the panels.** Figures 3E, 4, 5, 6A and 8G plot
  relative changes at each pacing frequency with asterisks; no number and no per-frequency P is printed anywhere in
  the text, legends or methods. I gave each drug unit a control group and one group per dose, with the frequency
  span the legend prints (`pacing: optical pacing, frequency "1–3 Hz"`), and added frequency-specific groups
  (1 Hz, 1.5 Hz, 3 Hz, ">2 Hz", "high beating rates") only where the text states a result for that frequency
  (Isoprenaline at 3 Hz, E4031 at 3 Hz and at high rates, Sotalol at 1 and 1.5 Hz, Flecainide at 1 Hz and >2 Hz).
  Where the direction is stated with no number, the item carries `stated_direction`, and P is the Methods'
  paper-wide threshold ("P < 0.05 (Methods)"). A figures reader could add the plotted points per frequency.
- **Weeks 2 and 3 of Figure 2A–D are plotted but never worded.** The post-test is Dunnett's against week 1, so the
  figure must hold four time points, but only "from week 1 to week 4" is printed. Because a context value needs a
  quote that holds it, units F2A and F2BD have groups for week 1 and week 4 only.
- **Recording-medium additions sit on `measurement_medium`, not `supplements`.** `supplements` is scoped to the
  culture medium; the 1% non-essential amino acids, 1% penicillin/streptomycin and 0.1% β-mercaptoethanol are
  additions to the IMDM recording medium, so I wrote them as qualifiers of `measurement_medium`. Culture
  supplements (Cor.4U medium is proprietary) are *not stated*.
- **`measurement_calcium_mM: "1.8"` has no unit in my wording** because the methods print the external solution as
  a list ("140 NaCl, 5.4 KCl, 1.8 CaCl2 …") with "(in mmol/L)" several lines earlier; a wording with "mM" would not
  be held by any single quote.
- **`maturation_strategy: not stated`.** The paper calls the change of FP over four weeks electrophysiological
  "maturation" but describes no intervention beyond keeping the cells in culture, so no strategy is stated.
- **`time_point: not stated` everywhere.** "17 h after transfection", "three weeks after gene transfer" and
  "two days after mRNA transfection" are times of culture counted from a step, so I put them all in
  `day_of_measurement` and left `time_point` unfilled rather than split the same facts over two fields. The
  baseline/drug distinction is `treatment`, not a `time_point`.
- **`genotype: healthy control line`** rests on "30,000 wild-type Cor.4U® cells" (Section 4.7); I applied the
  declared state to the whole paper, since one commercial cell product is used throughout.
- **`incubator_atmosphere: 5% CO2` is paper-wide** though stated only for the AAV culture and the FP recording
  steps; the Xpress.4U culture steps give no atmosphere.
- **Two printed numbers for the week 1 → week 4 beat rate.** The text says "a ~50% slowing", the legend
  "−47 ± 17%". Both are recorded (`change_text`, `change_legend`) with their signs as printed, so code may report
  them as disagreeing; I did not pick one.
- **`preparation: "fixation with 4% paraformaldehyde"`** for the immunostaining item: no sentence contains the word
  "fixed", and a context value must be held by its quote, so the wording follows the methods sentence.
- **Figure 6D is one recording stated in words.** "twice the beating rate" in the second phase is printed as words
  with no number and the two phases are not groups; the item has no values and a note.
- **Claims with no printed comparison in this paper:** "we optimised protocols using virus transduction or
  transient mRNA transfection" (no comparison between protocol variants is shown) and "tenfold lower virus titer in
  comparison to our earlier report [17]" (the earlier report's titer and expression rate are not shown here). I
  judged comparison *does not follow* / *cannot judge* rather than treat the cited study as a group.
- **Cross-reference error recorded:** Section 2.7 compares its automated Nifedipine result with "(Figure 4C)", but
  the manually analysed Nifedipine result is in Figure 4B; Figure 4C is E4031.
- **One file, no supplements.** The paper names no supplementary file, movie or source data, so `source.missing` is
  empty and the only file read is the main PDF.

## Vocabulary agent

- **max.DV mapped to the FP depolarising spike slope.** The paper's "maximum negative downstroke velocity" is the
  steepest negative slope of the extracellular FP spike, which it calls a surrogate for Na+ channel activity "in line
  with the AP upstroke velocity". `measure:field_potential_spike_slope` is defined as that slope, so I added
  "maximum negative downstroke velocity" and "max.DV" as synonyms rather than a new term. If a later paper means a
  repolarisation-phase downstroke by the same words, this synonym would be too broad and should be split off.
- **expressed_as left out of the max.DV mapping.** The same wording is absolute in Figures 2 and 3 (pA/pF-free
  slopes, "absolute values of max.DV") and a relative change in every drug figure, so each value must carry its own
  `expressed_as`; a mapping-level value would be wrong for half the items.
- **ChR2 currents are per capacitance.** 17.9 ± 2.0 and 9.6 ± 1.1 pA/pF do not fit
  `measure:optogenetic_photocurrent` (dimension current), so I added the child
  `measure:optogenetic_photocurrent_density` (current_density, qualifier `component`: peak / steady state),
  following the precedent that `measure:current_density` is a term of its own and not an `expressed_as`.
- **Transduction vs transfection.** The AAV FACS value (70 ± 11% ChR2-positive) is
  `measure:transduction_efficiency`, but the Xpress.4U mRNA values (>70% by microscopy, 79.9% by FACS) are not a
  viral vector, so I added the sibling `measure:transfection_efficiency`. I did **not** add "ChR2-positive cells"
  as a synonym of either: the same words describe both delivery routes in this paper, so matching on them would
  mis-assign a future paper.
- **Afterdepolarisations are FP deflections, not AP ones.** `measure:early_afterdepolarisations` is scoped to the
  action potential plateau; these are seen "at the end of the repolarisation phase of the FP", so Figure 6B is
  `measure:arrhythmic_event` (event: afterdepolarisations) and Figure 6C is `measure:arrhythmia_incidence`.
  `measure.counted` is left out because the paper does not say what the n = 15 counts.
- **CardioExcyte is one electrode per well.** I did not map it to `platform:microelectrode_array` (an array of
  electrodes per well) but added `platform:single_electrode_sensor_plate` under 2D culture, with the gold electrode
  surface as the new `substrate:gold_electrode`.
- **"confluent monolayer" as a preparation.** Mapped to `preparation:live_cells` with the synonym added there; the
  words also name a platform format, but `platform` already holds the sensor plate and does not contradict them, so
  I raised no split request. If the project would rather see monolayer in `platform` as well, that is a split to add.
- **`seeding_density: "low densities"` flagged *placeholder*.** A quantity field with no number and no declared
  state; the paper prints no density for the patch clamp replating.
- **"cells paced optically" (86.4%)** mapped to `measure:pacing_entrainment` (its definition covers the share of
  cells following the stimulus) with no synonym, since the record reader's wording is not the paper's.
- **Unknowns left alone:** the drug items' `temperature`, `measurement_calcium_mM` and `time_point` are *not stated*
  and were neither mapped nor flagged.

## Formula agent

- **No inputs to rebuild from.** The paper has no `data.yaml` or `readings.yaml` (Figs. 2–6 and 8 are bars and
  traces, none read), so all 36 derivations are *cannot check*. Reading the Fig. 2 and 3C,D bars would let code
  rebuild the five week-1→week-4 and 1→3 Hz changes.
- **Changes in Figs. 2 and 3C,D.** The Methods say these figures show absolute values, yet the legends print a
  percentage "from week 1 to week 4". I mapped them to `relative_change` and anchored on the text's "by 256%",
  "by 28%", "by 47%" and "by 43%" (and "~50% slowing") as the named operation. For "+256%" I added a labelled
  alternative (`d = x/x0`, week 4 as % of week 1), because "increased by 256%" can be read either way.
- **The `change_text` values** (~50%, 256%, 28%, 47%, 43%) restate the legend values, so they have no derivation
  of their own. Code could check that they match `change_legend` at printed precision, but that is a relation
  between values, not a derivation.
- **Drug effects (Figs. 3E, 4, 5, 6, 8).** "percent change normalized to control conditions" names a relative
  change. I wrote one derivation per item with no output, because the items print no values. Each item's P comes
  from a paired t-test on the FP parameters, not on the change, so code can carry P only under constant scaling.
  The spec does not say whether a derivation without an output is wanted.
- **ChR2 current density (pA/pF).** I recorded `no_formula`: the unit implies division by capacitance, but the
  Methods never state it, so it goes on the completeness list.
- **Percent positive cells** (FACS, microscopy, optical pacing) are counts over totals, but no formula is
  stated. I recorded only `fraction_bounds` for them, no derivation. "over 70%" is a bound-type string. Code
  judged it consistent, but I am not sure it is parsed as a lower limit.
- **Not modelled:** max.DV (a first derivative of the FP trace) and FPD (a delay) are signal-processing
  definitions, not closed-form steps between evidence items. The FPD analysis window ("a fraction of the
  inter-beat interval (1/pacing rate)") is `frequency_def`, but it produces no printed value.
- **No proposals and no assumption reports.** Every step maps to a definition or a derived entry; no model is used.
