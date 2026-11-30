## Record reader

- **SI file has no extension.** `pdf_ac7b05347_si_001` is a PDF without a `.pdf` suffix, so `text.source_files` skips it and every SI-anchored quote (30) fails the gate as "not found". Every one was checked with the gate's own normaliser on the file read as a PDF: all are found. I moved quotes to the main text wherever the main text states the same thing. The rest (hiPSC medium/coating, confluency, NRVM medium and isolation, dissociation reagents, measurement media, 37 °C, 2 mM Ca, HyPer dose, cm day 60, day 7) are stated only in the SI. They stay anchored there and are not downgraded to *not stated*. Needs a person: rename the file to `.pdf`, or have code sniff `%PDF`.
- **Fig. 3B \*\*\* has no reference group.** The legend marks only the OGD 3 hrs bar ("*** = p < 0.001"), and no control bar is shown. The text says GD, OD, OGD 1 h and 2 h were "not significant" without naming a comparator. I wrote one measurement item per group: the P goes on the OGD 3 hrs item, and `stated_direction: none` goes on the others, with a note. I did not invent pairs.
- **66 ± 5 % mortality and % viable cells are different measures.** The text and abstract print mortality; the figure plots % viable. I made a separate item (`F3B_mortality_OGD3`) with text and abstract copies. I took ± as SEM from Methods.
- **Many qualitative image-only items.** F4A, F4B/C, F5A/B/E, S2–S5 have no numbers. Directions come from text as `stated_direction`. For directionless descriptions the `finding` carries the result.
- **F5A dose series.** The text says PAS falls "proportionally" with glucose (2, 1.5, 1, 0.5 g/L), but `stated_direction` cannot express a direction along four levels. I left it off and gave a note. The glucose level went into `treatment: glucose` with a concentration qualifier, because no field holds medium glucose. The figure-only g/L labels are anchored `kind: unit`.
- **F5C/F5D (qPCR, WB, n = 2).** These are bars with no test, so each item is `groups: [cardiac, b27]` (condition first) with `stated_direction` from text. The Fig. 5C axis label "ACAVDL" is logged as a suspected error (text and primers: ACADVL).
- **Cardiac medium vs RPMI + B27** differ in `cm_medium` and `supplements` together (and in glucose, 1 g/L, figure text only, in other_conditions). Code will see them as aliased. I did not set `maturation_strategy`, although the paper frames the medium switch as improving hiPS-CMs; it is already held by `cm_medium`.
- **Which differentiation protocol.** Lian (CHIR99021 + IWP-4, 10 µM, days 0–1 and 3–5 from the Fig. 5A schematic) is applied where the SI says so (transcriptomic/proteomic, device cultures) and to Fig. 5A/B. F4B, F4C and S4 do not say which protocol, so those are `by_reference` to Lian [51]. One citation per by-reference was possible, so Burridge [52], cited in the same sentence, is noted only. Wnt days are read from the schematic, with a `kind: unit` anchor on the context value.
- **S3E control areas.** The channel areas outside the gas chamber got the same glucose-free medium change. I wrote their treatment as `glucose deprivation`, which is my reading of the protocol, not a sentence.
- **NRVM supplements.** "S/A" is defined one sentence earlier as Streptomycin/Ampicillin. I wrote it out as "streptomycin + ampicillin" with the "S/A" quote as its own anchor, plus a note.
- **Preparation wording.** "live cell imaging" (title) is used for Live/Dead and live-imaging units, because no quote holds "live cells". "lysed cells" is used for qPCR and WB lysates.
- **F1 (device, no cells)** is kept as a unit because it reports measured pO2 kinetics. Every biological field is *not applicable*. Fig. S1C (Ru(ddp) images) has no item.
- **Live-imaging citation mismatch.** The main text cites [54] (Martewicz 2017, Stem Cell Res) for confocal calcium imaging; the SI cites its ref. 6 (Martewicz 2012, Integr Biol = main [45]). Both are recorded as citations (`c54`, `c45_si`).
- **Cross-reference.** The SI says the differentiation protocols are "schematically shown in Fig. 5A&B", but they are in Fig. S5A,B. Main Fig. 5A shows the B27 protocol with glucose reduction, and 5B the cardiac-medium switch.
- **Not viewed:** SI figure images (S1–S5) could not be rendered in this session (renders to /tmp were not permitted, and the Read tool treats the extensionless file as text). SI units rest on their captions and the main-text descriptions. Movies S1–S5 are missing, and items rest on them.

## Vocabulary agent

- **platform "microfluidic device"** → *2D culture in a microfluidic chip chamber* (cells grow as a layer on the channel's glass floor). I added no synonym because the phrase also names 3D chips. The same text in F1BC (device validation, no cells) gets the same term, since identical text is mapped once per paper. If F1BC needs a cell-free platform, the reader should write it in its own words.
- **treatment, OGD** "oxygen deprivation + glucose deprivation" → the set {anoxia exposure, glucose-free}, not *simulated ischemia*. This way GD vs OGD and OD vs OGD each differ by one term. "Oxygen deprivation" (95% N2) → anoxia, with no synonym, because elsewhere the phrase may mean hypoxia.
- **treatment "normoxia"**: ChEBI has nothing for it, so I made the own term `treatment:normoxia` (the control arm of the anoxia exposure). It could also be read as `incubator_atmosphere` content. I did not raise a split request, because nothing else in the value would be left for the treatment field.
- **cm_medium "basal medium"** (B27-free protocol, cites c52): no base is named, so → *serum-free medium, base not named*, called "supplement-free basal medium". The term's scope speaks of serum-free media, so this fits only loosely. The SI also uses "basal medium" for the Lian protocol up to day 60 (RPMI + B27), so the reader may want to check whether the b27free group's medium is stated anywhere.
- **measurement_medium "recording saline solution"** → *extracellular solution*, with that phrase added as a synonym. The SI's recording solution has exactly the same recipe as what it calls "modified Tyrode's solution" (HyPer unit). I did not map it to Tyrode's, because that would be inferred from the recipe.
- **"30% ethanol in PBS"** (F1BC) is the solvent of the oxygen dye, not a cell bath; mapped as PBS + additive "30% ethanol".
- **New measures**: *oxygen equilibration time in a device* (root, time, qualifier `target`) and *histochemical stain intensity* (under histochemical staining), each with a standing key. "time to anoxic steady state" (F1C) also carries a `% pO2` value (0) under a time measure. That is arguably a second measure (*oxygen level in medium*) in one item, and the reader may want to split it.
- "microchannel geometry during gas perfusion" → *device membrane deflection*. That term is defined for pumped medium measured with a sensor; here it is gas flow judged by eye from a movie.
- "contractile activity" → *presence of beating*, and "calcium transients" → *presence of calcium transients*, with no synonyms (both wordings are generic). "after recovery" / "after reperfusion" inside measure wordings go back to the reader as split requests (time_point).
- **qPCR normalisation**: every F5C item states "fold change relative to RPMI + B27, normalized for GAPDH", so `normalised_to` is in the mappings. Western blot (F5D) normalisation is not stated, so I left it out.
- **No flags.** HFF-1 adopted as CVCL_3285. Ampicillin (CHEBI:28971) was also adopted for supplements, so "ITS + NEAA + streptomycin + ampicillin" now matches by code.

## Formula agent

- **Stern–Volmer formula written solved for the output.** The SI prints `I0/I = 1+kpO2`; the gate wants `output = expression`
  ("formula names ['pO2'] that are not inputs"), so the derivation states `pO2 = (I0/I - 1)/k`. The spec says "as the methods
  state it, as one equation" and does not say whether an implicit equation is allowed.
- **Stern–Volmer variable dimensions.** % pO2 is treated as a pressure and K as 1/pressure; the paper gives no units for k.
- **The printed 0% pO2 is near-trivial.** With I0 defined as the intensity at 0% pO2, a reading of 0% only says I = I0; no
  intensities are printed, so the step cannot be checked. The 30 s / 60 s times are read off traces, not derived.
- **Mortality vs viability.** The text prints 66 ± 5% mortality citing Fig. 3B, which plots % viable cells. Whether mortality
  = 100% − viability, or is relative to the control's viability, is not stated: written as `no_formula` with both as labelled
  alternatives, input pointing at F3B_viability_OGD3 (code: n 7 = n 7 consistent).
- **Live/Dead quantification not stated.** Hoechst counterstain suggests live/total nuclei, but live/(live+dead) is equally
  possible; five `no_formula` derivations with alternatives. No values printed or read (figures.yaml no_points), so none
  can be checked.
- **Pfaffl is named, its efficiencies are not.** "Pfaffl method" is mapped as a named operation to the proposed
  `pfaffl_relative_expression` (model); no primer efficiencies are reported, so both assumptions are *not stated*, and
  efficiencies of 2 (comparative Ct) are listed as an alternative. n = 2 per group for every transcript and blot.
- **Western blot "relative quantification".** Neither the reference group nor a GAPDH normalisation is stated (GAPDH is
  only in the antibody list): `no_formula` with ratio and ratio-of-products alternatives.
- **Proposals.** Two new given (model) entries: `stern_volmer_oxygen_quenching` (Lakowicz 2006) and
  `pfaffl_relative_expression` (Pfaffl 2001). `ddct_relative_expression` could later be derived from Pfaffl with
  et = er = 2; I did not propose that, as it would duplicate an accepted entry.
- No derivation looks wrong to me; there are too few printed numbers to judge.
