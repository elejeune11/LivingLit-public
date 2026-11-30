## Record reader

- **PCA tables (Table 1, Table 2, S1/S2 Tables) and S1 Fig, Fig 4A.** "Every table is a unit" conflicts with "model outputs are not groups or items". PCA loadings, variance explained and the k-means elbow plot are computed from pooled tissues, not measured. I left them out: s001/s003/s004 are listed in `not_used`, and Tables 1–2 are not units.
- **Pacing during twitch measurements.** Methods say developed force and spontaneous rate were obtained "in the absence of field stimulation", but the Fig 4A legend says the PCA used "tissues paced at 2 Hz", and the PCA inputs include developed force, c50, r50 and p50. I followed Methods (`pacing: none` for F2 and F4B).
- **Asterisks between days.** Methods say asterisks mark differences between tissue types and † marks differences between days. Yet Fig 2B/F/G and 3B/D put asterisks on between-day brackets, and Fig 4B uses † for the same WT developed-force comparison that Fig 2B marks **. I logged these as suspected errors and used the paired t-test from Methods. One Fig 3B bracket ending is ambiguous (I read it as WT day 11 vs WT day 6).
- **Fig 1E significance.** The figure has an asterisk on day 6 and the abstract says "significantly", but the Results text says "tended to". I logged this as a suspected error. Fig 1 has no asterisk key, so I used the Methods threshold.
- **Isoproterenol (F3E).** I used two genotype groups with the dose range as a unit qualifier, not one group per dose, because the printed test (extra-sum-of-squares F) compares whole curves. The schema has no kind for CI bounds, so they are written as `value` with `_ci95_lo/_hi` names.
- **S2 Fig ANCOVA.** One p < 0.001 is printed for "both days". I wrote one interaction item per day with the same P.
- **Context words not in the paper.** `preparation` for intact-tissue function is `not stated`, because no sentence says "intact tissue". `mechanical_load` is `not stated` (the tissues sit on PDMS posts, but no load is named). `cm_day_at_formation` is `not stated` (it would have to be computed from day 30 + 48 h). `cell_line` is `not stated` (the lines are unnamed). `treatment: none` in drug-free units is my reading, not stated by the paper.
- **differentiation_factors.** No quote of 30 words or fewer holds BMP4, Activin A and IWR-1 together. I used the ContextObj's own `anchor` plus a note, so the gate's holds-check does not cover this value.
- **Frequencies 1.5 Hz and 3 Hz** appear only as axis ticks, so they are anchored with `kind: unit`.
- **Measurement calcium.** The Tyrode's solution prints "3.3 CaCl2" with no unit; I logged it as a suspected error.
- **n.** Fig 1E gives BRAF n = 4 while Figs 2 and 3 give n = 5. Fig 4B has no n.
- **Not recorded:** the paced control group in Fig 3F, the Fig 1D traces, and plotted-only values (left for the figures reader).
- **Claims and citations are not in this record.** Writing that section was interrupted and was not completed.

## Figures and data reader (unit S2)

- **S2 Fig B–C: no individual points.** The figure (raster image in pone.0146697.s002.docx) plots only group means (wild type open circles, mutant filled triangles) with standard-error bars joined by lines; no per-tissue points. Recorded as `no_points: S2`; no script, no readings. No released data file holds these values (the record lists no .xlsx/.csv).
- **Day-11 diastolic axis labels.** The tick labels read 0.5, 0.8, 1.2, 1.5 at equal spacing (steps 0.3, 0.4, 0.3), so the printed labels look rounded (likely 0.833/1.167). Not read, but any later reading of this panel must not calibrate on the 0.8/1.2 labels.
- **Frequency range.** The S2 legend says pacing "from 1-2.5 Hz" (panel A traces), while panels B–C plot 1–3 Hz; the record's 3 Hz groups rest on the axis tick only.

## Vocabulary agent

- **Flags and split requests:** none. Every unmapped value was one context.
- **Platform 'human engineered cardiac tissues'**: I mapped it to *tissue between two pillars* because the Results describe tissues that compact "around the PDMS posts" and measure force from post deflection. I added no synonym, because "engineered cardiac tissues" also names other formats. The reader could name the posts in the value.
- **'time to 50% contraction' (c50)**: the paper defines it as "time from 50% to maximal contraction", so it is *time to peak force* at level 50 %, not *time to partial contraction* (start to 50 %). The wording alone suggests the second meaning.
- **'50% twitch duration' (t50)**: this is the full width at 50 % (Fig 2A cartoon: c50 + r50). No existing term fit, since *contraction duration at a stated level* runs from the start of contraction. I added *twitch width at a stated level* under *twitch duration* and rewrote the older sibling's scope to name it.
- **Relative forces (Fig 3A, S2 Fig)**: `expressed_as: fold`, from the Fig 3A axis (1.0 at 1 Hz) and the S2 tick labels the figures reader logged (0.5–1.5). `normalised_to` is the force at 1 Hz, as in each legend.
- **'NBS media'**: the paper never defines it; it only cites the protocol [9,24]. I added an own term *NBS medium* in `cm_medium` with the synonym, so code now matches it there. In `measurement_medium` the same text maps to *culture medium as bath* with `medium: NBS media`.
- **'DMEM + HEPES'**: the existing *HEPES-buffered medium* is defined for an unnamed base, so I added *HEPES-buffered DMEM*.
- **disease_model**: I adopted MONDO:0015280 (cardiofaciocutaneous syndrome) as stated. MONDO:0007265 (CFC1, BRAF) is more specific, but the record does not state that subtype.
- **'formation of functional hECTs'**: I added the root measure *formation of engineered tissues* (categorical) with `criterion: functional`. The paper does not say what "functional" means.
- **Possible record issue**: in TXT1 (the second BRAF line), `disease_model` is *not stated*, but the Discussion counts "one line derived from a patient with CFCS". I left it to the reader.
- **Stromal cell 'CD90+ cells'**: mapped to CL *stromal cell*, following the paper's own words ("a cardiac stromal cell marker"). The paper also calls the population "fibroblast-like".
- **No synonyms added** for 'cross-sectional area', 'maximum rate of contraction/relaxation', 'live cell sorting' or 'CD90+ cells', because each would be broader than its term.

## Formula agent

- **Nothing can be rebuilt.** Every figure is bars or means without points, and there is no data file, so all 68 derivations are *cannot check* except for library form. The printed values (EC50, passive modulus) come from a sigmoid fit and a linear-fit slope, whose inputs are not printed.
- **Spring constant.** The only statement is "elastic beam-bending theory", with the method "as previously described [9,24]". The record holds no citations, so I could not write a `by_reference` input. I gave one `no_formula` step (alternatives: `cantilever_tip_stiffness`, point load below the tip) that every Hooke step takes k from. Whether all posts share one k is not stated.
- **Hooke derivations per item.** I wrote `F = k*x` on each force-derived item (F2 DF and ±dF/dt, F4B SyF and DiF): 14 copies with the same assumption report (both *not stated*). The spec has no way to write one derivation for many items.
- **t50 = c50 + r50.** This follows from the Methods definitions and the Fig 2A cartoon. The text states it only in words ("reflecting both shorter contraction … and relaxation phases"). I wrote it as a stated sum anchored there; it could be argued to be *not stated*.
- **F4B DF = SyF − DiF.** There is no DiF item for WT alone, so the WT groups take DiF from `F4B_DiF_interaction`.
- **Fig 3A relative force.** No sentence states the normalisation; only the axis ("Relative Developed Force") and the 1.0 value at 1 Hz show it. I wrote `r = DF/DF1` with anchor *not stated*.
- **Fig 3E normalisation conflict.** Methods say min–max (minimum 0, maximum 1); the legend says "normalized to baseline beating frequency"; the axis is "(%)". I wrote min–max with the baseline ratio as an alternative.
- **Excitation threshold.** Methods give a "voltage gradient" with electrodes 20 mm apart, and the axis is V/mm, but the legend says "minimum voltage". I mapped it to V/d (`ratio_def`) with printed d = 20 mm.
- **qPCR "relative to cTnT".** It is unclear whether this is a ratio of 2^-ΔΔCt values or cTnT used as the ΔΔCt reference. I wrote a ratio, with the other reading as an alternative.
- **Passive modulus.** The paper's slope of a linear fit over 5–10 % strain is written as the chord `ratio_of_differences`, with least squares as an alternative. The `linear_elastic_stress_strain` assumptions are reported with the 5–10 % quote. The CSA for stress is per tissue and not printed (F1E is other tissues).
- **p50 = t50·f** is stated, but p50 is not an evidence item (it is a PCA input only), so it is not recorded.
