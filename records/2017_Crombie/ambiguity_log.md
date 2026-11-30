## Record reader

- **Significance marks are only in the figure.** Fig. 2 and Fig. 3 print thresholds in their legends
  ("** p<0.01 , **** p< 0.0001"; "* p<0.05, **, p<0.01, ***, P<0.001") but the asterisks and brackets that say
  *which* pair is significant exist only inside the panels. I anchored each pairwise item to the legend sentence that
  gives the test and thresholds, wrote the matching threshold in `stats.p`, and said in the item's `note` which mark
  the panel prints over (or between) which bars. The alternative — `significant, threshold not stated` — would have
  thrown away the legend's own thresholds.
- **Pairs with no mark are mostly not recorded.** Where a panel shows a bar with no asterisk (e.g. FA8 and FA9 at
  basal RMSSD, FA6+nif), the paper prints no result, so I wrote no item. Two exceptions: Fig. 3a FA6 and FA9, because
  the text states they beat more slowly than control (recorded with `stated_direction: down`, `p: not stated`), and
  Fig. 3h FA8, because the surrounding claims assert a reduced amplitude for all lines and the missing mark is what
  opposes them.
- **"30-40 beat per minute" against panel A.** The text gives a range for all FRDA lines; the FA8 bar in panel A sits
  visibly below 30. I did not write a suspected error, because judging it needs reading the bar by eye.
- **Fig. 2d is a test between two measures, not between groups.** MYL2 against MYL7 in the same samples is a paired
  t-test. I wrote one measurement item (`measure: MYL2 expression relative to MYL7`) over the four lines carrying the
  printed paired t-test, rather than inventing a contrast between MYL2 and MYL7 "groups".
- **Patients and fibroblasts as benchmark groups.** The clinical data (ejection fraction, FARS) and the "Patient,
  predicted" and "Fibroblasts" rows of Table 1 are not engineered material, so I made those groups `native tissue`
  (they inherit nothing). The schema has no kind for "a donor" or "a primary cell", and `native tissue` is the only
  one that stops the hiPSC culture context leaking onto them.
- **Table 1 cells with a single number.** FA8 CL1, FA9 CL1 and FA9 CL3 print one repeat number where every other cell
  prints GAA1/GAA2. Recorded as a suspected error on the GAA2 item, not corrected; no GAA2 value written for them.
- **The control line of the calcium measurements is not stated.** H9 is the control for Fig. 2 and the MEA panels add
  iPSC(Foreskin)-2; for Fig. 3e–h the paper says only "Control", so that group's `cell_line` is *not stated*.
- **`transgene: none` paper-wide, with a note.** The iPSC lines were made with non-integrating episomal vectors
  (OCT4, SOX2, KLF4, L-MYC, LIN28, shRNA p53, eGFP). Nothing is introduced into the cardiomyocytes, so I wrote *none*
  and put the reprogramming vectors in the value's note rather than treating reprogramming factors as a transgene.
- **`preparation` for lysate-like steps.** RNA extraction (qPCR), the dipstick assay and genomic DNA are written
  *not stated*, because the paper never words the preparation; only "fixed" and "dissociated cardiomyocytes" are
  stated. `purity` and `purity_method` are *not stated*: cardiac markers were used to confirm the phenotype, not to
  quantify purity.
- **`temperature: 37 °C`** is printed as "370C" in the MEA methods (a degree sign lost in the font); I wrote the
  value as it is meant and anchored it to that sentence.
- **Clone-level groups only where the paper separates them.** Table 1 and Fig. 1 name clones (CL1–3), so T1 has 15
  groups; everywhere else the paper plots lines (and a pooled FRDA bar), so groups are line-level even though the
  legends say the bars combine three clones.
- **Methods list a measure with no data.** The time constant of decay of the Ca2+ transient (tau) is listed among
  the measured parameters but no value, panel or statement reports it; nothing recorded.
- **Qualitative panels recorded as items without values** (Fig. 1, Fig. 2e–g, Suppl. Figs 1–5): claims rest on them,
  so leaving them out would have made those claims rest on nothing, but they carry no numbers, n or test.
- **Two "data not shown" claims** (normal karyotype; TEA not modifying isoprenaline's effect) rest on no item and are
  judged *does not follow* on presence.
- The paper's own DOI is not printed in the PDF, so `source.doi` is null.

## Vocabulary agent

- **FA6/FA8/FA9 are not in Cellosaurus.** The pinned release's "FA6" (CVCL_4034) is a pancreatic adenocarcinoma line and
  "FA9" (CVCL_2896, FA9JTO) a Fanconi anaemia line; adopting them on the label would have been wrong. Own terms
  `cell_line:frda_fa6/8/9` (clone as qualifier) and `cell_line:frda_fa6/8/9_fibroblasts` were added instead.
- **Patient fibroblasts in `cell_line`.** The field's scope is "the hiPSC line(s) the cells came from"; I gave each
  patient's fibroblast culture its own term (as Cellosaurus does for parental fibroblasts) rather than the iPSC line's.
  The same applies to WS1 (a fibroblast feeder line, adopted as CVCL_2766).
- **Flag, alternatives:** `replating_coating` "laminin or Matrigel" (units F2B, F3EH, S5). The paper never says which
  assay used which coating; only the MEA plates are named laminin-coated.
- **`cm_medium` "cardiac differentiation medium"** mapped to IMDM from the Methods recipe, with no synonym, because other
  papers use the phrase for RPMI/B27 media. The MEA bath ("…without albumin and ascorbic acid") is *culture medium as
  bath* with the medium as a qualifier.
- **L-ascorbic acid sesquimagnesium salt** is absent from ChEBI: own supplement term with xref to L-ascorbate
  (CHEBI:38290). "albumin" was mapped to human albumin (CHEBI:749447) because the recipe says "human albumin".
- **RMSSD** mapped to *beat-to-beat change in beat interval* (statistic RMSSD, a time) rather than *beat-to-beat
  variability of a measure* (dimensionless), because RMSSD is printed in ms.
- **"MYL2/MLC2v and MYL7/MLC2a immunostaining"** names two proteins; I read it as one atrial/ventricular panel (new term
  under protein staining) rather than flagging *several measures*. A reviewer could reasonably flag it instead.
- **New measures** with loose keys: clinical rating scale score (FARS), clinical cardiac phenotype by imaging
  (echocardiography), repeat expansion length (GAA1/GAA2), atrial and ventricular isoform marker staining.
- **Possible reader issues (record not changed):** the F3EH control group's cell line is *not stated* (the paper doesn't
  say), while F3ab pools H9 and iPSC(Foreskin)-2. "Data were expressed as percentage change from baseline" (MEA Methods)
  may apply to cFPD and RMSSD values; the mappings leave `expressed_as` to the values.

## Formula agent

- **Nothing can be rebuilt.** No figure was read (`figures: {}`, every panel bars only) and no data are released, so
  every derivation's inputs are *not stated* and code says *cannot check*; the derivations record the methods only.
- **ΔΔCT calibrator disagrees between Methods and legend.** Methods: "the control group was used as the calibrator";
  Fig. 2 legend: "relative to undifferentiated cells (A, B, D)". For Fig. 2b (cardiomyocytes) these are different
  calibrators; both written as labelled alternatives. The reference gene is "GAPDH or ACTB" (Methods) but "ACTB"
  (legend): also alternatives. Efficiency assumptions of the ΔΔCT model are not stated.
- **Fig. 2d paired t-test.** Written as a difference of the MYL2 and MYL7 relative expressions (the paired t works on
  differences), with the ratio as an alternative; the paper does not say which, or whether the test ran on ΔCT.
- **Ca2+ transient amplitude** read as the named operation systolic − diastolic Ca2+ (`difference_from_reference`),
  chained to F3G/F3F items. The paper never says how Ca2+ was expressed (Fura-2 340/380 ratio, or calibrated
  concentration); no derivation written for that unstated ratio step.
- **"Data were expressed as percentage change from baseline with baseline set to 100%"** (MEA Methods) sits right
  after the Bazett sentence; whether it applies to the basal cFPD of Fig. 3B is unclear. Written as an alternative on
  the Bazett derivation, not as a step. RMSSD is plotted in ms, so it was not applied there. RR unit for Bazett not stated.
- **Beating rate** has no stated formula (MC Rack output): one `no_formula` derivation on F3a_rate_range with
  60/RR and beat count/time as labelled alternatives.
- **Bounds:** the patients' ejection fractions (55, 60, 50 %) checked against `fraction_bounds`.
