## Record reader

- **Cell line for the cardiomyocytes.** The paper names WTC-11 only for the CDH5-mCherry endothelial clone, and says the
  CM and EC come "from the same parental iPS cell line". I wrote `cell_line: WTC-11` paper-wide, anchored to the EC
  sentence. A stricter reading would make the CM line *not stated*. `number_of_lines` is left *not stated* because no
  number is printed (one line is an inference from "same parental iPS cell line").
- **EC differentiation is stated only by citation** ("by modulating TGF-β signaling as previously described", ref 14), but
  `differentiation_factors` already holds the stated CM factors (CHIR99021 + IWP2) and a field takes one value per group;
  there is no EC-only group in any unit. The EC protocol is therefore not recorded as a `by_reference` value. The record
  has no by-reference context values at all for this reason.
- **Fibronectin coating** (50 µg/mL, central chamber, for the endothelial monolayer) fits no field: `replating_coating`
  is about replated cardiomyocytes, which here go into a fibrin gel. I left `replating_coating: not stated` and did not
  squeeze the fibronectin into another field; it is not written as an `other_condition` either because it belongs to the
  device as a whole rather than to one unit or group.
- **Preparation.** Measurements are made on live tissue inside the chip, but the paper never words this ("intact tissue",
  "in situ"), so `preparation` is *not stated* for every unit except F1 (immunofluorescence), where "fixed with 4% (v/v)
  paraformaldehyde" is printed.
- **Temperature and atmosphere.** 37 °C and 5 % CO2 are stated only for the microscope's environmental chamber during the
  dextran transport imaging. I put `temperature: 37°C` in F2ab and *not stated* elsewhere, and left
  `incubator_atmosphere: not stated` everywhere, because the 5 % CO2 describes the measurement chamber, not culture.
- **Model outputs left out and logged** (02-audit, Model and simulation outputs): the fitted hydraulic conductivities
  (1 × 10⁻¹⁵ and 0.8 × 10⁻¹⁵ m², COMSOL fit of Fig. 2c), the "<80 min to >90 % of steady state" from the COMSOL transport
  model (Supplementary Fig. S7), and every number of Table 1 (molecular properties and the drug loss computed from
  Equation 2, "<1 % per day"). T1 is kept as a unit with no evidence items for that reason, and F1 likewise has no items.
- **Supplementary Fig. S8 dose labels are image-only** (axis "[Doxorubicin] µM": 0, 0.1, 1.0, 10). Context anchors for
  those concentrations use the main text's wording for the same doses ("at 0.1 µM", "at 1 µM", "at 10 µM") and the S8
  legend for 0 µM; the significance brackets themselves are anchored with `kind: unit` to their panel. The S8 panel
  values (bar heights) are left to the figures reader.
- **Statistical test per item.** Methods state only "Unpaired t-test and one-way analysis of variance was used to compare
  columns"; no item says which of the two was used. I wrote that whole phrase with "(Methods)" as each item's `test`
  rather than picking one.
- **IC50 printed three times** (abstract, Results, figure label) with different precision for every drug. All three are
  recorded as separate values with source suffixes; none is marked a suspected error, since they agree at the coarser
  precision.
- **`stromal_cell: none`** is written from the complete enumeration of the cells loaded (tumor, iPS-CM, iPS-EC); the
  paper never states the absence of stromal cells in those words.
- **IC50 attached to groups.** An IC50 is a property of a dose–response curve, not of one group. For F3 and F4d, e I
  attached it to the drug group; for F4b, c (one group per concentration) I used `over: [the dose groups]`. The schema
  has no "curve-level" value.
- **Conduction velocity claim.** The Discussion asserts Doxorubicin reduced conduction velocity, but the only conduction
  velocity printed (Fig. 5c) is for untreated tissue at 0 and 48 h and rose, not significantly. I recorded that item
  under `opposes` rather than as a suspected error.

## Figures and data reader

- **F4bc (Fig. 4b, c): not read, marked `no_points`.** Both panels are raster images (page 9, one embedded image at
  96 dpi) showing Prism dose–response fits over one mean marker with error bars per concentration (Dox: log −2 to 2;
  Oxa: log −1 to ~1.7). No individual tissue points are plotted, so no check can use them. The axis is normalized rate
  change (%) after normalizing to each tissue's time 0 and to 0 µM, not bpm.
- **No released data or tables.** The paper has no data files; the supplements (S1–S9) are figures only. Supplementary
  Fig. S9 prints the mean spontaneous rates at 0 and 48 h for untreated tissue only, not per dose.
- **Record note (not edited):** the groups dox10 and oxa50 rest only on the text ("completely eliminated"); the figure's
  markers at those doses look consistent with 0 %, but that is by eye and is not stored.
- **S8 (Supplementary Fig. S8a–c): not read, marked `no_points`.** One raster image (Supp_FigS7-S9.pdf page 1,
  crop ≈ 62.5, 327.1, 552.1, 454.2; embedded 1020 × 265 px). Each panel (24, 48, 72 h) shows four hollow bars (0, 0.1,
  1.0, 10 µM Doxorubicin) with mean ± S.E.M. error bars and N.S./* brackets; no individual spheroid points, so no check
  can use them. The legend prints no n, and no table or data file gives these values. The record's legend quote reads
  "0 µM"; the PDF text layer reads "0 mM" (likely a µ glyph lost in extraction; not checked against a render).

## Vocabulary agent

- **Platform.** "three-chamber microfluidic tissue chip" mapped to *multi-tissue chip with endothelial barriers*, with
  the layout as the qualifier `configuration`. The fit is not exact. In Weng both tissues are fed one gravity-driven
  medium across a single iPS-EC lining. The term's earlier source has each tissue in its own medium. I judged this not
  different enough for a new term. I added no synonym, because the phrase could name chips without an endothelium.
- **Relative growth area (S8)** mapped to *area occupied by a cell population* (population "tumor spheroids") with
  `expressed_as: fold` and `normalised_to: area at 0 h`. Choosing fold over % of baseline is a guess. The record
  holds no values for these items, and I did not check the S8 axis unit.
- **Existing keys revised.** This paper reports *barrier permeability* and *cell population area* normalised. Their
  value keys now also require `measure.expressed_as` and `measure.level`, and their direction keys `measure.level`.
- **IC50.** The three IC50 wordings map to *IC50* with `response` set. `target` is left empty: these are phenotypic
  IC50s with no molecular target, and the existing value key requires `measure.target`.
- **Disease model.** "colon cancer" maps to MONDO:0021063 *malignant colon neoplasm*, whose synonyms list "colon
  cancer". It names the tumour co-cultured in the chip (SW620), not a cardiac disease.
- **Vehicle control (S9).** Mapped to *vehicle, solvent not stated* with qualifier control "vehicle control". S9 pools
  "all cardiac tissues treated with vehicle control" and does not say water or DMSO.
- **Cell types.** "tumor cell spheroids" counts as CL:0001063 *neoplastic cell*. "spheroids" is the form the cells
  take in the chip, so it got no split request.
- **Possible reader slip (not fixed):** `seeding_density` "1 × 108/mL" is 1 × 10⁸/mL with its superscript lost.
- No flags and no split requests.

## Formula agent

- **Nothing can be rebuilt.** No derivation input is printed except the 6 h collection time. There are no data
  rows or readings (figures.yaml lists only `no_points`), so every chain is *cannot check*. Only the library
  consistency of each stated formula is checked.
- **Equation (1)** (relative permeability) is a ratio of two rates d(I/Io)/dt. Each rate is written as one
  input (R, Rc) under `ratio_def`. The normalisation inside each rate (I/Io) is not a separate step: it cancels
  only if Io is the same in both tissues, which is not stated.
- **Conduction velocity** is printed as v = Δd/Δt, but `conduction_velocity_def` uses t2 − t1, and a library
  variable cannot be mapped to a difference. I proposed `conduction_velocity_from_delay` (derived: v = d/dt with
  dt = t2 − t1). Δd is described as "known distance", but its value is never printed.
- **Flow rate** Q = V/t: the anchor is the Fig. 2 legend ("collected for 6 h to calculate the flow rate").
  Flows were measured at several pressure differences, and the paper does not say which pressure (or which
  pooling) gives the printed 0.39 and 0.32 nL/s.
- **IC50s** (six items) are fit parameters (four-parameter logistic, Prism 7), so they are `no_formula`. The library
  has no curve-fit entry, and a fit needs the points anyway. The 4PL is named only in the Fig. 3 legend and Methods
  (tumor growth). For Fig. 4 (beat rate, capture rate), neither the fit nor (for capture rate) the normalisation is
  printed. The record's method fields say "four-parameter logistic" and "normalized" for F4bc and F4de, and I could
  not find those words for F4de in the paper.
- **Normalised fold changes** (tumor area, beat rate): y = (A/A0)/(Av/Av0) is mapped to `ratio_of_products`.
  These derivations have no output, because the plotted ratios are not printed. The paper does not say whether the
  vehicle term is a group mean (one constant) or per chip.
- **Supplementary Fig. S8**: "relative growth area" is mapped as A/A0, the Methods' 0 h normalisation (stated for
  48 h). The legend does not say whether the bars are also normalised to vehicle, so that is a labelled alternative.
- **Not recorded as derivations**:
  - Spontaneous beat rates (find-peaks in MATLAB; no rate-from-period formula stated): I treated them as measured.
  - Maximum capture rate: a highest paced frequency, not computed.
  - Equation (2), drug loss (%) = 100·(K/V)·S·sqrt(Dp·t/π), and Table 1: no evidence item holds these values
    (unit T1 has a note only), so there is no item to attach a derivation to. If the record later holds the
    Table 1 losses, a model entry for diffusive loss into PDMS would be needed (cited by citation 16).
  - The hydraulic conductivity KH is a COMSOL fit, outside closed-form algebra.
- **Bounds**: none apply. Relative permeability is a ratio of rates and can exceed 1, so `fraction_bounds` does not
  hold by definition.
