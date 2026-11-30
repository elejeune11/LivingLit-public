## Record reader

- **Supplemental Tables 1-3 are embedded EMF images.** Their numbers were decoded from the images' text glyphs (in memory), but the extractors do not see them, so all 120 table items are `kind: unit` anchors, not checked by quote matching. The Supplemental Table 1 legend is in a text box and is not extracted either; n and the test come from it.
- **`#` placement in Supplemental Tables.** Each `#` is a separate glyph just above and to the right of a value. It was assigned by position to the row below it and the column whose ± lies just left of it. Which groups a `#` compares is not printed; read as dose against 0, as a pair. Unmarked pairs have p *not stated*.
- **Test for a pair.** Legends say only "one-way ANOVA" or "repeat measure one-way ANOVA"; the post hoc (Tukey, or Dunnett for repeat measure "where appropriate") is taken from Methods and labelled so. For Fig. 1D and Supp. Fig. 2 this could be the repeat-measure/Dunnett route. The bars of Supp. Fig. 1 are left at the legend's wording.
- **Fig. 1D and Supp. Figs. 1B and 2** print no group values. The marked pairs were read from the figure (four bars from 1 Hz in Fig. 1D; two bars in Supp. Fig. 2), not measured. For Supp. Fig. 1B only the 1 µM pair is recorded; the 100 nM traces in panel A have no item.
- **Dose-response curves (Figs. 2-4)** plot means with error bars, no points and no tests. Each compound has an EC50/IC50 item and one item at the printed dose. Folds are recorded as values of that group normalised to baseline, not as a pair, since no test is printed. "6.6-fold increase" is kept as fold; the axis reads it as force divided by baseline.
- **Incubation time (10-30 min)** is a treatment qualifier, not `time_point`, so a drug group does not also differ from baseline in time.
- **cell_line = "iCell Cardiomyocytes2"**: a commercial cell product; the hiPSC line behind it is not named. `seeding_density` holds cells per ECT as printed ("100 000" with a space); no fraction was computed for `composition`.
- **endothelial_cell** left *not stated*: absence is not printed.
- **cm_medium** is by reference to Zhao et al. 2019 under the sentence covering ECT generation; that sentence does not name the medium. Other formation fields are *not stated*.
- **5% CO2** is the measurement chamber's, so it is in `other_conditions`, not `incubator_atmosphere` (culture).
- **Electrical stimulation protocol** (1 Hz start, 0.1 Hz daily, 6 Hz maximum) is repeated on the 3-week group of Supp. Fig. 2, although "all ECTs" is stated for a minimum of 6 weeks, and the 6 Hz maximum may not be reached in 3 weeks. Baseline in Supp. Fig. 2 has an unstated duration.
- **TXT2 (cross-sectional area)**: ± read as SEM from the Methods' general statement.
- **Table 1** is recorded both as ECT items and as other-study groups with a citation each. "a" superscripts (not a therapeutic dose) are not in the values. "133-632 nM" and "1.5-2.6 nM" are two values; nifedipine's "10-81 nM" is split between its two citations.
- **Suspected errors, all unmeasured:** the ± printed for milrinone (1.2) and PACAP27 (1.1) look larger than the drawn bars; "-119 ± 1" in Supplemental Table 1 may have lost a digit.
- **Nifedipine at 1 µM** "completely inhibited" in text, but Supplemental Table 2 lists nonzero parameters (with n = 6): recorded as opposing the claim.
- **Claim judgements:** "adult-like" and "canonical" claims are *cannot judge* on comparison (no adult tissue measured here); "lack of spontaneous beating" has no item because no rate after stimulation is reported.

## Figures and data reader

- **S1 (Supplemental Figure 1): not read.** Established from the drawing records of the embedded EMF, not from a render. Panel B draws exactly one marker per digoxin concentration per plot (7 positions, 10^-10 to 10^-4 M), with one-sided upper error bars on some; printed n=9 ECTs, 0 individual points. Panel A is 8 sample traces; it gives no counted value for ectopic activity.
- **S1 baseline:** panel B draws no marker for baseline; values are normalized to it.
- **S1 top dose:** the last marker in each plot sits on the zero line (10^-4 M) and has no error bar. Whether that is a measured value or no contraction is not stated.
- **S1 shared parts:** the source is a .docx; opening it with PyMuPDF finds no images, so `FigureSource` could not have read this figure.
- **S2 (Supplemental Figure 2): not read.** Seen as a coarse in-memory down-sampling of the embedded TIFF, not a full render: three bars with error bars and a two-line `#` bracket; printed n=6 and n=9 ECTs, 0 individual points. No table or data file gives these groups.
- **S2 shared parts:** the TIFF has a transparent background and sits in a .docx, so `FigureSource` could not have read it.

## Vocabulary agent

- **No flags, no split requests, no ids missing.** PACAP27 and FPL64176 are in ChEBI (80303, 249982).
- **Collagen in the gel:** the type is not printed, so it maps to collagen hydrogel, type not stated. "collagen" alone was not added as a synonym: it is broader than the term.
- **"engineered cardiac tissues" (preparation)** names the construct; mapped to intact tissue for the live measurements, not added as a synonym.
- **Effective plasma concentration** mapped to the existing clinical term; no synonym was added. Table 1 mixes levels tied to an effect, a steady-state level (nifedipine, Raemsch) and a level tied to reduced dP/dtmax (nifedipine, Clifton); total or free is not stated, so `plasma_fraction` is empty.
- **Concentration giving complete inhibition** (thapsigargin, Wrzosek): not an IC50, so a new measure. Table 1 prints it in the "EC50/IC50" part of the column.
- **Table 1 other-study groups** inherit the unit's platform, pacing, preparation and cell fields unless the benchmark rule makes them unknown; not checked here.
- **Post-rest group (F1 `prp`)** shares the force-per-area wording with the paced groups, so it maps to twitch stress although a post-rest twitch stress term exists. Mapping is per wording; its rest is a pacing qualifier. A different measure wording for that item would allow the narrower term.
- **TTPT and RT90** have the same wording for absolute values (Supp. Tables) and baseline-normalised ones (Supp. Fig. 1B), so `expressed_as` and `normalised_to` are left out. The S1B items carry no values, so nothing states it for them.
- **TTPT** has no stated start level. RT90 is read as 90% relaxation (level "90%"); the legend's "to 90% of twitch amplitude" read literally could mean a fall to 90% of the amplitude.
- **+dT/dt, -dT/dt** are in µN/s, so the force terms, not the tension ones. Synonyms not added: "maximal rate of contraction" is broader.
- **Ectopic activity** mapped to arrhythmic event in a recording (qualifier event); it is seen in sample traces, not counted.
- **Limited capture at 3 and 4 Hz** mapped to entrainment to pacing; the frequencies are only in the finding, since the item's pacing has no frequency qualifier.

## Formula agent

- **No library edits proposed.** `ratio_def` and `stress_def` cover every step with a stated formula; no models, so no assumption reports; no bounds.
- **Force:** pixel-to-force conversion is by citation (Zhao 2019), so it is *no formula*, written only on the four Fig. 1D items. The fold inputs use `by_reference` to the same citation: it gives the method, not the values, and no absolute force is printed.
- **Fig. 1D area:** "normalized to ECT cross-sectional area" does not say own or average area: labelled alternatives. A points at the TXT2 average (kind not stated); both have n = 6, but same ECTs is not stated. It was measured on fixed, cut tissue.
- **Folds:** Methods divide by the same tissue's baseline, so `mean of per-sample`. For S1B and S2 the legends only say "normalized to baseline": `not stated`. Items without a printed fold (nifedipine, thapsigargin, MYK461, digoxin above 10 µM) have no output. F3D, F4B and F3C_force_toxic are "above" a dose, not one dose.
- **EC50/IC50:** a Prism fit named by its option ("Sigmoidal with 3 parameters"); the equation is not printed and a fit is not closed-form algebra, so *no formula* and no Hill model proposed. Table 1's ECT EC50s restate these values and have no derivation of their own (endothelin-1: 0.1 nM there, 98 pM in the text).
- **S1B inputs:** the Supplemental Table 2 digoxin rows (n=9) are taken as the values normalised; that is a reading, not printed. Code's ratios of means (TTPT 3.38, RT90 2.145) have no printed value to judge against.
- **S2** is written per group on the pair items; milrinone at 6 weeks appears on both pairs. No derivation for the baseline group.
- **Not written:** +dT/dt, -dT/dt, TTPT, RT90 and TW50 (Supp. Tables) are derived from force traces with no formula stated and no traces released; spontaneous beat rate has no method.
- **Pointer:** a fit input is the normalised force at every dose, so it is *not stated*, not the one printed fold.
