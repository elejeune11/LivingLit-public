## Record reader

- **Two versions of the paper.** The folder holds the journal article and the PMC author manuscript. Both are in `source.files`; quotes come from whichever extracts cleanly. They differ on the low/high cFB force ratio ("approximately four fold" vs "roughly 3–4 fold"). I recorded both as separate items (`F4G_fold_text`, `F4G_fold_manuscript`), each flagged as a suspected error that points to the other.
- **Supplement .docx is images only.** It holds Supplemental Figs. 1–3 as pictures with no text. Units S1 and S3 are anchored to it with `kind: unit`. The S1 yield values (31 %, 75–106 %) are taken from the main text.
- **Fig. 2A day-6 significance bars can't be resolved.** Three bars are drawn, but at the printed resolution I can't tell which groups their ends sit over. I wrote one omnibus item (`F2A_day6`) and did not guess pairs.
- **Fig. 2 ET/MCR measurement day.** The text says day 6 after seeding; the legend says "at day 7". I used the text's day 6 and attached a suspected error.
- **Fold change printed for all frequencies at once.** "Four fold" relates low to high cFB at 1, 2 and 3 Hz together. `between` needs exactly one pair and `over` would wrongly assign the ratio to each group. I left the value unattached in a measurement item over all six groups. A "ratio over a family of pairs" form would help here.
- **Within-group active vs passive (Fig. 4H).** Following the brief, each measure is its own group item, and the paired test is in a note. The low-vs-high active-force bar is a pair item.
- **"No significant difference" statements without a printed pair** (Fig. 5E and 6E between regimes or hydrogels). I wrote them as the two-way ANOVA main effect the legend names, with `p: not stated` and `stated_direction: none`. This is my reading; the paper prints no main-effect P.
- **Before/after conditioning** uses `time_point` ("before/after electrical conditioning"). `maturation_strategy` stays at unit level, so the "before" groups also carry the planned regime. No day is given for "after" (the endpoint), so `day_of_measurement` is not stated.
- **Differentiation by reference.** The ventricular protocol cites [53, 54] together, but `by_reference` takes one citation, so I pointed to c53 and kept c54 as a citation. The atrial protocol points to [55]. All-trans retinoic acid (0.5 μM, days 3–5) is the only atrial factor printed, so I put it in `other_conditions` rather than a partial `differentiation_factors` set.
- **Preparation wording.** The paper never says "intact tissue", so live-tissue measurements use the anchored word "tissues". The others are "fixed", "Paraffin-embedded tissues" and "lysed".
- **Composition** is the printed CM:cFB cell-number ratio ("10:1", "10:2.5", "10:1.5 cell number ratio"). The Results text's non-myocyte:CM ratios (3:7 and 4:6) went to `other_conditions` of F4.
- **mechanical_load** is "flexible polymer wires" (the paper's words for the POMaC wires). The paper does not use the word "auxotonic".
- **Aprotinin and thrombin** are stated only for Collagen/Fibrin tissues. Aprotinin is in `supplements` for that group; the Collagen group's supplements are "not stated" (the paper does not state they are absent). Thrombin is in `other_conditions`.
- **Shared data.** The Fig. 5 "1Hz" group and the Fig. 6 "Collagen" group look like the same tissues (same conditions; same plotted bars and PRP points). The paper does not say so. I logged it here only; code's same-data check may pick it up once the points are read.
- **Compaction days 1–5** appear only on the figure axes (Figs. 3A, 4B). Their `day_of_measurement` anchors are `kind: unit` with the axis label as the quote.
- **Condition/reference order** where the paper has no control: higher density vs lower; cFB vs MSC; high vs low cFB; 0.2 Hz daily vs 1 Hz weekly; Collagen/Fibrin vs Collagen; after vs before; higher frequency vs lower.
- **Significance marks without stars.** Bars carry no asterisks or legend threshold. Following the brief, `p` is the Methods' paper-wide threshold, "P < 0.05 (Methods)".
- **Left out:** Fig. 1 (fabrication), Supplemental Fig. 2 and Video 1 (an example trace, no claim item), and the confocal/brightfield images (2F, 2H, 3C, 3G, 5G, 6G), apart from where a claim rests on their quantification.

## Figures and data reader

### F5 (Fig. 5D, F, G, H): figure F5F_PRP
- Read Fig. 5F (post-rest potentiation) from nihms-1528777.pdf p. 23. It is the same panel as journal_version.pdf p. 8, but a higher-resolution JPEG (300 dpi on the page against about 200 on a rotated page). Raster; the axis is calibrated from the six drawn y ticks (0–5), max misfit < 1 px.
- Counted 8 squares for 1Hz (w1) and 4 circles for 0.2Hz (d02); the legend prints n ≥ 4, which is consistent. No marker overlaps another. Some markers touch the error-bar lines: two 1Hz squares abut the vertical line from either side (split at the line), 0.2Hz circles touch the mean line or an SD cap. Each centre is taken from the box edge farther from any line plus half the median marker width, with a 0.5 px allowance added to the interval.
- Cross-check: the mean of the points equals the drawn mean line (1Hz 2.485 vs 2.485; 0.2Hz 1.692 vs 1.696). The SD of the points matches the drawn caps (0.2Hz mean+SD 2.007 vs 2.008), so the bars are stdev as the legend says.
- Not read: 5D and 5H (bars with error bars, no points); 5G (images). They are not listed by figures-needed. No released data: the supplement .docx has no tables.
- Audit note: the "points to P" check reports "groups without points: w1, d02" for F5F_PRP although both groups have stored points. Possibly because the legend names Tukey (multi-group) for a two-group panel; for the orchestrator to look at.

### F6 (Fig. 6D, F, G, H): no points
- figures-needed listed only F6H_align (cf, coll). I checked Fig. 6H at 400 dpi in nihms-1528777.pdf p. 24; it is the same panel as journal_version.pdf p. 9. It shows two bars (mean ± stdev, n = 3) with one significance line and no markers for individual tissues. I recorded it as `no_points: F6` and wrote no script. No table or released data gives the alignment ratios: the supplement .docx holds images only.
- Fig. 6F (PRP) does plot individual points, but F6F_PRP has `p: not stated`, so no check could use them and figures-needed does not list it. I did not read it. If the record later gets a P value for F6F_PRP, the panel can be read the same way as F5F_PRP.

### F6e (Fig. 6E): no points
- figures-needed listed the 12 groups of the FFR items (coll/cf at 1, 2, 3 Hz). Fig. 6E (nihms-1528777.pdf p. 24, checked at 400 dpi; same panel journal_version.pdf p. 9) is grouped bars, mean ± stdev, with significance lines and no individual tissue markers. Recorded `no_points: F6e`; no script. No table in the paper or the supplement .docx and no released data give these values, so the FFR items stay without numbers.

## Vocabulary agent

- **time_point flags (4).** "before electrical conditioning", "after electrical conditioning", "end of cultivation" and
  "end of culture after electrical conditioning" are event-relative phrases in a quantity field: neither a number nor a
  declared state, so flagged *not a context*. No flag kind fits exactly; the spec's kinds cover placeholders and mixtures,
  not a well-formed time that is not a number. These carry the F3ef before/after contrast, which now cannot compare until
  the reader gives days (Methods: conditioning starts after 7 days of compaction) in `day_of_measurement`.
- **"electrical conditioning" → intensity training, no synonym.** Every protocol in this paper is a frequency ramp, but the
  phrase elsewhere may mean fixed-frequency stimulation, so a synonym on the ramp term would be broader than the term.
- **"tissues" (preparation) → intact tissue, no synonym**: too generic to let code match it in other papers.
- **"Collagen/Fibrin hydrogel"** → {collagen hydrogel, type not stated; fibrin hydrogel}. The paper says "high concentration
  rat tail collagen" (normally type I), but the type is not printed, so I kept the term code gives "Collagen hydrogel".
- **Alignment ratio** (CM, cTNT): the paper names only OrientationJ distribution analysis, not the formula; mapped to
  orientation index with a structure qualifier; no synonym because "alignment ratio" could mean a fraction within an angle
  window elsewhere.
- **"cardiomyocyte fraction"** uses a different marker per line (cTnT, GFP+, NKX2.5+/cTNT+/MLC2v−), so the marker qualifier
  is left to each item's method.
- **New measure** `fraction of tissues reaching a positive force-frequency relationship` under force-frequency relationship;
  its key is loose (no derivation/method).
- **New platform root** `differentiation culture, format not stated` for flow cytometry of differentiation cultures (atrial
  cells came from EBs, ventricular protocols by reference).
- **Possible reader issue:** "flexible polymer wires" in `mechanical_load` describes the chip, not a load regime; mapped to
  auxotonic (tissue contracts against deflecting wires) via a synonym, as with "flexible post" before.

## Formula agent

- **Almost nothing to check.** The record has no printed force, FFR, PRP, alignment or collagen values, and only one panel is
  read (Fig. 5F PRP, which is an output, not an input). Every derivation is *cannot check*. They are written so that they
  record the formulas the methods state and chain once values arrive.
- **Force from deflection is by citation.** The manuscript cites [56] for the calibration curves. The record's c29 anchor
  (journal version) cites [29] for the same sentence. I used c56, as the manuscript prints it. The reader should check which
  is right: c56's own anchor is the OrientationJ sentence, which suggests the two versions number their references differently.
- **Normalised to 1 Hz / to 6 Hz.** These appear only on the axis labels (raster), except Fig. 4's legend ("active forces
  normalized to 1 Hz"). I mapped the F3D, F5E and F6E items to `ratio_def` with `anchor: not stated`, treating the axis label
  as a named operation that the gate cannot find in the text. PRP is anchored to the Methods re-pacing sentence; the 6 Hz
  denominator comes from the axis only.
- **Input groups across frequencies.** For F4F (3 Hz / 1 Hz), the 1 Hz input is a different group (`low_1Hz`) of another
  item. `item` inputs take "its value for this group", so this cannot be said exactly; I said it in a note.
- **Seeded cell number.** N0 = 25–150 million/mL × 2 μL, written with a proposed derived entry `count_from_density_volume`
  (from `ratio_def`). Code knows no volume units (μL, mL, million/mL), so the rebuilt value is "used as printed".
  I labelled the output "thousand cells" (25 × 2 = 50 thousand), which is correct, but code cannot convert it.
- **Yield above 100 %** (106 %) is printed for one group range. I applied no `fraction_bounds` to yield, since cells
  proliferate (cFBs) and DNA-based counts can exceed the seeded number. I applied it to the four CM-purity percentages only.
- **Collagen area** has two measured areas but no stated combination: `no_formula`, with the fraction as an alternative.
- **Fold change "3–4" / "approximately four"** covers 1–3 Hz at once; no numeric output could be attached.
