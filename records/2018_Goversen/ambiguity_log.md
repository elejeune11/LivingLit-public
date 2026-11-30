## Record reader

- **Levels of a number that exist only inside figure images.** Fig. 4 (800–2000 pS/pF), Fig. 5 (200–700 pS/pF), Fig. 2E
  (10 nM – 10 µM nifedipine) and Supplementary Figure 3 (GK1 150–700 pS/pF) show their levels only as panel keys and axis
  ticks; none of that text is extractable, so a context anchor for "800 pS/pF" or "10 nM" cannot be written. The spec says a
  level of a number is its own group, but context anchors are required from field set 3. I chose the anchorable side: each of
  these units has two groups (constant current vs simulated IK1; control vs nifedipine), with a note saying which levels the
  image shows. Consequence: the paper's statements about direction *along* the conductance (APD90 falls, upstroke velocity
  falls as GK1 rises) have no pair of groups to attach to, and are recorded as notes plus claims judged *cannot judge* on
  direction. If the figures-and-data reader reads the points, they carry the level in `x`.
- **Where dynamic clamp belongs among the fields.** Adding a simulated IK1 conductance is not a drug (`treatment`), not an
  introduced construct (`transgene`) and not a stimulation protocol (`pacing`). I put it in `maturation_strategy` ("simulated
  IK1 conductance"), because the paper's own framing is that it improves electrophysiological maturity. It is applied during
  the measurement, not during culture, which does not match the field's scope well; a vocabulary flag may be the better
  outcome.
- **Fig. 3 control vs BaCl2 are the same cells.** The reported quantity is the Ba2+-sensitive difference current, so control
  and 10 µM BaCl2 are not two groups here; the two groups are the cell populations that do and do not show a Ba2+-sensitive
  current, and the BaCl2 treatment sits in the unit's context with a note. The grouping "cells that express IK1" is not a
  context field, so it is written as each group's `other_conditions`.
- **"Cultured according to the suppliers' instructions."** Every culture field (medium, coating, differentiation factors,
  purity, day of measurement) is therefore *not stated*. This is a stated condition that no field holds, but there is no
  record-level place for it (`other_conditions` sit on units and groups), so it is logged here rather than repeated on each
  unit. It is not a `by_reference` value: the paper cites a supplier, not a paper, so this record holds no by-reference values
  at all.
- **Cell line per unit.** Two commercial products are used (Cellartis, Cor.4U). Figs. 2, 4, 5 and Tables 1–2 name one of them;
  Figs. 6, 7, Supplementary Figure 3 and the resting-potential text name neither, so `cell_line` is *not stated* in those
  units rather than inherited.
- **Compound sentences split into claims.** "Injecting IK1 resulted in a stable resting membrane potential, fast upstroke
  velocities, and prolonged action potential duration with a clear plateau phase" is one sentence with three assertions; I
  split it in two (membrane potential + upstroke, and action potential duration), because quoting a single clause such as
  "fast upstroke velocities" would be too short to be identifiable.
- **Direction asserted but nothing printed.** Figs. 4, 5 and 2F print no numbers at all; their items carry `stated_direction`
  and no values. The claims leaning on them are judged *cannot judge* on support, which may read harshly: the evidence exists
  as plotted points, it is just not printed.
- **Example traces as items.** Fig. 4 and Fig. 6 show single example cells. I recorded the printed numbers of Fig. 4
  (−94 mV, −180 pA) and the count of parallel channels of Fig. 6 as items, because they are printed measurements, but neither
  is an average and neither has an n.
- **"Significantly" without a test for the F7 nifedipine pair.** The legend marks only BayK-8644 with an asterisk
  ("*p < 0.05"); the text calls the BayK change "significantly prolonged" and calls nifedipine only "a shortening". The
  nifedipine item therefore carries `p: not stated` with the Methods test named, rather than borrowing the asterisk.
- **Whether a count is a measurement.** "3 cells recorded in parallel", "20 out of 28 wells (71%)" and "7 out of 12 cells" are
  throughput and yield rather than measurements of the cells; I recorded them as items, since they are printed results the
  claims about throughput rest on.
- **Supplementary figures as files.** Image1.TIF and Image2.TIF (implementation diagram, flowchart) and DataSheet1.ZIP (the
  CellML IK1 model) hold no measured values and are in `source.not_used`. Image3.TIF (Supplementary Figure 3) is in
  `source.files`, but no anchor can point into a TIF (only .pdf/.docx/.txt are extracted), so unit S3 is anchored to the
  main-text sentence that reports it.

## Figures and data reader

- **F2ef (Fig. 2e,f): no points.** Fig. 2F (raster, page 4) plots the mean normalized block of an average of 5 cells at five
  nifedipine levels (0, 10 nM, 100 nM, 1 µM, 10 µM) with error bars and a fitted Hill curve; Fig. 2E shows example raw traces.
  No individual cell is plotted, so no script was written and the unit is in `figures.yaml: no_points`. No table or released
  data holds these values (DataSheet1.ZIP is the CellML model; the TIFs are diagrams and Supplementary Fig. 3).
- The record's `ctrl`/`nif` groups merge four nifedipine levels into one group; the per-level means in Fig. 2F are therefore
  not attachable to separate groups even if read.
- **F3 (Fig. 3a–d): no points.** Fig. 3B and 3D (raster, page 5) plot the mean Ba2+-sensitive current density (pA/pF) at
  each voltage step (−120 to +30 mV, 10 mV apart) with error bars: an average of 7 cells with IK1 (B, with a smooth line
  through the means) and of 3 cells without (D). Fig. 3A and 3C are example raw traces. No individual cell is plotted, so no
  script was written and the unit is in `figures.yaml: no_points`. No table or released data holds these values. The legend
  does not say whether the error bars are SD or SEM. Fig. 3 shows 7 + 3 = 10 cells, while the text reports 7 out of 12 cells
  with IK1. The figure does not account for the other 2 cells (F3_count).
- **F5 (Fig. 5a,b): no points.** Fig. 5A (APD90, ms) and 5B (upstroke velocity, V/s) (raster, page 6) plot one mean per
  condition with error bars, for 4 cells: a red constant-current marker and a black line through the means at six simulated
  IK1 conductances (200–700 pS/pF). No individual cell is plotted, so no script was written and the unit is in
  `figures.yaml: no_points`. No table or released data holds these values. The legend does not say whether the error bars
  are SD or SEM. The constant-current APD90 marker in 5A shows no visible error bar (it may be hidden under the marker). The
  record's `ik1` group merges six conductance levels, so per-level means could not be attached to separate groups even if
  they were read.
- **F7 (Fig. 7a,b): no points.** Fig. 7B (raster, page 8) plots one bar per condition (control, 1 µM BayK 8644, 30 µM
  nifedipine) of mean normalized APD90 (%) with error bars, for 6 cells; Fig. 7A shows example AP traces from one cell. No
  individual cell is plotted, so no script was written and the unit is in `figures.yaml: no_points`. No table or released
  data holds these values (the supplementary files are model code and supplementary figure images). The legend does not
  say whether the error bars are SD or SEM. By eye the nifedipine bar sits near 82%, while the printed absolute means give
  81/118 ≈ 69%; a mean of per-cell ratios need not equal the ratio of means, and nothing was read or checked by code.

## Vocabulary agent

- **platform 'culture flask'**: matched to *2D culture* by a new synonym. It is the flask the cells grew in before
  dissociation; every recording is of single suspended cells on a planar patch clamp chip (Patchliner, NPC-16). The
  reader may have meant the culture platform; the measurement platform is not recorded. Not fixed here.
- **maturation_strategy 'simulated IK1 conductance'**: a new root term, *simulated IK1 added by dynamic clamp*. A computed
  current injected during the recording is not a culture intervention. I put it here because the paper frames it as
  improving electrophysiological maturity and the groups differ in it. No existing parent fits. A person may prefer a
  separate field for acute electrophysiological manipulations.
- **cell_line 'Cellartis Cardiomyocytes'**: Cellosaurus has the ChiPSC lines ("Cellartis Human iPS Cell Line N"), but the
  paper names none of them, so this is `adopt_own` (cell_line:cellartis_cardiomyocytes).
- **pacing 'current stimulus'**: mapped to *current clamp stimulation* without a synonym, because "current stimulus" on its own
  could name a field or point stimulus in another paper.
- **measure 'capture rate'**: mapped to *share of recording attempts yielding a signal* (signal: cell captured with seal
  > 150 MΩ), without a synonym, because "capture rate" also names pacing capture (maximum capture rate).
- **'cells recorded in parallel'** (3 cells, Fig. 6): mapped to *cells meeting a stated criterion*. It shows throughput more
  than it measures a property of the cells.
- **New measures**: *seal resistance* and *series resistance* are recording-quality parameters, so their keys are loose
  (no treatment, genotype or disease_model). *Simulated ionic conductance injected by dynamic clamp* (under maximal
  conductance) is set by the experimenter, not measured.
- **Threshold qualifier**: added `threshold` (current) to *fraction of cells expressing an ionic current* for "larger than
  50 pA". The existing standing key does not require `measure.threshold`, so shares with different detection thresholds
  can still be compared; revisit at the checkpoint.
- **Possible record issues**: in F3B and F3D ('Ba2+-sensitive current density'), the groups are defined by whether cells
  had the current, so the group split depends on the outcome. 'APD90' names both absolute (ms) and normalised (%, Fig. 7B)
  items, so `expressed_as` is left to the values.
- No flags and no split requests.

## Formula agent

- Only the count percentages are closed-form derivations (Table 1: 28/48, 20/28, 19/28; Results: 20/28 wells). All map to `ratio_def` and get a `fraction_bounds` check. Code finds all five consistent.
- Counts are exact, but as printed inputs they carry a ±0.5 last-digit interval (28 → [27.5, 28.5]). This only widens the check, and the brief says not to change it. Code also notes the units "cells", "sites" and "wells" as not known; they were used as printed.
- `capture_rate_text`: the Results sentence calls 58% a share of "captured cells". This derivation uses the table's denominator (48 chip sites), so it checks the number, not the wording. The record already flags the wording as a suspected error.
- `T1_ina.fraction_text` ("∼70%") gets a bound only. The text gives it for Na+ and Ca2+ currents together, so no single count pair produces it.
- Not written as derivations, because they are fitted parameters and not closed-form: Vhalf from Boltzmann fits (F2B, F2D) and the nifedipine IC50 from a Hill fit (F2F). No points or readings exist to refit them (figures.yaml lists no points), so a derivation would have no inputs. The library already has `boltzmann_activation` and `four_parameter_logistic_inhibition` if readings are added later.
- F7B APD90 normalised to each cell's own control (%) and the F3 Ba2+-sensitive current density (pA/pF, current/capacitance) are derived quantities. They have no printed or read values, so there is no output to rebuild and nothing was written. The GK1 values in pS/pF are set by the experimenter, not derived.
