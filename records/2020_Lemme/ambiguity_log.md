## Record reader

- **A context value that spans two sentences.** `differentiation_factors` is BMP-4, activin A and bFGF
  (mesodermal induction) plus XAV939 (Wnt inhibition), stated in two consecutive sentences of the
  supplementary methods. No quote of 30 words or fewer holds all four, and a field takes one value, so the
  value carries its own inline `anchor` (the mesoderm sentence) and a `note` naming the XAV939 sentence.
  The spec wants one `context_anchors` entry per stated value whose quote holds every word; here that is
  impossible without dropping a stated molecule. Flagged because it sidesteps the holds check.
- **Optical pacing in the `pacing` field.** `pacing` is scoped to *electrical* stimulation during the
  measurement or as a training regime. Every pacing in this paper is optical (blue light through ChR2), and
  the chronic 3-week interval pacing is a training regime, not a maturation strategy the paper names. I put
  all of it in `pacing` (values "optical interval pacing", "optical pacing", "continuous optical tachypacing",
  "illumination with blue light") and left `maturation_strategy` *not stated*. The field may need its scope
  widened, or a separate field for optical pacing.
- **Two pacings at once.** In the AP units the paced group is under the chronic optical regime *and* 2 Hz
  field stimulation during the recording. `pacing` is a set field, so I wrote
  "optical interval pacing + field stimulation" against "field stimulation", with rates as qualifiers. The
  schema has no way to separate a culture-long regime from the stimulation during the measurement.
- **Groups split by an outcome, not a condition (F6C).** Figure 6C compares EHTs in which tachycardia could
  be induced with those in which it could not. That is not a stated context field, so both groups carry it
  as `other_conditions` and their contexts are identical; code reports "no field differs". That is the right
  answer, but the record has no way to say "grouped by outcome" other than a unit `note`.
- **Levels of a number that code reads as one (S4b).** Supplementary Figure S4b compares cycle-length
  variability in the first 50 beats of tachycardia with later beats. Both `time_point` values contain the
  number 50, so code reads the two groups as identical. I kept the two groups and the stated direction.
- **Which temperature for the AP recordings.** The supplementary methods give 36.5±0.5 °C for the Tyrode's
  superfusion, the Figure 4 legend says APs were recorded at 37 °C. I wrote 36.5 ± 0.5 °C with a
  `suspected_error` on the context value rather than choosing silently.
- **Asterisks I cannot read.** Figures 6B and S6/S7 carry significance marks whose number of asterisks is
  only in the image, and the legends give a threshold sentence but no per-panel P. I wrote `p: not stated`
  rather than "significant, threshold not stated", because I cannot tell from the text whether a mark is on
  a given panel. Figure S4b's legend says "decreases significantly" with no P, so there I used the Methods'
  paper-wide threshold, "P < 0.05 (Methods)".
- **`number_of_lines`.** The supplement names one line (UKEi1) but never writes a count, and a context
  anchor must hold the value's words. Rather than compute "1" I wrote *not stated*.
- **`disease_model`.** The line is a healthy control line and the arrhythmia phenotype is produced by the
  pacing intervention, not by a genotype. I wrote `none` for the whole paper; one could argue the optically
  paced group models ventricular tachycardia.
- **`preparation` with no printed word for it.** The paper never says "intact tissue"; I used the paper's own
  word, "EHT", for the contractility and AP units, so the value stays anchorable. The vocabulary agent will
  have to map "EHT" to intact tissue, which collides with `platform` "engineered heart tissue".
- **Protocol details stated only by citation.** Coating, Wnt days, insulin day, confluency, purification and
  the day of EHT formation are not given; the methods say the differentiation and EHT generation were "as
  described before" (Breckwoldt 2017). I marked all of them `by_reference` to that paper rather than
  *not stated*.
- **F5C time course.** The text reads "After induction, the tachycardia accelerated with CL decreasing from
  249 ± 3 ms to 230 ± 4 ms" and later "within 1.5 min from tachycardia induction". Both values are inside
  the episode, so I made two time-point groups (after induction, 1.5 min after induction) plus the baseline
  group the legend names, for which no number is printed.
- **Superscripted ions break quotes.** Both extractors render "Ca2+" as "Ca2þ", so three quotes (the heading
  of Results 3.5, the CaMKII/ICaL/NCX sentence in Discussion 4.2) are cut before the ion, with a `note`
  giving the full printed wording.
- **Model and simulation outputs:** none in this paper. Figure 1 (platform schematic) and Figure 3 (protocol
  schematic) are not units: they show no measurement.

## Figures and data reader

- **S4a (Supplementary Figure S4a, supplement p. 3, raster image ~216 dpi).** Not read. The panel plots individual Poincaré points (CL n vs CL n+1; legend: "For each EHT, CL of 10 APs obtained from two impalements"), but each EHT's 10 markers sit on nearly the same cycle length and overlap into clusters, so markers do not each stand alone; under the raster rule (02-audit, Reading figures) the panel is not readable, and it draws no mean or error bar. Recorded as `no_points: S4a` in `figures.yaml` with that reason, since `no_points` is the only way to stop the unit being listed again; strictly it holds overlapping points, not no points.
- The number of EHTs per group is not printed for S4a; counted clusters could not substitute for it.
- No released data files: the paper's folder holds only the two PDFs, so there is no `data.yaml`.

## Vocabulary agent

- **Rhythm has no field.** The record reader put the paper's central condition — baseline rhythm vs an
  induced tachycardia, and which phase of the episode — in `time_point`, which is a quantity field and so
  holds no words. Seven values ("tachycardia episode", "basal rate", "spontaneous activity", "tachycardia",
  "during a stable tachycardia", "after tachycardia induction", "the end of tachycardia") are therefore
  flagged and sent back with a split request to a new field `rhythm` (kind terms). The spec gives no flag
  kind for "a context, but in a field whose kind cannot hold it"; I used *not a context*, which overstates
  the problem, because the gate requires terms or a flag and a quantity field takes no terms. Without the
  new field the paper's main contrasts (tachycardia vs baseline, F5B/F5C/S4) have nowhere to live.
- **UKEi1 is not in Cellosaurus by that name.** Cellosaurus holds UKEi001-A/B/C, UKEi002-*, UKEi003-* and
  UKEi070-* clones; the paper writes only "UKEi1", so no accession can be chosen. Added as the own term
  `cell_line:ukei1` (adopt_own) with that lookup note, rather than guessing a clone.
- **JTV-519** is in ChEBI only under its systematic name (CHEBI:43679,
  4-[3-(4-benzylpiperidin-1-yl)propanoyl]-7-methoxy-2,3,4,5-tetrahydro-1,4-benzothiazepine); adopted with
  "JTV-519" as a LivingLit synonym. Searches for "JTV-519" and "K201" returned nothing.
- **APD90 mapped as rate-corrected.** The methods say all APD parameters were Bazett-corrected, so every
  "APD90" in this paper maps to `measure:rate_corrected_apd` with level APD90, not to the uncorrected
  parent. If that blanket sentence does not in fact cover the tachycardia panels (F5C), the mapping is
  wrong for them.
- **"illumination with blue light" is in `pacing`.** 500 ms of continuous light applied to stop a
  tachycardia is not pacing in the usual sense; it is mapped to `pacing:optical_pacing` with a protocol
  qualifier because the field holds the optical stimulus and nothing else fits.
- **"repolarization fraction"** (APD90−APD50)/APD90 is close to the existing
  `measure:ap_repolarisation_phase_ratio` (a ratio of two duration differences) but is a different formula,
  so it became its own term under *action potential*.
- **"fraction of EHTs that formed functional contracting tissues"** was mapped to
  `measure:beating_construct_fraction` rather than `measure:tissue_formation` (which is categorical): the
  paper's criterion for formation is that the tissue contracts.
- **"mRNA levels of genes involved in hypertrophy"** names no gene, so it is flagged *several measures*;
  the genes are only in Supplementary Figure S6.
- **Thrombin.** "fibrinogen + thrombin" is mapped to the fibrin hydrogel alone, with a note: thrombin is
  what polymerises the gel, not a second substrate.

## Formula agent

- **Printed inequality as an output.** TXT3_formation prints ">90" % beside 32/33. Code judged the rebuilt
  97.0 % against 90 as a point value and flagged it *inconsistent*, though 97 % satisfies ">90". The output
  was left unset (the derivation is kept, with a note). Observation for code: a printed `>`/`<` value
  should be judged as an inequality.
- **Tachycardia rate (F5B).** "CL of 215 ± 8 ms (4.5 Hz)": 1/0.215 s = 4.65 Hz, which code flags. A mean of
  per-sample rates would be larger than 4.65 Hz, not smaller, so neither aggregation gives 4.5 Hz. The
  basal 1/0.702 s = 1.42 Hz agrees with the printed 1.4 Hz. Possible paper error (observation, not a verdict).
- **F5A 64 % of 11/17.** 11/17 = 64.7 % rounds to 65 %, not 64 % (truncated). Code calls it consistent
  because it widens the counts' printed intervals. Worth a look: counts are exact.
- **Figure 7 counts are only in the table image.** The flecainide (1/2 + 8/11 = 9/13 = 69 %) and JTV-519
  (0/2 + 6/11 = 6/13 = 46 %) efficacies pool unpaced and optically paced EHTs, but the counts are not
  extractable text and the record has no reading of the table, so these inputs are `not_stated` with a
  note. The record reader could record the table's counts as values; the efficacies would then be checkable.
- **Bazett RR.** Neither says whether RR was the 2 Hz stimulus interval (0.5 s) or each EHT's measured
  interval. I used 0.5 s, with the measured interval as an alternative. It also does not say whether the
  tachycardia APD90 values (F5C) were corrected; "all parameters related to APD" was taken to cover them,
  with RR = the panel's cycle length. ERP was not treated as "related to APD".
- **Capacitance and current density** are written with `ratio_def` (C = I/(dV/dt), J = I/C) rather than
  a new capacitor entry, to keep the given list short. I_Ca is printed positive although it is defined as
  the difference between the peak inward current and the end-of-step current, which is negative by convention.
- **% of control, 41 % higher, 49 % lower, APD +32 % / −20 %.** The per-sample inputs are not stated and
  aggregation is unknown, so all are *cannot check*. How the three housekeeping genes were combined is not
  stated. For the drug APD changes, the reference (pre-drug APD90) is assumed.
- **Force** (F2D, F4B) is stated only by citation (Mannhardt et al. 2016): `no_formula`, which goes on the
  completeness list.
