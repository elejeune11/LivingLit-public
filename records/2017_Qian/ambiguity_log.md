## Record reader

- **Device-only units (ST1, ST2, S2, S3, S11).** The paper characterises bare IDE structures in a conductivity standard with no cells. Every table is a unit, so I recorded them, with cell fields `not applicable` and the IDE structure as a `platform` qualifier (`IDE`, `structure: A`…). No field holds "electrode geometry"; a qualifier was the closest fit. Because cell fields differ between device units, the hiPSC units and the rat unit, `default_context` is empty and every unit carries the full context.
- **Table S1 is design parameters, not measurements.** I recorded them as items anyway (one per column, `kind: value`/`count`, noted as design), since every table row is to be recorded. Fig. S11's comparison table is the same mix (design values plus a measured transparency).
- **Calculated cell constants (Fig. S3b) are theory, not measurements.** I left them out as model outputs. I kept the printed "deviation from theory (%)" as an item, because the ESI text prints A's deviation as 40% and the table prints 39. That disagreement is logged as a suspected error and as two values.
- **Simulations (Fig. 5e, Fig. S10, ESI cardiac simulation) are left out as model outputs.** Note for whoever reads them: the text says simulated rate went from 0.6 Hz to 1.1 Hz, but the Fig. 5e label prints f=1.2 Hz (Fig. S10 cell 1 also shows 1.2 Hz). The "~90% of cases" pacemaker change is also simulation. The claim C_sim_rate is recorded with nothing to rest on.
- **Fig. 5d colour-bar maxima (31 ms, 26 ms) and Fig. 3d (25 ms)** are map scales; the paper never calls them a total activation time. Not recorded.
- **Wash-out group (F4).** Pre-drug, blebbistatin and wash-out are before/after states of one tissue. I put the drug in `treatment` and the wash-out in an `other_conditions` entry (treatment `none`), rather than adding a `time_point`. A `time_point` would have made every drug-versus-pre pair a confound. So code sees wash-out and pre-drug as identical in fields.
- **DMSO vehicle.** Drugs are dissolved in 0.1% DMSO, then diluted to an unstated final concentration. It is not added to `treatment` (incomplete set, unknown dose); it is noted here only.
- **Temperature.** "we recorded contraction after temperature was stabilized to room temperature" is a general statement. I applied it to the impedance (contraction) items of F2d, F4 and F5 through unit or item context. The MEA items stay `not stated`.
- **F2bc pre-seeding group** is the blank device before cells, but as an engineered group it inherits the unit's cell context. The schema has no "no cells" group kind.
- **Plateau 70–80 Ω** is printed for the stable period "through DIV-9" and attached to group DIV9. No printed group spans DIV-2 to DIV-9.
- **Cell source.** The paper names only the vendor (Cellular Dynamics International), not the line. `cell_line` is `not stated`, and the vendor is a `cell_types` qualifier `source`. "High-purity cardiomyocytes" has no number, so `purity` is `not stated`. "Majority ventricular-like" with atrial and nodal cells present is qualitative and goes in no field (composition `not stated`).
- **Pacing.** Methods describe 0.2 Hz, 4 V pacing, but the text says it was "not used for hiPSC-CMs". hiPSC units therefore have `pacing: none`, and the pacing parameters sit only in the rat unit (TXT3, movie S#3).
- **Representative data.** None of the cell experiments states n, a test or a P. All directions come from single representative recordings, so most claim judgements are `cannot judge` on support and replication.
- **Literature comparisons.** CV 3.5–20.1 cm/s [26–28] is an other-study group (F3/lit). The agreement of R and C with "previously reported values" [22] prints no literature values, so it is judged cannot judge.
- **Missing:** movies S#1–S#3 (TXT1_onset and TXT3_pacing rest on them).

## Vocabulary agent

- **Device-only units.** About half the items (ST1, ST2, S2, S3, S11) are design or cell-free electrical properties of the electrodes, not cell measures. I added generic device measures (electrode dimension, element count, area, overall dimension, transparency, trace/solution resistance, circuit capacitance, constant phase element and its exponent, cell constant) with keys on `platform` and measure qualifiers. Putting "IDE" (no cells) under a new `platform:cell_free_electrode_structure` is a judgement call. The spec does not say how to treat design parameters that are recorded as evidence.
- **"chip" vs MEA culture.** I added `platform:mea_ide_chip` because the chip combines an MEA with interdigitated electrodes. "chip" itself was not added as a synonym because it is too generic. I added `platform:ide_well_plate` for RTCA CardioECR rather than reusing single-electrode sensor plate, which has one electrode per well.
- **Preparation "monolayer".** Mapped to live cells, with a split request sending "monolayer" to platform. The value names a culture format, not a preparation, so the reader may want to write `live cells` instead.
- **time_point "prior to seeding"** was flagged *not a context*: a quantity field with no number and no declared state. The group is the blank device, so it belongs in cell_types/platform, or as the `baseline` state.
- **"tissue morphology and beating phenotype"** was flagged *several measures*.
- **Beat rate from field potentials.** "field potential firing rate" was mapped to contraction frequency (beat rate), following the vocabulary's mapping of MEA beat period to inter-beat interval. Blebbistatin in this paper decouples electrical and mechanical rates, so a separate electrical-rate term may be warranted at the re-map checkpoint.
- **"cell size" 20–50 μm** was mapped to cell length. No general cell-dimension term exists, and "cell size by a proxy signal" does not fit.
- **"contraction peak width"** was mapped to the broader twitch duration because the level is not stated. **"contraction recording"** (recordable on geometries B–D but not A) was mapped to recording signal quality.
- **"gold" substrate** was mapped to gold electrode without a synonym, because "gold" alone is broader.
- **Cell types.** CL has no class for primary or species-specific cardiomyocytes, so "primary rat cardiomyocytes" was mapped to CL:0000746 with a split of "rat" to species, which already agrees.
- **Possible record issue.** S2_baseline_trend records plateau frequencies (kHz) under the measure "baseline impedance". Those values are the frequency range of the plateau, not impedances.

## Formula agent

**Code gaps that make verdicts wrong here (for the orchestrator):**
- **Units.** `numbers.SI` does not know Ω/Ohm, kHz, nF, pF, μS cm−1 or 1/cm, so electrical inputs are "used as printed". Two cases:
  - F2bc_C is rebuilt as 6.735e-06 against 6.7 nF and flagged "constant factor 1e-06". In SI, 1/(2π·278 kHz·85 Ω) = 6.74 nF, which agrees with the printed value.
  - S3_measured_K (Ω × μS cm−1 against 1/cm) is off by a factor of 1e6. In the deviation chain, Kc comes out in 1/m (from μm) while Km stays in 1/cm as printed, so every dev_* is rebuilt as about 99 % and judged "inconsistent".
- **Numbers grouped with a space.** `parse_number('144 100')` gives 144, and the same happens for '8 582' and '1 238' (Table S2 Rs). S3_measured_K.K_A–K_C are therefore rebuilt from 144, 8 and 1 Ω.

**Judgements:**
- **Stated formulas rearranged.** Rs = K/σ and 2πf*RC = 1 were written with the output on the left (K = Rs·σ, C = 1/(2πfR)) so that code can rebuild them.
- **Reading of the ESI cell-constant equation.** The equation is an image that extracts as "3 S/W … K 2 / L(N−1)". I read it as K = 2·∛(S/W)/(L(N−1)), and then K/n for n cells.
  - L is the overlay length, as the main text says. Fig. S3b's A value of 25.25 /cm matches the overlay length of 88 μm.
  - The proposed model (Olthuis 1995) is exact for S = W, which holds for all four geometries. The paper's general ∛(S/W) form is not that model, so code reports the stated formula as "inconsistent with model" even though the numbers agree.
- **Cell arrangement.** The ESI says the cells are "connected in parallel", but the main text says C and D are "serially connected IDE assemblies". The ESI also calls A a "nine-IDE array" while Table S1 gives 1 cell. I used Table S1 and the parallel K/n rule.
- **The calculated K values** (25.25, 1.06, 0.144, 0.036 /cm) are printed only in the Fig. S3b image. They are rebuilt from Table S1 and are not used as printed inputs.
- **Deviation sign and reference** are not stated. I read them as (Kc − Km)/Kc, with |Km − Kc|/Kc and (Kc − Km)/Km as labelled alternatives.
- **Electrode area (ST1_area)** has no stated method. N·(full finger length)·W·n reproduces all four printed areas; this is kept only as a labelled alternative.
- **Transparency** ("black-to-white ratio") is left with no formula, because which colour is transparent and what the ratio is taken to are not stated.
- **Conduction velocity:** global CV and NE CVs were "calculated" from activation maps with no formula, distances or times given, so they are marked no formula.
- **Citation URLs.** The Olthuis DOI is cited from memory and should be checked. The RC and conductivity citations use Wikipedia URLs, as rise_time_bandwidth does.

**Observations for code (my arithmetic; not verdicts):**
- K_A: 144 100 Ω × 100 μS/cm = 14.41 /cm, against 15.40 printed. K_D: 373.3 × 1e-4 = 0.0373, against 0.038 printed. B and C agree.
- Kc_D from Table S1 is 2/(5·30·0.3806 cm) = 0.0350, against 0.036 in Fig. S3b.
- dev_D printed as 11 %. Measured 0.038 against theoretical 0.036 gives 5.6 %; against the rebuilt 0.0350 it gives 8.5 %, or 6.6 % with the measured K rebuilt from Rs.
- dev_A is printed as 39 % in Fig. S3b and 40 % in the text. The rebuilt value is (25.25 − 15.40)/25.25 = 39.0 %.
- Cp: ε0·78.3/Kc gives about 48 pF for C, against 78.09 − 8 = 70 pF measured after the lead correction. That is about 45 %, above the stated "not more than 30%". This is not encoded, because no single value is printed.
