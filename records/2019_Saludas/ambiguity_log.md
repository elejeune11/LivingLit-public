## Record reader

- **Empty `default_context`.** Two units (TXT1, TXT2) measure microparticles with no cells, and the in vivo units have an
  MP-only group, so every culture field is "not applicable" somewhere and nothing holds paper-wide. The schema forbids a
  default field being set again in a unit or group, so I left `default_context` empty and wrote every field per unit or
  per group. Correct by the rules, but it makes the record long and repetitive.
- **Microparticle-only units.** Particle size and ζ potential are printed measurements with no cells. I recorded them as
  units (TXT1, TXT2) with the microparticles as groups and the coating in `substrate`; no field really describes "the thing
  measured is a material, not cells". The alternative was to omit them, which would drop printed values.
- **Host animal against cell context.** In vivo, the cells are human and the heart is mouse. I set `species: mouse` for the
  cardiac-function and morphometry units (the measured object is the mouse heart) and `species: human` for Fig. 5 (the
  measured object is the human graft). The mouse strain, sex and age and the coronary ligation are in `other_conditions`;
  `donor_age` is about a donor of native tissue or a patient line, so the mice's 8–12 weeks is not in it.
- **In vivo "treatments" in `treatment`.** The paper calls "MPs coated with PDL and collagen" and "hiPSC-CM-MPs" treatments,
  but they are not drugs, and the field adopts ChEBI. I used `treatment` because the comparison varies them, and the
  presence of cells is also carried by the cell fields ("not applicable" in the MP group), which makes every in vivo pair a
  confound by code. That is faithful: the MP group has no cells, so the pair cannot be a single-field contrast.
- **`preparation` wordings.** I had to word preparation from quotable sentences: "Fix & Perm kit" (FACS), "RNA extraction
  with TRI Reagent" (qPCR), "mechanically dissociated cells", "paraffin-embedded serial sections". For echocardiography in a
  live mouse I wrote "not applicable"; no field names an in vivo measurement.
- **`insulin_day`, `cm_day_at_formation`, `day_of_measurement`, `number_of_lines` left not stated.** The Methods give
  durations only, and Fig. 1A draws a timeline (Day 0/3/10/15/23/25) that is figure text; computing a day from durations is
  forbidden, so these stay not stated. The figure's days are for the figures reader.
- **Spread for the microparticle values.** Fig. 1's legend says S.D., the Methods say means ± S.E.M. for the paper, and the
  particle-size and ζ values are in running text with no stated spread. I took the Methods' S.E.M. with
  `spread_source: methods`.
- **Significance without a printed P.** The Alamar Blue 1.7-fold increase is called "significant" with no P; I wrote
  "P < 0.05 (Methods)" from the paper-wide threshold. The 1.99-fold value at 4 days carries no significance word at all, so
  its P is "not stated".
- **Two-day comparisons with no numbers.** "After 2 days, no differences could be found ... for any of the functional
  parameters" is one sentence covering four measures; I wrote four items with `stated_direction: none` and that sentence as
  the anchor, since values exist only as bars.
- **Values I did not take.** The FACS histogram prints "cTnT+ 93,1" inside the image, and Fig. 1C, Fig. 3 and Fig. 4 plot
  bars whose numbers (except those printed in the text) exist only in the figures. Left to the figures-and-data reader.
- **"Data not shown".** "MPs alone were able to improve cardiac output and stroke volume (data not shown)" is recorded as a
  claim resting on nothing (presence: does not follow); there is no item for it.
- **Quote extraction.** Both extractors render ±, <, > and × of this PDF as "6", ",", "." and so on, so no quote I kept
  contains those signs; several anchors are shortened to the part of the sentence that survives extraction (e.g. the
  paracrine claim, which is split by a page break).

## Vocabulary agent

- **FAC matched to two measures by code.** "fractional area change (FAC)" matches both `measure:fractional_area_change`
  (tissue area strain, synonym "fractional area change") and `measure:lv_fractional_area_change` (synonym "FAC"). Here it
  is the echocardiographic LV FAC only. Edits only add, so I cannot move the synonym; the re-map checkpoint or a person
  should resolve it. Not stored, since code matches it.
- **Flags, several measures (4):** the two multi-gene qRT-PCR items (pluripotency: NANOG, POU5F1, SOX2; cardiac: eight
  genes), "a-sarcomeric actinin staining and nucleation" (sarcomere organisation + mononucleation) and "presence and
  morphology of transplanted hiPSC-CMs" (engraftment + morphology). Each needs one item per gene or per measure.
- **Split request:** F2A `platform` "ultra-low cluster flat-bottom sterile polystyrene plate" names the vessel, which belongs
  in substrate (low-attachment plate). Platform mapped to a new term, *suspension culture in a low-attachment well*; whether
  cells on MPs should instead be microcarrier culture is a judgement I left to the stated words.
- **Coated-MP substrate values** ("coating with 30 μg/ml collagen and 100 μg/ml PDL") are mapped to the coatings only
  (collagen coating + new poly-D-lysine). The PLGA MPs they coat are not in the value, so they are not added. The Fig. 2
  legend says collagen type I but the value does not, so I used *collagen coating, type not stated*.
- **In vivo treatments:** "MPs coated with PDL and collagen" and "hiPSC-CM-MPs" got own treatment terms (intramyocardial
  microparticle injection; intramyocardial injection of cells adhered to microparticles, under intramyocardial cell
  injection). ChEBI has no PLGA class.
- **Possible record issues:** F5 sets `species: human` while F3 and F4 (same mice) say mouse. The grafted cells are human, so
  the field is ambiguous for histology of a human graft in a mouse. The F2B title says "hiPSCs" for hiPSC-CMs (the paper's
  own wording).
- **New measure:** "number of viable cells (Live/Dead staining)" is a count judged from images, so I added *number of live
  cells by live/dead staining* under cell viability instead of reusing that fraction term.
- ESV/EDV are mapped to LV volumes without adding "end-systolic volume" as a synonym, which would be broader than the LV term.

## Formula agent

- **LVEF as a named operation.** The paper names LVEF, ESV and EDV but gives the echo method only by citation (Benavides-Vallve et al., 2012). I mapped LVEF = (EDV − ESV)/EDV to `relative_decrease`, treating "ejection fraction" as a named formula (like "fold change"). If the spec means a cited echo method makes this `no_formula`, the two LVEF derivations should be dropped. The alternative I labelled is that the Vevo 770 computed LVEF from another view or model than the printed volumes.
- **LVEF rebuilt from group means (code: inconsistent).** (111.80 − 63.16)/111.80 = 43.5 % against a printed 41.25 %; (142.70 − 96.95)/142.70 = 32.1 % against a printed 33.21 %. Aggregation is not stated. The mean of per-sample EF can differ from the EF of the mean volumes, so this may not be an error in the paper. Code could not run the mean-of-per-sample alternative (no per-sample data). The gap goes in opposite directions in the two groups.
- **FAC, infarct size, engraftment and survival fold** are stated formulas, but their inputs (areas, counts, survival values) are not printed. All are *cannot check*. For engraftment the denominator, 150,000 injected cells, is printed. For infarct size it is not stated whether areas were summed over the 12 sections or the per-section percentages averaged (labelled alternatives).
- **Survival fold, text against abstract** (1.7 against 1.70; 1.99 against 1.99). I wrote one derivation per printed value. The "survival calculated following the manufacturer's instructions" step comes before them; it is cited only and has no printed value, so I did not write it as a derivation.
- **2^-ΔΔCt (F1C).** The method is named, but the calibrator sample is not, and no Fig. 1C values are recorded. The derivations have no output. Both efficiency assumptions are not stated.
- The 2-day echo items (F3_*_2d) have no printed values, so I wrote no derivations for them. The inclusion criterion "LVEF below 45% at day 2" is a threshold, not a derived value.
- Audit note (not mine to fix): code reports the unit 'μl' as "not known; used as printed" for ESV and EDV.
