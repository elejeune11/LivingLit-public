## Record reader

- **Fig. 2 is not a unit.** Fig. 2 shows representative AP and ionic current traces with their predominance areas; no value, n or test is printed for it, and every current density is stated in the text against Fig. S1. I made the text + Fig. S1 one unit (`S1`) and left Fig. 2 out. The spec does not say what to do with a purely illustrative main figure.
- **Cell subtypes have no field.** Ventricular-like, atrial-like and nodal-like hiPSC-CMs are the groups of Fig. 3, but no context field holds a cardiomyocyte subtype (it is not `cell_types`, which is the construct's cell types). I wrote them as groups with empty context and the subtype in each group's `other_conditions`, so code sees no contrast between them — which is right, since the paper prints no test between subtypes.
- **Arrhythmia categories as groups.** In Fig. 5 and Fig. S2 the "groups" are DADs with a CaT elevation, DADs without one, and phase 3 EADs: categories of events, not conditions. Same for the four E-4031 responses in Fig. 7. I wrote them as groups (the t-test in Fig. S2C is between two of them) with the category in `other_conditions`; their contexts differ in no field, so code finds no contrast.
- **Voltage-clamp blockers as group treatments.** Each current in Fig. S1 is measured with its own blocker cocktail. I made each current a group of `S1` with the blockers in `treatment` and the voltage protocol in `other_conditions`. This stretches "groups" (nothing is compared), but it was the only way to keep each item's context right.
- **Units of the E-4031 durations.** The text prints "420.9±3.6", "891.7±8.7", "355.2±3.7" and "547.3±6.9" with no unit. I wrote `unit: ms` (the unit of the same measures in Fig. 3) and said so in each item's note; recording "not stated" would have blocked every comparison.
- **Percent changes between a treated group and baseline.** "increasing by 72% and 77% … from their baseline values" is a value between two groups, so it cannot sit on a one-group measurement item. I gave each change its own item with `compares: [prolong, baseline]` and no stats, since no test is printed.
- **END-2 co-culture has no field.** Differentiation is by co-culture with END-2 cells, which is neither a `differentiation_factor` (not a molecule) nor a `cell_type` of the construct. It is in `other_conditions` of the units it applies to. Fluo-4 loading is likewise an `other_condition`, not a `treatment`.
- **Feeder densities are not `seeding_density`.** 26,000 cells/cm² MEF and 50,000 cells/cm² END-2 are feeder-layer densities, not the hiPSC-CMs' seeding density, so `seeding_density` is *not stated*.
- **`donor_age` of two lines.** The field is a quantity; the paper gives two ages (56 and 34 years). I wrote "56-year-old + 34-year-old" as one value, as the paper words it.
- **MDP of the oscillating cells.** "The MDP was decreased to 42.7±3.4%" gives a percentage with no stated reference while the other MDP is in mV; I recorded it as printed with `expressed_as: % of baseline` and a suspected error for the missing reference.
- **One anchor could not span a column break.** The sentence naming both cell lines is split across pages, so `cell_line`, `number_of_lines` and `donor_age` are anchored to three different sentences that each hold their own words.

## Vocabulary agent

- **UTA.04511.WT is not in Cellosaurus 57.0** (searched 'UTA.04511.WT', 'UTA.04511', '04511', 'UTA.0'); added as own term `cell_line:uta_04511_wt`. UTA.04602.WT is CVCL_RN25.
- **`hipsc_medium` 'ko-DMEM'.** The existing `ksr_medium` is DMEM/F12-based, so I added `hipsc_medium:knockout_dmem_based` with synonym 'ko-DMEM'. The value names only the base; the paper's KSR, NEAA, GlutaMax, 2-mercaptoethanol and bFGF are not in any field for the hiPSC stage.
- **`cm_medium` 'EB medium'** maps to `cm_medium:knockout_dmem` (the paper defines it as ko-DMEM + 20% FBS ...). I added no synonym, because 'EB medium' names other formulations in other labs.
- **`purification` 'beating areas were cut'.** New root term `purification:manual_dissection`. The synonym is the paper's sentence fragment, which is unlikely to match elsewhere.
- **'chromanol' vs 'chromanol 293B'.** I mapped the IKr group's 'chromanol' to CHEBI:34637 (Chromanol 293B), as the IKs group shows, but added no synonym: the bare word names a compound class.
- **CaCl2 as a treatment** (Ito group) is mapped as stated to CHEBI:3312. The reader suspects CdCl2 was meant. I did not change it.
- **Peak vs tail current density.** I added the qualifier `component` (peak/tail) to `measure:current_density` and to its standing key. Without it, peak and tail IKr at 0 mV would compare as one measure. If has no stated component.
- **IK1/If test potential '130 mV'** is mapped as printed; the record's suspected error says −130 mV.
- **Flag, several measures:** 'immunostaining of cTnT, CaV1.2 and RyR2' names three proteins in one item; protein staining takes one protein.
- **Measures that name every group** ('proportion of patched cells of each subtype', 'proportion of cells showing each response to E-4031') are mapped without the subtype/response qualifier, which their keys require. Each value's group carries it only as `other_conditions`, so keys will see that qualifier as unknown.
- **Correlations** are reported as r², and `between_measure_correlation` does not separate r from r². I left that to the value units.
- **New measure terms:** `afterdepolarisation_count` (type, criterion), `delayed_afterdepolarisation_amplitude`, `calcium_to_action_potential_duration_ratio`, `drug_response_type_cell_fraction`. Each has a loose standing key.

## Formula agent

- **Subtype shares: the whole is not stated.** "∼90% / ∼5% / ∼5% of the patched cells" is rebuilt as 37/(37+2+2) from the N of each subtype's APD90 item. The paper never gives the number of patched cells, so this assumes that every patched cell was one of the 41 analysed. Code finds it consistent (90.2 %, 4.9 %).
- **Current densities as derivations.** "current density" in pA/pF names I/Cm, but the methods say nothing about the capacitance normalisation, and no current or capacitance is printed. I wrote the nine densities as `ratio_def` with both inputs not stated (cannot check). They put the missing capacitances on the completeness list. The drug-sensitive currents (IKr, IKs, IK1, If) are themselves differences of currents; I did not chain that step, because nothing is printed for it.
- **Changes from baseline under E-4031.** The 72 %, 77 %, 41 % and 2.4 % changes use baselines that are not printed. The F7 `baseline` group has no values, and F3's ventricular averages are other cells, so I did not use them. All four are cannot check. "decreased by 2.4%" is mapped to `relative_decrease` (an unsigned value).
- **"MDP was decreased to 42.7±3.4%"** is read as % of baseline (`ratio_def`), following the record's `expressed_as`, with "decreased by" as a labelled alternative. Neither input is printed. An MDP at 42.7 % of a −70-ish mV baseline would be about −30 mV, which fits "depolarized MDP", but the paper does not state it.
- **CaT90/APD90 ratios** are taken as ratios of means ("This implies" follows the averages). All four are consistent at printed precision.
- **APD90/APD50 ratios (1.4, 1.8)** have no printed APD50. With SEMs of 0.01 they are probably means of per-AP ratios; the aggregation is not stated.
- **r² bounds.** I applied `fraction_bounds` to the four r² values (r² is the fraction of variance explained). The entry's statement speaks of "a fraction of a whole", which is a slight stretch.
- **Not recorded:** the relative DAD and CaT amplitudes (% of APA, % of CaT amplitude) behind the S2 correlation. They are inputs to a correlation, not printed outputs, so no derivation is possible.
