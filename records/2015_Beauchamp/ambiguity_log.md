## Record reader

- **Mostly qualitative paper.** Almost every result is an image or a sentence with no numbers or test. Only Fig. 3A (diameter brackets, n = 8, ***p < 0.001), the isoproterenol rates "40 to 70 beats per minute" and "six times" more live than necrotic cells are printed. I recorded the qualitative observations as measurement items, plus `stated_direction` where the text gives a direction. Most claim judgements are therefore *cannot judge* on support and replication.
- **cm_day_at_formation "day 32".** The supplier matures the cells "until day 32, at which point they are frozen", and the lab seeds them directly after thawing. I wrote "day 32" with a note and did not treat it as unstated. A cryopreserved product's day is not a culture day in the usual sense.
- **Differentiation fields stated by reference.** The fields from differentiation_factors through purity are `by_reference` to ref. 13 ("The details of the procedure were published previously"). The paper names no line beyond "iCell Cardiomyocytes", so cell_line holds that product name.
- **Hypertrophy medium.** Base medium (DMEM with Glutamax) and the stimuli (20% FCS + IGF-I) both differ from maintenance medium. I put the base in cm_medium and FCS + IGF-I in treatment. Code will see a confound (cm_medium + treatment), which is correct for this design.
- **Fig. 3C size comparison.** "2500 cells ... consistently higher ... compared with larger MTs" has no test. I wrote one `main effect`-form item, condition [2500] against reference [5000, 10000, 20000], with stated_direction up. The schema has no form for "one group against the rest, untested".
- **S2 caspase "no increase over culture time".** I wrote this as an `omnibus` item across the 1, 5 and 21-day groups with stated_direction none and no test, because no test is printed.
- **Fig. 3C time course.** The beat rate is plotted every 2 days over 30 days for each group. I kept time as a curve (day_of_measurement "every 2 days over 30 days"; the figures reader can use x) rather than one group per day, because no test runs along time.
- **Fig. 5D/E temperature.** This is a continuous ramp from 20 to 45 °C over four experiments. I made three groups: cold (22 °C), ramp (20 °C up to 45 °C) and return to normothermic. The steep increase is a measurement item on the ramp group, not a pair, because no pair is printed.
- **Reference groups not labelled in the figures.** "before caffeine" (Fig. 4E) and the pre-drug 60 s sequence (Fig. 5A–C) have no printed label, so their labels are mine. Fig. 4C/D/E and Fig. 5 show representative traces only: no n.
- **preparation for live MTs.** No sentence says "intact". I used "adherent MTs", worded from the Fig. 5 Methods sentence, for F4 and F5. For F3 (photographs, beat counting, live/dead) preparation is *not stated*.
- **Laminin-coated glass for calcium imaging** went to `other_conditions`, not replating_coating, because MTs are not replated cells.
- **Values only in figure images.** "5000 cells", "20000 cells" and the iso "15 min" appear only in raster figure labels, so their context anchors are `kind: unit`.
- **PE control set.** For the control I wrote treatment "without phenylephrine" (the legend says "with and without"). Ascorbic acid in the control is not stated, so the ascorbic acid factor stays unknown.
- **Abstract sentence "Contractile pharmacology was tested with several agents ..."** says what was done, not a finding, so I did not record it as a claim.
- **C24 quote** stops at a page break ("persisted for at least" | "1 month ..."). I quoted the part before the break so the subject is kept.
- **Supplement citation "(27)"** for the lysis buffer cannot be resolved: the supplement prints no reference list, and main-text ref. 27 is unrelated.
- **Suspected error.** The Supplementary antibody list reads "mAb to myosin light chain-2V (MLC2a, ...)", so an atrial antibody is labelled 2V. It is recorded on S1n_MLC2a.
- **Cross-references.** "(Fig. 3C, asterisk)" should be Fig. 2C, and the doxorubicin "(Fig. 5D)" should be Fig. 5C.
- **No model outputs.** There are no model or simulation outputs to leave out.

## Figures and data reader

- **F3AB (Fig. 3A, B): not read.** Fig. 3A is an embedded raster (main.pdf p. 6) of three mean bars (2500, 5000, 10000 cells) with upper error bars and two *** brackets; it plots no per-microtissue points, so the legend's n = 8 per group cannot be counted. Fig. 3B is photographs. Recorded under `no_points`.
- **No other source.** The paper has no released data files, and neither the main text nor the supplement prints the diameters in a table or in the text.
- **F5DE (Fig. 5D, E): not readable.** Fig. 5E (main.pdf p. 8) is part of one embedded raster image (~150 dpi native) plotting four experiments (squares, triangles, diamonds, inverted triangles, joined by lines) of beats per minute against bath temperature (20-45 °C). It does plot individual points, but markers of different series overlap each other and the lines (around 29-31, 33-35, 37-39 and 41-42 °C), so not every marker stands alone; no mean or bar is drawn. Under 02-audit (*Reading figures*) it is *not readable*; it is recorded under `no_points`, the only slot the schema offers, with the reason stated. A partial read of the markers that do stand alone was not attempted (the run code rejects raster points that are not all countable). Fig. 5D is representative displacement traces (22, 27, 35, 37, 43, 45, 38 °C) with no rate values. No text, table or supplement prints the rates; F5E_rate_temperature (n "four individual experiments"), F5D_cold and F5D_reversible stay without numbers.
- **Schema gap.** `figures.yaml` has `no_points` but no separate slot for "plots points, not readable (raster overlap)"; this unit's entry uses `no_points`.

## Vocabulary agent

- **Flags (4).** `time_point` "directly after thawing" and `temperature` "normothermic conditions" are words in quantity fields that are not declared states: flagged *placeholder* (no flag kind fits exactly; neither is a number). Two measures name two things each and are flagged *several measures*: "spontaneous Ca2+ release events and contractions" (F4D) and "Ca2+ transient decay and recommencement of spontaneous beating" (F4E_recovery).
- **Split request.** `cm_medium` "DMEM with Glutamax": DMEM mapped; GlutaMAX (Ala-Gln, a supplement) sent to `supplements`.
- **"without phenylephrine"** mapped to *medium alone, no added factor* (control "without phenylephrine"), not the state *none*, because ascorbic acid in the control is not stated.
- **Hanging drop platform.** Added *hanging drop microtissue* under *cell aggregate* rather than a `mold` qualifier, following the existing child *aggregates in stirred suspension culture*; a qualifier would have been equally defensible. MTs are moved to GravityTRAP wells after 4 days; the term covers that.
- **"microtissue diameter"** mapped to *cell aggregate diameter* with no synonym. The vocabulary already carries "MT diameter" as a synonym of *tissue width* (engineered tissues), which may draw future spheroid MT diameters to the wrong term.
- **"cells before seeding"** mapped to *dissociated cells*, whose definition says "separated from a tissue"; these are thawed supplier cells in suspension. No closer term exists.
- **"amplitude of MT motion"** kept on *image-based contraction amplitude* (metric: edge motion) because the units of the SoftEdge traces are not printed.
- **"global Ca2+ transient"** mapped to *calcium transient trace* (ΔF/F0, `expressed_as` % change); *synchrony of calcium transients* was the alternative, but the line scans are of single cells.
- **New measure** *indicator dye penetration into a tissue* (fluo-4, F4A) with a loose key (not a functional measure, so no treatment/genotype/disease_model).
- **Western blots (S1)** mapped to *presence of protein bands*, one protein qualifier each; EH-myomesin named the same way in staining and blot.
- **Record:** "sparks or wavelets" is the paper's own phrase for one kind of event, so not flagged as alternatives.

## Formula agent

- TXT3 "six times more calcein-AM-positive cells than necrotic cells": mapped to `ratio_def` (r = L/N); the reading "(L − N)/N = 6" (L/N = 7) is kept as a labelled alternative. "On average" leaves aggregation unstated (mean of per-MT ratios vs ratio of totals); counts and n are not shown, so code cannot check. The printed value is the word "six".
- F5A 40 → 70 beats per minute: the rate comes from 60 s motion-tracking traces in IonWizard; the methods do not say whether beats were counted per minute or the rate taken as 1/mean interval, so both steps are `no_formula` rather than `frequency_def` with unstated inputs. The spec lists "rates from periods" as derived, but gives no rule for a rate whose method is only a software name.
- Not written as derivations: Fig. 3C rates (counted for 30 s, plotted per minute — a unit conversion, with no printed values or readings); Fig. 4 ΔF/F0 (a stated normalisation, but no value is printed); Fig. 5E rates against temperature (not readable, no values). The spec does not say whether a derivation with no output value should be written; I left these out.
- No models used, so no assumption reports; no bounds applied (the ratio is not a fraction). No proposals.
