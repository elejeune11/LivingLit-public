## Record reader

- **Asterisks are only inside the figures.** Every quantitative panel is an ANOVA with a Tukey post hoc test whose
  pairs are drawn as asterisks in the image; the legends state the thresholds ("*: adjusted p-value<0.05; **: adjusted
  p-value<0.01") but not which pair carries which mark, and the figure text is not extractable. I wrote one item per
  pair the text or legend names in words ("passive force is significantly lower in all mutant cell lines"), with
  `p: significant, threshold not stated`, and one omnibus item across the unit's groups where the legend states an
  outcome collectively ("not significantly different between any groups studied"). A figures reader could later read
  the marks; nothing here presumes them.
- **Two supplement files with identical text.** `cronosmanuscript_supplement_final.pdf` and
  `circ_circulationaha-2018-039521_supp1.pdf` extract to byte-identical text (68 470 characters). I listed the
  journal-named file in `source.files` and the other in `source.not_used`; if they differ in some way text extraction
  does not show, that choice is wrong.
- **Method tables are not units.** Supplemental Tables 1–5 (sgRNA, genotyping primers, off-target genes, antibodies,
  qPCR primers) hold no measurement and no group. The spec says every table is a unit, but a unit with no evidence
  item would carry no contribution, so I left them out and name them here.
- **Quantities the paper states only as a span.** Calcium and nanopattern cells were "replated 23-32 days after the
  start of differentiation and imaged 21-28 days later": the day of measurement is a sum of two spans, so I wrote
  `day_of_measurement: not stated` for those units and kept the replating span in `cm_day_at_formation`. The same
  rule left `wnt_activation_days`, `wnt_inhibition_days`, `number_of_lines` and `purity` *not stated*, although each
  could be computed or counted from the protocol.
- **Which Cronos KO line each printed number belongs to.** The text prints "92.6 and 29.1 μN in Cronos KO", "468.6 and
  349.2 μN/mm2" and "642.7 and 260.4 μm/s" without naming the lines; I assigned them to Cronos KO-1 and Cronos KO-2 in
  the order the figures label the lines, and noted that on each item.
- **`disease_model` for the engineered truncation lines.** The lines are CRISPR truncations made to study titin, not
  patient lines, and the paper never calls them a model of dilated cardiomyopathy, so every group carries
  `disease_model: none` even though the introduction motivates the work with DCM.
- **Benchmark groups.** Fetal and adult tissue, the secondary-only control slide, and the reanalysed ChIP-seq tracks
  (Paige et al, ENCODE) are `native tissue` / `other study` groups carrying only what the source says about them.
  The secondary-only control is a staining control rather than a tissue of its own; `native tissue` was the closest
  kind.
- **Figure values I did not take.** Supplemental Figure 7F prints sarcomere lengths (1.77, 1.73, 1.67, 1.67 μm) as
  labels inside the panel. Which label belongs to which group can only be read from the panel's layout, so I left
  them for the figures reader.
- **The combined-value anchor.** `differentiation_factors` (Activin A + BMP4 + Chiron 99021 + XAV939) and
  `purification` (lactate selection + cytosine β-D-arabinofuranoside) are each stated across neighbouring sentences
  of one protocol paragraph, so no single quote holds the whole wording. I used the value's own `anchor` with a note
  naming the neighbouring sentence, rather than splitting the set or dropping a member.
- **Conflicts recorded, not resolved.** The Fig. 3 and Figure III legends label the fifth group "TTN-A−/−-1" twice;
  the main text says multinucleation was higher in TTN-Z−/− at 60 days while Supplemental Figure 7D says the fraction
  of multinucleated cells is not significantly different; Supplemental Figure 11 panel G carries significance marks
  the legend never describes. Each is a `suspected_error` on its item.
- **Preparation and mechanical load wording.** The paper never writes "intact tissue" or "auxotonic", so EHT force
  items carry `preparation: not stated` and `mechanical_load: flexible post` with the post stiffness as a qualifier;
  the micropost arrays are written the same way.

## Vocabulary agent

- **"Cronos KO" in `genotype`.** The Cronos knockout removes an internal TTN promoter, not a coding exon, and the lines
  still express full-length titin. There is no term for "isoform knocked out", so I mapped all three edited lines to
  `genotype:ttn_variant` and separated them only by the `variant` qualifier ("exon 2 (Z disk domain)", "exon 326
  (A-band region)", "Cronos knockout"). Two papers will meet on *TTN variant* even where the lesions differ in kind;
  a `consequence` qualifier is the only thing holding them apart.
- **`mechanical_load` of single cells on microposts.** The record writes "micropost array" in `mechanical_load` and
  `platform`. I mapped the load to `mechanical_load:auxotonic` (cells shorten against elastic posts) with the post
  stiffness as a qualifier, but the paper never uses the word, so this is my inference from the post stiffness.
  I added no synonym, because "micropost array" is a platform name.
- **"pacing" with no stimulus named.** The EHT methods say only "1.5-Hz pacing"; the calcium methods say "electric
  pacing". Rather than read the one into the other I added `pacing:paced_stimulus_not_stated`. It is a sibling of
  electrical and optical pacing, so EHT force will not match a paper that names electrical pacing — conservative, but
  it keeps the record's words.
- **Nanopatterns in two fields.** "nanopatterned coverslips" is the platform (new term under 2D culture) and "culture
  on nanopatterned substrates" is the maturation strategy (new term *topographic alignment cues*). The same surface
  therefore appears in two fields, as the field scopes require; neither value was split.
- **">1 nucleus" is not *multinucleated* as the vocabulary defines it.** `measure:multinucleated_cell_fraction` is
  defined as more than two nuclei, but Supplemental Figure 7D counts cells with more than one and 7E cells with more
  than three. I added `measure:cells_above_nucleus_count` with a `threshold` qualifier instead of forcing either
  into the existing term. This leaves two nearly duplicate families (fixed classes and a threshold), which a later
  checkpoint may want to merge.
- **Circular variance.** Labelled "circular variance of orientations" rather than the paper's bare "circular
  variance", so the value stays unmatched and carries the `structure: myofibrils` qualifier its standing key needs.
- **qPCR normalisation.** `expressed_as: fold` and `normalised_to: HPRT` come from the methods ("relative expression
  levels were determined using the ΔΔCt method with HPRT"), not from the figure legends; the legends state no scale.
  If the figures turn out to plot something else, these qualifiers are wrong.
- **"cross-sectional area" (Supplemental Figure 11G)** maps to `measure:tissue_cross_sectional_area` from the unit it
  sits in. I deliberately added no synonym, because the same two words name a cell's cross-section elsewhere.
- **Values I could not record.** None was flagged: every stated value was one context. "HS27a bone marrow stromal
  cells" got no synonym because the wording runs across a page break in the extracted text and no single quote holds
  it, so an identical wording in another paper will still reach an agent.

## Formula agent

- **Nothing is rebuildable.** There is no data.yaml or readings.yaml (figures.yaml is empty), and no deflection or
  cross-sectional area is printed, so all 26 derivations come out *cannot check*. Reading Figure 3B/3C,
  Supplemental Figure IIIA and XIG (cross-sectional area) would let code check Fig. 6C tension and the ≈10 % / ≈25 %
  ratios.
- **Implied cross-sectional areas (observation for code).** The printed means give F/σ = 193.4/939.6 ≈ 0.21 mm² (WT),
  92.6/468.6 ≈ 0.20 mm² (KO-1) and 29.1/349.2 ≈ 0.083 mm² (KO-2). The KO-2 area being about 40 % of WT may be what
  the unexplained significance marks on Supplemental Figure XIG show. A ratio of means is not a mean of ratios, so this
  is indicative only. The aggregation is not stated.
- **Max. twitch velocity is printed in μm/s.** The Results call it "maximum twitch force velocity" and the methods say
  kinetics "were obtained from the force profiles", but μm/s is the unit of post deflection rate, not force rate. With
  one constant k the two differ only by k = 0.95 μN/μm, so the conclusion is unaffected. I wrote it as `no_formula`.
- **≈10 % and ≈25 %: which TTN-Z−/− mean?** The text pools "TTN-Z−/− EHTs"; whether a is Z1, Z2 or the pooled mean
  is not stated. I wrote three labelled alternatives and kept a and b as not stated (the panels have not been read).
- **Force "normalized to cell size" (Fig. 3F).** The Results say "normalized for cell area" and Supplemental Figure VF
  measures cell size as the number of posts. The denominator is therefore not stated. I gave two alternatives.
- **Passive tension in Supplemental Figure XI.** The legend says only "passive tension". I took division by
  cross-sectional area from the parallel Supplemental Figure III legend and the axis unit (µN/mm²).
- **Calcium F/F0 with Fura-2.** The axes print F/F0, but Fura-2 is usually read as a 340/380 ratio, and the paper does
  not say which signal is used. I mapped F/F0 to ratio_def with both inputs not stated.
- **One derivation stands for sibling items.** Hooke's-law force for S3B (four pair items), F/F0 for the S6A pair
  items, and CytoSpectre circular variance for F6E/S7G are each written once, on one item, with a note. The gate keys
  a derivation to one item, and none of these has a value to check.
- **Gate gap.** An `item:` input with no group (F3C tension's F → F3B_force_omnibus) silently resolved to the item's
  only value, the "≈10 %" ratio, and fed it in as a force. The gate did not object. I switched it to a `derived:`
  input. Code could check that an item input's unit matches the library variable's dimension.
