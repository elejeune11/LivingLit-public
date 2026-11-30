# 2019_Park — ambiguity log

## Record reader

- **Almost no numbers are printed.** Every result of this paper lives inside figure images (violin plots, bar
  charts with sample numbers written on the bars, volcano plots, fitted curves with 95% CI bands). The only
  printed numbers I found are the n lines in figure legends, "n=3" for the two western blots, and "8"/"eight"
  recordings in Supplemental Table 1. Items therefore carry stated directions and tests, and almost no values.
  I recorded the *text's* statements as the items; which bar carries which asterisk cannot be read from text.
- **Significance per pair is unreadable.** Legends define thresholds ("*, P<0.05; **, P<0.01") but the marks sit
  in the image, so for nearly every item I wrote `p: not stated` rather than guessing "significant, threshold not
  stated" (no mark is visible to me in text). The exception is Fig. 3G/6I, where the text states the criteria
  ("nominal P<0.05, and FDR<0.2"); those items carry `p: nominal P<0.05`.
- **Which pairs the figures print.** For Fig. 1C/1D, 5B, 6B/6D I wrote one item per pair the *sentences* name
  (each CPVT line against WT, with and without ISO; each inhibitor against its own ISO control). The figures may
  print more pairs; I did not invent them.
- **Fig. 3C has 16 groups** (4 lines × hi/lo pacing × ±ISO) but the text names only two comparisons: each CPVT
  line against WT at high pacing with ISO, and "high pacing rate and ISO most potently evoked reentry". I wrote
  those six items; the second kind differs in two fields (pacing and ISO) and code will label it a confound,
  which is what the paper did.
- **Pooled groups.** "CPVT1" (union of CPVT1p and CPVT1e) and "All" are groups the paper itself shows; I kept
  them as printed groups rather than splitting them, and never summed the per-line n.
- **Levels of frequency as groups.** Fig. 3H/I, 6J/K plot a curve over pacing frequency; I made 1, 2 and 3 Hz
  groups and wrote the trend as a 3 Hz vs 1 Hz pair with the text's stated direction. Fig. 5D/E and Suppl. Fig.
  13B/C are the same kind of plot, but there the text compares ±AIP / ±dantrolene, not frequencies, so I kept
  pacing at the unit level ("1-3 Hz", "≥ 2 Hz").
- **NRVM and Cor.4U are groups of this study, not benchmarks.** Neonatal rat ventricular myocytes and commercial
  Cor.4U cardiomyocytes were made into opto-MTFs here, so I kept them `kind: engineered` with their own
  context (species rat, M199, pre-plating, 2 day old donor …) rather than calling them native tissue to avoid
  inheritance. Because they differ from the hiPSC lines inside Suppl. Fig. 9, ~14 culture fields could not sit in
  `default_context` and are repeated in every unit.
- **insulin_day: "not applicable".** B27 *without* insulin is used in the differentiation, culture, selection and
  chip media; insulin is never added. I did not compute a day from the protocol durations.
- **cm_day_at_formation: "not stated".** The paper states "after 15 days of differentiation and 3-5 days of
  lactate selection"; the day of seeding onto the chip would have to be computed, so I left it not stated.
- **mechanical_load: "not stated".** The tissue sits on a gelatin film whose cantilevers are peeled before
  measurement; the paper never names a load during culture. The film's Young's modulus (56 kPa) and thickness
  (188 µm) are qualifiers of `substrate`.
- **Groups whose lines the text does not name.** Suppl. Fig. 12 (dantrolene, cell clusters) and Suppl. Fig. 18B/C
  (AIP, single cells) quantify groups whose lines appear only in the image. I wrote the groups the legend's words
  support ("control iPSC-CMs", "CPVT iPSC-CMs ± ISO ± dantrolene"; "ISO", "ISO + AIP") with `cell_line: not
  stated`. Suppl. Fig. 5I/J quantifies Ca2+ sparks and after-depolarizations in single cells, but no sentence
  names its groups at all, so I recorded no unit for it — the clearest thing I had to leave out.
- **AIP concentration differs between sections** (0.025 µM for cell clusters, 2 µM for tissues, 250 nM in Suppl.
  Fig. 18A, 300 nM in 18B/C). I wrote each as printed in its own unit rather than flagging a conflict; they are
  different experiments.
- **ISO dose.** 1 µM for cell-cluster work (Methods), 10 µM for tissues (text "0-10 µM ISO"; video legends "10 µM
  ISO"). Supplemental Table 1 prints "ISO (10 µM)" per row.
- **Supplemental Table 1's treatment varies by row** (some rows ISO, some not) and pacing is 0.7-3 Hz. I kept one
  unit with three tissue-type groups, `treatment: not stated`, and put the two mechanism classes in
  `other_conditions`; recording each row as its own group seemed to invent structure the table does not have.
- **Claim judgements.** "support" is `cannot judge` for most claims because no test can be checked from printed
  numbers. I judged "strength" `overstated` where a causal or necessity word ("creating", "create ... by",
  "required", "critical role") goes beyond an association measured in the same tissues, and "scope" `overstated`
  where a conclusion about "CPVT-causing RYR2 mutations" rests on the S2814A edit in one line (CPVT1e).
- **Suspected errors / cross-references.** Three places where text points at a panel or video showing something
  else: Suppl. Fig. 13 (text says CPVT1e, figure shows CPVT1 = union), Suppl. Fig. 15 legend (cites "Fig. 6H";
  the volcano plot is 6I), Suppl. Video 14 legend (calls Video 11 a CPVT1p recording; Video 11 is CPVT1e). The
  CPVT2e row of Suppl. Table 1 points at Suppl. Video 13, which is described as a CPVT1p recording — recorded as
  a `suspected_error` on that item.
- **Not recorded:** 60-comparison panels (Suppl. Fig. 15) as its own unit, since its marks are in the image and
  the same comparisons are already items under Fig. 3G and 6I; the videos (not in the folder, listed in
  `source.missing`); the fitted quadratic curves, which are model output, not measurements.

## Figures and data reader

- **S19 (Suppl. Fig. 19D, supplement p. 34, one raster image):** no script. Item `s19_nd` involves `s2814a` and
  `s2814a_iso` only; the panel prints "ND" for both S2814A lanes with and without ISO and plots no bar or points for
  them, so there is nothing to read; recorded under `no_points` in `figures.yaml`. No released data or table gives
  these values (the paper's folder holds only PDFs).
- **Record note (not edited):** the blot has two S2814A lines, "S2814A" (PGP1/WT background) and "CPVTe-S2814A"; both
  are ND. The S19 groups `s2814a`/`s2814a_iso` are labelled CPVT1e-S2814A, so the WT-background S2814A line has no
  group. The quantified bars also include a CPVT1p Ctrl/ISO pair (with individual points, n=3) that no S19 item
  covers; WT and CPVT1e pairs (items `s19_ratio_wt`, `s19_ratio_cpvt1e`) show individual points but were not listed
  by `figures-needed` for this job.

## Vocabulary agent

- **Disease model.** The source names its lines CPVT1p/CPVT1e/CPVT2e, but CPVT2e is its *second* engineered
  CPVT line and still carries an RYR2 variant (D358N), not a CASQ2 one. So every group maps to the generic
  MONDO:0017990 (CPVT); the gene-specific MONDO children (CPVT1 = RYR2 MONDO:0011484, CPVT2 = CASQ2
  MONDO:0012762) would have been wrong, and the labels invite that mistake.
- **`genotype: CPVT` flagged (several conditions).** In Suppl. Fig. 12 the group "CPVT iPSC-CMs" pools lines
  whose genotypes differ (R4651I and D358N), and the value is a disease name, not a genotype. Flagged, not
  inferred; `cell_line` is *not stated* there, so nothing contradicts.
- **Two values flagged *several measures*:** "Ca2+ wave speed and activation time" (Fig. 2E, two maps) and
  "after-depolarizations and intracellular Ca2+ release events" (Suppl. Fig. 18B–C, two simultaneous
  recordings).
- **Spatial vs temporal dispersion.** The source's "temporal dispersion" is the coefficient of variance across
  consecutive pulses, i.e. across beats, so it maps to the existing `measure:beat_to_beat_variability`; its
  "spatial dispersion" is the coefficient of variance across pixels of one tissue, for which no generic term
  existed, so `measure:spatial_variability` was added (of_measure, statistic). Splitting one phenomenon across
  an existing and a new term is the part of this job I am least sure of.
- **`normalised_to` left out** of the relative diastolic Ca2+ mapping: the supplement gives two different
  baselines for its relative quantities (0.7 Hz without ISO for diastolic level; 1.5 Hz without ISO for
  "global variables"), so the values carry their own.
- **"contractile stress of MTF cantilevers" (Suppl. Fig. 8)** was mapped to `measure:stress_trace`, since the
  panel shows waveforms over time at four pacing rates and the finding is about their frequencies; mapping it
  to `measure:twitch_stress` would also have been defensible.
- **"differentiation efficiency" (Suppl. Fig. 5)** maps to `measure:marker_positive_cells` (FACS purity of
  lactate-selected iPSC-CMs); the legend never names the marker, so no `marker` qualifier is given.
- **Primary cells in `cell_line`.** The NRVM comparison group's cells are a primary isolate, not a line;
  Cellosaurus has no entry, so they are an `adopt_own` term in `cell_line`. The corpus has no field for a
  primary cell source, and `cell_types` for that group stays the default *cardiomyocytes* although the source
  says ventricular (CL:0002131) — a record-reader question, not fixed here.
- **"cell clusters" not made a synonym.** The source means clusters of 3–10 cells
  (`preparation:small_cell_clusters`), but the bare wording would also match large aggregates, so the value is
  mapped with the `cells_per_cluster` qualifier instead. Same reason for not making "complete culture media" a
  synonym of the Cor.4U medium.
- **Set qualifiers are lossy.** `collagenase 1 + 0.25% Trypsin` and `0.1% trypsin + 0.1% type II collagenase`
  map to a two-term set whose members both declare `concentration`, so only `type` could be carried; the
  concentrations are in the mapping notes. The spec gives no way to attach a qualifier to one member of a set.
- **B27 without insulin.** Code reads the word "insulin" in the supplements value as the supplement insulin,
  which would be wrong here, so the value is mapped to {B27, lactate} with `insulin: without insulin`.
- **`purification: puromycin`** (Cor.4U) maps to `purification:genetic_selection` with `agent: puromycin`; the
  source states the puromycin step but not the resistance cassette it selects for.
- **RYR2-S2808A line.** The record's genotype for `CPVT1e-S2808A` reads "RYR2-S2808A homozygous" and does not
  repeat the R4651I/+ background that the line's name implies. Mapped as printed; not fixed in the record.

## Formula agent

- **Nothing can be rebuilt.** The record prints no values (only a count of 8 recordings), and the paper has no
  `data.yaml` or `readings.yaml`, so all 63 derivations are recipes: code reports *cannot check* with the library
  formula *consistent*. They become checkable once figures are read.
- **Relative diastolic Ca2+ (13 items)** written as two steps: background subtraction (`difference_from_reference`)
  then `(F-F0)/F0` (`relative_change`), with F0 at 0.7 Hz without ISO as the methods state. Suppl. Fig. 15's legend
  normalises "global variables" to 1.5 Hz without ISO instead; whether relative diastolic level is one is not stated,
  so the F3G/F6I items carry that baseline as a labelled alternative. The mean over > 500 sampling points was not
  written as its own `mean_def` step.
- **Dispersions (29 items)** map to `cv_def` ("coefficient of variance", a named operation), spatial = CV over pixels
  of per-pixel pulse averages, temporal = CV over pulses of per-pulse spatial averages. Whether the Fig. 3G volcano
  values of these are also normalised to 1.5 Hz is not stated; no alternative written.
- **Film stress** (s8, s11) is a modified Stoney's equation stated only by citation (Feinberg 2007, cs4): no formula,
  on the completeness list; modulus 56 kPa and thickness 188 µm are printed inputs. Twitch stress = peak − baseline
  (`difference_from_reference`) chains from it.
- **Western blot ratios** (S18A, S19) map to `ratio_def`. S18A's "ratio ... compared to WT" could mean a ratio also
  normalised to WT; I read "compared to WT" as the statistical marks.
- **Not written:** Ca2+ spark / release-event incidence (no formula or unit stated; may be a plain count), spontaneous
  beating frequency, CaS itself (gradient of activation time; no item measures it alone), the volcano plots'
  "two-fold change" (fold change of CPVT1 over WT; no item holds it), and functional block (a 0.2 cm/s threshold,
  not a derivation). No models used, so no assumption reports; no bounds (no values).
