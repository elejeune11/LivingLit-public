## Record reader

- **CHIR99021 cannot be written into `differentiation_factors` as a set member.** No single sentence of
  the paper names CHIR99021 together with XAV939 or IWP2, so a set wording like "CHIR99021 + XAV939" has
  no quote that holds all its words and the context-anchor check refuses it. I wrote the late-phase
  molecules as the field's value and the early-phase activator as qualifiers
  (`early_phase: CHIR99021`, `early_phase_concentration: 10 µM`), each anchored to the Methods sentence.
  The alternative (dropping CHIR99021 from the record) loses a central condition; a two-anchor context
  value would solve this properly.
- **Fig. 2a has no untreated control.** The panel's dot plots are IgG control, four single-inhibitor
  conditions and the combination; the bar graph has five bars and no "Con". I left the IgG control out
  of the groups (it is a staining/gating control, not a differentiation condition) and logged it here.
  Fig. 2b and 2c–e do have a "Con" lane, so those units carry a sixth group.
- **Western and qPCR panels of Fig. 2 print no numbers**, and no statistical test is printed anywhere in
  Fig. 2 or Fig. 3. Their items therefore carry a measure, groups, n and a finding but no values and no
  stats; the directions the text asserts ("highest in…") are not written as `stated_direction` because
  the figures do plot values a figures reader may read.
- **Table 2's three rows (nodal-, atrial-, ventricular-like) are groups that differ in no context field**
  — they are classes of the recorded action potential, not experimental conditions. I kept them as
  groups (the table shows them as such) with empty contexts and noted it on the unit.
- **The undifferentiated-hiPSC bar in Fig. 4f** is an engineered group, not a benchmark, so it inherits
  the paper's default context. I overrode the fields that genuinely differ (cell types, cm medium,
  differentiation factors, purification, transgene, substrate, replating coating, supplements, time
  point), but it still inherits paper-wide protocol descriptors that do not apply to undifferentiated
  cells (Wnt activation/inhibition days, insulin day). There is no mechanism short of `kind` (which
  would be wrong) to say "this group is before the protocol".
- **Zeocin is written in two fields across units**: as `treatment` in the two dose/time viability units
  (Fig. 4c), where the paper varies it as an exposure, and as `purification` ("selection with Zeocin")
  wherever selection defines the group. I judged this not to be one field's words copied into another,
  because the two units use Zeocin for different purposes, but it is a judgement call.
- **Timing fields.** Measurements after day 20 (all of Fig. 4–6) have no stated day of differentiation —
  the paper gives only "48 hr after infection" and "48 hr of selection". I wrote
  `day_of_measurement: not stated` and put those into `time_point` rather than computing day 24.
  Likewise `insulin_day: day 7` is read from the medium change to insulin-containing B-27 at day 7.
- **Fig. 4c's levels** (24/48/72 h; 125/250/500/1000 µg/ml) are printed only on the axes for 24 h and
  500 µg/ml; those two qualifier values are anchored to the axis labels with `kind: unit`.
- **Whether Fig. 4c cells were infected** is not stated (the text says "differentiated cells (day 20)"),
  so those units carry `transgene: not stated`.
- **Supplementary videos 1–4 are not in the folder**; three items (contraction onset, contractile
  properties, sheet motility) rest partly on them and say so in a note.
- Fig. 1 and Fig. 4b are schematics and Table 1 is a primer list: none is a unit (no measurement).
- Panel-letter mismatches in the Fig. 2 and Fig. 3 legends are recorded as cross-references, and the
  text's "days 3–15" against the panel's "days −3–15" as a suspected error on the morphology item.

## Figures and data reader (F2a)
- Fig. 2a (p. 5, raster image): the graph is a bar chart of % cTnT-positive cells (mean ± S.E.M.,
  n = 3 independent experiments) with no individual points; recorded as `no_points`, no script written.
- The flow-cytometry plots print one representative percentage per condition (70.4, 78.2, 62.4, 61.8,
  86.5 %), already in the record as `F2a_cTnT_rep`. The bar means are not read (no check uses a bar mean).
- No released data: the record lists only main.pdf.

## Figures and data reader (F2b)

- Fig. 2b (p. 5, raster image): grouped bar chart of relative optical density (% of control) for cTnT,
  MLC2a and MLC2v in six conditions, mean ± S.E.M. of three experiments, with no individual points;
  recorded as `no_points`, no script written. Bar means not read (no check uses a bar mean).
- The western blot is one representative lane per condition; band densities are not printed.
- No table or released data gives these values (the record lists only main.pdf).
- Record note: unit F2b's `groups` lists [x5, x10, i5, i10, xi] while its items list `con` too, and the
  unit `note` says the bars are in "Fig. 2a"; both look like copy-overs from F2a (not edited here).

## Figures and data reader (F2ce)

- Fig. 2c–e (p. 5, raster image): three bar charts of TNNT2, MYL7 and MYL2 mRNA expression relative to
  Con (Con = 1) in six conditions, mean ± S.E.M. of three experiments, with no individual points;
  recorded as `no_points`, no script written. Bar means not read (no check uses a bar mean).
- No table or released data gives these values (the record lists only main.pdf).
- Legend note: the legend's "(C)" covers panels C–E together; the record's unit already spans Fig. 2c–e.

## Figures and data reader (F3cf)

- Fig. 3c–f (p. 6, raster image): eleven bar charts of relative mRNA expression (OCT4, NANOG, Brachyury T,
  MESP1, GATA4, ISL1, MEF2C, Nkx2.5, TNNT2, MYL7, MYL2) at days 0, 1, 3, 5, 7, 10, 15 and 20, mean ± S.E.M.
  of qPCR in triplicate, with no individual points; recorded as `no_points`, no script written. Bar means
  not read (no check uses a bar mean).
- No table or released data gives these values (the record lists only main.pdf).
- Legend note: the legend labels the gene groups (A)–(D) while the panels are C–F; the record already
  notes this as a cross-reference.

## Figures and data reader (F4ct)

- Fig. 4c (left), page 8, sits in a raster figure (one embedded image): four grey bars (Con, Zeocin 24,
  48, 72 hr; cell viability, % of control) with error bars and ** marks, three independent experiments.
  No individual points plotted; recorded as `no_points`, no script written. Bar means not read (no check
  uses a bar mean).
- No table or released data gives these values (the record lists only main.pdf).

## Figures and data reader (F4cd)

- Fig. 4c (right), page 8, same raster figure as F4ct: five grey bars (Con, Zeocin 125, 250, 500,
  1000 µg/ml for 48 h; cell viability, % of control) with error bars and ** marks, three independent
  experiments. No individual points plotted; recorded as `no_points`, no script written. Bar means not
  read (no check uses a bar mean).
- No table or released data gives these values (the record lists only main.pdf).

## Figures and data reader (F4f)

- Fig. 4f, page 8, same raster figure: five bar panels of relative mRNA expression. OCT4 and NANOG show
  a grey bar (undifferentiated hiPSCs, ~1.0) and two near-zero black bars (Zeocin − / +); TNNT2, MYL7 and
  MYL2 show two black bars (non-selected vs selected) with error bars and * marks. Three independent
  experiments. No individual points plotted (checked at 300 dpi); recorded as `no_points`, no script
  written. Bar means not read (no check uses a bar mean).
- No table or released data gives these values (the record lists only main.pdf).
- The TNNT2, MYL7 and MYL2 panels also have an hiPSC position on the x axis with no visible bar (at or
  near zero); the record's items for these genes compare only sel vs ns, which matches the figure.

## Figures and data reader (F5b)

- Fig. 5b, page 9, raster figure: three representative current-clamp traces (nodal-, atrial- and
  ventricular-like), each as a train and one expanded beat, with scale bars and a dashed reference line
  only (no value axis, no per-cell points); recorded as `no_points`, no script written.
- The traces are one cell per AP type, not the n = 32 cells. Per-type AP parameters are printed in
  Table 2 and the type proportions in the text, which the record already carries.
- No released data: the record lists only main.pdf.

## Vocabulary agent

- **Zeocin has no ChEBI id of its own.** I searched ChEBI for "zeocin" (no hit) and for "phleomycin";
  Zeocin is the trade formulation of phleomycin D1, so `treatment` adopts `CHEBI:75046` (phleomycin D1)
  with "Zeocin" as a LivingLit synonym. If a later reader means the mixed phleomycin complex
  (`CHEBI:75044`), the two will not match.
- **"RPMI/B-27" is mapped as a medium synonym, not split.** The wording names the basal medium and its
  supplement in one value, so a split request to `supplements` would be defensible; the vocabulary
  already carries "RPMI-B27" as a synonym of `cm_medium:rpmi_1640`, so I followed that precedent and
  added "RPMI/B-27" as a synonym. The B-27 (minus insulin before day 7, full after) is then only in the
  record's text, not in `supplements`, which these units state as *not stated*.
- **`TNNT2-copGFP-T2A-ZeoR` is one cassette carrying two transgenes**, so it maps to the set
  {`transgene:gfp`, `transgene:drug_resistance_gene`} with qualifiers `promoter: TNNT2`, `drug: Zeocin`.
  It is not flagged *two fields in one*: both parts are `transgene`.
- **"percentage of GFP-positive cells" is one wording for two things** — the share of cells that took up
  the reporter 48 hr after infection (Fig. 4a) and the purity of the selected population (Fig. 4e).
  Identical text is mapped once, so both go to `measure:marker_positive_cells` (marker GFP) rather than
  to the narrower `measure:transduction_efficiency`.
- **"cell survival under 250 µg/ml Zeocin" has no quantity**: the paper only states complete death of
  uninfected cells against survival of infected cells. I mapped it to the broader `measure:cell_viability`
  rather than adding a categorical survival term; a later paper that prints such an observation with a
  quantity would make a split worth it.
- **Gene expression normalisation differs by figure.** Fig. 3 states normalisation to GAPDH; Fig. 2 and
  Fig. 4 state none. For the genes whose wording appears in several units (TNNT2, MYL7, MYL2, OCT4,
  NANOG) I left `normalised_to` out of the mapping, as the spec asks; the GAPDH-only genes carry it.
- **One new measure term**: `measure:reporter_fluorescence_presence` (parent
  `measure:reporter_fluorescence_intensity`) for "cells composing of cardiomyocyte sheets expressed green
  fluorescence", which states no intensity and no positive fraction.
- **`platform:cell_sheet` vs `platform:detached_cell_sheet`.** Fig. 6's sheets are released from
  temperature-responsive plates (20 °C, 30 min) and imaged as mono- and triple-layered sheets. I mapped
  "cardiomyocyte sheet" to `platform:cell_sheet` (the surface the paper names) rather than
  `detached_cell_sheet`; the record keeps the layer count as a group qualifier. The triple-layered sheet
  arguably fits the detached multilayer term, but one stated text maps once.
- Table 2's nodal/atrial/ventricular rows are classes of recorded AP, not contexts; nothing was mapped
  for them beyond `measure:cardiomyocyte_subtype_proportion` on the proportions item.
- No value needed a flag, and no split request was written.

## Formula agent

- **AP-type percentages (T2_types)** mapped to `part_of_whole_three` with the per-class n of Table 2
  (8, 16, 8) as printed constants; the three classes are taken as the whole of "APs (n = 32)". Code
  rebuilds 25 %, 50 %, 25 %: consistent.
- **F4g cTnT-positive percentage** (75.2 ± 13.5 %, 97.8 ± 1.3 %): written as `ratio_def` with both
  counts not stated; the denominator (DAPI nuclei? GFP-positive cells?) is not stated, nor whether the
  mean is of per-image percentages. Cannot check.
- **Western blot (Fig. 2b)** "densitometry relative to β-actin" → `ratio_def`, inputs not stated, no
  printed output. The bar graph's axis reads % of control, a second normalisation the text never states;
  I did not write it as a step.
- **qPCR (Fig. 3c–f)** "normalized to endogenous GAPDH" → `ratio_def` with 2^-ΔΔCt
  (`fold_change_from_ct`) as a labelled alternative; how Ct values became expression is not stated.
  Figs. 2c–e and 4f state no reference gene at all, so I wrote no derivation for them (no anchor).
- **Flow-cytometry gate percentages** (Figs. 2a, 4a, 4e) and the CCK-8 viability (% of control on the
  figure axis only) are instrument outputs or unstated normalisations without printed inputs; I wrote no
  derivation for them, only `fraction_bounds` on every printed percentage (all consistent).
- No models are used, so there are no assumption reports; no proposals were needed.
- The spec does not say whether a derivation with no printed output (Fig. 2b, Fig. 3) is wanted; I wrote
  them so the stated normalisations are on record, all "cannot check".
