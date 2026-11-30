## Record reader

- **Set values no single sentence states.** `differentiation_factors: "CHIR99021 + IWP4"` and the two drug sets of
  Fig. 7G/H (`"blebbistatin + verapamil"`, `"blebbistatin + flecainide"`) are each stated in two separate sentences, so
  no quote holds all the words of the value. The spec wants one anchor per stated value whose quote holds its words. I
  wrote them as context objects with their own inline anchor (which the gate accepts without the word check) plus a note
  naming the second sentence. A rule for a value anchored by two quotes would fit better than a note.
- **Day labels of the time courses live only in the figures.** Fig. 2B (days −2, 5, 7, 12, 14, 20, 24, 31), Fig. 2C
  (0, 5, 7, 14) and Fig. 3A (−2, 5, 12, 14) print their day groups on the axis only. I made each day a group and
  anchored the day values to the axis text with `kind: unit`. The same holds for the FACS percentages of Fig. 2C.
- **Fig. S8, S9, S10 have no unit.** Their qPCR time courses would need day groups, and only their captions
  (mmc11.docx) are in the folder — the figure images are not, so the days cannot be read. I left them out rather than
  invent groups; the claim about both lines rests on Fig. S11/S12 instead. Fig. S13B's per-sample DNA values are in the
  same position: the item carries the text value "less than 3%" only.
- **The acellular scaffold as a group kind.** The vdECM slice is processed human donor myocardium, not an engineered
  construct, and it carries no culture context. I gave the vdECM groups of Fig. 4 and Fig. S13 `kind: native tissue`
  so they inherit nothing; the cost is that the native-versus-decellularized pair is a value comparison with no contrast.
- **Which line Fig. 7I was run on is not stated** (the legend says only "the indicated markers"), so `cell_line` is
  *not stated* for that unit. The same for the strain unit (Fig. S14): the main text says "hPSCs-CLCs"; only the Video
  S9/S10 captions say mCherry-CLCs at day 24, which is where `day_of_measurement: "day 24"` comes from.
- **Matrigel against vdECM is an aliased confound.** Platform (monolayer / cardiac graft), substrate and
  `cm_day_at_formation` all change together; code labels all 21 pairs confounded and aliased. That is what the paper
  varies, so I wrote each field as stated and left the labelling to code.
- **`preparation` is mostly *not stated*.** The paper words fixation ("fixed in 2% paraformaldehyde") and the FACS
  disaggregation, but never how the qPCR or the optically mapped samples were prepared, so I wrote *not stated* rather
  than inferring "lysate" or "intact tissue".
- **`insulin_day` and `number_of_lines` are *not stated*.** B27-minus-insulin is replaced by B27 on day 5, and the
  lines used are named per unit, but neither is stated as such; both would have to be computed from other statements.
- **Qualitative immunostaining panels are items.** Each marker of each immunofluorescence panel is one measurement item
  with no values, so that claims about marker expression can rest on something. This makes 60 of the 95 items
  measurements with no numbers; a lighter form for "shown, not measured" would help.
- **Not recorded:** the introduction calls MYH6 "an important transcription factor essential for cardiac muscle
  contraction", which is wrong (MYH6 is a sarcomeric myosin), but it is a background statement, not a value, item or
  claim of this paper, so there is nowhere in the schema to flag it.
- **MYL7** is named in the text as analysed with the other cardiac genes but has no panel in Fig. 3A (it may be in the
  missing Fig. S8). I did not write an item for it and did not call it a cross-reference, since the sentence cites both
  Fig. 3A and Fig. S8.

## Figures and data reader

- **Fig. S13 (unit S13): no script.** The figure image is in the folder after all: it is embedded in `mmc11.docx`
  (`word/media/image30.tiff`, placed just before the Fig. S13 legend). Panel A is immunohistochemistry (actin, desmin,
  Col IV) with no numbers. Panel B is not a plot but a printed table, so I wrote `no_points: S13` and no reading.
  As printed in the table (decimal commas; transcribed from the image, to be checked by the record reader, not stored
  as a result): sample #56 (age 66, M) left ventricle INITIAL "4280,09 ng/mg", DECELLULARIZED "114,53ng/mg";
  sample #60 (age 72, M) "2349,37ng/mg" and "54,46 ng/mg". These give n = 2 per group for S13_DNA (s_native,
  s_vdecm) and are consistent with the text's "less than 3%" (about 2.7% and 2.3%). Record correction needed: the
  S13_DNA note ("whose image file is not in the paper's folder") is wrong, and the printed per-sample values could be
  recorded as table values.
- **Fig. S8, S9, S10 images are also embedded in mmc11.docx** (images 25–27 by document order), contrary to the record
  reader's note; their qPCR time courses could be given units if wanted.
- **Embedded workbook** `word/embeddings/Hoja_de_c_lculo_de_Microsoft_Excel1.xlsx` holds only the qPCR primer table
  (gene, forward, reverse, reference); no group values.

## Vocabulary agent

- **`ES4` has two exact Cellosaurus hits**: `CVCL_1200` (label ES4) and `CVCL_C771` (ESe014-A, Spanish registry,
  synonyms `ES[4]`/`ES4`). I took `CVCL_C771` because the paper says the line came from the Banco Nacional de Lineas
  Celulares and the supplement spells it `ES[4]`. This is a judgement, not a stated accession; if it is wrong, every
  `ES4` mapping of this paper is wrong. I added `ES4` and `ES[4]` as synonyms of `CVCL_C771`, which will also catch a
  future paper meaning `CVCL_1200`.
- **`FiPS#1` is not in Cellosaurus** (searched `FiPS#1`, `FiPS1`, `FiPS 1`, `FiPS4F1`; the Spanish FiPS lines there all
  carry a disease or donor prefix). Added as the own term `cell_line:garreta_fips1`.
- **`ES4 mCherry_MYH6`** is the TALEN-targeted clone, not a line of its own: I mapped it to the parent line and let the
  new transgene term `transgene:mcherry_myh6_knock_in` carry the reporter. Two papers using different clones of one
  line will therefore compare as the same `cell_line`.
- **`mCherry fluorescence`** has no good measure term. I used `measure:reporter_activity`, whose definition says
  "driven by a stated pathway or response element" and "usually divided by a constitutive control reporter"; here it is
  a knock-in locus reporter read qualitatively from images. A term for a knock-in reporter's signal may be wanted.
- **`DAPI nuclear staining`** is a DNA stain, so neither `measure:protein_staining` nor the quantified
  `measure:dna_staining_intensity` fits. I mapped it to `measure:histological_organisation` with the feature
  "nuclei stained with DAPI" (question 6, the broader term).
- **`maximal strain capacity`** (ratio of elongation in the direction of maximal contraction, from 500 fps movies) went
  to `measure:contraction_motion_amplitude` with the metric as a qualifier, not to `measure:contractile_shortening`
  (which is shortening as a fraction of resting length of a whole tissue).
- **Two drug items are relative values, not measures**: "reduction of Ca upstroke by verapamil" and "reduction of
  conduction velocity by flecainide" map to the base measure with `expressed_as: % change` and a `normalised_to`
  naming the pre-infusion state, per the relative-measure rule. No `relative_*` term was added.
- **Flags (2, both *not a context*)**: `time_point` "verapamil infusion" and "flecaidine infusion". `time_point` is a
  quantity field and holds no words; these name a drug phase, and the drug is already in `treatment` of the same unit.
  They are not *two fields in one*, because the two fields agree. The record reader may want a field or a group label
  for "during drug infusion" instead.
- **One split request**: `cm_medium` "RPMI/B27" names a supplement as well; the paper's `supplements` value already
  names B27, so nothing is missing — the request only records that the words belong to another field.
- **`penicillin-streptomycin`** is the sold mixture: mapped to both ChEBI ids, and not added as a synonym of either,
  since a synonym may not be broader than its term. The hyphen is not a separator, so the whole value needs a mapping.
- **`gelatin`** (F1C mesoderm and endoderm) is a coating of glass chamber slides, which the existing
  `substrate:gelatin_hydrogel` excludes, so I added `substrate:gelatin_coating`. `adherent colony` likewise became
  `platform:stem_cell_colony` under 2D culture rather than being mapped onto `monolayer`.
- **Not recorded**: nothing stated was left without a term or a flag. The record's `S13_DNA` unit prints DNA per dry
  tissue mass but no `expressed_as`/`normalised_to` on the measure wording, so I left both out and let the values carry
  them.

## Formula agent

- **3.78-fold strain (S14_strain.strain_fold).** Mapped to `ratio_def` on the two printed means; code rebuilds 15.53/4.21 = 3.69 (interval 3.68–3.69), inconsistent with the printed 3.78. The paper does not say whether the fold is a ratio of means or a mean of per-graft ratios (unpaired groups, so the latter is unlikely); observation for code, not a correction.
- **Conduction velocity (F7C).** No CV formula is printed; "wavefront propagation conduction velocity" was treated as a named quantity and mapped to `conduction_velocity_def` with every input not stated. Distances, activation times and the MATLAB method are not given.
- **Flecainide reduction (F7H).** "reduction of the conduction velocity ... 63 ± 9%" read as a relative decrease (CV0 − CV)/CV0 (`relative_decrease`). The pre-drug CV is left not stated rather than pointed at the Fig. 7C values: the paper does not say they are the same recordings.
- **Verapamil (F7G).** The legend says "reduction of Ca upstroke time", the text "reduction of the upstroke velocity"; absolute or relative is not stated, so no formula, with both alternatives labelled.
- **qPCR (F2B, F3A, F7I; 22 items).** The record calls them fold changes, but the RT-PCR methods name no reference gene, calibrator or 2^-ΔΔCt; no formula. No readings exist, so nothing could be rebuilt anyway.
- **FACS percentages (F2C).** Gate shares with no counts; no formula, `fraction_bounds` applied to every printed percentage. The negative-gate values are the complements of the positive ones, but no formula is stated for that, so no complement derivation was written.
- **Residual DNA (S13_DNA).** "less than 3%" read as vdECM DNA / native DNA (`ratio_def`); inputs are only in Fig. S13B, which is not in the folder.
- The spec's rule "formula not stated → no_formula" sits uneasily with "a named operation is a stated formula" when only the quantity is named (CV, % reduction); I used the library where the name fixes the formula, and no_formula where it does not (verapamil).
