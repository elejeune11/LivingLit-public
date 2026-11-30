## Record reader

- **Most of this paper is not hiPSC-CM work.** Three systems are reported: neonatal rat ventricular myocytes
  (NRVMs) transfected with JUP2157del2, Dsg2mut/mut mice in vivo, and hiPSC-CMs from one ACM patient. I recorded all
  three, with the hiPSC arm (Fig. 7, Supplemental Tables 2 and 3) read in full detail.
- **Group kind for the NRVM cultures.** They are primary rat cells, not an engineered hiPSC construct, so
  *native tissue* was tempting; I chose `kind: engineered` so that the adenoviral `transgene` contrast (JUP2157del2
  vs nontransfected) stays computable, and wrote the hiPSC-only fields as *not applicable* in the NRVM units. The
  mouse in vivo groups are `native tissue` (they inherit nothing, which is right: no culture context applies).
- **Supplemental Tables 1–3 are images.** Each holds 111 targets × 3–4 comparisons (≈1200 printed numbers) in a
  picture of a spreadsheet, with no text layer. I transcribed the rows for the cytokines plotted in Fig. 4B
  (Table 1), Fig. 7D (Table 2) and Fig. 7E (Table 3) and anchored them with `kind: unit`; the remaining rows are
  **not recorded**. Their fold-change cells are colour bins ("<1", "2-4", ">20"), not measured values, and I wrote
  them as printed with `expressed_as: fold`.
- **Which comparisons from those tables.** For each transcribed target I wrote the two central pairs (disease vs
  control; Bay 11-7082 vs untreated disease) and added the other printed columns only where the table marks them
  significant. The unmarked cells of those columns are therefore not in the record.
- **Fig. 4 and Supplemental Table 1 are one unit** (likewise Fig. 7B/D with Table 2 and Fig. 7C/E with Table 3),
  although the spec says every table is a unit: the table is the complete data set of the same experiment the
  figure plots, and splitting them would put a P value and its figure in different units.
- **Sets with two members and one anchor.** `differentiation_factors` holds CHIR-99021 and IWR-1, but no sentence
  names both, and a context anchor must hold every word of the value. I wrote `value: CHIR-99021` with
  `qualifiers: {wnt_inhibitor: IWR-1}`, each with its own anchor. A set field that needs one anchor per member has
  no clean form in the schema.
- **Counts the paper does not state.** Wnt activation and inhibition durations, culture day of measurement and the
  number of lines could all be computed from the protocol (CHIR day 0 to day 2, two lines named); I wrote them
  *not stated* rather than deriving them.
- **Untreated JUP2157del2 cells.** Methods say transfected cultures treated with vehicle (DMSO) were the controls,
  but the Fig. 2 legend says "in the absence or presence of Bay 11-7082". I wrote `treatment: vehicle (dimethyl
  sulfoxide)` for the Fig. 1 units and `none` for Fig. 2.
- **Qualitative panels.** Fig. 1A/1B, Fig. 2, Fig. 5, Fig. 7A and the supplemental figures report distributions and
  array blots judged by eye, with no values, n or test. I recorded them as items with `stated_direction` only; a
  large part of the paper's claims rests on them.
- **Preparation wording.** The field values are worded from the quote that anchors them, which makes some of them
  awkward ("10% buffered formalin and paraffin", "lysed in radioimmunoprecipitation assay buffer", "fixation with
  methanol"): the paper never writes "fixed sections" or "lysate" for the mouse work.
- **Replication unit.** Fig. 1D's n is "5 microscopic fields from each condition" (supplement: 5 fields per culture
  well), so the n counts fields, not cultures. I wrote it as printed and judged the claims' replication dimension
  against it.
- **Two suspected errors logged**, not corrected: the Fig. 6 legend prints n=8 for Bay 11-7082–treated mice in
  panels E and F while Supplemental Figure 3 and Supplemental Table 1 print n=10 for the same cohort; and the
  Table's S-Amp for Dsg2mut/mut is printed as −0.042±0.05, at a different precision from every other S-Amp value
  and with a spread larger than the mean.
- **Correlation items** (Fig. 6, Supplemental Figure 3) relate two measures in the same animals, so they are not
  contrasts: I wrote them as measurement items over the groups involved, with r in `statistic` and the printed P.
  Only the LIX and OPN rows of the Pearson matrix (Supplemental Figure 3E/F) are recorded.

## Figures and data reader (F3)

- Fig. 3 (journal_version.pdf p. 7) is one embedded raster image (1312x1032 px, ~200 dpi), with no vector markers.
- There are no released data files. Supplemental Tables 1-3 hold only cytokine fold-changes, so no table gives the
  F3 values (pRelA/p65, % ejection fraction, % fibrosis, % apoptotic nuclei).
- Panel B (pRelA/p65 and total RelA/p65 / GAPDH) has horizontal bars with error bars and no individual points.
- Panels D, F and H are box plots with dots drawn over them. The dots sit on box edges, median lines and
  hatching, and they overlap each other. Far fewer dots are visible than the printed n (10/5/9/17); WT in D shows
  only 1-3 dots that can be told apart. Not every marker stands alone, so the unit is *not readable* (02-audit,
  raster counts). It is recorded in `figures.yaml: no_points.F3`. No script, readings or data rows were written.
- The legend says "Quantitative data in B, D, F, and H are shown as mean±SEM", but D, F and H are drawn as box
  plots (median, quartiles, whiskers, mean x). The record reader may want to flag this.

## Figures and data reader (F6)

- Fig. 6 (journal_version.pdf p. 11) is one embedded raster image (1313x939 px, ~200 dpi). It has no vector markers.
- There are no released data files. Supplemental Tables 1-3 hold only cytokine fold-changes, so no table gives the
  per-mouse (EF, fibrosis/apoptosis/LIX/OPN) pairs behind F6A-F.
- All six panels are scatter plots of individual mice, but markers overlap in every panel:
  - A: open circles are stacked at EF ~90 %, fibrosis 0, with another cluster at EF ~92 %.
  - B: open squares abut at apoptosis 0, EF 90-93 %.
  - C and D: grey, filled and open markers pile up at EF 88-93 %, near 0.
  - E and F: the WT grey circles and the responder open circles are stacked near expression 0-10.
- Not every marker stands alone, so the unit is *not readable* (02-audit, raster counts). It is recorded in
  `figures.yaml: no_points.F6`. No script, readings or data rows were written.
- The legend says "Data in A through D are shown as mean±SEM" (and the same for E and F), but every panel is a
  scatter of individual animals with no mean or error bars. The record reader may want to flag this.
- A and B show responders and non-responders separately, but the record's group `dsg2_bay` pools them. That is
  consistent with the printed n=17.

## Figures and data reader (S3)

- Supplemental Fig. 3 (supplement PDF p. 13) is one embedded raster image (1431x1802 px over 438x551 pt, ~235 dpi). It has no vector markers.
- There are no released data files, and no table gives the per-mouse (LIX/OPN, % apoptosis/% fibrosis) pairs.
- A-D are scatter plots of individual mice, but markers overlap in every panel:
  - The WT grey circles are stacked on the y axis at expression 0.
  - The responder open red circles pile up at expression 5-10, near 0 %, and several are cut by the x axis.
- Not every marker stands alone, so the unit is *not readable* (02-audit, raster counts). It is recorded in
  `figures.yaml: no_points.S3`. No script, readings or data rows were written.
- E and F are printed tables (Pearson p-value and r matrices). The record already holds their values as item statistics.
- Points visible in A-D: 5 grey, 5 filled red, 3 thick open (non-responders) and about 7 thin open (responders). That is
  consistent with the printed n=5/5/10, but the overlap near the origin means the count cannot be confirmed.
- The legend splits the Bay11-7082 mice into responders and non-responders, but the record's group `dsg2_bay` pools them.
- The record's suspected_error (Fig. 6 legend n=8 vs n=10 here) is unaffected.

## Vocabulary agent

- **Bay 11-7082 not in ChEBI by name.** The local lookup finds no hit for "Bay 11-7082"; I adopted CHEBI:85928
  "(E)-3-tosylacrylonitrile", which is the compound's structure, with "Bay 11-7082" as an anchored synonym. A person may
  want to confirm the identity.
- **Arrhythmogenic cardiomyopathy has no MONDO class.** MONDO only has arrhythmogenic right ventricular cardiomyopathy and
  syndromic forms, so the value maps to the broader MONDO:0004994 (cardiomyopathy), reported as `no_ontology_term`.
  2021_Bliley made the same choice.
- **Flag, platform "primary culture".** This says where the cells came from, not what they were grown on, and the Methods
  do not name the culture surface. Flagged *not a context* for a re-read (likely *not stated*).
- **Flags, several measures (6).** F1B, S1 and F3J each give the distribution of 3 to 5 proteins as one measure. F2 puts a
  whole cytokine array in one value. S2 groups echocardiography, trichrome, TUNEL and SAECG. F5 has one item for three
  cytokines and one for two cell populations. Each needs one item per protein, cytokine or measure.
- **Mouse vehicle.** The record writes the in vivo vehicle as "vehicle". The Methods give 65% DMSO, 15% ethanol and 20%
  saline, so I mapped it to that set (DMSO, ethanol, treatment:saline). treatment:saline's definition is about
  material-injection vehicles, so it fits only roughly. The Bay 11-7082 groups got the same vehicle, but their treatment is
  recorded as Bay 11-7082 alone, so code will see Bay against vehicle as a swap of treatments, not an addition.
- **One wording, three preparations.** "X expression (target/reference band)" is the same text in F4 (mouse myocardium
  lysate), F7D (hiPSC-CM lysate) and F7E (culture medium), so it is mapped once, to protein_level. For F7E the protein
  comes from medium, which is closer to secreted or released protein level. Only `preparation` tells them apart. A reader
  could give F7E its own wording ("... in culture medium") so it can map to secreted_protein_level.
- **Total and phospho protein.** The protein_level key matches on `measure.protein` and not on `epitope`, so I named the
  protein "phospho-RelA/p65 (Ser536)" against "total RelA/p65" to keep the two in separate strata.
- **RWT printed in mm.** The Table gives relative wall thickness as "RWT, mm", but RWT is normally a dimensionless ratio. I
  gave the new term dimension *dimensionless*, so the printed unit may fail a unit check. This looks like a printing error
  in the source.
- **IVSd.** Mapped to lv_wall_thickness with region "interventricular septum". I added a `phase` qualifier (end diastole).
  The existing key does not require phase.
- **"fractional shortening (FS)".** This is echocardiographic left ventricular FS, mapped to lv_fractional_shortening.
  Note that the bare synonym "fractional shortening" belongs to contractile_shortening
  (tissue shortening), so a bare "fractional shortening" in a mouse echo table would be mis-matched by code. That synonym
  should be revisited at the re-map.
- **"heart rate"** in mice is matched by code to contraction_frequency, an existing synonym. It is in vivo, so pacing is
  *not applicable*.
- **Preparation "in vivo".** This is set for all Table items, including HW/BW, which is weighed after excision, and for
  F6A/F6B correlations. I mapped it to living_animal_heart with no synonym, because "in vivo" would also cover implanted
  tissue.
- **cell_types "neonatal rat ventricular myocytes".** Added as a synonym of CL:2000046 (ventricular cardiac muscle cell).
  The species (rat) and age (1-day-old) are already in their own fields. A cell_line term
  `cell_line:neonatal_rat_ventricular_myocytes` exists from an earlier paper; this record puts *not applicable* in
  cell_line, which I left alone.
- **New ECG terms.** pr_interval, p_wave_duration and ecg_wave_amplitude (qualifier `wave`) are roots beside qt_interval,
  qrs_duration and qrs_amplitude. A shared ECG parent may be worth adding at a checkpoint.

## Formula agent

- **Heart rate from RR-I (T1_HR.hr_*)**: the paper never says HR = 1/RR; I wrote it as the named rate ("Heart rate, bpm") with `frequency_def`. Of means, wt_bay (461.5 vs 464) and dsg2_bay (508.5 vs 512) come out inconsistent. Observation for code: mean of per-beat or per-mouse 1/RR exceeds 1/mean(RR) by about HR·CV² (Jensen). With SD = SEM·√n this gives 461.5·(9.84/130)² ≈ +2.6 → 464.1 and 508.5·(10.3/118)² ≈ +3.9 → 512.4, so both printed values fit "mean of per-sample". Code cannot run that alternative without per-mouse points.
- **Fractional shortening (T1_FS.fs_*)**: the legend names it ("FS, fractional shortening") but gives no formula. I mapped it to `relative_decrease` from the group means of LVIDd/LVIDs. All four groups agree at printed precision.
- **RWT printed in "mm"**: relative wall thickness is a ratio of lengths but the Table gives it the unit mm. PWd is not printed and the formula is stated only by the ASE citation (ref 28), so I gave no_formula with two labelled alternatives.
- **LVM is under "Morphometry"**, but its method (weighed, or echo cube formula) is not stated. I gave no_formula.
- **EF** is stated only by citation (ASE guidelines, ref 28; ref 6). I gave no_formula on both EF items.
- **Fold changes (F4, F7D, F7E; 149 values)**: the supplementary tables say only "presented as fold-change", and the printed values are ranges or thresholds (">10", "2-3"). I wrote a ratio of group target/reference signals with inputs not stated, so these cannot be checked. Whether the ratio is of group means or a mean of per-sample ratios is not stated. The text's "≈13-fold" against the table's ">10" for IL-1β is consistent, but the table banding is coarse.
- **Western blots (F3B)**: the record's measure says "normalised to GAPDH", but neither the journal text nor the supplement states that normalisation (the supplement only lists an anti-GAPDH antibody), and no values are printed. I wrote no derivation.
- **In vivo TUNEL (F3_apoptosis_*)**: only "percent apoptotic nuclei" is named. The denominator (all nuclei? DAPI/hematoxylin?) is not stated.
