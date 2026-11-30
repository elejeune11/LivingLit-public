## Record reader

- **Most of this paper is not engineered tissue.** Ground squirrel, mouse and human myocardium, isolated mouse
  cardiomyocytes and the SHaRe patient cohorts all got `kind: native tissue`, so they inherit nothing from the paper's
  iPSC-CM default context. For the SHaRe cohorts (Fig. 6A–6C, Supplemental Tables 1 and 4) "native tissue" is a poor fit —
  they are patients, not tissue — but the schema has no group kind for a clinical cohort, and `other study` would need a
  citation to another paper. I chose *native tissue* and note it here.
- **Hibernation state** (summer arousal, interbout euthermia, torpor) fits no context field; written as
  `other_conditions` on each group of TXT1 and F1.
- **Dose–response panels (Fig. 3E/3F, 3K/3L)** plot MYK-461 doses with no printed value and no per-dose label that
  identifies which dose an asterisk marks. The spec says a dose level is its own group, but I could not read the exact
  dose levels of the iPSC-CM panels from the axis without guessing, so I wrote one group per genotype with the dose range
  as a `treatment` qualifier and one measurement item per genotype and measure, carrying the text's `stated_direction`.
  The figures reader can add the per-dose points.
- **Significance bars that span several groups.** Fig. 2D–2G, 3I, 4F, 4G and 6D–6G print one P or asterisk over a bar
  that spans several bars; the Fig. 2 legend says a spanning bar means the significance is shared. I wrote one pair item
  per group under the bar, each carrying that P. Where the bar spans the three VUS-IHM– tissues (Fig. 6D/6E) nothing says
  which group it compares, so I wrote an omnibus item instead.
- **Fig. 6F/6G "NS"** could compare the treated tissues with WT or with their own untreated samples. Read as against WT
  (the convention the Fig. 2 legend states); noted on the items.
- **Fig. 4 legend swaps F and G**: the legend describes F as the MYK-461 panel and G as the 2-DG panel, while the panels
  and the Results text say the opposite. Recorded as two cross-references; the units follow the panels and the text.
- **Fig. 5 statistics sentence** ("One-way ANOVA and 2-way ANOVA ... were used for A and C and D, respectively") does not
  divide cleanly over three panels. Written as printed in each item's `test`, with no attempt to assign.
- **Two residue numbers for one sample**: the Results text writes MYH7Y833H/+, Supplemental Table 2 and Fig. 6 write
  Y883H. Both wordings are kept (unit F6DG uses the text's, ST2 the table's) with a `suspected_error`.
- **Two names for one mouse variant**: the text introduces the mice as R403Q, R719Q and V606M but measures Myh6R719W/+;
  logged as a `suspected_error` on the group's genotype.
- **Supplemental Table 1** prints counts and percentages per race and genotype in a layout whose rows are not
  recoverable from either extractor; I recorded the group sizes (which are extractable) and the footnote's Fisher's exact
  result, and left the per-category counts to a reader who can see the table. The percentages of the recorded row are
  likewise not transcribed.
- **Supplemental Table 3** is an image: its values are anchored `kind: unit`. Its row label (MYH7/MYH6) contradicts its
  own footnote (MYH7/(MYH6+MYH7)) and the text's "20-fold greater expression of MYH7 than MYH6"; recorded as a
  suspected error, not corrected.
- **Culture medium and supplements in `default_context`.** RPMI 1640 with B27 and insulin is stated only in the
  SarcTrack section of the supplement; I treated it as the paper's culture medium for every iPSC-CM unit. If that is too
  generous, it belongs in the F3 units only.
- **Two wordings for 1 Hz pacing** ("paced at 1Hz" for mouse cells, "1Hz pacing" for iPSC-CMs) because each had to be
  worded from its own quote; the vocabulary agent will map both.
- **Model output not recorded**: the quasi-atomic IHM model (PDB 5TBY) renderings in Fig. 2A–2C and the structural
  classification of residues are not measurements and were left out, except as the citation to ref12.
- **Supplemental Figure 1** (averaged fluorescent decay curves) carries no item: it shows the fits from which Fig. 2's
  proportions derive, and the paper prints no value for it.

## Figures and data reader

- **Released data**: none. The record lists only the article PDF and the supplement PDF; there is no data or table file for F1.
- **Panels read (unit F1)**: Fig. 1E (DRX %) and Fig. 1F (SRX %), page 5, both in one script `figures/f1_ef.py` (entry `f1_ef`).
  The whole of Fig. 1 is a single embedded raster image (about 200 dpi native), so it is read raster at 300 dpi by colour
  (red Summer, orange IBE, blue Torpor). The tick labels are raster text, so the script finds the tick marks as short dark
  rows beside each y axis and hard-codes the printed label values (E 0–50, F 50–100). Interval: 0.75 px at 300 dpi (half a
  native pixel, wider than the 0.6 px default) plus the calibration misfit.
- **Markers**: no marker touches another (all stand alone, countable), but the black mean and SEM lines cross four of them
  (E Summer ≈32, E Torpor ≈25.6, F Summer ≈66.8, F Torpor ≈78). Each is rebuilt from its visible top or bottom edge and the
  marker diameter, with a 1 px wider interval. The occluding line is on the side the script expects in each case.
- **Counts vs printed n**: E Summer 11, E IBE 11, E Torpor 10; F the same (11/11/10). The legend gives "3 hearts in each
  physiological state, with 3 to 4 samples studied per heart", so 9–12 samples per state, consistent. The same samples in E
  and F: the per-group DRX + SRX means come to 99.9–100.0 %.
- **Means**: the point means agree with the plotted mean lines to within 0.03 (e.g. E Torpor 23.74 vs a line at 23.75;
  F Torpor 76.19 vs 76.21). The text's rounded values (DRX 35 %, SRX 65 % for summer/IBE; SRX 75 % for torpor) sit about
  1–2 points from the plotted means (DRX ≈33, SRX ≈67, SRX torpor ≈76.2). Recorded as printed; not corrected.
- **Record problem (n)**: the F1 items give n as "3 hearts" ("counts: hearts"), but the SEM bars are over the plotted
  samples: (SD of points / SEM)² ≈ 11.0, 11.3 and 9.6, matching 11, 11 and 10 points. So the audit's "n implied by error bar"
  check returns *inconsistent* for the four F1 items with readings. The record reader may want n to state that the bars are
  over samples (3–4 per heart). The 1-way ANOVA (p = 0.013) presumably also treats samples as independent.
- **Group mapping**: the IBE points (not in the job's listed groups) are mapped to the F1E_drx_arousal / F1F_srx_arousal ibe
  groups so the IBE readings are kept; the job's three listed groups (E Summer, E Torpor, F Summer) are all covered, and so is
  F Torpor.

### Fig. 2D and 2E (unit F2DE)
- **Tables and data first**: no released data file; the supplement's tables (1–3) hold demographics and isoform expression,
  not SRX/DRX values. No text gives per-genotype SRX/DRX values.
- **Not readable, recorded as `no_points`**: the panels plot individual samples, but page 7's figure is one embedded raster
  image (~200 dpi). In every group the markers overlap one another (WT, Myh6 403/+, 606/+, 719/+ circles form clusters; the
  MYK-461 triangles pile up at the mean) and the black mean/SEM lines cross them. Raster counts need every marker to stand
  alone (02-audit, Reading figures), so no points were read and no script written. Even if a MYK-461 group could be
  separated, WT (the reference group of all 12 items) cannot, so no item would gain a point-based check.
- **Judgement**: overlap was judged on a 600 dpi render of the panel, not by a blob count in code. Fig. 1E/1F (same paper,
  same style) was readable because its markers stood apart; here they do not.
- **Record note**: as in F1, the 10–15 points per group exceed the "3 independent heart tissues" in n, so the plotted
  points are presumably samples (several per heart). Not checkable without readable points.

### Fig. 2F and 2G (unit F2FG)
- **Tables and data first**: no released data file (the paper folder holds only the article and supplement PDFs); the
  supplement's tables hold demographics and isoform expression, not SRX/DRX values, and the text gives no per-genotype values.
- **Not readable, recorded as `no_points`**: the panels plot individual samples as open circles (untreated) and open triangles
  (MYK-461), but they are part of page 7's single embedded raster image (~200 dpi). Judged on a 600 dpi render: within every
  group the markers overlap or touch (WT's ~11 circles form one cluster; MYH7 403/+ circles and triangles pile up around the
  mean; 606/+ and 719/+ triangles touch), and the black mean/SEM lines cross several. Raster counts need every marker to stand
  alone (02-audit, Reading figures), so no points were read and no script written. WT, the reference group of all 12 items,
  cannot be separated, so no item could gain a point-based check even if one treated group could.
- **Judgement**: overlap was judged by eye on the render, not by a blob count in code. Open (ring) markers make overlaps
  harder still for colour masks, since touching rings merge into one blob.
- **Record note**: as in F1 and F2D/E, the 7–15 markers per group exceed the "3 independent heart tissues or
  differentiations" in n, so the plotted points are presumably samples (several per differentiation). Not checkable here.

### Fig. 3C/3D (unit F3CD)
- **No points readable.** Fig. 3C (sarcomere shortening, %) and 3D (relaxation duration, ms) are part of one embedded
  raster image (all of Fig. 3, ~200 dpi native). Filled circles overlap in every group; WT is a solid blue mass in both
  panels, and the mean/SEM lines cross the markers. Recorded as `no_points: F3CD`; no script, no readings.
- **No released data or table** gives these values (the supplement holds no per-cell table for Fig. 3).
- **Judgement**: overlap was judged by eye on a 400 dpi render, not by a blob count in code. The 3D Myh6 403/+ group
  (~25 markers) looks closest to separable, but its WT reference is not, so no item could gain a point-based check.
- **Record note**: roughly 25–90 markers per group against the printed n "3 hearts per genotype", so the points are
  cells, not hearts; n counts hearts in the record. Not checkable here.

### Fig. 3I/3J (unit F3IJ)
- **No points readable.** Fig. 3I (sarcomere shortening, %) and 3J (relaxation duration, ms) in paced isogenic iPSC-CMs are
  part of page 8's single embedded raster image (all of Fig. 3, ~200 dpi native). Each group holds roughly 50–150 open
  circles packed into a swarm; circles overlap their neighbours in every group, including WT, and the black mean/SEM lines
  cross them. Recorded as `no_points: F3IJ`; no script, no readings.
- **No released data or table** gives these values (no data files; the supplement's SarcTrack methods give no per-group
  values).
- **Judgement**: overlap judged by eye on a 400 dpi render, not by a blob count in code.
- **Record note**: about 50–150 markers per group against the printed n "iPSC-CMs from 3 separate differentiations", so the
  points are cells or clusters, not differentiations. Not checkable here.

## Figures and data reader (F4C)
- Fig. 4C (sarcomere content, page 9): individual measurements are plotted, but the panel is part of one embedded raster image (~200 dpi). WT markers touch or overlap in clusters, 606/+ and 719/+ markers overlap, and the mean and SEM lines cross markers in every group, so no raster count is possible. Recorded as `no_points`; no script.
- The legend gives no n per group (only "3 separate differentiations"), so there was no count to check against.
- No supplement table or released data file gives these values.

## Figures and data reader (F5AD)
- Fig. 5A–5D (PCr, ATP, PCr/ATP, NAD/NADH; page 11) read by `figures/f5_ad.py` (raster, one embedded image of all of Fig. 5 at ~200 dpi). 80 points: 3 WT circles and 7 MYH7-variant squares in each panel; the mean line and upper SEM cap for each group are read too.
- Markers and mean/SEM lines are all black. No two markers touch, but several sit on a line. An 11 px disc opening at 300 dpi removes the lines and keeps the markers. Where a marker lies against a mean line or cap, a strip of the line stays attached. Those markers' centres are rebuilt from the free edge and the median marker height, with a 1 px wider interval. The code raises an error for any blob that looks like two markers.
- Checks: in every group the mean of the points equals the plotted mean line to within 0.3 %. For A WT, the SEM from the points (0.191e6) equals the bar (1.254e6 − 1.063e6).
- n: the legend prints only "≥2 independent differentiations, per genotype". Variant combines MYH7 403/+, 606/+ and 719/+, so its 7 points are pooled across three genotypes; which point belongs to which genotype is not shown. The audit marks the variant "n implied by error bar" check inconsistent (implied 6.8 vs 7 points, printed n [2, 30]). This may come from the per-genotype n being applied to the pooled group.
- Record note: the audit's points-to-P check says "groups without points: wt, variant", although both groups now have stored points. This is for the record or the audit code to look at; nothing changed here.
- No supplement table or released data file gives these values.

## Figures and data reader (F5FK, Fig. 5F–5K)
- No released data file or supplement table gives the glycolytic intermediates; the supplement only lists the targets measured.
- Read: Fig. 5J (PEP) in `figures/f5_j.py`, from the embedded raster of Fig. 5 (page 11, ~200 dpi), rendered at 300 dpi. WT has 6 black circles: three on the x axis (value 0, read as 1.4–2.0), one on the SEM stem against the mean line (centre rebuilt from its lower edge), and two near 265 and 282. MYH7 403/+ has 6 red squares, read by colour; two of them are cut by a black SEM cap and their centres are rebuilt from the free edge (1 px wider interval).
- Checks: the mean of the points matches the plotted mean line (WT 108.5 vs 109.1; 403/+ 234.0 vs 234.5), and the SEM from the points matches the bar (WT 54.5 vs 54.1; 403/+ 22.6 vs 22.8). The legend prints no n ("≥2 independent differentiations, per genotype"), so 6 vs 6 points cannot be checked against a printed n.
- Mismatch: a two-sample t test on the read points gives P 0.053–0.066 (pooled) and 0.066–0.080 (Welch), against the printed "p = 0.03"; the audit marks F5J_pep inconsistent. Half of these values (a one-tailed test) would fall near 0.03, but the paper does not say which tailing it used. Nothing was adjusted.
- Not read: 5F, 5G, 5H, 5I and 5K (`no_points: F5FK`). In each of them the 16–19 WT circles touch one another in clusters and are crossed by the mean and SEM lines, so the reference group cannot be counted. The 403/+ red squares (6 per panel) could be separated by colour, but without WT points no check can use them.

## Figures and data reader (F6DG, Fig. 6D–6G)
- No released data file or supplement table gives the human-tissue SRX/DRX values; Supplemental Table 2 gives only patient demographics.
- Not read (`no_points: F6DG`): the panels plot individual samples, but they sit in one embedded raster of Fig. 6 (page 12, ~200 dpi). WT filled circles touch in pairs and sit on the mean/SEM lines; R17C/+, R403Q/+ and R719W/+ circles overlap in clusters; the MYK-461 triangles (6F/6G) overlap. WT, the reference of every item, cannot be counted, so no raster count is possible. No script written.
- The legend prints no n per group, so there was no count to check against.

## Figures and data reader (S3AC, Supplemental Fig. 3A–3C)
- No released data file or supplement table gives the mouse-tissue glucose, pyruvic acid or glucose-6-phosphate values.
- Read: Supplemental Fig. 3A–3C (cir-141-828-s001.pdf, page 14) in `figures/s3_ac.py`, from vector drawings. Each sample is a filled circle about 2.2 pt across. The circles are drawn after the mean and SEM lines, so no line hides a marker. Counts: A WT 5, 403/+ 4, 719/+ 6; B WT 6, 403/+ 4, 719/+ 6; C WT 5, 403/+ 4 (C 719/+ has 6 circles but is not returned). The legend prints no n, so the counts cannot be checked against one. WT has 5 points in A and C but 6 in B. Two circles drawn at exactly the same position would show up as two drawings, and none do. The mean of each group's points matches its plotted mean line (for example A 403/+ 62585 vs 62560; B WT 17297 vs 17300; C WT 22049 vs 21960). The audit's (SD/SEM)² check gives a number within 0.1 of each count.
- A significance-bar drop line in panel B stands exactly on the 719/+ category tick. The script tells it apart from the SEM stem because it has no centred caps.
- WT is the reference of two items in A and B. A figures.yaml label links to only one item, so the WT readings are stored twice ("A wt for m403", "A wt for m719", and the same in B).
- Mismatch: S3B_pyruvate_m403 (printed *, P < 0.05, Bonferroni) gives P 0.17–0.37 from the read points under every family and variance option, so the audit marks it inconsistent. Its WT has 6 points, and one high WT point (about 29,400) overlaps the 403/+ range. S3A_glucose_m719 is close (P 0.07–0.11).
- Record note: S3C_g6p_m403's points-to-P check is "cannot check (groups without points: m719)". The Bonferroni family includes 719/+, but no item compares 719/+ in panel C (it has no star), so its plotted points have no item to link to. An item for C 719/+ vs WT (not significant) would let the family be checked.

## Figures and data reader (S3DG, Supplemental Fig. 3D–3G)
- No released data or table gives these values, so they are read from the figure.
- Read: Supplemental Fig. 3D–3G (cir-141-828-s001.pdf, page 14) in `figures/s3_dg.py`, from vector drawings. Each sample is a filled circle about 2.2 pt across (WT black, MYH7 403/+ red). The mean line is drawn over the markers, but the markers are read from their own coordinates, so none is hidden. No two circles share a position.
- Counts: WT 18 and 403/+ 6 in every panel. The legend and the methods print no n. The methods say 1.5x10^6 cells per sample and "two technical replicates" per sample, so it is unclear whether the 18 WT points are separate samples or replicates. The 18 vs 6 imbalance is unexplained. The audit's (SD/SEM)² check gives 18.3–18.4 and 5.9–6.0, which match the plotted counts.
- The mean of each group's points matches its plotted mean line (D WT 27.38 vs 27.38; E 403/+ 6.245 vs 6.244; G WT 21.75 vs 21.75).
- The p-value bracket's drop lines stand on the category ticks. The script tells them apart from the SEM stems because they have no caps.
- Mismatches (T-tests, printed per panel): S3D (p < 0.0001) and S3E (p=0.0305) agree under a pooled t-test only. S3F (p=0.0103) gives pooled 0.0106–0.039, just above the printed value. S3G (p=0.0459) gives pooled 0.057–0.14 and Welch higher. The audit marks S3F and S3G inconsistent. A test on technical replicates or a different n would explain this. That is not resolved here.

## Vocabulary agent

- **Flag, incubator_atmosphere "without CO2" (not a context).** The supplement says "incubated at 37 °C for 60 min without CO2". This is the Seahorse plate's equilibration before the assay, not the culture atmosphere this field holds. It also has no number. The reader should move it to `other_conditions` or write it as a number. No flag kind fits exactly.
- **Split request, substrate.** "fibronectin-coated rectangular micropatterned substrate and polyacrylamide gels" maps to {fibronectin, polyacrylamide}. The words "rectangular micropatterned substrate" go to `platform`, which already says micropatterned substrate.
- **"scraped monolayers" → skinned tissue.** The stated value does not say the cells were permeabilised. The methods sentence does: the monolayers were scraped, pinned and permeabilised for Mant-ATP. A separate term for permeabilised scraped iPSC-CM monolayers was considered and not added.
- **"iPSC-CM clusters" → replated cells, not small cell clusters.** The clusters were imaged in a culture replated at about day 14. The sibling term "small cell clusters" excludes replated cells.
- **"scraped cells" → metabolite extract.** The cells were scraped into extraction solvent, so the value names a step, not the measured sample. Mapped to what was measured.
- **"experimental buffer" → extracellular solution; "XF media" → unbuffered DMEM.** Both come from recipes in the supplement. No synonyms were added, because the wordings are generic.
- **Pacing.** "paced at 1Hz" (mouse cells) → electrical pacing, because the supplement says custom electrodes, 20 V. "1Hz pacing" (iPSC-CMs) → pacing, stimulus not stated. The two wordings come from different methods, so they stay apart.
- **Vehicle.** Mapped to vehicle, solvent not stated. MYK-461 was dissolved in DMSO, but the vehicle arms of F4F (2-DG) and F4G are not stated to be DMSO. Both use the same wording, which is mapped once.
- **Pooled genotype.** "combined MYH7403/+, MYH7606/+, and MYH7719/+" is one group the paper itself pools (Fig. 5A–5D). It maps to MYH7 variant with qualifier variant "R403Q, V606M and R719W, pooled". It is not flagged as several conditions. A reviewer may disagree.
- **New genotype classes.** SARC+ (pathogenic sarcomere variant, any of 8 genes), SARC– (no pathogenic sarcomere variant, a new root term) and MYH7 VUS IHM+/IHM– (children of MYH7 variant) were added as terms. They are cohort classes, not single variants. The single human tissues (e.g. MYH7R17C/+, which the paper calls VUS–IHM+) stay on MYH7 variant with the variant as a qualifier, because their genotype value names only the variant. No synonyms for "SARC–" or "VUS IHM–": normalisation strips the dash, so "SARC–" would become "sarc" and over-match.
- **MYH7/MYH6 RNA and protein (Supplemental Table 3).** Mapped to transcript and protein isoform fraction (MYH7 over MYH6+MYH7), following the table footnote, not the row label. The record already labels this as a suspected error. The fold value "MYH7 expression relative to MYH6" is gene expression ratio, `expressed_as` fold.
- **Measures added.** Myosin SRX and DRX proportions (under a parent, proportion of myosin heads in a relaxed state). Also: sarcomere periodic-component peak area (under sarcomere power score), metabolite abundance ratio, reporter fluorescence intensity, time to clinical event, clinical event hazard ratio, and cohort participant count. "sarcomere content" got no synonym: other sources use the phrase for other readouts.
- **Heart rate.** Ground squirrel heart rate (in vivo) is a synonym of contraction frequency, with qualifier structure "whole heart in vivo". Species and platform keep it apart from in vitro beat rates.
- **Values the record may have recorded wrongly (not fixed).** F2DE/F3CD say Myh6R719W/+ while the methods introduce R719Q (the record flags this). F6DG says MYH7Y833H/+ while ST2 says MYH7Y883H/+; both are mapped as printed. F2DE donor_age is "8-week-old" but F3CD is "8-week old": same value, two wordings. The F5AD preparation is "scraped cells", but its method says methanol:water extraction while F5FK uses acetonitrile:isopropanol:water.
- **Standing keys.** Written for all 9 new measures. Each value key requires treatment, genotype and disease_model. The myosin-state keys also require preparation, temperature and species (species may vary for directions). The clinical keys require species, genotype, disease_model and measure.outcome. Neither method nor derivation is required yet.

## Formula agent

- **ST3_myh7_fold (20-fold).** The stated formula is the named fold change MYH7/MYH6. The paper prints no counts, only the Table III fraction MYH7/(MYH6+MYH7) = 0.95 that the sentence cites. So I wrote `fold = f/(1 - f)` (`ratio_from_fraction`) with f = the WT RNA fraction, and kept the named form as an alternative. Code: 19 (17.2–21.2) against "20-fold", consistent. This also supports the record reader's suspected error: the row label "MYH7/MYH6" is really MYH7/(MYH6+MYH7).
- **F1F_srx_difference ("10% more").** I read it as percentage points (75 − 65). The relative reading (15 %) is listed as an alternative. The spec gives no rule for "X% more" on a value that is itself a percentage.
- **DRX/SRX proportions.** These come from an unconstrained double-exponential fit, and the paper does not say whether a proportion is the amplitude itself or A/(A1+A2). I wrote no_formula with both forms as alternatives. In the readings, DRX + SRX ≈ 100 % in every F1 state (summer 33.2 + 66.7, torpor 23.8 + 76.2). I did not write a complement (DRX = 1 − SRX) derivation because the paper never states one.
- **PCr/ATP (F5C).** The ratio is rebuilt from the Fig. 5A/5B readings (wt 0.0026, variant 0.0012), but F5C has no printed value, so code cannot judge it. `output` takes only a value path, not a reading, so the Fig. 5C readings go unused (a spec/gate gap). Per-sample pairing across panels A/B is by index only.
- **"normalized by total of protein"** (F5F–K, S3A–G) and **NAD/NADH**: these are named ratios (`ratio_def`) with neither input printed, so all are cannot check. I did not write PCr and ATP (F5A/B) as per protein, because their method states no normalisation even though the axis reads area/mg protein.
- **Maximal respiration (F4E).** This is stated only as "according to the manufacturer's instructions", so I wrote no_formula, with `mito_maximal_respiration` as a labelled alternative. Basal OCR (F4F/F4G) is measured directly. Protein was measured by BCA after the assay, but the paper does not say whether OCR is normalised to it, so I wrote no derivation.
- **ST1 total.** 494 + 1,471 + 54 + 77 = 2,096, which code finds consistent. I read the Total column as the sum of the four genotype columns, but the paper never says the groups partition the cohort. Observation: several of Supplemental Table 1's row percentages are not count/N (Asian 55/2,096 = 2.62 % vs printed 2.86 %; SARC+ 10/494 = 2.02 % vs 2.17 %). These percentages are not in the record, so they were not checked.
- **Hazard ratios (F6C)** come from Cox models with frailty, which are not in the library. Their CIs were not checked: there is no bound entry for lo ≤ HR ≤ hi.
- **Bounds.** fraction_bounds is applied to the printed proportions, MYH7 fractions and ejection fractions (the "<30%" EFs are skipped). All are consistent.
