# 2020_Madsen — ambiguity log

## Record reader

- **Which knockout line a figure shows.** Figure legends often say only "DNMT3A−/−" while the figure key names a
  particular clone (Fig. 5 shows "DNMT3A -/- #2", Fig. 6E/F "#1"). Where the legend names a clone I used that group
  (`ko1`, `ko2`); where it says only "DNMT3A−/−" I wrote a generic group `ko`. So the same clone may appear as `ko` in
  one unit and `ko2` in another; code cannot tell they are the same line.
- **Which test produced a printed asterisk.** No figure legend names a test. The Methods give a paper-wide rule
  ("an unpaired t test (2 groups), a 1-way ANOVA (more than 2 groups), or a 2-way ANOVA ... Bonferroni posttest"),
  but "as appropriate" leaves the choice per panel open, so every item's `stats.test` is *not stated* rather than a
  test I picked. The printed P strings are kept as printed ("***P<0.001", "ns").
- **Which pair an asterisk marks.** Marks sit over a group (Fig. 1B, 3A/B, Fig. VI) or over a bracket (Fig. 6A–C,
  Fig. 7A/C). For marks over a group I took wild type as the reference, because the panel's y axis or the text names
  it ("normalized to wild-type"). Brackets I read from the page at 300–400 dpi: Fig. 7C's `*` spans wild type to
  DNMT3A−/− and its `ns` spans wild type + GFs to DNMT3A−/− + GFs.
- **Figure X A's one mark over five groups.** The legend prints "***p<0.001 from d3-d29/30" with a single bracket
  beside all five lines, so I wrote one omnibus item, not pairs, although the text words it as knockout against
  wild-type and isogenic control.
- **`preparation` has no stated wording for a beating EHT.** The paper never writes "intact tissue". I used
  "intact EHT", anchored to the only sentence that calls an EHT intact ("Lipid staining with Oil Red O on fixed
  intact EHTs"). Other preparations are worded from their own methods sentence ("lysed EHT", "paraffin-embedded
  EHT", "DNA isolated from homogenized EHT", "cryopreserved cardiomyocytes").
- **Serum as a qualifier of `supplements`.** Groups differ in which serum the medium holds (horse serum,
  lipoprotein-deficient serum, dialyzed serum, none), but no sentence states a full medium for the depleted sera. I
  wrote `supplements: {value: "penicillin/streptomycin + insulin + aprotinin", qualifiers: {serum: ...}}` everywhere
  so one wording maps once; a reading where serum is a set member would need a complete list the paper never prints.
- **Protocol details by reference.** `hipsc_coating`, `wnt_activation_days`, `wnt_inhibition_days`, `insulin_day` and
  `confluency` are *by reference* to ref. 24 ("Basic stem cell culture and cardiac differentiation were performed as
  described before"); the measurement bath's calcium is *by reference* to ref. 31 ("Tyrode's solution at defined
  calcium concentrations"). The differentiation itself uses activin A/BMP-4/bFGF and the Wnt inhibitor XAV939, so
  "Wnt activation days" may not apply at all — I did not decide that.
- **Figure 2 mixes two media in one panel.** Force and RR scatter run over culture time with serum withdrawn at the
  dotted line, so the medium is not a group but a phase. I set the unit's `supplements` to the serum-free medium (the
  panel's subject) and put the two-media fact in `other_conditions`. The tested comparisons at d20 and d30 are in the
  separate unit S6, where medium and day are group fields.
- **Direction stated without values.** Several results are reported only in words (PITX2 hypomethylation, PPARγ
  promoter methylation, HIF-1α protein in Fig. 6E/F, glycolytic genes, H3K27me3, Ki-67, the TEM panels). I used
  `stated_direction` on those items; for Fig. 6E/F that is a direction on a measurement item over six groups, because
  the text's comparison (knockout against isogenic control) does not pick one serum condition.
- **Fig. 1G pacing capture written as three pairs.** The paper contrasts "all 3 knockout lines" with wild type but
  prints no test. I wrote one pair item per knockout line with a stated direction, plus a measurement item carrying
  the only printed number (wild type lost capture at ">3 Hz").
- **A suspected error in Figure 3's legend:** "**P<0.001, ***P<0.001" gives both marks the same threshold. Recorded as
  `suspected_error` on the three items marked ** (KCNMA1, MYH6, NPPB); nothing corrected.
- **"≈40%" has no stated reference group.** The text says DNMT3A protein "was reduced by ≈40% in the DNMT3A+/−
  mutant"; the panel (Fig. I E) plots isogenic control, +/− and −/−. I wrote the value as `between: [het, iso]`.
- **Left out and not recorded as items** (analysis outputs rather than measurements of groups): Fig. 3C and Fig. IX
  pathway mapping (−log P of enrichment), Fig. VIII A/C/D (sample clustering, Venn diagram), Fig. XVII is kept but
  Fig. XIX sequencing quality data (library size, mapping efficiency) is not, Fig. IV A/B in-silico mRNA predictions,
  Fig. 8 overview scheme, Fig. 2E/F and Fig. X B–F representative traces and screenshots. Supplemental Tables II–IV
  hold primer and sgRNA sequences and Table I a list of upstream regulators from the IPA software — no measured
  values, so no unit rests on them.
- **`number_of_lines` left *not stated*.** The paper names a parent line, an isogenic control and three mutants but
  never prints a count of lines used, and I did not add them up.
- **Claims about the discussion's mouse comparison.** `c_discussion_species` explains the contrast with ref. 22 using
  a species difference this paper does not test; judged *does not follow* on support, comparison, scope and presence.
- **No source data files.** Both files in the folder (main article, Data Supplement) are used. The raw RNA-seq and
  RRBS data are released through BioProject 646856, which is not in the folder: listed in `source.missing`.

## Figures and data reader

- **F1ab (Fig. 1A, 1B; main PDF p. 5): `no_points`.** I wrote no script, readings or data rows.
  - Fig. 1A shows mean±SEM force-time curves only, so it has no individual points.
  - Fig. 1B plots one dot per EHT, but the figure is an embedded raster image (about 300 dpi). Colour masks found most
    dots merged with the mean/SEM line into one blob per group (800–1130 px; one dot is about 80–110 px). Only 2 (WT),
    1 (+/-), 3 (-/- #1) and 0 (-/- #2) dots stand alone, against the printed n=7-12 EHTs per group. The dots cannot be
    counted, so the panel is not readable. Only mean±SEM could be read, and no check uses it.
- No table (main text or Supplement Tables I–IV) and no released data file gives RT80% values. The folder has no
  .xlsx or .csv files.
- So F1B_het, F1B_ko1 and F1B_ko2 keep only their printed P (***P<0.001) and n range.

### Figure unit F1ce (Fig. 1C–1E)
- Listed groups: F1C_mhc (wt, ko) and F1D_mlc (wt, ko). No table in the main text or supplement and no released data
  gives MYH7/MYH6 or MLC2A/MLC2V values.
- 1C and 1D plot a dot per EHT, but they are raster (p. 5, the same embedded image as 1A/1B) and the dots merge with the
  mean/SEM lines. Blobs at 300 dpi: one dot is about 100–110 px. 1C WT has 1 lone dot plus a 1112 px blob; 1C −/− has a
  single 986 px blob; 1D WT has a single 1127 px blob; 1D −/− has 2 lone dots plus a 1150 px blob. No group can be
  counted, so the unit is recorded as `no_points` and has no script.
- Possible mismatch, seen only by eye at 600 dpi and not recorded as a value: 1D −/− seems to show 4 dots (about 9.3,
  9.0, 8.0 on the mean line, 6.7), against the printed n=3.
- 1E (fold change of PITX2, NR2F2, KCNA5, KCNJ3) was not among the groups listed for this job.

### Figure unit F3ab (Fig. 3A, 3B; main PDF p. 7): `no_points`
- Listed groups: 28 genes × (ko, wt). No table in the main text or supplement and no released data (the folder has no
  .xlsx/.csv; raw data are on BioProject 646856, not in the folder) gives the NanoString values.
- The panels are one embedded raster image. Wild type is not plotted as points at all, only as the dashed line at 1
  ("All values normalized to wild-type"), so the wt groups can never have points from this figure.
- The knockout dots (n=3 per gene) merge with the mean/SEM lines. At 300 dpi one dot is a blue blob of 74–79 px, while
  every gene has a merged blob of 240–650 px and at most 2 lone dots. No gene has all 3 dots standing alone, so nothing
  is counted or read. No script, readings or data rows.
- Record note (not edited): the items compare ko against wt, but wt is the normalization reference (fixed at 1 with no
  spread shown). A two-group check could not be run even from perfectly readable knockout dots.

### Figure unit F5ab (Fig. 5A, 5B; main PDF p. 9): `no_points`
- Listed groups: F5A_pparg (wt, ko2). No table in the main text or supplement and no released data gives PPARγ fold
  change values (the folder has no .xlsx/.csv).
- 5A is one embedded raster image (~300 dpi). It plots a dot per sample with mean±SEM, but the dots merge with the
  mean/SEM lines at both 300 and 600 dpi. One dot is a blob of about 90–100 px at 300 dpi. DNMT3A−/− #2 has 5 lone dots
  plus a 1114–1205 px blob holding the mean line, the SEM bar and the dots near 5.5–5.7. Wild type has 2 lone dots plus a
  1343 px blob holding the mean line, the SEM bar and the dots near 0.3–1.4. Neither group can be counted, so there is no
  script, no readings and no data rows.
- Possible mismatch, seen only by eye at 600 dpi and not recorded as a value: each group seems to show about 8 dots
  (DNMT3A−/− #2: about 7.2, 6.3, 5.7, 5.6, 5.6, 3.4, 3.3, 2.2), against the printed "n=3 EHTs per group". The dots may be
  technical replicates, or n may be misprinted.
- 5B (bisulfite clones and CpG methylation %) belongs to F5B_meth, which was not listed for this job. Its clone dots
  (filled = methylated, open = unmethylated) are a raw per-clone readout that a later job could count, if needed.

### Figure unit F6abc (Fig. 6A–6C; main PDF p. 10): `no_points`
- Listed groups: F6A_freq, F6B_force and F6C_rr, each for ko (lactate vs glucose) and wt (lactate vs glucose). No table
  in the main text or supplement and no released data gives these values (the folder has no .xlsx/.csv).
- 6A–6C are one embedded raster image. Red (lactate) and olive (glucose) colour masks at 300 dpi: one dot is a blob of
  84–90 px. Every group has one merged blob of 620–1184 px that holds the mean line, the SEM bar and the dots near the mean.
  Lone dots against the printed n=8: A wt lac 3, wt glu 2, ko lac 5, ko glu 2; B wt lac 5, wt glu 5, ko lac 3, ko glu 3;
  C wt lac 0, wt glu 1, ko lac 1, ko glu 5. No group can be counted, so there is no script, no readings and no data rows.
- Record note (not edited): the figure shows no genotype label beyond "DNMT3A -/-" (no clone number), and A and B are
  normalized to baseline, so values are fold changes, not absolute frequency or force.

### F6ef (Fig. 6E and 6F)
- Read Fig. 6F (main PDF p. 10, part of one embedded ~300 dpi raster image) with `figures/F6F_hif.py`. 6E is the
  blot image and gives no numbers. No table or released data file gives these values. The y axis is calibrated from the
  five raster tick marks (0.0–0.8), since there are no text labels.
- Dots against the printed "n=2 to 3 EHTs per group": DNMT3A-/- #1 dialyzed serum has 2 dots, both on their own, with
  nothing under the mean line. Their mean (0.132) matches the mean line (0.1322). These are the only points stored.
- DNMT3A-/- #1 LDS has 2 lone dots (0.2285, 0.0579) and a third dot hidden under the mean line: the line bulges 1–2
  rows above and below it, and the SEM upper end (0.1915, SEM ≈ 0.049) matches 3 values, not 2 (0.085). It is not countable.
- DNMT3A-/- #1 control serum and all three isogenic-control groups each have one dot (iso LDS: two) merged with the
  vertical SEM line or the lower whisker, so they give only the mean and SEM upper end (countable: false). Those dots
  could be resolved from row widths (a dot is about 11 px wide, the line 5–6 px), but the brief requires every
  marker to stand alone. This is a design question for the rule.
- DNMT3A-/- #1 dialyzed serum has no visible SEM whiskers, although 2 dots this far apart should give about ±12 px, so it has no error reading.
- Result: no isogenic-control points exist, so the item's knockout vs isogenic test cannot be checked from points.

### Figure unit F7a (Fig. 7A; main PDF p. 11): `no_points`
- Listed groups: F7A_force (ko vs ko_gf) and F7A_force_wt (wt vs wt_gf). No table in the main text or supplement and no
  released data gives these force values (the folder has no .xlsx/.csv).
- 7A is part of one embedded raster image (1969×1249 px over the figure, about 300 dpi). It plots a dot per EHT with
  mean±SEM. Colour masks at 300 dpi: one dot is a blob of about 80–110 px. Wild type has 4 lone dots plus an 823 px blob;
  wild type + GFs has 7 lone dots plus an 867 px blob; DNMT3A−/− has 8 lone dots plus a 1031 px blob; DNMT3A−/− + GFs has
  4 lone dots plus blobs of 1210, 301 and 216 px. Against the printed n=10–15 per group, no group has every dot standing
  alone, so nothing is counted or read. No script, readings or data rows.
- Record note (not edited): the figure key says only "DNMT3A -/-" (no clone number), so the record's generic `ko` is kept.

### Figure unit F7bc (Fig. 7B and 7C; main PDF p. 11): `no_points`
- Listed groups: F7C_hif_ko (ko vs wt) and F7C_hif_gf (ko_gf vs wt_gf). 7B is the blot image and has no values. No table
  in the main text or supplement and no released data gives these HIF-1α values (the folder has no .xlsx/.csv).
- 7C is part of the same embedded raster image as 7A (about 300 dpi). It plots a dot per EHT (n=3) with mean±SEM. Colour
  masks at 300 dpi: one dot is a blob of 82–91 px. Wild type has 2 lone dots and a 1061 px blob (its middle dot, near 0.37,
  sits on the vertical SEM line); wild type + GFs has no lone dot (one 840 px blob); DNMT3A−/− has no lone dot (one 849 px
  blob); DNMT3A−/− + GFs has 2 lone dots and an 812 px blob. No group has all 3 dots standing alone, so nothing is counted
  or read. No script, readings or data rows.
- As in Fig. 6F, the wild-type middle dot could be resolved from row widths (dot about 11 px wide, line 5–6 px), but the
  knockout groups' dots lie on the mean line and whiskers and could not be, so neither item's test could be checked even then.

### Figure unit F7d (Fig. 7D; main PDF p. 11): `no_points`
- Listed groups: F7D_glyco (ko, ko_gf). No table in the main text or supplement and no released data gives these values
  (the folder has no .xlsx/.csv; the RNA-seq data are in BioProject 646856, listed as missing).
- 7D is part of the same embedded raster image as 7A–7C (about 300 dpi). It plots 3 dots per gene (6 genes) and group with
  mean±SEM. Colour masks at 300 dpi: one dot is a blob of about 86–110 px. DNMT3A−/−: per gene one merged blob of 277–594 px
  and 0–2 lone dots; DNMT3A−/− + GFs: one merged blob of 408–577 px and 0–1 lone dots. No gene/group has all 3 dots
  standing alone, so nothing is counted or read. No script, readings or data rows.
- Record note (not edited): F7D_glyco has one pair of groups (ko, ko_gf) for 6 genes; the panel's values are per gene, so even
  readable points would need a gene split (one item or group per gene) to be assigned. The unit's `stats: p: ns` is not
  printed on panel 7D (no significance marks appear there).

### Figure unit F7ef (Fig. 7E and 7F; main PDF p. 11): `no_points`
- Listed groups: F7E_glucose_ko / F7F_lactate_ko (ko vs ko_gf) and F7E_glucose_wt / F7F_lactate_wt (wt vs wt_gf). No
  table in the main text or supplement and no released data gives these values (the folder has no .xlsx/.csv).
- 7E and 7F are part of the same embedded raster image as 7A–7D (about 300 dpi). Each plots a dot per EHT (n=4) with
  mean±SEM, normalized to WT ctrl with a dashed line at 1.0. Colour masks at 300 dpi: one dot is a blob of about 85–105 px.
  7E: wild type 1 lone dot (the others on the mean line, the dashed line and the axis component); wild type + GFs 2 lone
  dots plus a 988 px blob; DNMT3A−/− no lone dot (an 851 px blob; the top dot sits on the dashed line); DNMT3A−/− + GFs 1
  lone dot plus an 823 px blob. 7F: wild type 2 lone dots; wild type + GFs 2 lone dots plus a 979 px blob; DNMT3A−/− 1
  lone dot plus an 853 px blob; DNMT3A−/− + GFs 2 lone dots plus a 784 px blob. No group has all 4 dots standing alone,
  so nothing is counted or read. No script, readings or data rows.
- Figure note: in 7F the wild type + GFs dots and bar are drawn in black, not the grey the legend gives (7E uses grey);
  the group is identified by its position (second of four, under the "ns" bracket with wild type).
- Record note (not edited): the figure key says only "DNMT3A -/-" (no clone number), so the record's generic `ko` is kept.

## Figures and data reader (S1a)
- Supplement Fig. I A read as vector (`figures/S1A_dnmt.py`): 6 groups (DNMT1/3A/3B × hiPSC/hiPSC-CM), 48 points, plus mean and SEM upper end per group. No released data or table gives these values.
- Counted points match the legend n (hiPSC 4, CM 10 per isoform); means of the read dots agree with the drawn mean lines to within 0.015.
- Broken y axis (0-6 below, ~6-60 above with ticks 20/40/60); each segment calibrated separately. The top CM DNMT3A dot lies just above the break on the compressed upper scale: 7.85 (interval 6.8-8.9). The drawn mean (3.945) agrees with this reading.
- CM DNMT3B dots sit at about 0 (five read as -0.0002, in the interval of 0); CM DNMT1 and DNMT3B dots overlap heavily but are separate vector objects, so they are counted.

## Figures and data reader (S1de)
- Supplement Fig. I E read as vector (`figures/S1E_dnmt3a.py`): isogenic control 2 dots (0.0452, 0.0428; drawn mean 0.0440) and DNMT3A+/- 2 dots (0.0316, 0.0205; drawn mean 0.0261). Counts match the legend (n=2); the drawn means equal the means of the read dots. No SEM bars are drawn. Fig. I D is the blot image (no values). No released data or table gives these values.
- DNMT3A-/- (group `ko`) has no marker or bar, only the printed text "No band detected", so it has no reading; it is not listed in figures.yaml.
- From the readings het/iso ≈ 0.59 (about 41% lower), consistent with the printed "≈40%".
- Record problem (not edited): unit S1de carries `method: quantitative polymerase chain reaction (qPCR)` and `n: n=4 (hiPSC), n=10 (hiPSC-derived cardiomyocytes)` with groups hipsc/cm, which belong to Fig. I A; the legend gives Western blot and n=2 for I E.

## Figures and data reader (S1f)
- Supplement Fig. I F read as vector (`figures/S1F_global.py`): wild type 3 dots (69.34, 69.19, 69.01; drawn mean 69.19) and DNMT3A-/- 4 dots (67.17, 66.62, 65.92, 65.41; drawn mean 66.29), % methylated Cs. Counts match the legend's n=3-4 (which group has 3 is not printed; the figure shows wild type 3, DNMT3A-/- 4). The drawn means equal the means of the read dots within 0.01. No released data or table gives these values (raw RRBS data are in BioProject 646856, listed as missing).
- Broken y axis (0-60 below, 65-75 above the break); every marker lies on the upper segment, calibrated from its three ticks only. A long black dashed line across the plot at the wild-type mean level is ignored.
- Record note (not edited): unit S1f carries `n: n=2` and a value `dnmt3a_reduction_text: ≈40%` between het and iso; both belong to Fig. I D/E, not I F (legend n=3-4).

## Figures and data reader (S4c)
- Supplement Fig. IV C, hiPSC half (s001 p. 18), read as vector (`figures/S4C_hipsc.py`): DNMT1, DNMT3A and DNMT3B transcripts normalized to GUSB for wild type, DNMT3A+/-, DNMT3A-/- #1 and #2. 4 dots per group, except DNMT3B in DNMT3A-/- #2 (3 dots); all within the printed "n=4-9 per genotype". The means of the read dots agree with the drawn mean lines (within 0.08). Some dots overlap almost entirely (e.g. DNMT3A+/- for DNMT3A, four dots at 0.87-0.92) but are separate vector objects.
- The isogenic control (orange in the legend) has no marker, mean or SEM in the hiPSC half, so `iso_hipsc` has no reading for any of the three items. The record lists iso_hipsc as a group of all three S4C_hipsc items; the figure shows the isogenic control only in the CM half.
- Broken y axis (0-6 below, 20-60 above, its axis line running down to ~6): each segment calibrated from its own ticks. DNMT3B values lie on the compressed upper segment (~0.83 pt per unit), so their intervals are wider.
- No table or released data gives these values. The CM half (unit S4ccm) is not read in this job.

## Figures and data reader (S4ccm)
- Supplement Fig. IV C, cardiomyocyte half (s001 p. 18, crop x 305-545), read as vector (`figures/S4C_cm.py`, same construction as `S4C_hipsc.py`; SEM caps here are 3.44 pt, not 4.2): DNMT1, DNMT3A and DNMT3B transcripts normalized to GUSB for all five groups (wild type, isogenic control, DNMT3A+/-, DNMT3A-/- #1, #2). 131 readings stored; gate passes.
- Dots per isoform: wild type 9, isogenic 4 (DNMT3B 3), DNMT3A+/- 9, DNMT3A-/- #1 3, DNMT3A-/- #2 9. DNMT3A-/- #1 (3 dots in every isoform) is below the printed "n=4-9 per genotype"; every vector marker of that colour in the panel was counted (9 = 3 x 3), so this is a figure/legend mismatch, not a missed dot.
- Means of the read dots agree with the drawn mean lines (e.g. DNMT3A wild type 3.83 vs 3.82, DNMT1 DNMT3A+/- 1.201 vs 1.203). The top wild-type DNMT3A dot (8.1) lies above the axis break on the compressed upper scale; the drawn mean agrees with that reading.
- DNMT3B: many dots sit on the x axis line (read 0.0001). The DNMT3B mean lines of DNMT3A-/- #1 and #2 are drawn on the axis line (0.0003) although one dot of each lies above 0 (0.03 and 0.09); recorded as drawn. Resolution near 0 is ~0.015 per 0.13 pt.
- No table or released data gives these values.

## Figures and data reader (S5a)
- Supplement Fig. V A (p. 19, vector): one marker per genotype and culture day (16 black wild-type, 14 orange isogenic control), joined by lines with SEM whiskers; the legend gives Mean±SEM, n=22-55 EHTs. It shows no individual EHTs, so it is recorded under `no_points` with no script. The record lists no data file and no table gives these values.
- Record problem (not edited): in unit S5a, `anchor` repeats the Figure IV legend ("Relative DNMT isoform transcript abundance ... n=4-9 per genotype"), and `method: qPCR`, `n: n=4-9 per genotype` and groups het/ko1/ko2 seem to be copied from unit S4c. Item S5A_force has the correct Figure V anchor, video-optical method and n=22-55 EHTs.

## Figures and data reader (S5bc)
- Supplement Fig. V C (p. 19, vector) read by `figures/S5C_rt.py`: 8 black wild-type and 10 orange isogenic-control dots, plus the drawn mean and SEM upper end of each group. Group colours come from the page legend (the panel has no x labels). The legend prints no n for panel C (n=22-55 belongs to panel A), so the counts cannot be checked against a printed n; the SEM bars imply n of about 8 and 10, which agrees with the dots.
- Dot means agree with the drawn mean lines (wild type 0.1377 vs 0.1375 s; isogenic 0.1121 vs 0.1121 s). The dots sit at discrete values about 0.01 s apart (probably frame-time steps), stacked in rows.
- Fig. V B (averaged contraction peak at 2 Hz) is a mean curve with no individual EHTs and is not read. No item rests on it alone.
- No data file is listed. No table gives these values.

## Figures and data reader (S5d)
- Supplement Fig. V D (p. 19, vector) read by `figures/S5D_mhc.py`: 3 black wild-type and 3 orange isogenic-control dots, plus the drawn mean and SEM upper end of each group. Group colours come from the page legend (the panel has no x labels). Counts match the printed n=3.
- Dot means agree with the drawn mean lines (wild type 0.6748 vs 0.6756; isogenic 0.5381 vs 0.5378); the SEM bars imply n = 3.0 for both groups.
- From the read points, the t test gives p of about 0.04-0.07 (pooled 0.041-0.059, Welch 0.047-0.066), against the printed *p<0.05, so the audit marks it close. The test is not stated.
- No data file is listed. No table gives these values.

### Fig. VI (unit S6), figure job

- **Read:** `S6_serum_free` (Supplement p. 20, vector). It reads only the No serum (d30) half of panels A (force, mN) and B (RR
  scatter), the groups the S6A_free_* and S6B_free_* items need. Every dot is a separate filled circle; the means and SEMs
  of the read dots agree with the drawn mean lines and caps (means within 0.003), so no dot is missing or doubled.
- **Broken RR scatter axis:** the lower segment runs 0-3 (ticks 0, 1, 2, 3) and the upper ~3-25 (ticks 5, 15, 25, 2 pt per
  unit). Each is calibrated on its own and split at the axis-break caps. DNMT3A+/- and -/- #2 each have a dot at ~3.7, and
  the -/- #1 SEM cap (3.98) also lies on the compressed upper segment.
- **Counts against printed n:** the legend's "n=51-58 EHTs from 3 batches" matches no d30 group. Read counts: A wt 33,
  het 33, ko1 36, ko2 35; B wt 33, het 33, ko1 36, ko2 34. The 10% serum half (not read) has 76/60 (A/B wild type), 51,
  52 and 43 filled circles, so the printed range does not match those either: wild type differs between A and B, and ko2
  has 43. The audit reports the d30 mismatch as inconsistent (FD14-FD17). Values are stored as read.
- **One group, several items:** wild type d30 in A enters three items (S6A_free_het/ko1/ko2), so the script returns it
  under three labels that hold the same readings.

## Figures and data reader (S7ad)

- **Not readable:** Supplement Fig. VII A-D (s001 p. 21, vector) are mean±SEM time courses (one marker per culture day:
  A 17, B 14, C 14, D 18; legend "Mean±SEM, n=11 EHTs" for A-C and "n=6 EHTs" for D). No individual EHT is plotted, so
  `no_points` was written and no script. The paper has no released data files and no table gives these values, so the
  items S7A_force, S7B_freq, S7C_rr and S7D_force get no values.
- **Record note:** the record's S7ad groups are ko1 and ko2 only, with no comparison group; each item contrasts phases
  (+ serum vs - serum) within one line over time, which the group structure does not show.

## Figures and data reader (S7eg)

- Read Supplement Fig. VII E-G (s001 p. 21, vector) with `figures/S7EG_depleted.py`: 12 groups (isogenic control and DNMT3A-/- #1, LDS and dialyzed serum, in frequency, force and RR scatter), 92 readings (individual EHT dots, drawn mean, upper SEM cap).
- No released data file; no table gives these values.
- Group colours come from the legend at the top of the page (orange isogenic control, light blue DNMT3A-/- #1). The record's groups say nothing about colour, so this assignment rests on that legend.
- Counted dots against the printed n=4-7: isogenic LDS 7, isogenic dialysis 4, DNMT3A-/- #1 dialysis 4 in all panels. DNMT3A-/- #1 LDS has 7 dots in E but 8 in F and G, above the printed range. No exactly coincident dot was found in E. The 8-dot means agree with the drawn means in F and G, so the 8th dot is a real EHT, not a stray symbol. The printed n range may be wrong, or E may omit one EHT.
- In E the DNMT3A-/- #1 LDS dots are tightly clustered (five at the same height). The mean of the read dots (0.512) is just under the drawn mean line (0.514).
- Values are normalized to control EHTs in standard medium (the dashed line at 1.0 in E and F). G's RR scatter is not normalized.

## Figures and data reader (S10gi)
- Read Supplement Fig. X H and X I (s001 p. 24) with one vector script, `figures/S10HI_volume_matrix.py`. X G is a photograph and gives no values. There is no released data file, and no table gives these values.
- Group colours: black is wild type and light blue is DNMT3A-/-. The x labels under each axis set the order, and the script checks the dot colours against it.
- I (matrix protein): 3 dots per group, matching the legend's n=3 EHTs per group. The means of the read dots (wt 1.464, ko 1.251) agree with the drawn mean lines (1.464, 1.250). Each group has an SEM bar with caps.
- H (cell volume): 1 dot per group (wt 6.79, ko 10.68 mm³), drawn on its own mean line, with no SEM bar. The legend says the cells of 3 EHTs were pooled, so each group is one pooled measurement. The audit reads the "3" in "cells from 3 individual EHTs each were pooled" as n=3 and marks S10H_volume as inconsistent (FD1, FD2). I think 3 is the number of EHTs pooled into the single sample, not the number of plotted samples. The record reader should set this item's n so that it does not count as 3 points (record not edited).

## Figures and data reader (S13)
- I read Supplement Fig. XIII B-E (s001 p. 27) with one vector script, `figures/S13_seahorse.py`. The four panels are basal, maximal and non-mitochondrial respiration and ATP production, all in OCR (pmol/min/30 K cells). There is no released data file, and no table gives these values. Each well is a filled circle: black is wild type and blue is DNMT3A-/-, and the script checks this against the legend squares. Each group also has a mean line and an SEM bar. 94 readings were stored, and the gate passes.
- Counted dots against the legend's "n=10 wells": B has 10 per group and D has 10 per group. C has 9 per group. E has 11 for wild type and 9 for DNMT3A-/-. There are no exactly duplicated marker objects. In every group, the mean of the read dots agrees with the drawn mean line: C wt 721.7 vs 722.3, C ko 285.0 vs 284.9, E wt (11 dots) 85.14 vs 85.12, E ko 49.85 vs 49.91. So the plotted counts are the wells the means were taken over, and the printed n=10 is not exact for C and E. The audit marks this as inconsistent (FD3, FD4). I left it unadjusted.
- Panel A (OCR time course) plots one mean ± error per time point for each group, with no wells, so it is not read. S13A_ocr has no reading and still appears in `figures-needed`. `no_points` is set per unit, and this unit's B-E panels do have points, so A could not be marked there.

## Figures and data reader (S15de)
- I read Supplement Fig. XV E (s001 p. 29) with one vector script, `figures/S15E_capacity.py`. The panel shows glycolytic capacity as ECAR (mpH/min/30 K cells). There is no released data file, and no table gives these values. Each well is a filled circle: black is wild type and blue is DNMT3A-/-. Each group has a mean line and an error bar. The y axis is calibrated from its four major tick lines and their label words. 45 readings were stored, and the gate passes.
- Counted dots against the legend's "n=18-21 wells": wild type has 19 and DNMT3A-/- has 22. The 22 is one more than the printed range. All dots are separate objects at distinct positions. The means of the read dots agree with the drawn mean lines (wt 48.5 vs 48.54, ko 53.2 vs 53.26), so all 22 plotted wells went into the DNMT3A-/- mean. I left this unadjusted.
- The audit reads the printed "n=18-21" as n [18] only. So wild type's 19 dots are also marked inconsistent (FD6), although 19 lies inside the printed range. This looks like a limit of the shared n parser, not of the figure.
- The error-bar half-lengths (46.0, 29.3) equal the SD of the dots, not the SEM. The legend does not say which is shown.
- Panel XV D (ECAR time course) plots one mean per group per time point, with no wells and no error bars, so it is not read. S15D_ecar has no reading and still appears in `figures-needed`. `no_points` is set per unit, and this unit's panel E does have points, so D could not be marked there.

## Figures and data reader (S2)
- Unit S2 (Supplement Fig. I C and Fig. II) has nothing to read. Fig. I C (s001 p. 15) is an agarose gel image of the long-range PCR products, and Fig. II (p. 16) shows Sanger chromatograms and G-banded karyotypes. Neither plots a quantitative point, bar or curve. I added `no_points: S2` and wrote no script.
- The listed groups (S2_offtarget het/ko1/ko2) are a qualitative finding ("no unwanted mutations") that appears only in the text. No figure shows the off-target sequencing. Supplement Table III lists the off-target sites and primers, not results. No released data file exists.
- Possible record problem: the S2 unit's `groups` (ko_fresh, ko_serum, ko_free) and its `method` (qPCR) do not match its items. Those items use het/ko1/ko2/wt and Sanger sequencing, long-range PCR and karyotyping. The unit's `context` also looks copied from another unit (it gives serum and EHT details for a cell-line characterisation). The record reader should check this.

## Vocabulary agent

- **Platform.** "fibrin-based engineered heart tissue" names an EHT but not its format, so it maps to the broader *3D engineered tissue*. The methods say the tissues were cast between flexible silicone posts (*tissue between two pillars*); the reader could write the format in `platform`. Split request: "fibrin-based" → substrate (agrees with `substrate: fibrin`).
- **Isogenic control.** Mapped to *wild type* (gene DNMT3A). The paper's isogenic control carries the same chromosome 1 trisomy as all three knockouts, and wild type does not. The record does not show the trisomy anywhere in genotype, so code sees no difference between wt and iso, and it cannot see that knockout vs wild type also differs by trisomy. Suggest that the reader records the trisomy (in genotype or other_conditions) for the iso, het, ko1 and ko2 groups.
- **Clones.** Added the qualifier `clone` on *gene variant* for "#1"/"#2". Zygosity is kept as printed ("−/−"), although the paper calls #1 compound heterozygous.
- **Flags.** day_of_measurement "over culture time" (several conditions: a time course); "freshly dissociated" (not a context: an event with no day number); incubator_atmosphere "hypoxic conditions" (not a context: no O2 level printed, method by reference). None of the six kinds fits the last two well: they are contexts, just not quantities. Measures "transcript abundance of glycolytic genes" and "transcript abundance of low- and high-abundance genes" are gene panels, and "histological appearance (H&E, MLC2V, Oil Red O)" is three stains, so all three are flagged as several measures.
- **Unsure.** "pacing capture" and "highest pacing frequency followed" → *maximum capture rate*, not *entrainment* (the figure plots a frequency ramp). "differentiation efficiency" → *cardiomyocyte yield*, although the paper counts all output cells, not only CMs. Fig. 3 transcripts: I chose `expressed_as: fold`, `normalised_to: wild-type`. The legend says "normalized to wild-type" and the supplement's axis says "Fold change over wild-type". "relative expression" (Fig. 1E) and "PPARγ transcript abundance" are left without expressed_as because what they are normalised to differs or is not stated. TEM observations (sarcomere alignment, lipid droplets in (pre)apoptotic cells) → *ultrastructure*. *Histone mark signal* is defined for ChIP-seq, but this paper used ChIP-qPCR. "mitochondrial swelling and cristae structure" names two features of one TEM observation; it maps to one *mitochondrial morphology* term rather than being flagged.
- **New terms.** *DNA methylation* (qualifier locus), *matrix protein concentration* (under *ECM component content*, mass per volume), *unintended genome-editing changes* (off-target mutations, indels at the cut site). Standing keys were written for all three.
- **Adopted.** cortisol CHEBI:17650 (synonym hydrocortisone) in supplements; D-glucose CHEBI:17634 in treatment. The vocabulary already holds glucose CHEBI:17234 in treatment, so the two now coexist.
- **"force"** is printed in mN in some figures and normalised to control in others (S7). It maps to *twitch force* with expressed_as left to the values.

## Formula agent

- **One output.** The record holds almost no printed values (figure readings only), so 112 of 113 derivations have no output to judge. They record the method: inputs, kinds, and the completeness list. The one chain is S1DE_dnmt3a: ≈40% reduction rebuilt from the S1E readings as 40.7% (consistent). The two S1E groups are not paired (n=2 each), so the mean-of-per-sample alternative pairs dots in reading order. I kept it as `aggregation: not stated` anyway.
- **Seahorse rotenone without antimycin A.** The methods list "1.5 μM oligomycin, 0.4 μM FCCP, 1 μM rotenone" for the Mito Stress Test: no antimycin A. The partition model assumes "rotenone and antimycin A abolish mitochondrial respiration". I reported that quote against the assumption (verdict *reported*), but rotenone alone may leave complex II respiration. That is an observation for code and people, not a verdict. Basal, maximal and ATP production need rates from the Fig. XIII A time course, which plots means only (not read), so only the non-mitochondrial readings enter. Maximal respiration and glycolytic capacity map to `difference_from_reference`. Which ECAR baseline glycolytic capacity uses (pre-glucose or post-2-DG) is not stated.
- **Formula not stated but mapped.** Glucose consumption and lactate production map to `difference_from_reference` (fresh minus 24 h, and the reverse), with "the 24 h concentration alone" as an alternative. The paper only says concentrations were measured 24 h after medium change. %-methylation (S1F, F1F) maps to `ratio_def`. I would accept either being moved to `no_formula`.
- **qPCR "normalized to GUSB".** I read this as a named ratio (`ratio_def`), with comparative Ct (2^-ΔCt) as a labelled alternative. The quantification method is never stated, so `ddct_relative_expression` is not applied. F5A ("Normalized PPARγ transcripts") and F1E ("Relative expression") do not say what they are normalised to.
- **Force and RR scatter.** Force (14 items) is stated only by citation (r30): `no_formula`, on the completeness list. RR scatter (10 items) defines R but gives neither a formula nor a citation for the scatter: `no_formula`.
- **Proposal.** `cylinder_volume_diameter` (derived from `circular_cross_section_area` with V = A*h in assumes) is for the haematocrit-tube cell volume (S10H). The 1.15 mm inner diameter is printed; the column height is not, so it cannot be rebuilt.
- **Spec gap.** An output must be an `<item>.values.<name>` path. A derivation whose result exists only as figure readings (the S7E/F normalised values, the F6F HIF ratios, the Seahorse wells) cannot name its own readings as output, so these readings can only act as inputs.
