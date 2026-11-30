## Record reader

- **Significance brackets read from images.** No figure has extractable text, and the paper prints no values in text or tables. Each nested bracket ("*" from one bar, or a sub-bracket, to another sub-bracket) was taken to print every pair between its two sides (e.g. Fig. 2b: {GFOGER, collagen} × {cRGD, FN} = 4 Tukey pairs). Endpoints of the ambiguous brackets (Figs. 1e, 3c, 3f, 6b–e, S7b–d, S9b) were found by scanning the rendered page in memory. Unsure: whether a nested bracket means "each vs each" or a pooled comparison. The schema has no form for "set vs set, not a main effect", so I wrote pairs.
- **Fig. 1c**: two asterisk brackets join points at mandrel speeds that are not printed (axis 0–3000 RPM, about 7 points). I recorded one measurement item with no pairs and logged it here. I did not invent speed groups.
- **Fig. 1e top bracket** spans 0.01 → 10.0 and has ticks at 0.01, 0.1 and 1.0. I read it as {0.01, 0.1} vs {5.0, 10.0}; the lower bracket is 1.0 vs {5.0, 10.0}. This is low confidence.
- **Fig. 6b**: one asterisk over a three-drop comb (glass, µCP, DVS). I recorded it as an omnibus item with "* p < 0.05" because no single pair is printed.
- **Bars with no mark** (Fig. 3d, 3e; Fig. S8c, although the S8 legend gives "* p < 0.05"): Fig. 3d and 3e are group measurements without a test. S8c became pairs with `stated_direction` from the Results sentence on costameres and `p: not stated`.
- **Labels printed in images became context, not values**: LAP concentration and elastic modulus (Figs. 5a, S5, S6a, S7a), alignment coefficient (Fig. 4a, S7), seeding density (Fig. 3a). They are substrate or platform qualifiers anchored `kind: unit`. Unsure whether the moduli (1.0/15.0/24.0 kPa) should also be values of an elastic-modulus item; I kept each fact in one place.
- **Fiber alignment and mandrel speed have no field.** I put them as `platform` qualifiers (alignment, mandrel speed, alignment coefficient). Adhesive ligand went in `replating_coating`. Fiber stiffness and LAP went in `substrate` qualifiers.
- **µCP lines substrate**: Methods say "PDMS coated coverslips"; Results say lines "on glass". I recorded PDMS-coated coverslips with a suspected_error naming the conflict.
- **day_of_measurement** is days on the substrate after seeding ("All studies were carried out for 7 days"), not days of differentiation. Fig. 1f's "Assess d37" would give day 37, but day 14/28 equivalents are not printed, so I used day 7/14/28 throughout and computed nothing.
- **cell_line**: the titin-GFP line is named only through ref. 34 and the "gift from the Seidman Lab", so it is `by_reference`. GFP-titin and connexin43-GFP are in `transgene`. Fig. S9 uses a different line (AICS-0053 cl.16), so cell_line and transgene sit in each unit, not the default.
- **Cell-free units** (F1c, F1e, S4a–c): I set every cell-culture field from the default to "not applicable" through item-level context overrides. Unsure whether item overrides of default fields are the intended mechanism.
- **pacing** for calcium imaging is "none" (the text says "spontaneous beat rate"). Fixed-sample items take "not applicable" for the measurement-condition fields.
- **Not stated / not used**: species (the paper never says human), purity, culture calcium, culture atmosphere (5% CO2 is given only for pre-imaging equilibration), mechanical_load (fibers tethered to rigid glass: a stated condition with no clean field value). The differentiation medium (RPMI + B27 minus insulin) has no field; I left it out.
- **Unit of replication**: all tests use fields of view across 3 tissues, from one representative replicate study (Methods). I judged replication "overstated" on most claims for this reason.
- **Suspected errors**: Fig. 5 legend swaps (c) and (d); Fig. 7g axis says ms but spans 0–0.6; Fig. S8 legend n wording ("n ≥ 12 fibers fields of view") and "* p < 0.05" with no marks drawn; µCP substrate conflict.
- **Movies S1–S5** are cited but not in the folder. No item rests on them alone, so `missing` is empty.
- **Fig. 7 title** ("Aligned fibrous matrices induce myofibril organization…") is judged against Fig. 7, which compares culture durations only.

## Vocabulary agent

- **No flags, no split requests.** Every unmapped value was one context or one measure.
- **"fibrous matrix" → electrospun fibrous scaffold** without a synonym: the phrase is broader than electrospinning (pull-spun and printed-fibre platforms exist). The reader's platform qualifiers (alignment, mandrel speed, alignment coefficient) were declared on that term. Because one wording is mapped once per paper, the cell-free F1c unit gets the same platform term as the seeded units.
- **"suspended networks" → cell-free material sample**, **"non-patterned" → monolayer**, **"live imaging" → live cells**: none got a synonym because each wording is generic. "Live cells" rather than "intact tissue" is a judgement: the paper calls the layers "tissues", but they are confluent layers on fibres or glass.
- **DVS** is a new root substrate term (dextran vinyl sulfone) carrying the LAP and stiffness qualifiers. Stiffness is a text qualifier because the record mixes "1.0 kPa" with "soft".
- **GFOGER and cRGD** are new replating_coating terms (siblings of GFPGER and GRGDS). The field's name fits poorly: these ligands are coupled to the fibres, not used to coat a replating surface. A person may want a "cell-adhesive ligand" field.
- **Coefficient of alignment** (Fig. 1c) is never defined in the text, so I added a root "derivation not stated" term rather than force it onto orientation index.
- **Connexin43 per cell (a.u.)**: mapped to protein fluorescence intensity (region: per cell). The paper does not say whether it is intensity or stained area.
- **Decay time level "90%"** comes from the record's definition (Fig. S1 image). It is not in the extractable text.
- **Peak-to-peak irregularity** maps to beat-to-beat variability with qualifiers (SD of the peak interval). I added no new term and no synonym, so the qualifiers are not lost when a later paper uses the same words.
- **Contraction correlation coefficient** is computed from calcium-flux traces, not motion. It became a numeric child of calcium-transient synchrony.
- **Reader check:** the µCP substrate (PDMS-coated coverslips vs "on glass") is still the reader's suspected_error; I mapped the Methods wording.

## Formula agent

- **Nothing to check.** The paper prints no value for any derived measure (bars only, no data.yaml, no readings.yaml), so no derivation names an `output`; every chain is *cannot check*. I wrote the derivations anyway to record how each measure is built (and the by-citation modulus for the completeness list).
- **One derivation per measure, not per item.** The record has 6–13 pairwise items per measure with one shared definition. I keyed each derivation on the measure's first item and named the siblings in a note. Unsure: the spec says "for every evidence item"; per-item copies would add about 60 identical, uncheckable entries.
- **Peak-to-peak irregularity → sd_def**: the divisor (n − 1 vs n) is not stated; given as an alternative.
- **Beat rate → ratio_def (beats / time)** from the words "beats per minute"; 60/mean interval (frequency_def) is a labelled alternative, which differs under irregular beating.
- **Contraction correlation coefficient → mean_def**: which region pairs are averaged (all 120 pairs of 16 regions, or each against a reference) is not stated; the Pearson step itself is by citation (ref35). Fig. S1 says "multiple regions", Methods "16".
- **No formula**: sarcomere alignment deviation (SD of a fitted Gaussian), elastic modulus (elastic-membrane model, refs 32–33 only), total vinculin area per cell ("per cell" ambiguous), cell density, area under the vinculin–height curve (integration rule not stated), coefficient of alignment (never defined).
- **Not treated as derived**: rise time, decay time to 90 %, FWHM, fiber diameter, nuclei per field, connexin43 per cell (no operation stated beyond "expression per cell").
- No proposals, no model assumptions (every entry used is a definition), no bounds (the only fraction, % Ki67+, has no printed value).
