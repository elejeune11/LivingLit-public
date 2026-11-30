# 2019_Toepfer

## Record reader

- **Doses of the plotted points in Fig. 5.** The Methods give "half-log doses ranging from 0 to 10 μmol/L" and no
  panel of Fig. 5 labels its points. Online Fig. IX labels the MYK-461 doses as 0, 0.1, 0.3, 1, 3 and 10 μM, and the
  points of every Fig. 5 panel sit at the same six x positions. I took those six doses for all four drugs and wrote
  them in each group's `treatment` qualifier, with the reasoning in the units' notes. If the doses of CK-1827452,
  verapamil or propranolol differed, every F5 group's concentration is wrong, though the pairs and their P are not.
- **Which dose each asterisk belongs to.** Fig. 5 prints asterisks above or below a curve rather than beside a
  labelled pair, and both drugs of a panel are plotted together. I assigned each asterisk to the dose it sits over
  and to the curve whose colour it is nearest, reading the panels at 450 dpi, and wrote one pairwise item per
  asterisk against that drug's own untreated control (the dotted line). Marks sitting between two doses near the
  origin (0.1 and 0.3 μM) are the least certain.
- **Two measures of the same movies (Fig. 2G–H).** FFT and SarcTrack analysed the same 3 movies, and the legend
  reports a Student t test between the two techniques. That is a test between measures, not between groups, so the
  schema has no place for it: I wrote one item per method, with the groups being the MYK-461 doses, and put the test
  in each item's note. A `compares` between items would say it properly.
- **The spread of Table 2.** Table 2 states "mean±SEM of 3 biological replicates", but its ± is about ten times the
  SEM printed for the same mean in Fig. 4 (146±89 against 146±8 ms). I recorded both as printed, with a
  `suspected_error` on every Table 2 value, rather than choosing one.
- **`preparation`.** The paper never uses the field's words (intact tissue, dissociated cells). It does say imaging
  was done on "small hiPSC-CM clusters of 2 to 4 cells", which I wrote as the value for the SarcTrack units, and
  "single cell" for the traction-force unit. Both are the paper's wording, neither is a declared state.
- **`incubator_atmosphere`.** "5% CO2" is stated for the imaging stage and for the drug equilibration, never for the
  culture, which is what the field scopes. I left it *not stated* rather than fill a culture field from a
  measurement sentence.
- **`purification`.** The Online Fig. II timeline shows a "-Glucose" window, which is a known enrichment step, but
  the paper never says it is one. Left *not stated*; the timeline is not recorded as a purification.
- **Differentiation days.** `wnt_activation_days`, `wnt_inhibition_days` and `insulin_day` are by reference to
  Burridge 2014 [3]. The Online Fig. II and III timelines draw the windows against a day axis, but reading days off
  an axis is a measurement, not a stated value, so I did not fill them.
- **`differentiation_factors` from a figure.** The molecules (GSK3i, WNTi) appear only inside the Online Fig. II and
  III timeline images, which do not extract as text. I wrote them with a `kind: unit` anchor. This is the one
  context value of the record that rests on figure text.
- **Fig. 4C and 4D labels.** The two Gaussian labels in each panel are not tied to a legend key; I assigned them by
  which curve each sits over (1.705 ± 0.003 to paced, 1.71 ± 0.003 to unpaced) and said so in the item's note.
- **Synthetic sarcomeres (Fig. 2A–D).** Ground-truth curves the paper generates and the algorithm's fit to them are
  model outputs, so they are neither groups nor items. The claim that rests on them ("correctly measured these
  prescribed contraction and relaxation rates", claim r2) therefore has nothing to be judged against, and I judged
  its support, presence and direction *cannot judge* rather than *follows*.
- **`number_of_lines`.** Three tagged lines are compared in Fig. 3, but the paper never states how many lines or
  clones a given experiment used, and "three differentiations" is not three lines. Left *not stated*.
- **One claim against its own figures.** The Results say MYK-461 "increased the duration of both contraction and
  relaxation", while Fig. 5B–C and Online Fig. IX B–C show both durations falling with dose. I judged the claim's
  direction *does not follow* and listed the six marked dose items under `opposes`, rather than record a
  `suspected_error` on the figure.
- **Wording of `platform` for the hydrogel unit.** "micropatterned fibronectin polyacrylamide hydrogel substrates"
  carries the coating and the material into the platform's words, because that is the only phrase the Methods give.
  `replating_coating: fibronectin` and `substrate: polyacrylamide` repeat parts of it; the vocabulary agent may want
  the platform term split.

## Figures and data reader (unit S9, Online Figure IX)

- **No released data** for S9; no table gives these values. Read from the figure (res-124-1172-s001.pdf p. 12),
  which is one raster image embedded at ~200 dpi.
- **Panels A–C read as bars only (`S9_abc`).** Each field of view is an open circle, but in every dose group circles
  touch or overlap, and several lie under the red mean and SEM lines (worst at 0 μM). No group's markers all stand
  alone, so no points were read (`countable: false`) and there is no count to compare with an n. No n is printed
  anyway: the legend gives only "~200 sarcomeres" per field of view. The red mean line and upper SEM cap were read for
  all 18 groups. Calibrated from the printed y ticks (A 0–15 %, B 0–200 ms, C 0–300 ms). Intervals: 0.9 px at 300 dpi
  (0.6 px scaled for the ~200 dpi embedding), plus the calibration misfit, plus a quarter of the line thickness.
- The bar means agree with the means plotted in panels D–E (e.g. 0 μM: shortening ≈ 9.6 %, relaxation ≈ 158 ms,
  contraction ≈ 182 ms). Per the spec, no check uses these bar readings.
- **Panels D–F not read.** They show group means ± SEM only. D–E plot shortening against relaxation or contraction
  duration, and F plots beat rate against dose with a broken x axis. So S9_beat, S9_corr_relax and S9_corr_ct have no
  readable points. The unit is recorded in `no_points: S9` with that explanation, so figures-needed no longer lists it.

## Vocabulary agent

- **`contraction duration` is matched by code to *twitch duration*, which is probably wrong for this paper.** SarcTrack
  fits a sawtooth with a contraction limb and a relaxation limb; "contraction time/duration" here is the contraction
  limb (rest to peak shortening), and "relaxation duration" is "time to peak relaxation after peak contraction"
  (Fig. 3B legend). The existing synonym `contraction duration` on `measure:twitch_duration` (whole twitch) therefore
  mis-maps S7_ct and S9_ct. I cannot store a mapping over a code match; the re-map checkpoint should look at that
  synonym. I mapped `contraction time` (T2, F5) to *time to peak force* without adding a synonym, since other papers
  use "contraction time" for the whole twitch; that term's definition says force peak, here it is peak shortening.
- **MYK-461 and CK-1827452** are added as synonyms of mavacamten (CHEBI:756998) and omecamtiv mecarbil (CHEBI:188664).
  The paper never prints the generic names; the identity rests on the well-known development codes, and the paper's
  roles (allosteric myosin inhibitor; myosin activator) agree. ChEBI 257 carries neither code as a synonym.
- **`GSK3i + WNTi`** mapped to two ChEBI role classes (CHEBI:91092 tau-protein kinase/GSK-3 inhibitor; CHEBI:78031
  Wnt signalling inhibitor). No synonym: the words are figure text that does not extract.
- **New measure `sarcomere shortening`** as a root term rather than under *contractile shortening*, whose definition
  is whole-tissue shortening. Values are % of initial sarcomere length.
- **Sarcomere counts.** "sarcomeres measured per movie" (FFT: user-selected sarcomeres, i.e. analysis yield) and
  "mean sarcomere count" (per field of view) both go to *number of sarcomeres*, with a new qualifier `per`. The
  existing key of that measure does not name `measure.per`; the re-map agent may add it.
- **Contracted / relaxed sarcomere length** → *sarcomere length* with a new qualifier `phase`. "Relaxed SL" and the
  existing synonym "resting sarcomere length" are probably the same quantity, but the latter matches with no phase.
- **`gene expression profile`** (RNA-seq PCA, no difference stated) → *principal component score*, gene_set
  transcriptome; component not stated.
- **Platform.** The 12-well and 96-well imaging plates map to *2D culture* with a `format` qualifier (cells are
  clusters of 2–4, not a monolayer). The hydrogel unit S6 maps to *micropatterned culture*, not *single cell*: the
  island is not described here (by reference to [4]); split requests for "fibronectin" (replating_coating) and
  "polyacrylamide hydrogel" (substrate), both already filled and agreeing.
- **Possible reader omissions (not fixed):** units F2gh and F6gh have `platform: not stated` although the Methods say
  all SarcTrack imaging used the imaging-optimized plates; F6cd has `transgene: TTN-GFP` while F6cd is a Western blot
  of the same TTN-GFP line (fine) but legend D says hiPSCs and legend C hiPSC-CMs (already noted by the reader).
- No flags raised.

## Formula agent

- "Initial sarcomere length" (Fig. 3 legend) taken as the relaxed SL of Table 2 / Fig. 4D. Code's rebuild from relaxed and
  contracted SL: unpaced 11.4 % against a printed 10.3 % (inconsistent, table and figure); paced 10.0 % (table) and 10.3 %
  (figure) against 11.3 % (consistent only through the wide interval of '1.9'). The rebuilt values reverse the paced/unpaced
  order; the paper may pool per-sarcomere values differently, or the Fig. 4C label assignment (1.705 paced) may be swapped.
- The stated definition is applied to every SarcTrack shortening item (T1 calls it "Contractility, %"); no lengths are printed
  for those, so they are cannot check. FFT (SarcOptiM) shortening is stated only by software name: no formula.
- "100-fold more data points" (Fig. 2G legend): totals give 1489/13 = 114.5, per-movie means 496/4 = 124. Code: inconsistent
  at printed precision; '100' reads as a rounded figure, which the record cannot mark.
- Per-movie counts for MYK-461 (273, 3): number of movies not stated; 820/3 and 9/3 match if it is 3 (alternative only).
- "reduced by 44% (P=0.01) of normal": read as a relative decrease; "reduced to 44 % of normal" given as an alternative.
  The legend says 50 %. Fig. 6D bars are not read, so neither is checkable.
- Contractile stress (max minus min RMS of traction vectors) mapped to difference_from_reference; the RMS step and traction
  reconstruction are not rebuildable (no values printed, TFM out of scope).
- Beat rate from sinusoidal fitting mapped to frequency_def (f = 1/T); the period is not printed. Measure id
  measure:contraction_frequency chosen for beat rate (terms.yaml has no mapping for "beat rate" that I could see).
- fraction_bounds applied to the printed "<5" %: code reports consistent; unclear whether the bound check reads "<5" as 5.
