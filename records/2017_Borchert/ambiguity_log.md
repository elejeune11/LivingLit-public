## Record reader

- **Patients as groups (ST1, TXT1).** Online Table 1 (patient age, sex, trigger, LVEF, NYHA) and the whole-exome
  sequencing results are statements about the donors, not about cultured cells. The schema has no donor object, so I wrote
  them as units whose groups are the patients themselves with `kind: native tissue`, which keeps them from inheriting the
  culture context. A patient is not tissue; "donor" would be the right kind.
- **Donor age in the figure units.** Table 1 states each donor's age, but no figure legend says which donors a panel's
  `cell_line` list stands for in terms of age, so `donor_age` is *not stated* in `default_context` and appears only in the
  ST1 and TXT1 patient groups. Carrying the ages into the engineered groups would be an inference.
- **`number_of_lines`.** Online Table 5 gives, per figure, "24 cells of 3 controls", "41 cells of 3 patients" and so on.
  I left `number_of_lines` as *not stated* paper-wide rather than writing a per-group count, because the printed counts are
  of donors (controls/patients), not of cell lines, and several donors contributed two lines (Online Table 2).
- **Genotype of the TTS lines.** The paper found variants in patients 2 and 5 only, and never writes a genotype for the
  lines used in a figure. TTS groups therefore carry `genotype: not stated` and only the TXT1 groups carry the variants.
  The `genotype ~ disease_model` link will not fire for the figure units.
- **Purity conflict.** The Methods state ">90% cardiac TNT+", the Results ">85% at culture day 60", the Fig. 1A legend 87%
  and the panel 86.7%. I put ">90% cardiac TNT+" in `default_context` (the Methods statement, which covers the whole paper)
  and recorded the Results and legend values as the F1A item, with a `suspected_error`.
- **Significance marks without assignable pairs (Fig. 1E, 4C, 4D, 5B, 5E).** Several panels print brackets and asterisks
  over bars whose membership I could not read with certainty from the page. Where the text names the comparison I wrote the
  pair; where it does not (Fig. 4C and 4D per-dose asterisks) I wrote one item per arm with the text's `stated_direction`
  and noted on the unit that the per-dose pairs are left to the figures reader. Fig. 1E's "significantly greater in TTS
  after Iso" is written as a main effect of the two Iso doses because the figure's bracket spans more than one pair.
- **Dose levels as groups.** The Fig. 2J, 4C and 4D dose axes carry up to seven Iso levels; the text names only some. I
  wrote groups for the named levels and put the full axis range in a unit `note`, rather than inventing group labels for
  doses that appear only as tick marks.
- **P printed as a legend threshold sentence.** Most panels mark significance with asterisks and define the thresholds in
  the legend. Following the spec I wrote the legend's threshold sentence ("*p < 0.05; **p < 0.01; ***p < 0.001 (legend)")
  rather than a P. Where a figure mixes `*` and `§` with different meanings (Fig. 2E–H, 5E) I wrote the mark that the item's
  comparison carries, which is my reading of the panel.
- **Fig. 3C has two kinds of curve in one panel** (acute, 24-h pre-incubated, and b-blocked), and Fig. 3E replots the same
  EHMs. I made one unit F3CE for both, since they are the same experiment on the same EHMs.
- **"μmol" versus "mmol" in the main text.** The extracted text renders μ as m throughout the main PDF ("1 mmol/l Iso"
  where the figure prints "1 μmol/L"). I wrote values and context as printed in the figures and used the extractor-friendly
  form only inside quotes where the quote would otherwise not be found.
- **Relaxation (Online Fig. 6A).** The Results state faster relaxation in TTS EHMs; the supplement legend states no
  significant difference by one-way ANOVA. I recorded the item with the legend's statistics, the text's direction, and a
  `suspected_error`, and let claim D5 oppose it.
- **Representative blots and images** (Fig. 1B, 1C, 2D, 5A, 5F, Online Fig. 1, 4A, 8A, 9) print no numbers. I wrote the
  qualitative ones as items with `stated_direction` where the paper states a direction, and left the Sanger
  electropherograms (Online Fig. 9) and the teratoma and pluripotency panels (Online Fig. 1) out as characterisation of the
  lines rather than measurements of groups.
- **Measurement medium of the FRET experiments** has no name in the paper ("a buffer containing 144 mmol/L NaCl …"), so the
  stated value is a fragment of that sentence rather than a short term.

## Figures and data reader

- **F1D (Fig. 1D, p. 4).** Both panels (annexin V % top, annexin V/PI % bottom) plot only bars with SEM error bars,
  3 control and 3 TTS bars each, no individual points. Recorded as `no_points` in `figures.yaml`; no script written. No
  released data file or table gives these values (the paper ships main.pdf and mmc1.pdf only). The record's item
  `f1d_annexin_pi` covers the bottom panel but is not in the figures-needed list; it is in the same position.
- **F1E (Fig. 1E, p. 4).** NR4A1/GAPDH plotted as 12 bars with SEM error bars only (6 control, 6 TTS: Basal, Iso 100 nmol/L,
  Iso 5 mmol/L, Epi 100 nmol/L, Epi 500 μmol/L, Epi rec), no individual points. Recorded as `no_points`; no script. No table
  gives these values (Online Table 3 lists only primers, Online Table 4 antibodies). The printed fold changes in the Results
  ("16- to 19-fold" etc.) are the only numbers. Note: the axis is NR4A1/GAPDH in absolute ratio units (Basal ≈ 100), not
  fold over basal; the record's `unit: "fold"` for those printed values is the text's wording.
- **F2AC (Fig. 2A to 2C, p. 6).** 2A and 2B are single representative CFP/YFP traces (one cell each), not group data.
  2C plots 6 bars with SEM error bars only (change in FRET ratio, % of 1 mmol/L TTS; control and TTS at 100 nmol/L,
  1 μmol/L and 1 mmol/L Iso), no individual points. Recorded as `no_points`; no script. Online Table 5 ("Figure 2C:
  FRET-ratio Iso") gives only differentiations and cells per line (24 cells of 3 controls, 41 cells of 3 patients), no
  values. The bar labels read "24/6" and "41/7" (cells/differentiations?), while Online Table 5 sums to 6 control and 7 TTS
  differentiations, which agrees. The y axis is % of 1 mmol/L TTS, not the fold changes printed in the Results (1.18, 1.55,
  1.98); the fold values cannot be checked against the plotted scale without the 100 nmol/L baseline of each group.
- **F2DH (Fig. 2D to 2H, p. 6).** 2D shows representative Western blots only. 2E (pPLN-S16/PLN), 2F (pRYR2-S2808/RYR2
  [norm.]), 2G (pCav1.2-S1928/Cav1.2 [norm.]) and 2H (pTNI-S23-24/TNI [norm.]) each plot 6 bars with SEM error bars
  (control and TTS at Basal, Iso 100 nmol/L, Iso 5 mmol/L) and no individual points. Recorded as `no_points`; no script.
  No supplement table gives values; the Online Figure 3 legend gives only n. The printed fold changes in the Results
  (5.7, 13, 14, 3.3 to 6.4, 3.3 to 3.7, 1.2 to 3.0, 1.5 to 1.6) are the only numbers. In 2F to 2H, Basal is set to 100 in
  both groups ([norm.]), so the TTS-vs-control fold changes for RYR2, Cav1.2 and TNI cannot be read from those panels.
- **F3A (Fig. 3A, p. 8).** Vector panel: 10 filled bars (control blue, TTS orange; Basal, Iso 100 nmol/L, 1 μmol/L,
  1 mmol/L, 5 mmol/L), SEM caps, two legend swatches, significance brackets (** / *** / **). No marker objects and no
  individual points (n = 148 TTS and 153 control cells). Recorded as `no_points`; no script. No supplement table gives
  values. The only T50 numbers are the basal means ± SEM in the Results (883.6 ± 30.3 vs 1,018.3 ± 35.6 ms); the Iso
  100 nmol/L and 1 mmol/L items (f3a_t50_iso100, f3a_t50_iso1mm) have no printed values, only legend p thresholds.
- **F3B (Fig. 3B, p. 8).** One mean ± SEM marker per group at each of 10 calcium levels (0.2 to 4 mmol/L), joined by a
  fitted curve; no individual EHM points (n = 15 control, 14 TTS EHMs). Recorded as `no_points`; no script. The supplement
  table "Figure 3B, Online Figure 6B, C: Force of contraction [mN]" gives only differentiations and EHMs per line
  (4 + 11 control, 3 + 11 TTS; its TTS column is headed "cell number (n)"), no values. No force value is printed in the
  text, so f3b_foc has only the stated direction and the legend's *p < 0.05.
- **F3CE (Fig. 3C and 3E, p. 8).** Fig. 3E (the listed groups c, c_iso24h, t, t_iso24h) is four filled vector bars with
  SEM error bars (Iso EC50 fold-change); no markers and no images on the page, so no individual EHM points (n = 11/5
  control, 10/7 TTS). Fig. 3C is mean concentration-response curves with SEM error bars. Recorded as `no_points`; no
  script. The supplement table "Figure 3E: Iso EC50 [fold-change]" gives only differentiations and EHMs per line, no
  values. The mean EC50s behind 3C are printed in the Results (f3c_ec50, f3c_ec50_iso24h); the fold-changes in 3E are not.
- **S6B (Online Figure 6B, mmc1.pdf p. 31).** Vector panel: four filled bars (black control, dark grey control Iso 24h,
  light grey TTS, lightest grey TTS Iso 24h) with SEM caps and one *** bracket over the TTS pair; no marker objects and
  no images on the page, so no individual EHM points (n = 15/5 control, 14/7 TTS). Recorded as `no_points`; no script.
  Online Table 5 ("Figure 3C, Online Figure 6B") gives only differentiations and EHMs per line, no values, and no
  beating frequency is printed in the text. The legend's single *** does not say which pair it compares; the bracket
  spans TTS to TTS Iso 24h by position.
- **F4AB (Fig. 4A and 4B, p. 10).** Vector panels: per panel 8 filled bars (control blue, TTS orange; Iso 0.01, 0.1, 1,
  1000 μmol/L) with one-sided SEM caps, two legend swatches and significance brackets; no marker objects and no individual
  cells (legend: 23 to 51 cells ICI, 11 to 29 cells CGP). Recorded as `no_points`; no script. No supplement table gives
  values. The brackets agree with the record's items (4A: * at 0.1, ** at 1, *** at 1000; 4B: * at 1, ** at 1000). The y
  axis reads "Change in FRET [%]" but runs 0.0 to 1.0, so it looks like a fraction rather than a percentage. The record's
  0.01 μmol/L groups (ici_*_001, cgp_*_001) have no item.

## Figures and data reader (F4C)
- Fig. 4C (MEA beating frequency, Control and TTS panels, page 10): mean curves with SEM error bars only; each marker is the mean of n = 3 MEA experiments at one Iso dose, so there are no individual points. Recorded as `no_points` in figures.yaml; no script written.
- No released data file; the supplement (mmc1.pdf) has no table with these frequencies.
- Record note: the figure prints "****" under the Control CGP+ICI 0.1 umol/L point, but the legend defines only ** and ***.
- Fig. 4D (relative T50, Control and TTS panels, page 10): filled vector bars with SEM error bars only; no individual cells plotted. Recorded as `no_points` in figures.yaml; no script written.
- The supplement table "Figure 4D/ Online Figure 7A+B/Online Figure 10: rel. T50 [%]" gives only differentiations and cell counts per line (69 control cells of 3 controls; 73 TTS cells), no T50 values; no released data file.
- Each condition's 0 umol/L bar is normalized to 100 %, so the per-condition comparisons in `f4d_t50_subtypes` and `f4d_blockade` cannot be checked from points.

## Figures and data reader (F5B)
- Fig. 5B (Oil Red O area, page 12): 10 filled vector bars (control blue, TTS orange) with one-sided SEM caps and significance brackets; no marker objects and no images inside the panel, so no individual images are plotted. Fig. 5A is representative micrographs. Recorded as `no_points` in figures.yaml; no script written.
- No released data file (main.pdf and mmc1.pdf only); no supplement table gives the areas.
- The axis is "rel. Positive Oil Red O Area [%]" (0 to 800), with TTS Basal near 100; the printed 5.0- to 5.7-fold values (f5b_lipid_epi100, f5b_lipid_epi500) are the text's ratios and cannot be checked from points.
- Brackets: ** and *** span TTS Basal to TTS Epi 100 nmol/L and TTS Epi 500 umol/L by position, consistent with the record's legend p values.

## Figures and data reader (F5CD)
- Fig. 5C (CD36/GAPDH, 0 to 2000) and 5D (CPT1C/GAPDH, 0 to 200), page 12: 10 filled vector bars each (control blue, TTS orange; Basal, Iso 100 nmol/L, Iso 5 mmol/L, Epi 100 nmol/L, Epi 500 umol/L) with one-sided SEM caps and * brackets; no individual differentiation points. Recorded as `no_points`; no script written.
- No released data file; the supplement table for Figure 5C/5D gives only differentiations per line (7 control, 7 TTS), no values.
- The printed fold changes (6.1, 7.1, 1.7, 1.6) cannot be checked from points. By eye, the axis is labelled "CD36/GAPDH" with control Basal near 100, i.e. values look scaled to control Basal = 100 although the legend says "ratio of normalized mRNA to GAPDH"; not recorded as a value.

## Figures and data reader (F5E)
- Fig. 5E (mitochondrial area, page 12): 6 filled vector bars (control blue, TTS orange; Basal, Iso 100 nmol/L, Iso 5 mmol/L) with one-sided SEM caps; no marker objects and no images inside the panel, so no individual images are plotted. Fig. 5F is representative micrographs. Recorded as `no_points` in figures.yaml; no script written.
- No released data file; the supplement table "Figure 5E: Mito/α-actinin area" gives only differentiations and image counts per line (46 to 54 control, 70 to 80 TTS images), no values.
- The y axis is labelled "Mito/α-actinin Area [%]" but runs 0.0 to 1.5, which reads as a ratio rather than a percentage (the Methods describe a ratio of two pixel percentages).
- Marks by position: * over a bracket in the control group (Basal to Iso 5 mmol/L) and §§§ over TTS Basal, consistent with f5e_mito_control and f5e_mito_tts_basal; § also sits over TTS Iso 100 nmol/L and Iso 5 mmol/L, which no item records.

## Figures and data reader (S2E)
- Online Fig. 2E (mmc1.pdf page 27): 8 panels, each 2 filled vector bars (control black, TTS grey) with one-sided SEM caps; no marker objects, curves or images inside the panels, so no individual Western experiments are plotted. Online Fig. 2D is representative blots. Recorded as `no_points` in figures.yaml; no script written.
- No released data file; the supplement table "Online Figure 2E: basal expression/phosphorylation" gives only differentiations and Western counts (7 control / 8 TTS Western experiments for PLN), no values.
- The SERCA panel's axis reads "SERCA/GAPDH" (record measure says SERCA2a). Blot lanes in 2D are labelled 2-C-1, 3-C-1, iFB3 for controls while the record's group lists iFB2; noted only.

## Figures and data reader (S3)
- Online Fig. 3 (mmc1.pdf page 28): panels A to E are filled vector bars (control black, TTS grey) with one-sided SEM caps; no markers, curves or images, so no individual Western experiments are plotted. Recorded as `no_points` in figures.yaml; no script written. No released data file exists for this paper (PDFs only).
- Online Table 5 gives only counts: 3D (RYR2) 6 Western exp. of 3 controls / 7 of 3 patients; 3E (TNI) 3 of 2 controls / 3 of 2 patients. The record item `s3de_ryr2_tni_epi` prints "n=6/7" for both RyR2 and TnI, which fits 3D only; 3E is n=3/3 per the table. Noted for the record reader.
- 3A (absolute pPLN-S16/PLN) and 3B/3C (normalized) plot the same marker; only 3A is the record's item s3a. 3C is Iso, not Epi, and is shared with Fig. 2E in Online Table 5.

## Figures and data reader (S4B)
- Online Figure 4B (p. 29 of mmc1.pdf): two filled vector bars (control, TTS) with one-sided SEM caps and an n.s. bracket; no markers, no images in the panel. Not read (no individual points); recorded as `no_points`.
- No released data file; the Online Table (Figure 2J/Online Figure 4B) gives only N differentiations and n MEA measurements (8 control of 3 lines, 7 TTS of 2 patients), matching the record's n. Its TTS rows list 1-TTS and 8-TTS only (the "2 patients" fit the record's cell_line).

## Figures and data reader (S7AB)
- Online Figure 7A (T50) and 7B (rise time) (p. 32 of mmc1.pdf): filled vector bars (4 per control/TTS panel) with one-sided SEM caps and significance brackets; no markers, no individual cells. Not read; recorded as `no_points`, no script.
- No released data file; the Online Table (Figure 4D/ Online Figure 7A+B/Online Figure 10) gives only differentiations and cell numbers. Record n (TTS 73 cells for t_ici and t_noinh) matches the legend (73 TTS cells); the legend gives one cell total per genotype, not per treatment, so per-group n = 73 is the legend total applied to each bar.

## Figures and data reader (S7C)
- Online Figure 7C (p. 32 of mmc1.pdf): control and TTS panels of frequency [Hz] vs Iso, 4 conditions (no inhibitor, ICI, CGP, CGP+ICI) with one vector marker plus SEM bar per dose (16 markers per panel). The legend says data are mean±SEM of n = 3 MEA experiments, so the markers are means, not individual experiments. Recorded as `no_points`, no script. No released data file; the Online Table (Figure 4C/Online Figure 7C) gives only counts (3 MEA measurements of 2 controls; 3 of 3 patients), matching the record's n = 3.
- The record's item s7c_frequency_ici says "without Iso", but the panel plots frequency against Iso doses (0 to 1000 µmol/L); the item's comparison would be the 0 µmol/L markers. The CGP group the panel plots has no record group (the record lists no inhibitor, ICI, ICI+CGP only). Noted for the record reader.

## Figures and data reader (S7F)
- Online Figure 7F (p. 32 of mmc1.pdf): filled vector bars (Change in FRET [%], axis 0.0 to 1.0; ICI red, CGP blue, ICI+CGP purple; control and TTS at 0.01, 0.1, 1, 1000 µmol/L Iso) with SEM error strokes; no markers and no images. Recorded as `no_points`, no script.
- Groups c_cgp and c_ici (item s7f_b2_over_b1_control) get no values from figure, text or data; the paper has no released data files, and the Online Table (Figure 4A-B/Online Figure 7F) gives only differentiations and cell counts.- **S8 (Online Figure 8, mmc1.pdf p. 33).** 8A is the original Western blots. 8B is five vector bar panels (CAV1.2-S1928,
  NR4A1/GAPDH, PLN-S16, RYR2-S2808, TNI-S23/24, all normalised to Iso 1 mmol/L) with filled bars (control black, TTS grey)
  and one-sided SEM caps; the only other vector objects are the "+ISO" braces. No markers, no images, so no individual
  Western points. Recorded as `no_points`; no script. Online Table 5 gives n = 3 Western experiments of 3 donors per group
  for PLN/RYR2/TNI, but only 2 of 2 donors for Cav1.2 and NR4A1, while the record's items give per_group n = 3 for all
  measures (the items pool all five targets). Online Table 5 lists 1-TTS, 2-TTS, 5-TTS for PLN/RYR2/TNI but only 1-TTS and
  5-TTS (and 3-control, iFB2) for Cav1.2/NR4A1, so the record's single `cell_line` per group covers both line sets.

## Figures and data reader (S10)
- Online Figure 10 (mmc1.pdf p. 35): five panels (2-TTS, 5-TTS, 8-TTS, 3-control, iFB2-control), each 20 filled vector bars (no inhibitor, ICI, CGP, ICI+CGP at 0, 0.1, 1, 1000, 5000 µmol/L Iso) with SEM error strokes and stars; no marker objects and no images, so no individual cells are plotted. Recorded as `no_points`; no script.
- No released data file (PDFs only). The Online Table (Figure 4D/ Online Figure 7A+B/Online Figure 10) gives only counts: 2-TTS 26, 5-TTS 24, 8-TTS 23, 3-control 22, iFB2 22 cells (2 differentiations each), matching the record's per-group n.
- Each panel's y axis is labelled "T50 [ms]" but runs 0.0 to 1.5 (relative T50, as the legend and record measure say). The figure also plots a 5000 µmol/L Iso dose that the Online Table heading omits. Its groups are per line × inhibitor × dose; the record's S10 groups are per line only.

## Vocabulary agent

- **Cell lines not in Cellosaurus.** The pinned release has only UMGi145-A/UMGi146-A (10-TTS, 11-TTS, donors of a later
  study) under Takotsubo, and nothing for iFB2. I added eight own terms, one per donor (1-, 2-, 5-, 8-TTS; 1-, 2-,
  3-control) plus iFB2, with the clone as a qualifier ("1-C-1", "8-TTS-1, 1-TTS-1"). The paper's own name "2-controls"
  (supplement legends) is a synonym of 2-control. A donor-level term with clone qualifiers was my choice; a term per clone
  would also fit Online Table 2.
- **CGP and ICI not added as synonyms.** They abbreviate CGP 20712A and ICI 118551 here, but other CGP and ICI compounds
  exist (CGP 12177, ICI 182,780), so the bare abbreviations would be broader than the terms. The six treatment values
  that use them are stored mappings.
- **"Three-month-old" (day_of_measurement) flagged** *not a context*: it is a quantity, but code does not parse the
  hyphenated adjective ("4 week-old EHM" parses). None of the flag kinds fits a quantity that does not parse. Rewriting
  it as "three months" would fix it.
- **"primary skin fibroblasts" in TXT1 preparation flagged** *not a context*, with a split request to `cell_types`: it
  names the source cells of the sequenced DNA, not a preparation.
- **Six measures flagged *several measures*:** several genes or phosphosites in one item (SOX2 and LIN28; ACTN2, α-MHC,
  β-MHC, cTNT; RYR2 and Cav1.2; RyR2 and TnI; the two "phosphorylation of PKA targets" items in Online Fig. 8).
- **New measures:** `measure:camp_level` (Epac1-camps FRET; the β1 and β2 "responses" are the same measure under
  different blocker treatments), `measure:lipid_stained_area_fraction` (Oil Red O area, under lipid droplet content) and
  `measure:population_variant_allele_count` (ExAC counts). The ExAC items describe a population database, not cells. I
  gave them a measure instead of flagging them because the reader recorded them on purpose.
- **Suspected record issues.** `txt1_rbm20` is worded "allele frequency" but its printed value is the number of alleles
  screened (>121,000) with no carrier. `s3a_pln_epi` has the measure "PLN-S16 phosphorylation (absolute)" but its method
  is "ratio of normalized phosphorylated protein over total protein", and those two disagree. "PLN-S16 phosphorylation
  (absolute)" is mapped to protein_level (phospho-PLN against GAPDH/α-actinin), following the F2E method.
- **Preparation "Engineered heart muscle (EHM)"** is mapped to intact tissue, as earlier papers' "EHT" and "whole EHT"
  were. The value names the construct, not the preparation.
- **FRET buffer** ("buffer containing 144 mmol/L NaCl") is mapped to the broader term extracellular solution. It is an
  unnamed HEPES-buffered saline.
- **Oil Red O** gets a child term of lipid droplet content because an area fraction and a dye intensity are different
  numbers. "mitochondrial area normalized to a-actinin" maps to mitochondrial area fraction, with normalised_to "a-actinin
  area".

## Formula agent

- No data.yaml or readings.yaml exist (every figure is in `no_points`), so 38 of 40 derivations have only not-stated
  inputs: they record the method and the output, and code says "cannot rebuild". The one numeric chain is Fig. 3E
  (Iso EC50 fold change to the respective untreated group), rebuilt from the EC50s printed for Fig. 3C (TTS 19/6 = 3.2,
  control 64/13 = 4.9); Fig. 3E prints no fold values to judge them against. The bars of Fig. 3E, 2E-H, 5B and 5C could
  be read from the figure by a reader to give these chains inputs.
- Fold "ranges" (`over: [g1, g2]`: NR4A1 16-19, Cav1.2 3.3-3.7, control RYR2 1.2-3.0 / Cav1.2 1.5-1.6) do not say which
  end belongs to which dose, so those derivations carry no `group`. Control NR4A1 is printed "10- to 8-fold" (lo > hi):
  recorded as printed.
- The fold reference is implied, not named, for NR4A1 (basal of the same genotype) and for the MEA "Frequency
  (Fold-Change)" of Fig. 2J (presumably each experiment's pre-Iso rate). Written as ratio_def with the reference
  not stated.
- FRET folds (1.18, 1.55, 1.98): the text says "increase in the CFP/YFP ratio" while Fig. 2C plots the *change* in
  FRET ratio; fold of the change vs fold of the ratio is a labelled alternative. Text "1 mmol/l (1.55-fold)" vs the
  record's 1 μmol/l group: a lost μ glyph, not a disagreement (checked only through the record).
- Fig. 3D "222 ± 32 %" change in beating frequency: percent change (relative_change) vs percent of baseline is
  unstated; also whether the baseline is each EHM's own (the legend says the same EHMs were used) or the untreated
  group mean (n = 14/15, Online Fig. 6B). Both are alternatives.
- The EHM cross-sectional area formula ("CSA calculated according to the following formula: CSA =") is printed as an
  image that pdftotext does not carry; recorded as `no_formula`. A person can read it from the page and the step could
  then map to an ellipse entry (ellipse_area / elliptical_cross_section_area) if it is pi*FW*SW/4.
- qPCR: the supplement describes standard curves (absolute amounts) and "threshold cycles ... normalized to
  housekeeping genes and controls"; the legend says "ratio of normalized mRNA to GAPDH". Written as ratio_def with
  2^-ddCt as an alternative.
- Western blots: the loading control per blot (GAPDH or α-actinin) is not stated.
- Shared normalisation steps (FRET bleed-through ratio, Western normalisation, phospho/total, qPCR, Oil Red O area %,
  mito/actinin) are written once under one representative item each; the spec's per-item keys would repeat them on
  every item of the measure. Unclear whether the spec wants one per item.
- EC50 (Fig. 3C) is a curve-fit output (model not stated): `no_formula`. "Normalized inotropic response" names no
  reference: `no_formula`.
- Proposal: `bleedthrough_corrected_ratio` (derived from ratio_def, r = a/(b - k*a)), for the stated
  CFP/(YFP - 0.7xCFP).
- No model entries are used, so there are no assumption reports.
