## Record reader

- **A set whose members no single sentence states.** `differentiation_factors` for the cardiomyocyte protocol are BMP4, Activin A, KY0211 and XAV939, but they are introduced over four sentences and no quote of 30 words holds all four, so the value could not be anchored as one set. I wrote `value: "BMP4 + Activin A"` with `qualifiers: {wnt_inhibitors: "KY0211 + XAV939"}`, each with its own anchor. The schema has no way to anchor one set value in two quotes.
- **A field at group level forces it into every other unit.** Code rejects a `default_context` field that any group also sets, so putting `treatment`, `genotype`, `transgene`, `cell_types`, `day_of_measurement`, `replating_coating` or `cell_line` into one unit's groups forced those nine fields to be repeated in all fourteen units. I did that; most of the repeats are "not stated" or "not applicable".
- **Ranges across clones have no group.** "ranged from a maximum of 96.4% to a minimum of 32.6%" covers all AAVS1-targeted ACTC1WT/WT clones, including clones with no printed value, so `over:` could not name them. I added a group for the clone set (`awall`, `amall`) beside the named clones (`aw3`, `aw12`, …). The maximum 96.4% is therefore printed twice in the unit, once for the set and once for clone 12; the paper never says they are the same clone, so I did not merge them.
- **Asterisk keys are not several P for one test.** Figures 2A, 2D, 4F and 5D print a key with two or three asterisk levels for one post-hoc family. Recording the extra levels in `p_values` made code report them as the same P disagreeing. I kept only the first printed P on each item; the further thresholds belong to pairs that are drawn in the figure and named nowhere in the text.
- **Post-hoc pairs are in the figure only.** Figures 2A, 2D, 3A, 3B and 5D run ANOVA (or Kruskal-Wallis) with a post-hoc test and mark the significant pairs with asterisks on the bars. Only Figure 2D, 3A and 3D name their pairs in the text. For 2A and 3B I wrote one omnibus item; for 2A the omnibus names only the five clones that carry printed values, although the panel plots more.
- **Which field holds puromycin enrichment.** The paper calls it "puromycin enrichment" (a purification), but Figure 3D compares puromycin against no puromycin, which matches `treatment` ("a drug or other exposure that a comparison varies"). I used `treatment`, with `purification: "not stated"`.
- **Declared state vs. the printed genotype.** `genotype` has the declared state "healthy control line", and the paper calls MYH7WT/WT "wild-type" and "isogenic wild-type control". I wrote the printed genotype ("MYH7WT/WT") instead, because the state would drop the gene and zygosity; the vocabulary agent can add the state.
- **hiPSC against hiPSC-CM is a change of `cell_types`.** Figure 3A compares the same clone as hiPSCs and as hiPSC-CMs. No field names differentiation state, so the pair differs in `cell_types`, `day_of_measurement` and `replating_coating` and code will call it a confound. There is no other honest way to write it.
- **Abstract-only numbers.** 24 and 20 clones, 0–99.5%, 2.1–93.1%, 98.93% to 1.3% and "ten-thousand-fold" appear only in the Abstract; 98.93% and the fold drop appear nowhere else at all. I put them in a unit `TXT1` ("Results stated only in the Abstract") rather than attaching them to figures whose printed values differ (the Results give "greater than 98.3%", 22738→175 and 45666→64).
- **"Peak after two days".** The Abstract puts the doxycycline peak at two days; Figure 4A/4B/4C put the cardiomyocyte peak at day 0. I recorded both and marked the Abstract claim's scope overstated, with the Figure 4A item under `opposes`.
- **Malformed P.** Figure 2D's P is printed in the text as "**** p = < 0.0001" (both an equals and a less-than). I wrote it as printed, flagged it as a suspected error, and put the legend's "**** p < 0.0001" in `p_values`.
- **Table 1 is a unit with no items.** It lists primer sequences and annealing temperatures, which are method parameters, not measurements, so `T1` has a `where` and a `title` and nothing else.
- **Figure 5 panel letters.** The legend labels the drug-rescue panels "(H–L)" while the text cites "Figure 5H–I". Recorded as a cross-reference; I did not open the figure to check which panels exist.
- **Peer review is not recorded.** The PDF carries two referee reports and the authors' responses, which quote wording introduced in version 2. None of it is this version's own text, so no claim, value or context value comes from it; `source.version_note` says so.
- **Substrate and mechanical load.** All culture is 2D on coated plasticware, so I wrote `substrate: "not applicable"` and `mechanical_load: "not applicable"` and left the coatings in `hipsc_coating` and `replating_coating`.
- **number_of_lines paper-wide.** "Using the five lines above" is stated once for the R-GECO work; single units use one or two of those lines, and no unit states its own count. I left "five" in `default_context` rather than inventing per-unit counts.

### Re-read after the FigShare source data files were added (33 files)

- **The two Figure 3 file names are swapped.** `Fig 3B.xlsx` holds GECO-positive before and after puromycin selection
  (the paper's panel D) and `Fig 3D.xlsx` holds alpha-actinin and GECO positivity for the three genotypes (panel B). I kept
  the units as the paper labels them, said which file holds each panel in the unit's `note`, and anchored their groups to the
  file that holds them. I did not rename anything.
- **Printed 1.33% and 1.3% match neither panel's own file.** `Fig 3A.xlsx` gives 2.42, 2.02, 1.86 for MYH7MUT/MUT15 CM,
  while 1.2, 1.38, 1.42 sit in the panel-B file. The Results print 1.33% (Figure 3A) and 1.3% (Figure 3D) for what look like
  two different panels' data. Recorded as `suspected_error` on `F3A_hom` and `F3D_pair`; nothing corrected, no mean computed.
- **Values the files hold for groups the paper never names.** Figure 2A's file holds 24 clones (the paper names five),
  Figure 2D's five clones (two named), Figure 4A/4C/4D/4F six to eight time points (three or four named), Figure 5I all three
  MYH7 genotypes with and without drug (one pair named) and Figure 5L the whole ACTC1 pair with and without drug (not
  mentioned at all). I added a group per column and a measurement item per column family so the figures-and-data reader has
  somewhere to put the rows; the printed items and their values are untouched. The alternative — leaving the columns with no
  group — would have thrown away most of what the files hold.
- **No text anchor for a day the file alone states.** `day 4`, `day 6`, `day 8` and `adherent cells` are stated only by a
  spreadsheet column header, which no text extractor reads, so a `context_anchors` entry could not hold their words. I used an
  inline `anchor` on the context value with `kind: dataset cell` (`Fig 4A.xlsx!Sheet1!C1`), which code checks by reading the
  cell. `suspension cells` has a Methods sentence and is anchored there.
- **Day 12 is two samples.** `Fig 4D.xlsx` has a "Day 12 suspension" and a "Day 12 adherent" column; the printed 64-fold is
  closest to the adherent one. I kept the paper's `h12` group for the printed value and added `h12s` and `h12a` for the file's
  two columns, telling them apart with `preparation` ("suspension cells", "adherent cells"). Whether the panel plots one bar
  or two I could not tell without opening the figure.
- **A new panel with no printed anything.** Unit `F5l` (the ACTC1 drug experiment) rests on a file name and a legend that
  reads "(H–L)"; the paper prints no value, no n per group and no test for it. Its items carry the legend's n and no stats.
- **Raw qPCR exports are in `not_used`.** The three TaqMan exports hold Ct per well and RQ per sample, and one pair of them
  covers a first cardiomyocyte and a first haematopoietic differentiation with doxycycline-minus controls that the paper never
  shows. No item measures Ct and `DataValue.kind` has no place for it, so I explained them in `source.not_used` rather than
  invent units for an unpublished experiment. The formula agent's missing ΔΔCT inputs are in these files.
- **Three files are byte-different but cell-identical copies.** `C54_CM diff_data_1st.xls`, `C54_Haem Diff_data_1st.xls` and
  `C54_Haem and CM diff_data_2nd.xls` reproduce the three `Fig 4*`-named exports exactly (compared sheet by sheet, cell by
  cell); listed in `not_used` as copies.
- **Line scan files hold events, not group values.** The five event-detection files are one row per Ca2+ transient (amplitude,
  half-width, decay tau) with no per-scan percentage, and the five representative line scans are one trace of one cell. Both
  sets went to `not_used`; counting abnormal events out of them would be a derivation, not a stated value.
- **The off-target tables are in silico.** Predicted off-target sites with scores for guides 2 and 3: a design table, so
  `not_used`, as for model outputs.
- **`Protocols.docx` names the line and a definition.** It gives the percentage R-GECO1.0 definition (number R-GECO1.0
  positive divided by number of OCT4 positive nuclei × 100), which I put in `definition` on `F2A_rgeco`, and two
  transfection conditions no field holds, which became `other_conditions` on F1. Its "approximately 10,000 cells per well"
  for clone screening disagrees with the Methods' 50K cells/cm2; the protocol is written as a recommendation, so I left the
  Methods value and recorded nothing.
- **`Fig 3B.xlsx` names the cell line ("REBL PAT MYH7 R453C HOM 15") that the paper only gives by citation.** I left
  `cell_line` as the committed `by_reference` to [19] rather than change it in two units and leave the other eight
  inconsistent. Worth a decision: a supplement naming the line is a statement in this source.
- **Clone identity is not a field.** The clone groups of one cell line differ in nothing code can see (`F2D_pair` already
  reports "identical context"), so the 24 clones of Figure 2A are 24 groups that look alike to every rule.
- **Figure 4A's and 4D's "iPSC" columns are the same three numbers**, and so are Figure 4C's and 4F's. I treated them as one
  day 0 sample and put it in the cardiomyocyte unit only, with a note; the haematopoietic series items start at day 2.

## Vocabulary agent

- **A quantity written in words after the field's name.** `day_of_measurement` "day two" and "day four" are quantities
  (03-vocabulary: "a quantity printed with its number in words is a quantity"), but `quantity_value` reads a number word
  only as the *first* word of the value, so both come back unmapped. A quantity field takes no terms, so the only way to
  close them was a flag, and no flag kind fits a value that is one context: I used *placeholder* with a note saying what
  code cannot read. Either the parser should read a number word anywhere, or the spec should name a flag kind for a value
  code cannot parse.
- **"MT" is never expanded.** The immunocytochemistry methods say "vitronectin- or MT-coated 96-well plates … for
  hPSC-CMs or hPSCs, respectively"; hiPSCs are maintained on 1:100 Matrigel. I mapped `replating_coating` "MT" to Matrigel
  as a judgement and added no synonym, because "MT" would mis-match microtissue wordings in other papers.
- **"transgene expression" is flagged *several measures*.** The Abstract's "reduced by up to ten-thousand-fold" sits over
  two read-outs of the same cassette (HOXA9 qRT-PCR and mScarlet imaging) and matches neither printed pair. Flagged rather
  than assigned to qRT-PCR; the reader already marked the number as a suspected error.
- **mScarlet imaging needed a measure.** `measure:gene_expression` is an mRNA level and `measure:reporter_activity` is
  written around a luciferase-style ratio, so I added `measure:reporter_fluorescence` under reporter activity for a
  fluorescent reporter quantified from images, with its own standing key.
- **PCR product size as a measure.** The 1221 bp, 1186 bp and 517 bp bands are stated values with no measure term, so I
  added `measure:pcr_product_size` (dimension dimensionless; bp is not a unit code knows) with the qualifier `amplicon`.
- **Haematopoietic differentiation had no cell type.** `cell_types:differentiating_ipsc` is defined as a *cardiac*
  differentiation, and CL has no class for a culture sampled through a directed differentiation, so I added the own term
  `cell_types:differentiating_ipsc_haematopoietic` beside it (CL searched for hematopoietic cell, hematopoietic precursor
  cell, differentiating).
- **Genotype of the ACTC1 control.** The paper calls ACTC1WT/WT "corrected", so it is mapped to
  `genotype:gene_corrected` (gene-corrected isogenic line), while MYH7WT/WT, which the paper only calls "wild-type", is
  mapped to `genotype:wild_type`. If the MYH7 trio was also made by editing, that term is less specific than it could be.
- **One cassette, several qualifiers.** `doxycycline-inducible HOXA9-T2A-mScarlet-CAG-G418` maps to three transgene terms
  (overexpressed gene, mScarlet, drug-resistance gene), but qualifiers are flat per mapping: HOXA9 is under pTRE and G418
  under CAG, so I left `promoter` out and said so in the mapping's note. The same holds for `locus: AAVS1`, which belongs
  to the cassette as a whole.
- **Percentages of events have no `expressed_as`.** The abnormal-calcium key requires `measure.expressed_as`, but a share
  of transients is not a relative value in the sense of the fixed list (absolute, % of baseline, % change, fold,
  normalised). I left it out and let code read it from the printed unit.
- **Matrigel-coated flasks.** Mapped by a new synonym on `platform:culture_2d`; the coating words also name
  `hipsc_coating`, which the record already records as Matrigel, so I wrote no split request.

## Formula agent

- **"ten-fold increase" is a word, not a number.** `F5D_values.fold_hom_wt` is printed as "ten-fold", so code can only
  report the rebuilt 11.2 / 1.1 = 10.18 and says *cannot check*. I also could not tell whether "increase" means the
  ratio (10.2) or the fractional increase (9.2); I wrote the ratio and the other as a labelled alternative.
- **The abstract's "ten-thousand-fold" matches no printed pair.** The candidates are 22738/175 = 130 (Figure 4A) and
  45666/64 = 714 (Figure 4D). The record already flags it as a suspected error; I recorded the step with both inputs
  *not stated* rather than guess which panel the abstract means. An observation for code, not a verdict.
- **ΔΔCT with no Ct values.** All four fold changes are stated as the ΔΔCT method (a named operation, mapped to
  `ddct_relative_expression`), but no Ct, no efficiency and no replicate data are printed and the FigShare qPCR files
  are listed as missing, so every qPCR derivation is *cannot check* and both of the model's assumptions are *not stated*.
- **Percentages of positive cells are not recorded as derivations.** They come out of the imaging software; no numerator
  or denominator is printed, so there is no stated step to write. I applied `fraction_bounds` to them instead.

## Figures and data reader (F5hi)

- **Released data, no script.** Fig. 5I's per-cell values are in `Fig 5I.xlsx` (Sheet1, row 2; group headers in row 1),
  so no figure was read. `data.yaml` holds 79 `point` rows: WT/WT vehicle B2:R2 (17), WT/WT drug W2:AB2 (6),
  WT/MUT vehicle AR2:BL2 (21), WT/MUT drug BM2:BS2 (7), MUT/MUT vehicle CH2:DB2 (21), MUT/MUT drug DC2:DI2 (7).
  Columns were assigned to groups by the header spans (each header begins a block that runs to the next header).
- **The WT/MUT pair (item F5HI_pair) was written too**, though `figures-needed` listed only the WT/WT and MUT/MUT groups,
  because the file holds it. Its cells give mean 6.32 / SD 3.41 (vehicle) and 2.18 / 1.95 (drug), matching the printed
  6.32% (±3.4%) and 2.18% (±1.9%).
- **n.** Counts are 17, 6, 21, 7, 21, 7 cells. All satisfy the printed "n > 4 cells", but the WT/WT drug (6) and both drug
  groups are small. The file does not say which differentiation each cell comes from.
- **Zeros.** Many cells are exactly 0 (no abnormal events in that cell). They are kept as they are and not marked suspect.
- No cell looked like a unit slip, so none is marked suspect.

## Figures and data reader (F5l)

- **Source.** All four F5l groups are in `Fig 5L.xlsx` (Sheet1, one row of per-cell values under four headers: A1, L1, W1, AH1),
  so 24 `data.yaml` rows (kind: point, unit %) were written and no figure script. The figure itself was not read.
- **n.** Counts are 8 (WT/WT vehicle, A2:H2), 4 (WT/WT drug, L2:O2), 7 (WT/MUT vehicle, W2:AC2), 5 (WT/MUT drug, AH2:AL2).
  The WT/WT drug group has 4 cells, which does not satisfy the printed "n > 4 cells across minimum of two differentiations".
  The file does not say which differentiation each cell comes from.
- **Repeated value.** A2 and E2 (WT/WT vehicle) both hold 6.52921. It may be a copied cell or two cells with the same ratio;
  it is kept and not marked suspect, since nothing shows it is wrong.
- No cell looked like a unit slip, so none is marked suspect.

## Vocabulary agent (re-map after the source-data re-read)

- **Only three values were new.** All earlier mappings, flags and edits still hold and were kept; their edits are already
  in the log, so only the three `preparation` terms below are new.
- **Suspension and adherent cells.** `preparation` held no term for a fraction of a culture, so I added *cell fraction of a
  culture* (top level) with *suspension cell fraction* and *adherent cell fraction* under it. They are child terms rather
  than one term with a text qualifier so that the h12s/h12a pair differs in a term. I did not map them to *RNA extract*:
  that the samples were lysed for qRT-PCR comes from the method, and no field is filled from another's text.
- **"adherent cells" has no synonym.** It is stated only by the header cell `Fig 4D.xlsx!Sheet1!H1`, and a synonym needs a
  quote from the paper's text, so it is mapped in `terms.yaml`. "suspension cells" is anchored in the Methods and now
  matched by code.
- **"percentage of alpha-actinin-positive cells"** → *marker-positive cells*, marker alpha-actinin; no population qualifier,
  since the Fig 2D file is a hiPSC-CM screen and that is carried by `cell_types`.
- **"day two" / "day four" are still flagged** (`placeholder`): the re-read kept the words. The flag kind is the nearest one
  on the list; what the reader is asked for is the day as the figure prints it ("day 2", "day 4").
