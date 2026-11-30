# 2017_Gao — ambiguity log

## Record reader

- **Half the paper is an animal study.** Figures 4, Online III and Online IV measure the infarcted *mouse* heart,
  not the engineered tissue. The schema has no group kind for a treated animal: *native tissue* and *other study*
  would make every MI vs MI+hCMP pair a benchmark comparison with no contrast, which misrepresents real experimental
  contrasts. I kept those groups *engineered* (the default), wrote `species: mouse`, marked every hiPSC culture field
  *not applicable* for those units (the sample measured is host myocardium), and let the groups differ in
  `disease_model` (myocardial infarction / none) and `treatment` (hCMP transplantation / cell-free scaffold / none).
  Units that measure the human graft inside the mouse (F3B, TXT1, TXT2) keep the hiPSC context and `species: human`.
- **`default_context` is empty.** Because the scaffold-only unit (F1) and the in vivo host units mark the culture
  fields *not applicable*, nearly every field differs between units, and the rule "a field that differs between units
  is written in each unit, never in `default_context`" leaves nothing paper-wide. The record therefore repeats the
  context in each unit.
- **`differentiation_factors` spans two sentences.** The GSK-3β inhibitor and the Wnt signaling inhibitor are named in
  consecutive sentences, so no single quote holds both words of the set. I wrote the set value with its own
  `anchor` (the GSK-3β sentence) rather than splitting the field or dropping a factor; the schema allows one anchor
  per value, so the Wnt half is unverified by the gate.
- **Which bracket is which, in bar charts.** Fig. 2C prints two `**` brackets over the day 1/3/7 bars; I read them as
  contraction speed (day 7 vs day 1 and day 7 vs day 3) because the brackets sit over the black contraction bars and
  because the text claims an increase. Relaxation got a measurement item with a stated direction and no test. In
  Online Figure II, each marked gene carries two brackets; I assigned the upper to hCMP day 7 vs hCMP day 1 and the
  lower to hCMP day 7 vs monolayer day 7, following the two sentences in the Results. For αMHC (`**` and `*`) and for
  Online Figure IV (`**` and `*`) the assignment changes which P goes with which pair; I could not resolve it from
  the printed figure.
- **Fig. 2I–J groups are named only inside the image.** "Inside Structure" and "Outside Structure" appear on the x
  axis and nowhere in the text, and no context field holds the distinction, so the two groups carry it as
  `other_conditions` anchored to the figure (`kind: unit`) and have no differing context field.
- **Conduction velocity and APD curves.** Panels 2F and 2G plot many pacing cycle lengths, but only 800 and 300 ms are
  named in text or legend. I made groups for those two only rather than invent levels I cannot name.
- **`measurement_medium` for the calcium transients** is Tyrode's salt solution, which the Methods name for
  de-esterification; the medium during the recording itself is not stated separately. I took it as the bath.
- **`preparation`.** The paper never says "intact tissue", so functional in vitro units are *not stated* rather than
  inferred; immunostained units are *fixed*, the qPCR unit is *total RNA*, the engraftment unit *total DNA*.
- **Seeded population of the control patches conflicts.** The Fig. 2M legend says known quantities of hiPSC-CMs were
  seeded; the Supplemental Methods say the control patches held the same 2:1:1 ratio of CMs, ECs and SMCs. Recorded
  the legend's wording with a `suspected_error` on the item; nothing corrected.
- **Online Figure II axis labels** print "MHC" twice (the α and β are missing from the printed labels); logged as a
  suspected error on the αMHC item.
- **Claims that rest on missing files.** The synchronous-beating claim rests on Online Videos IV and V, which are not
  in the paper's folder (all five videos are in `source.missing`); the claim is judged *cannot judge* on support and
  presence.
- **Instrument resolution (≈600 nm lateral, 1.8 μm axial) and the single-photon printer figures (≈30 μm, ≈50 μm)**
  are properties of apparatus, cited to earlier work rather than measured here; they are not evidence items. The
  "7:1 native CM aspect ratio" is recorded as a literature claim, not as a native-tissue group, because no source
  is given for it.
- **The peak beat rate** is named in the Methods as something the motion-vector software measures, but no value or
  panel reports it; left out.
- **The engraftment value 11.2 ± 2.3 % is printed a second time** in the histology sentence (TXT1). A value belongs to
  one item, and the item carries one anchor, so the repeat is not written a second time under a source suffix; the
  abstract's 24.5 % and 11.2 % are.

## Figures and data reader (S2)
- Online Figure II (supplement p. 22, vector) plots mean bars with upper error bars for monolayer/hCMP on days 1 and 7 per gene; it shows no individual points, so it is recorded as `no_points: S2`. No script was written.
- The paper has no released data files. No supplement table gives the qPCR values.
- The panel A x labels print as "MHC" twice. The α/β glyphs are missing from the text layer, so αMHC and βMHC can be told apart only by their order, matching the legend (αMHC, βMHC).

## Figures and data reader (S3)
- Online Figure III (supplement p. 23, vector): panels B (TUNEL+ %), D (vascular density) and E (arteriole density) plot one filled bar per group (MI, MI+Scaffold, MI+hCMP) with an upper error-bar cap only; the vector layer holds no point markers. Recorded as `no_points: S3`; no script was written.
- Panels A and C are micrographs. The paper has no released data files, and no supplement table gives these values.

## Figures and data reader (S4)
- Online Figure IV (supplement p. 24, vector): panel B (Ki67+ cells/HPF) plots one filled bar per group (MI, MI+Scaffold, MI+hCMP) with an upper error-bar cap only; the vector layer holds no point markers. Recorded as `no_points: S4`; no script was written.
- Panel A is micrographs. The paper has no released data files, and no supplement table or text gives these values.

## Vocabulary agent

- **Cell line identity.** The vocabulary's `cell_line:zhang_hcipsc` ("hciPSC") is a Sendai-reprogrammed line from left-atrial fibroblasts; this paper's hciPSCs were reprogrammed from male cardiac fibroblasts with lentiviruses. I could not tell whether they are the same line, so I added an own term (`cell_line:gao2017_lentiviral_hcipsc`) with no synonym. If a person knows they are the same, the two should be merged at a checkpoint.
- **Unnamed differentiation molecules.** The paper names only classes ("GSK-3β inhibitor", "Wnt signaling inhibitor"). I adopted the ChEBI role classes CHEBI:91092 (EC 2.7.11.26 (tau-protein kinase) inhibitor; GSK-3 is EC 2.7.11.26) and CHEBI:78031 (Wnt signalling inhibitor), with the paper's words as synonyms. These are classes, not compounds: under a key they will look *broader* than CHIR99021 or IWP2, not the same.
- **hCMP platform.** The cells are seeded onto the surface of a pre-formed multiphoton-printed GelMA scaffold, and the paper does not say whether it is 2D or 3D. I mapped hCMP and "control patch" to `platform:biomaterial_scaffold` (format not stated). I did not add "hCMP" as a synonym because the same group's later hCMPs are fibrin patches. Also, `substrate:gelma_hydrogel` is defined for cells *embedded* in GelMA, but here the cells sit on its surface. I still added "gelatin methacrylate" as a synonym because the material is the same; the platform term carries the format.
- **"Matrigel-coated plates".** The F2M legend says cells were seeded "into Matrigel" and the Results say "on Matrigel-coated plates". I followed the reader and mapped it to 2D culture.
- **Gene names.** The qualifiers keep the paper's names (cTnT, αMHC, SERCA2, PLB, NCX1…), not HGNC symbols. Text comparison will miss TNNT2 against cTnT in other papers.
- **Flag: preparation "echocardiographic assessments"** (F4BC) is *not a context*: it is the measurement method. The reader should give the preparation (e.g. in vivo heart) or *not stated*.
- **Possible reader issues (not fixed):** "fixed sections" is not printed (the text says "the sections were fixed"). Stromal_cell is *none* although hciPSC-SMCs are in cell_types. The F2M suspected-error note (CMs only, or the 2:1:1 mix, seeded in controls) is left for the reader. Bovine pericardium is also sutured over the hCMP in vivo (Results), but no in vivo context records it.
- **New measures:** fabrication fidelity (coverage area, intensity variation of the printed scaffold); mean orientation angle (a new dimension, `angle`); surviving fraction of seeded cells (under cell viability: a count over cells seeded, not a live share); ratio of cell type counts (a three-way ratio, 1.42:0.93:1). I judged the ratio to be one composition measure and did not flag it as several measures.
- **Infarct wall thickness** is a percentage of the septal wall. I mapped it to LV wall thickness with `expressed_as: normalised` and `normalised_to: septal wall thickness`, although that term's scope says it is absolute.

## Formula agent

- **No figure readings or data rows exist** for this paper (every panel is bars or means only), so every derivation is checked against the library's formulas only: code finds each one consistent with its entry but can rebuild none of them.
- **Infarct size has two definitions.** The Fig. 4 legend says "a percentage of the circumflexion length of the left ventricular free wall"; the Supplemental Methods say "the percentage of the surface area of the left ventricular anterior wall occupied by scar". I wrote the legend's length ratio and gave the area fraction as a labelled alternative. Observation for code: the same measure is described two ways.
- **Infarct wall thickness:** the legend says "a percentage of the thickness of the septal wall"; the Supplemental Methods say "the ratio of the thicknesses". I treated them as the same ratio.
- **Calcium transient F/F0:** F0 is taken from "background regions", not from the cell's diastolic baseline. I wrote the formula as stated (a ratio). This is not the usual baseline-referenced amplitude, so it may not compare with other papers' F/F0.
- **Normalised angle:** "normalized to the average longitudinal angle of the channel walls" could be a ratio or a difference. I wrote the ratio and gave the difference as an alternative.
- **qPCR:** 2^-ΔCt normalised to GAPDH, then normalised to day-1 monolayers (Online Fig. II legend). I wrote two steps: `ddct_relative_expression` with ddct := ΔCt, then `ratio_def`. The paper does not say whether the day-1 reference is the group mean (one constant) or one sample per pair.
- **EF uses the cube formula on an LAD-ligation (regional) infarct.** For the assumption "minor axis represents the whole ventricle", I reported only the ligation quote, with no numeric limit, so code gives "reported". A person may judge that this assumption fails in the MI groups.
- **Histology engraftment:** "multiplying by 15" (every 15th section) is in the equation as a printed constant. "Multiplying by 100" is left to the percent convention.
- **TXT2 ratios** ("1.42: 0.93: 1") are one printed string with no single value path, so the CM/EC and SMC/EC derivations name no output.
- **No formula:** the contraction and relaxation speeds are stated only by citation (Huebsch et al., cs12), and scaffold fidelity is described as a "pixel-by-pixel comparison" with no formula.
