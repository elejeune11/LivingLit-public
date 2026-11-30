## Record reader

- **IC50 printed twice, conflicting.** Fig. 4 legend gives metoprolol 2.3 µM and E-4031 1.9 nM; Table 1 gives 244 µM and 392 nM, and prints 2.3 µM and 1.9 nM as the ETPC. All recorded in one item, legend values labelled suspected errors; not corrected.
- **IC50/EC50 unit.** They belong to both Fig. 4 and Table 1; put in T1 (tables before figures) with `_table`, `_text`, `_legend` values. F4 keeps the curves.
- **ETPC.** Clinical concentrations taken from refs 28 and 35 are recorded as `other study` groups (`etpc_*`). Table 1 cites nothing and the Fig. 4 legend cites 28 and 35 jointly, so `redfern28` on isoproterenol, metoprolol and E-4031 is an assignment, noted on each group. The schema takes one citation per group.
- **Pig or guinea pig.** Table 2 prints "pig" for ref. 36, a guinea-pig heart paper; kept as printed, suspected error. "Animal" groups are `other study`, not `native tissue`, because the data are borrowed.
- **Differentiation factors anchor.** No quote of 30 words holds both CHIR99021 and IWP4, so the set value carries its own `anchor` (the IWP4 sentence), which the gate does not compare with the value's words. Each molecule is quoted in the `context_anchors` entry of its concentration.
- **Temperature quote cut before "°C".** Both extractors print "37uC"; the quote ends at "37".
- **S1c preparation.** "dissociated using 0.25% trypsin ... 37 °C, and then fixed" cannot be one quote for the same reason: `preparation` is "fixed", `dissociation_reagent` "trypsin".
- **S1c day.** Methods say both "day 15–20" (washing) and "day 20" (result); day 20 in the field, the other as an other condition.
- **Movie 8 dose.** "1 nM Verapamil" conflicts with Fig. 4b; kept, suspected error. Movies 5–8 are not in the folder; the items rest on their legends, so the beat-rate changes cannot be checked. Baseline and drug differ in treatment and time point.
- **CHIR99021 "WNT inhibitor".** Methods call it an inhibitor; no field holds its role and no place for a suspected error on a word of a quote. Not recorded in the record. Wnt activation duration is never printed (day 0 to day 1 medium changes), so not stated.
- **Day fields relative to loading.** "at least 5 days after loading", "One week after loading", "Within 7 days of formation", "cultured for 7 days" are not days of differentiation; written as printed in `day_of_measurement`, never added to the loading day.
- **Pacing of drug tests** is "spontaneous" from the Results sentence on beat rates; F3 (GCaMP6) is left not stated because no sentence says it for that experiment. Drug solutions were preheated to 37 °C, but the measurement temperature is not stated.
- **Cell line.** Never named. The GCaMP6 (also GCaMP6f) reporter is a transgene in F3 only; whether other figures used that line is not stated.
- **B27-C and RPMI/B27-C** (MEA) are never explained; kept as printed.
- **Table 2 `±`.** Spread type of the borrowed values is not stated; written "103.2 ± 6.03" in one value. "Significantly higher" in the text has no test; the Methods' t test was not assigned to it. The 950 nM is repeated in the two pair items.
- **TXT2.** The 2D and slice EC50 values are not printed; the treatment and measure of those studies are not stated here, only the comparison. The 2D pair has a stated direction; "comparable" was not written as `none`.
- **n.** "at least three independent experiments" is a paper-wide sentence, applied to F4 and the IC50 items only.
- **Movie 3 beat rate.** The text prints "bpm" and the movie legend "beats per minute"; each unit is kept as printed.
- **E-4031 ETPC.** Legend says none is highlighted, Table 1 prints 1.9 nM; a note on the item.
- **S1d** has no per-gene items: the panel is gel bands with labels in an image, no numbers or test. The unit field contexts of the iPS group are written *not applicable* for the differentiation fields.
- **Fig. 1 panel letters.** Legend letters are shifted against the drawn panels and text; two cross-references. Supplementary Fig. 1 legend prints (c) twice.
- **Left out (model outputs):** simulated velocity profile, oxygen 0.19 mM (Suppl. Fig. 4), Peclet 693, the 10× fluidic resistance ratio (equations 1 and 2). Device dimensions are design values.
- **Claim judgements on F4** were made by looking at the plotted curves (verapamil rises before it drops; metoprolol and E-4031 are flat or scattered until the last doses); the points are means with S.D., not individual points, so nothing was read. Replication is "cannot judge" almost throughout.
- **Claims left out:** generic or prospective statements ("may have the potential to replace animal studies", design advantages, cost) with no evidence item.

## Vocabulary agent

- **Platform.** The existing *microfluidic cardiac microphysiological system* is defined by anchoring posts; this paper describes a weir and 2 µm barrier microchannels, and no posts. A sibling was added. If the post requirement was only one paper's detail, the two terms are near-duplicates; they still match at platform@1. The paper's generic name is not a synonym.
- **FRAP.** The existing FRAP term is for a tagged protein; a tracer recovery term and its diffusion time were added. The probe's concentration is printed twice and differently, so it is not a qualifier.
- **Cessation of beating.** The measure names presence, the value is a concentration (1 µM, "above"). Mapped to *concentration giving complete inhibition*, response beating; it is a bound.
- **Cardiac protein expression** names three proteins; mapped to the marker panel term, not flagged *several measures*, because one panel-level finding is recorded.
- **Relative beat rate.** Axis is "Rel. beat rate" around 1; the reference is not stated, so *normalised*, with no `normalised_to` (not *fold* of baseline).
- **Unbound ETPC.** "Unbound" is written `plasma_fraction: free`, the term definition's own word. "Estimated" against "effective" therapeutic concentration is taken as the same clinical exposure.
- **IC50/EC50.** T2 and TXT2 use bare "IC50"/"EC50", matched by code without `response`; the paper compares them with contractility and other studies' readouts. No `target` was given.
- **GCaMP6.** The Discussion says GCaMP6f; the stated value is GCaMP6, mapped as variant not stated. The reader may want to re-read this.
- **Papillary muscle**: *intact tissue*, rather than *excised tissue sample*; the source says nothing more.
- **Velocity along and across the channel** use the existing `component` qualifier; the existing key of contractile velocity does not require it.
- **Field potential**: the trace has no term of its own; mapped to waveform morphology though no shape is described.
- **B27-C** is unexplained; kept as the formulation qualifier.
- **EBs**: the paper says only "EBs"; whether they were replated is not stated.
- **Possibly incomplete in the record** (not changed): `dissociation_reagent` omits the DNase I printed with collagenase II; supplements hold B27 with insulin only, while B27 without insulin was used to day 7; `preparation` "cardiac tissue" and "microtissue" may be one thing in two wordings.
- **Flags and split requests:** none. **No ontology ids** needed. **Process:** a command to view another paper's `terms.yaml` (2021_Lauschke) was issued by mistake for format; it was denied and nothing was read.

## Formula agent

- **Mean ETPC of verapamil.** "Mean ETPCunbound" names a mean, but what is averaged is not stated. The midpoint of the printed 25–81 nM is written as an alternative only; code does not run alternatives of an unstated formula.
- **Safety margin, metoprolol and E-4031.** The Table 1 IC50 is the input, since the formula is the column of that table. The legend IC50s are noted on the inputs; they equal the ETPCs.
- **Isoproterenol margin** uses an EC50 where the formula prints IC50.
- **Safety margin of borrowed values** (Table 2) is treated as this paper's calculation with the 53 nM of the caption; the IC50s are constants, their spread not used.
- **Relative beat rate** appears only as an axis label; treated as *not stated*, not as a named operation. IC50/EC50 fits are *not stated*; no logistic model is mapped.
- **"Normalized"** GCaMP6 fluorescence is mapped to `ratio_def` with an unstated reference; background subtraction or min–max is not excluded.
- **Velocities** map the averaging of vector amplitude to `mean_def`; displacement to velocity, and the x and y components, are not stated. S1f is assigned the same method by the record.
- **cTnT** "over 90%" is the output of a fraction with no counts printed; the 96 of the histogram is only bounded.
- **GAPDH normalisation** is recorded though the panel shows gel bands only.
- **Not recorded:** Peclet number and fluidic resistance (equations 1 and 2) have no evidence item.
