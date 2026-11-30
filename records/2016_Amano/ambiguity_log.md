## Record reader

- **Coating method and LbL step have no field.** Filtration-LbL vs centrifugation-LbL (F2ac, F3a, F3bc), the LbL step number (F3a) and the filter pore size (S1) are what the groups differ in, but no field holds a cell-coating method or a step count. Written as group `other_conditions`, so code finds no contrast field for these pairs. A `coating_method` field (or a qualifier on `substrate`) would make them comparable.
- **Initial cell number in the coating step** (1, 5, 10 × 10^6 on the x axis of Fig. 2a, b and 3b, c) is not a seeding density of a culture. Left to `x` for the figures reader, not written as groups. Methods 2.5 gives these numbers as × 10^5 and the axes as × 10^6: written as a suspected error on F2a_yield and F3b_yield.
- **× and µ in quotes.** Both extractors lose "×" (pdftotext drops it; PyMuPDF gives a control character) and give µ as "l". Quotes holding numbers like "1 × 10^6" are written as extracted ("1 106"), and µ quotes as "lM"/"lm" (differentiation factors, Fig. 6 detection speed). The values keep the printed form ("1 × 10^6 cells"). Pore-size other_conditions are worded without "µm" ("0.4 pores") because the holds-check does not try µ variants.
- **Preparation for beating and motion items** (TXT1, TXT2, TXT3, F6, F8a) is "not stated": the paper never says "intact tissue", and an unanchored wording fails the gate. For yield, viability and flow cytometry, "single cell" is taken from "nanofilms coating onto single cell surfaces".
- **S3f bracket pairs** were found by parsing the EMF vector drawing in mmc1.docx. Bracket end points were matched to bar centres, with the 0.25 and 0.5 bars drawn at a 2× scale. The pairs are 0.5–0.25, 0.75–0.5, 1.0–0.5, 2.0–0.75 and 2.0–1.0, all ††. The scale reading is mine; a person should check it against the rendered figure.
- **Pairs in F3a, F7c, F7d and F8d** were placed from the glyph positions (F3a: † x-positions against step labels) and the rendered page (brackets). F7c: 25–0 ††, 50–25 †, 50–0 ††, 75–25 ††. F7d: 25–0, 50–25, 75–50 ††. F8d: 1000–1 and 1000–50 ††.
- **Fig. 8d ††:** the legend defines †† only "compared to 2D in (a)". For panel d, P is written as the Methods' threshold, "p < 0.05 (Methods)", not as p < 0.01.
- **Test:** Methods state a Student's t-test for all comparisons, so every †/†† pair carries it, including multi-group panels (Fig. 7, 8d, S3) where the family is unclear.
- **n:** "three independent experiments" (Methods 2.10) is applied to every plotted item. No legend gives n.
- **Values with words** are kept as printed: "over 70–75%" was split into "70" and "75", and "approximately 5", "over 10", "over 90", "about 130", "around 40", "ca. 95", "ca. 88" and "one-third" are kept with their words. Whether code parses these bounds and approximations is untested here.
- **LDH "one-third lower"** looks like "one-third of" in Fig. 2c (about 500 against 1600, by eye). It is a suspected error on the value, not corrected.
- **Fig. 6a maximum detection speed** (130 / 13 µm/s) is the colour-scale maximum, recorded as an item with a note. It is not a result.
- **Seeding for 3D tissues in F8/S6/TXT4** is not stated for these experiments; NHCF50 composition comes from the legends. The NHCMEC number (1.0 × 10^5) was carried from Methods 2.6, which states it for vascularized tissues in general. The 2D seeding "2 × 10^4 iPSC–CMs, NHCFs and 4 × 10^3 NHCMECs" is ambiguous (each or total).
- **Purity:** paper-wide "between 35% and 70%" was written for every iPSC unit except F5, where "50–60% ... in this experiment" is stated. It is unclear whether F4/F6/TXT3 used the same batch as F5.
- **number_of_lines** is left "not stated": only 253G1 is named, and a count would be computed. **wnt_activation_days** is "not applicable" (a BMP4/activin protocol, no Wnt activator); **confluency** is "not applicable" (EBs in a bioreactor).
- **cell_types vs stromal_cell:** cell_types holds the cardiomyocytes only ("iPSC–CMs", "rCMs"; "none" for NHCF100, which has no CMs). NHCFs go to stromal_cell and NHCMECs to endothelial_cell, with the NHCF ratio in `composition` ("25% NHCFs").
- **0 nM in Fig. 8d** is written as treatment "none" (group label "0 nM").
- **Fig. S6 series labels** ("1 x 10^5 cells", "10 x 10^5 cells", text inside the EMF image) do not match the caption (3D tissues and 2D cells). This is a suspected error on S6_viability. Dox concentrations in S6 are only on the axis, so they went in a note rather than as groups.
- **Software** "Metamorph 6.2r6 and WimTube" (Methods 2.7, "for measurements of occupied area percentage") was assigned to the area items F5b, F7c, F8d and S3f. Which panel used which program is not said.
- **Supplementary Fig. S4** (CD31 DAB histology) is not cited in the text and has no measurement, so no unit was made. Movies 1–5 are listed as missing; TXT1 and TXT3 rest on them.
- **Not recorded:** the Fig. 6b traces are curves, not points; NHCF ratio "cell density" is stated but not quantified; Fig. 1 is a schematic.

## Figures and data reader

- **S3 (Supplementary Fig. S3f): no points.** The figure is an EMF picture inside mmc1.docx (image3.emf), not a PDF page. Its records were listed in memory (no file written): panel f has five filled bar polygons (0.25, 0.5, 0.75, 1, 2 x 10^5 NHCMECs), five I-shaped error-bar polygons, five †† brackets and the axes (0–50 %, "Capillary area (%)"); there are no ellipses or other small marker shapes, so no per-sample points. Written as `no_points.S3` in figures.yaml; no script.
- **Shared parts:** `FigureSource` opens PDFs only, so even a points panel inside a .docx EMF could not be read by a figure script as things stand. No table or released data gives the S3f values.

## Vocabulary agent

- **"3D-tissue" platform** mapped to *cell-accumulation tissue in a culture insert* (the parent), not to the unframed child: the paper names no gel frame but does not say there is none. "3D-tissue" is too generic for a synonym. The reader's platform qualifier `vessel` ("24 well cell culture inserts") is not declared on the term (it declares `insert`); the gate did not object, but a re-read could use `insert`.
- **NHCMECs:** CL has no cardiac microvascular endothelial cell (searched 'cardiac microvascular endothelial cell', 'heart microvascular', 'cardiac capillary'). Mapped to CL:0010008 *cardiac endothelial cell* with `no_ontology_term`; CL:2000008 *microvascular endothelial cell* was the other broader candidate.
- **"ES Cell Medium" (ReproCELL)** mapped to *Primate ES Cell Medium* without a synonym: the generic wording could match other ES media in later papers.
- **"without FBS"** added as a synonym of *serum-free*. It states only that FBS is absent; if a later paper uses it with another serum, the synonym would over-match.
- **Fig. 6d measure:** legend and Results say "time interval of beating", the axis says "Time interval between relaxation and contraction (s)" (0–3 s). Mapped as printed to *inter-beat interval*, no synonym; it may be the rest interval between relaxation and the next contraction.
- **Flags:** day_of_measurement "D4" (a Fig. 6b series code "D4 5L 0%", not a printed day; *not a context*); "solution removal and cell collection" and "TnT and Cx43 immunostaining" (*several measures*); "cell number or viability" (*alternatives*); "maximum detection speed (colour scale)" (*not a context*: a colour-scale bound, as the reader noted).
- **New measures:** *solution removal through a filter membrane*, *cell yield after a processing step* (LbL coating yield, % of input cells; not the differentiation yield) and *marker-positive cell count* (flow-cytometry count of FN-coated cells above 10^1 intensity; the existing *marker-positive cells* is a fraction). Keys written loose; none requires `method`.
- **Area items** (azan colour area, TnT/vimentin/negative area, CD31 capillary area) all mapped to *tissue area fraction* with `component`; the CD31 "occupied area percentage" could also be read as a stained area ratio.
- **rCMs** added as a synonym of CL:0000746 (species is in its own field). **NHCFs** added to CL:0002548 (the singular "NHCF" was already there; code does not match plurals).

## Formula agent

- **F2c "one-third lower".** I mapped it to `relative_decrease` because that is what the sentence says. The record reader suspects the authors meant "one-third of", and I kept that reading as a labelled alternative (`s = L/L0`). There are no readings of Fig. 2c, so code cannot check either one.
- **Yield and viability (Figs. 2a, S5, S6; text 3.2).** None of these gives a formula or prints its inputs, so I marked them `no_formula`. For yield, the methods say only that living cells were counted by trypan blue. The initial-cell-number axis is also off by ×10 between Methods 2.5 and the figures (a suspected error the record reader already found). I did not treat "Yield (%)" or "viability" as a named operation, but that is debatable.
- **Bounds.** I put `fraction_bounds` on the yield and viability values. I left it off TXT2 "over 90% of either cell number or viability": cell number relative to seeding is not strictly part of a whole. I also left it off the F2c relative decrease.
- **Not written:**
  - Capillary "occupied area percentage" (Figs. 7c, 8d, S3f) has no printed values and no readings.
  - F6 motion-vector velocities and intervals are given only by citation [30,31], and those citations are not in the record.
  - F8a BPM was counted over a period that is not stated.
  - The RCF formula (Methods 2.4) belongs to no evidence item.
