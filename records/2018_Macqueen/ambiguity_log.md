## Record reader

- **Which files are the source.** The folder holds the journal PDF (with the Reporting Summary bound in), the NIHMS author manuscript, the NIHMS supplement (figure legends S1–S14 and movie legends) and a second NIHMS supplement that is the Reporting Summary again. I anchored to the journal PDF and supplement 1, listed the author manuscript in `files` (same text, read and compared), and put supplement 2 in `not_used` as a duplicate. The text's supplementary figure numbers often do not match supplement 1 (elastic moduli cited as 2c but shown in S2D; XPS cited as 2b but shown in S2C; rotor poles cited as Fig. 12 but shown in S11; Methods' "Supplementary Fig. 4a/4bi/4C" and "Figs 6 and 7" point at S5/S7/S8–S9 content). I logged these as cross-references. The journal's own SI may be numbered differently and is not in the folder.
- **Two species in one unit.** Rat (NRVM) and human (Cor.4U) ventricles share most figures, so every cell-source field (species, cell_types, cell_line, medium, supplements, purification, dissociation, differentiation fields) differs between groups and sits in every group. Code will flag rat-vs-human pairs as confounds. That is correct, but it is noisy for Fig. 3c (16 groups).
- **Cell-free scaffold units** (S2A, S2C, S2D, F4b, part of F4c): I wrote every cell field as `not applicable`. Because these units exist, only `substrate` holds for the whole paper and ends up in `default_context`.
- **Iso dose levels without printed concentrations.** Fig. 3b/c plot doses at log[C] −10…−4, but the text prints only 10−10, 10−9, 10−8 and 10−4 M. I wrote the treatment qualifier as `log_concentration: "−7"` etc., anchored to the axis tick text "0 –10 –9 –8 –7 –6 –5 –4". For Fig. 3b I took the groups to be 0, −7 and −4, and the starred pair to be −4 vs 0. Both come from the plot, not from words.
- **Fig. 3c P values conflict.** The legend says asterisks are "compared with baseline (no Iso)", yet it prints NRVM pairs against 10−4 M. It also gives two P values for 10−9 vs 10−4 M (0.006 and 0.011): I recorded both, using `p_values` and a suspected error. The panel shows three brackets for four printed pairs. The omnibus P values (0.0325 / 0.524 for Hz; 0.183 for Cor.4U % increase) are recorded as omnibus items.
- **Stroke-work test not named.** Fig. 3b prints P = 0.04 / 0.038 with "*P < 0.05", but the Methods name one-way ANOVA + Tukey only for OOP and beat rate. I set the test to `not stated`, put "*P < 0.05" in `p` and the exact P in `p_values`. I also added `stated_direction: down`, because no WS values are printed.
- **Unlabelled ± values** (500 ± 31 kPa, 74 ± 15 kPa, OOP 0.84 ± 0.02, ~130 ± 15 bpm): written as one printed string with `spread: not stated`. The legend versions carry SEM. Text ET spread 15 against legend 9.5, and legend NRVM OOP 0.084 against text 0.84, are both suspected errors.
- **Factors relative to native hearts** (EF 50–250×; work ~10⁴/10⁵/10⁸×, abstract 10⁴–10⁸×): these relate rat and human ventricles together to native ventricles, so no single engineered group can be `between`. I attached them to no group and added native-tissue / other-study (ref. 24) groups to the unit. Superscript exponents are recorded as printed (10⁴); extraction drops them ("104").
- **Spelled-out numbers** ("three to five days", "seven out of eight", "four days") are recorded as printed words. Code may not parse them.
- **Qualitative image results** (SEM comparison, immunostaining, echo, HBR PV loops, extended culture, spiral-wave patterns) are recorded as items without values, because claims rest on them.
- **Comparisons stated without a test** (calcium-free PBS vs M199; cooling 37 °C → <30 °C): written as `compares` with stats `not stated` plus `stated_direction`. The spec's `compares` implies a printed test, but a groups-form item cannot say which side is the condition.
- **Directions of measurement as groups.** Elastic modulus longitudinal vs transverse, and HBR with vs without valves, differ in no context field. I recorded each as `other_conditions` on the group, so code will see no contrast.
- **F5 injury.** I wrote it as `treatment: biopsy punch` (diameter, holes as qualifiers) and also as `disease_model: structural arrhythmia` for injured groups, since the paper calls it a disease model. These two fields always change together (aliased). Pre-injured ventricles (day 11, rotors not pinned) are a fourth group. n is not printed as a number: one ventricle is reported.
- **Values left unwritten.** `preparation` for live PV/optical/echo measurements is `not stated`, because "intact tissue" is not the paper's wording. Optical-mapping bath is `not stated` (the ventricles are only "rinsed with Tyrode's buffer" before recording). Temperature during optical mapping is `not stated` ("temperature-controlled Petri dish").
- **Left out** (model or design values, logged here): the resonant-bending scaling estimate (0.67 Hz < fB < 2 Hz); scaffold dimensions and the ~500 μl design volume; catheter calibration agreement (~300–600 μl) and the small-amplitude calibration ΔP/ΔV (S5, S6); HBR imposed ΔP = 60 / 10 mmHg labels in Fig. 4b; S3A (adult rat LV vs NRVM cross-section, images only); S7D (same data as Fig. 3c).
- **NRVM dissociation** is recorded `by_reference` to ref. 64 ("isolated ... using published methods"). Other NRVM isolation details (purification, purity) are `not stated`.
- **PGP1 seeding density** is printed as 10⁵ cells cm⁻² and recorded with the superscript. No insulin day is recorded, because none is stated (it would have to be computed from the protocol).

## Figures and data reader

- **F3b (Fig. 3b, right column, WS/WS0 box plots): read**, vector (`figures/f3b_stroke_work.py`, journal_version.pdf p. 5). No released data or table holds these values. Only Iso 0 and Iso −4 groups are read (the items' groups); the −7 boxes are not.
- **Counted points vs printed n.** Rat panel: 3 points per group (printed N = 4 ventricles, legend and panel). Human panel: 4 points per group (printed N = 3 ventricles). The counts look swapped between the two species; not corrected. A hidden fourth rat point cannot be excluded at −4 (no overlap seen), but the −7 and −4 rat groups both show exactly 3 distinct markers.
- **Iso 0 points** are WS0/WS0 = 1 by construction and drawn as stacked identical objects (3 rat, 4 human); each object is counted as a point. These points carry no information beyond the normalisation.
- **Box medians disagree with the points.** Rat −4: points 0.29, 0.43, 0.67, drawn median 0.46 (point median 0.43). Human −4: points 0.14, 0.36, 0.60, 0.70, drawn median 0.45 (point median 0.48). The dotted means agree with the point means (0.462 vs 0.464; 0.450 vs 0.451), and whiskers match min and max. Stored as read.
- Calibration: four y ticks per panel, tick lines matched to labels; interval 0.5 pt plus calibration misfit.
- **F3c (Fig. 3c, four box-plot panels: beat rate Hz rat/human, beat rate % increase rat/human): read**, vector (`figures/f3c_beat_rate.py`, journal_version.pdf p. 5). No released data or table holds them. Points, red dashed means, medians, quartiles and min/max whiskers are read for every dose in each panel.
- **Counted points vs printed n.** 8 points in every rat group and 4 in every human group, in all four panels (printed N = 8 and N = 4). The % panels at baseline are 8 (rat) and 4 (human) stacked objects at 0, each counted once.
- **Read means vs printed values.** Rat baseline 2.17 Hz (printed ~130 bpm = 2.17 Hz); human baseline 1.52 Hz (printed ~85 bpm = 1.42 Hz, within the printed ±15). % increase at 10⁻⁴ M: rat 41.9, human 39.5 (printed ~40).
- **P from read points (my own check, not stored).** One-way ANOVA: human Hz 0.524 (printed 0.524), human % 0.183 (printed 0.183), rat Hz **0.326 (printed P = 0.0325)**. The rat Hz P looks like a decimal slip, but the stored record is not corrected. Tukey over the 8 rat % groups: 10⁻⁴ vs 0 = 0.0002 (printed P < 0.001); vs 10⁻¹⁰ = 0.0025 (0.003); vs 10⁻⁹ = 0.0077 (0.006 / 0.011); vs 10⁻⁸ = 0.0056 (0.008).
- **One plotted group, several links.** Labels are `<item without F3c_>__<group>`. Rat % at 10⁻⁴ M is returned once for each of the four pairwise items, with the same readings.
- **Rat % groups −7, −6, −5 are read but not stored.** No item includes them, because the record has no omnibus item for the rat % panel. The audit's Tukey `points to P` for the rat % pairs therefore builds its family from the "16 groups of the unit", which mixes rat and human and probably also Hz readings. It gives p = 0.0 under equal variances and marks the pairs inconsistent, although the readings agree with the printed P (see above). This is a record/check problem, not a reading one.
- The rat Hz ANOVA (F3c_hz_rat) got only n checks in the audit, with no omnibus check from points.

## Figures and data reader (F5)

- F5 (Fig. 5; Supplementary Fig. S11): the only listed group is `preinjured` (item F5_preinj). Neither figure plots the
  pre-injured ventricles: Fig. 5a/b and S11 A–C show isochrone heat maps and calcium-intensity traces of the one healthy
  ventricle, then injured with a single hole and a hole pair. The pre-injured ventricles (day 11, "two pre-injured")
  appear only in the Methods text, and the item is qualitative (rotor pinning prevented). Recorded as `no_points: F5`;
  no script, no readings. No released data file holds F5 values (the paper releases none).

## Vocabulary agent

- **Platform.** The scaffolds are pull-spun, not electrospun, so they don't fit `platform:electrospun_fibrous_scaffold`.
  I added a root term `platform:pull_spun_nanofibrous_scaffold` with two children, ventricle chamber and flat sheet.
  It is a root term, like the electrospun one, so seeded ventricles do not sit under `platform:engineered_3d` at
  level 1. 'ventricle scaffold' and 'nanofibrous sheets' are each used for both cell-free and seeded constructs; only
  cell_types tells them apart.
- **Record issue: platform of S2A group `dlv`.** The group is decellularized human left-ventricle tissue, but it
  inherits the unit platform 'nanofibrous scaffolds'. It should be its own platform (native or decellularized tissue);
  not fixed here.
- **Substrate 'PCL/gelatin nanofibres'.** Mapped to polycaprolactone with a new qualifier, `blended_with: gelatin`.
  No gelatin term fits pull-spun blend fibres (the existing ones are a gelatin hydrogel and electrospun gelatin), so I
  used a qualifier rather than a set.
- **Purification 'puromycin'.** Mapped to genetic_selection (agent puromycin). The paper does not name the resistance
  transgene, so this is a judgement.
- **Disease model 'structural arrhythmia'.** Mapped to MONDO:0007263 (cardiac rhythm disease) and reported as
  *no ontology term*: MONDO has no injury-induced re-entry model.
- **Treatment 'biopsy punch'.** Added an own term in the adopted field, `treatment:punch_injury`, with the qualifiers
  diameter and holes. ChEBI has no injury classes; this follows treatment:cryoinjury.
- **Chamber measures.** 'chamber pressure change' maps to lv_developed_pressure and 'chamber volume change' to
  stroke_volume, the same way 'ejection fraction' already matches. Those definitions say "in vivo", so platform has
  to keep engineered chambers apart.
- **'excitation rate'.** Mapped to calcium_transient_frequency, although the item covers both plane waves and pinned
  spirals.
- **'PV recording stability'.** Mapped to beating_presence (mode: stable spontaneous contraction). This is a weak
  fit, because the item is more a feasibility statement than a measure.
- **'stroke work'.** The same wording covers absolute values (TXT1) and WS/WS0 (F3b), so `expressed_as` is left to
  the values.
- **Flags:**
  - *several measures*: 'cell density' names cells/mm² and cells/mm³, two dimensions in one wording.
  - *several measures*: 'cell alignment and infiltration' names two readouts.
  - *alternatives*: donor_age '21-day-old or 3-month-old'. Code parses it as a quantity, so it is flagged explicitly.
  - *not a context*: 'two-day-old' (donor_age) and 'another two days' (wnt_inhibition_days) cannot be parsed as
    quantities. The reader should write them as 'two days'. No flag kind fits an unparseable quantity well; the spec
    could add one.
- **Split requests:**
  - 'B27' in cm_medium 'RPMI/1640+B27' belongs in supplements.
  - 'calcium-free' in measurement_medium 'calcium-free PBS' belongs in measurement_calcium_mM.

## Formula agent

- **Stroke work: false ×1000 flag (code units).** WS = ΔP × ΔV is the stated formula ("Thus ... stroke work was";
  ~50 μmHg × ~5 μl = 0.25 mmHg × μl exactly). Code's unit table (`numbers.UNITS`/`SI`) knows none of μmHg, mmHg, μl,
  mm3, nJ or "mmHg × μl", so it multiplies the printed numbers as printed (250) and flags "constant factor 1000 ...
  absolute values off" on `TXT1_WS.ws_nrvm` and `ws_hipsc`. That flag is a unit artefact, not a paper error; it needs
  pressure and volume units (and energy for nJ) in code. The same gap leaves the 0.25 mmHg × μl → 35 nJ (and 0.05 → 7)
  conversion unrecorded as a derivation: it is a unit change, no formula. By hand 0.25 mmHg × μl = 33 nJ, 0.05 = 6.7 nJ.
- **Stroke work as a product.** Proposed `pressure_volume_work` (derived: work_def + stress_def with V = A·d). Stroke
  work is strictly the PV-loop area; ΔP·ΔV is that area only for a rectangular loop. The paper calls its loops
  elliptical, for which the area is π/4·ΔP·ΔV (0.20 rather than 0.25 mmHg × μl). Recorded as a labelled alternative;
  whether the product or the ellipse is meant is a judgement I could not settle.
- **Ejection fraction denominator.** No end-diastolic volume is printed beside the EF values. I used the abstract's
  design "diastolic chamber volume of ~500 µl" as a constant input (5/500 = 1 %, 1/500 = 0.2 %, both consistent). The
  catheter "working volume range of ~300–600 μl" would give 0.8–1.7 % and 0.17–0.33 %.
- **Factors to native hearts.** EF factors 50/250 imply a healthy EF of ~50 % that is never printed; I paired factor 50
  with EF 1.0 % and 250 with 0.2 % (the paper prints two ranges, unpaired). Stroke-work factors (10⁴, 10⁵, 10⁸) divide
  values of ref. 24 by an engineered WS the paper does not name (0.05 or 0.25); recorded with that input `not_stated`.
- **Beat rate % increase pairing.** Readings in Fig. 3c are in drawing order; per-index % changes from the Hz panels
  reproduce the read % points to 0.5 %, so the points are paired by ventricle and `mean of per-sample` is valid
  (rat 41.7 %, human 39.6 %, against ~40 %). Of means would give 38.8 % and 35.0 %.
- **OOP.** Stated only by name and citation (refs 35, 54): `no_formula`. The paper says OOP "ranges from zero ... to
  one", but `fraction_bounds` is for fractions of a whole, so I applied no bound to OOP (the legend's 0.084 would pass
  it anyway). The library has no order-parameter bound.
- **Not written:** F3c_base (~130/~85 bpm) is a mean of the Hz panel converted to bpm, not a formula; the library has no
  identity/unit entry to link the F3c_base value to the Hz readings (reader already notes human 1.52 Hz vs 85 bpm =
  1.42 Hz). F5 rotor rate and spatial period: no inputs printed. S2C gelatin/solvent and F3b WS/WS0 are recorded with
  all inputs `not_stated` (values plotted only; WS0 normalisation per ventricle).
