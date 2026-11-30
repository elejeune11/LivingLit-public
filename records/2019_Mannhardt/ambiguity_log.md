## Record reader

- Isometric/auxotonic and flexible/fixed post (F2ac, F4a, F4b, F4c, S6): no field holds load *during the measurement*; `mechanical_load` is load during culture, and the canula is inserted for the measurement (paired tests). Kept as group `other_conditions`, not squeezed into `mechanical_load`. Consequence: code finds no contrast for these pairs. Wanted: a measurement-load field.
- F2df: video-optical and piezo differ only in method, not context. T1/T2 are one measurement item per method; the printed paired test (ns) sits on each.
- F3a, F3c, S6: the drug pair differs in treatment and in time_point (baseline / after incubation); both are stated. S6 prints no exposure time, so time_point is not stated after isoprenaline.
- S5: singlet and burst peaks are phases of one EHT, set apart by `other_conditions`. S5B is an image-only table, transcribed peak by peak from an enlarged image (43 rows); the legend's "three singlet" / "burst of 40" fixes the split (rows 1–3 / 4–43), although the fourth peak is spaced like a singlet.
- S3: only the displayed means (decimal commas as printed) are recorded, not the scrolled list of single peaks; whether they cover the 15 peaks of the legend is assumed. S1, S2 and S4 carry no item (layout, traces without numbers, formula); the S4 formula is for the formula agent.
- Species of F1, S3, F5 and TXT1 is not stated, so all cell fields are not stated there.
- 24-well EHTs outside TXT1 are worded "strip-like EHT" (Abstract); TXT1 prints "24-well EHTs".
- Spread: Methods say data in the text are mean ± SD, legends mean ± SEM; text values are recorded as SD (methods). The TXT1 patch value looks like an SEM of the perfused group in Fig. 5f (suspected error).
- Temperature: 37 °C is stated only for culture/incubator, so `temperature` is not stated. `pacing` is not stated anywhere.
- `preparation`: "living EHT" is worded from the Fig. 1b legend; used for the whole paper because every measurement is of contracting EHTs.
- Human iPSC protocol is stated only by citation: differentiation_factors, hipsc_medium and hipsc_coating are by reference ("growth factor-based" names no molecule); the Wnt, insulin and confluency fields are not stated.
- Seeding density is printed with a superscript (10⁶), which text extraction flattens to 106; written 10^6.
- F5f: text says "larger currents", the panel plots charge; the axis is followed. "Intervention" is the perfused group (legend). Perfusion is put in `maturation_strategy` (control: none), although the paper frames it as functional improvement.
- Fig. 4 and 5 asterisks have no printed threshold; S6 defines only *, so ** has none. Pairs without a mark have P not stated.
- Text wording of isoprenaline medium is "modified Tyrode's solution", legends "protein-free Tyrode's solution"; the legends' wording is used.

## Figures and data reader

- F2df: Fig. 2f (T1F, T1C, T2F, T2C) is a raster panel of bars with SEM error bars and no individual points; recorded as `no_points`, no script. The only points are in 2e (charge against force), which do not give T1 or T2. No counts to compare with the printed n = 8.
- Fig. 2f prints two axes, T1 (left) and T2 (right), both 0.00–0.15 s.

## Vocabulary agent

- `contraction peak` (F2d_overlay): flagged *several measures*; the panel overlays charge and force. One item each would map (contraction-induced charge, force trace).
- `charge` and `charge amplitude` share one new measure: F5f and TXT1 print "charge" for what the methods call the amplitude, while F1c is the whole curve. `charge` alone is too generic for a synonym, so it is mapped. Charge is not mapped to twitch force, although the paper treats it as force.
- T1/T2: level 80% is taken for every item (Fig. 2 legend, Fig. 4 axes, Fig. S3 legend "80% from peak"). The paper does not say whether 80% means 80% of peak height or 80% of the way down; T1 is mapped to time to peak force from that level. Comparisons with other papers' relaxation to 80% rest on that reading.
- `neonatal rat cardiomyocytes`: CL:0000746, not CL:0002495 (CL's synonym "neonatal cardiomyocyte" sits on *fetal* cardiomyocyte; donors are postnatal) and not ventricular (CL:2000046), since the stated value does not say ventricles. The record could word it "ventricular".
- `patch-like EHT`: mapped to tissue patch on flexible poles; the T beams are only "slightly flexible" silicone. No synonym: the wording does not say how the patch is held.
- `strip-like EHT`, `24-well EHT`: two-pillar tissue; one post is a (stiff) piezo-bending actuator in most units, two silicone tubes in F2ac. No `posts` qualifier, because one mapping serves all units. No synonyms: the wordings do not state two posts.
- `continuous perfusion`: new root term, not a kind of dynamic culture, whose definition is free-floating constructs in moving medium; the synonym is as general as the paper's phrase.
- Burst and pause durations: new root measures; arrhythmia episode duration covers sustained, induced episodes and the paper calls the bursts typical of rat EHT.
- `early aftercontractions`: arrhythmic event in a recording (event qualifier), not early afterdepolarisations, which need action potential traces.
- `1/(T1+T2)`: not a beat rate although shown in Hz; new measure.

## Formula agent

- **Decimal commas (S3), for code:** `numbers.py` drops commas as thousands separators, so S3's 0,134 s is read as 134 s (all five S3 values are off by 1000 wherever they are parsed). With its output named, `S3_invT.inverse_sum` came out falsely *inconsistent*, so the output is left out; its unjudged rebuilt value (0.0034965) is wrong for the same reason. By hand 1/(0.134 + 0.152) = 3.497, interval 3.484–3.509, which holds the printed 3.491 Hz.
- **Figure S4 not read:** it holds the force formula, but the supplement (.docx) could not be opened in this session (the extraction commands needed approval). `F2c_force.force` is `no_formula`, stated by citation; no cantilever entry or assumption report was mapped, because the paper's own equation was not seen. Needs a rerun with the supplement readable.
- **S6, F2f, F4a, F4b, F5f carry no values or readings** (F2f has no points; the others have no figure script), so the % of baseline steps and the method differences cannot be rebuilt.
- S6 and F4c name their groups differently (`auxotonic_iso`/`auxotonic_bl` against `auxotonic`). An `item` input uses the derivation's own group, so x and x0 both point at one S6 item and only the note tells them apart.
- Charge is the integral of the current: no library entry covers an integral over a trace, so the nine charge derivations are `Q = S` with `no_formula`. A proposal was not made: no sampled currents are recorded, so it could never be evaluated.
- "Multiplied by the factor 2" (Results 3.2) is not written as a derivation: no item reports a force from the piezo system, and the paper does not say whether any printed charge carries the factor. Observation: the factor is justified by a reduction of 44 ± 7%; a factor from that mean is 1/(1 − 0.44) = 1.79.
- "Half the contraction force" (legend) and "44%" (text) are two statements of one reduction; only the 44% is a value.
- Aggregation of the % of baseline values is not stated. 'Respective baselines' suggests per-EHT percentages, but is not taken as a statement of it.
- 0.83 as both R2 and Pearson's r: not a derivation, since the paper states no relation between them; already a suspected error in the record. `fraction_bounds` is applied to the R2.
- T1 and T2, video against piezo (F2f): the paper states only a paired test; it is written as a difference, the usual reading of a paired t test.
- cm_medium is DMEM by composition; the paper's name "EHT medium" is the generic term and is not used.
