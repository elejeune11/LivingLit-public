## Record reader

- **Supplement images not viewed.** The .docx figures (S1–S5, certificates of analysis) are embedded images, and writing renders to /tmp needed an approval this headless run did not have. Items for S5C (Ca amplitude) and S5D (beat rate) are recorded without the marked pair: the S5 legend prints "*p < 0.05" for panel D, but which pair is marked is not recorded. The certificates (iCell lots, Matrigel) may hold purity or lot values; I did not record them. A figures reader should look at S5D.
- **Text "±" for cell area (Section 3.3) has no stated spread.** The Fig. 2G legend says the boxes show mean ± SE, but the text values (721 ± 373 μm², n = 6) look SD-sized next to the plotted box. I wrote `spread: not stated` and left the question to the *which spread* check.
- **The TCPS day-1 cell-area value is used in two pair items.** The text prints 721 ± 373 μm² once, but it belongs to both printed pairs (random vs TCPS, significant; aligned vs TCPS, "only random differed"). I copied it into each item because code reads values per item. The aligned-vs-TCPS pair has no printed P; its note quotes the text.
- **Pairs stated as "no difference" with no P** (MLC-2v Matrigel vs gelatin, aligned vs random; day-1 vim/cTnT; day-7 cell area): `p: not stated` plus `stated_direction: none`. For aligned vs random MLC-2v, the Discussion does not say which aligned group it means. I chose the gelatin-coated one, which has the same coating as the random group.
- **The F3C `p = .29` test is not named.** The Methods say "ANOVA with Tukey … or independent sample t-tests where appropriate". I recorded it as an omnibus over the three groups.
- **The Fig. 3B legend names a different measure.** It says "significant MLC-2v intensity", but the panel plots the ratio of MLC-2v to cTnT positive cells. I logged this as a suspected_error on the three † pairs.
- **Reference numbering looks shifted in the Discussion.** Several in-text numbers do not match the reference list: the Biowire "52" is Akar 2007 (Nunes Biowire is 53); physiological CV "49" is Patel 2015; MLC-2v "47" is a gelatin-chemistry paper; vimentin "57–59" do not fit; 55 and 56 are the same Herron paper. Citations are recorded under the printed number with the entry printed at that number. The schema has no suspected_error on a citation.
- **Coating concentrations are not qualifiers.** Gelatin 1 mg/ml and Matrigel ~0.05 mg/ml are stated for the scaffolds, but no concentration is stated for the gelatin-coated TCPS, so I kept `replating_coating` as plain "gelatin"/"Matrigel" rather than create a spurious qualifier difference. Seeding density "50,000 cells per 28.2 mm²" is stated for scaffolds only, so the TCPS groups have `seeding_density: not stated`; the paper gives only the TCPS well area.
- **`cm_medium` is a set of both media.** It holds iCell Plating Media and Maintenance Media (plated in one, exchanged at 4 h to the other); the schema has no plating-medium field.
- **Material units** (F1 fibres, S1 coating, ST2 PCNU) have no cells. Cell fields are `not applicable` per unit, while the paper-wide `not stated` fields stay in default. Table S1 is "adapted from reference 18", so its groups are other-study groups (c18), although the material is the same scaffold.
- **F4C** plots the change between day 1 and day 7, so `day_of_measurement: not applicable`. The measure name carries the days.
- **Benchmark groups from the Discussion** (Biowire ~15 cm/s, Herron 45 cm/s, ventricle 30–100 cm/s, adult CM area 10,000–14,000 μm²) were added so the claims comparing against them rest on items. "Stimulated" for Biowire went into `maturation_strategy` as the source words it. I left out PLGA 2.7 GPa, native myocardium 0.02–0.5 MPa, the second TCPS 3 GPa [45], and the epicardial fibre angles: they are literature values that no claim rests on.
- **"1000–1300 μm²"** (Discussion) is recorded `over` the three day-7 groups. The text does not say which groups it covers.
- **The Fig. 2G legend says "24 hours"** while the text says "1 day". Group labels follow the legend, and `day_of_measurement` is "day 1".
- **Synchronous-beating observations** rest on Supplementary Videos V1–V4, which are not in the folder (listed in `source.missing`).
- **Abstract claim on cTnT.** "similar levels of cardiac troponin-T" has no quantified cTnT item; only images (Fig. 3A) support it. The claim (C04) is judged on its MLC-2v half; its cTnT half has presence `cannot judge`.
- **Cross-reference.** The S4 legend cites "Figure (C) in Figure S1" for the continuous monolayer on aligned scaffolds; S1 shows FITC-BSA coating.

## Figures and data reader (F2BCG)

- No released data: the supplement .docx tables hold scaffold properties only (conversion, contact angle, modulus, Mw/PDI); no cell area.
- Fig. 2G (page 6, raster, one embedded image ~450 dpi) read by `figures/f2g_cell_area.py`: y axis calibrated on the five major ticks (0–2000 μm2, labels as printed). Boxes are mean ± SE (legend, n = 6). Fig. 2B, C are SEM images (nothing to read).
- Points not returned: in every group some diamonds overlap each other or the box outline (standalone diamonds per group at 600 dpi: tcps_d1 3, tcps_d7 3, rnd_d7 3, rnd_d1 1, aln_d1 2; the rest merged), so countable is false and each group gives mean and upper box edge only. No point count can be checked against n = 6.
- Box means agree with the printed day-1 values (read 722 / 275.6 / 458.4 vs printed 721 / 275 / 457 μm2), and box tops agree with mean + printed ± / √6: the printed ± looks like SD while the box is SE.
- Day-7 groups (read means 1230 / 1240 / 1227 μm2) have no printed values. Figure groups link to the d7_vs_d1 items; the d1 readings also bear on the d1_rnd_vs_tcps and d1_aln_vs_tcps items, but a GroupLink carries one item.

## Figures and data reader (F2DJ)
- No released data: the only data or table file is the supplement .docx (Tables 1–2: scaffold and PCNU properties), which holds no F2DJ values.
- Fig. 2H (alignment), 2I (circularity), 2J (aspect ratio) are one embedded raster image (page 6). Each group is a box (mean ± SE, n = 6) with six diamonds. In every group of every panel, diamonds overlap in stacked pairs (e.g. aligned in H near 0.71 and 0.63; aligned in J near 3.5) or sit on the box lines, and in the TCPS and random groups they merge into one column inside a thin box. No group's markers all stand alone, so raster counts and points are not readable (02-audit, Reading figures). Box means are not read, so F2DJ is recorded as `no_points`. Fig. 2D–F are micrographs.
- Judgement: two overlapping diamonds could be split by their outer tips, but the spec does not allow points from overlapping markers, so I did not try.

## Figures and data reader (F3AB)
- No released data or table holds F3AB values (the supplement .docx tables are scaffold and PCNU properties).
- Fig. 3B (page 7) is part of one embedded raster image. Each group is a box (mean ± SE, n = 6) with diamonds. TCPS shows only five separable diamonds against n = 6 (two touching near 0.10–0.12, one on the box bottom edge); random has two touching pairs and one on the box top; aligned Matrigel has a touching pair and one on the mean line; aligned gelatin has three stacked across the box lines and a touching pair. No group's markers all stand alone, so no points are readable; recorded as `no_points`. Fig. 3A is micrographs.
- Record note: the caption's † reads "significant MLC-2v intensity when TCPS compared to scaffolds", while the axis and items use the MLC-2v/cTnT positive-cell ratio.

## Figures and data reader (S5)
- Figure S5 is the embedded image `word/media/image5.tif` of `jbma-sup-0001-Supinfo.docx` (rendered in /tmp to look at, deleted after).
- Panel C (S5_amplitude: TCPS gelatin, aligned Matrigel, aligned gelatin) shows bars (mean) with SD error bars only and no individual points, so `no_points: S5` is written and no script. The legend's N=3, n=3 cannot be checked against markers.
- No released data file exists; the supplement's two tables (scaffold properties, PCNU characterization) hold no S5 values.
- Record note for S5_beat_rate says the '*p < 0.05' pair could not be seen. In panel D a single '*' sits above the TCPS (gelatin) bar only; which comparison it marks (TCPS vs one or both aligned groups) is not drawn. Not recorded here (record reader's field).
- FigureSource opens a PDF page only; a figure embedded in a .docx would have to be opened directly (PyMuPDF opens the .tif). Not needed for this unit.

## Figures and data reader (F4AB)
- No released data or table holds F4AB values (the supplement .docx tables are scaffold and PCNU properties).
- Fig. 4B (page 8) is part of one embedded raster image (~450 dpi). Each group shows mean ± SE lines (n = 6) with markers: circles for day 1, triangles for day 7. In every day 1 group the circles (~0.85–0.99) stack on and around the short whiskers. In every day 7 group at least one triangle sits on the error-bar stem or under a whisker cap (TCPS ~0.13–0.15; random ~0.30; aligned Matrigel ~0.36–0.39; aligned gelatin ~0.23–0.25). No group's markers all stand alone, so no points are readable and nothing can be checked against n = 6. Recorded as `no_points: F4AB`, with no script. Fig. 4A is micrographs.
- Judgement: the day 7 TCPS and aligned Matrigel triangles that sit on the stems are partly visible, and their tips might be separable, but the spec does not allow points from overlapping markers.
- Fig. 4C (unit F4C) is bars with SE only (no points), seen while rendering; not this job.

## Figures and data reader (F4C)
- Fig. 4C (page 8, part of the one raster image of Fig. 4) shows four solid bars (mean) with standard-error bars (n = 6): TCPS gelatin, random gelatin, aligned Matrigel, aligned gelatin. No individual points are drawn, so `no_points: F4C` is written and there is no script. n = 6 cannot be checked against markers.
- No released data file exists. The supplement .docx tables hold scaffold and PCNU properties, not vim/cTnT differences.
- Each item compares a per-group difference (day 1 minus day 7). The day 1 and day 7 values behind it are in Fig. 4B, which is unreadable (see F4AB), so no point-level check is possible for this unit.

## Vocabulary agent
- **D-PHI/PCNU** is a composite of two polyurethanes. It is mapped by code to the set {D-PHI, PCNU}: two new terms under *polyurethane*, and "/" splits the value. The composite's 1:1 mass ratio is not recorded as a qualifier.
- **"aligned / random nanofibrous scaffold"** are mapped to *electrospun fibrous scaffold* with `orientation`. I did not add "nanofibrous scaffold" as a synonym, because *pull-spun nanofibrous scaffold* is a separate root and the synonym would mis-match it.
- **"iCell CM Plating Media"** could not be anchored as a synonym: the PDF text breaks it across a page ("plated with iCell" … "CM Plating Media (CDI)"). The new term *iCell Cardiomyocytes Plating Medium* is reached through a stored mapping.
- **"stimulated"** (Biowire, cited) does not say what kind of stimulus. I added *stimulation, kind not stated* instead of assuming electrical stimulation.
- **Biowire** (cited, ref. 52/53): I added an own term under *3D engineered tissue*. Its definition (a single suture in a channel) comes from the platform's original description, not from this paper's text, and is kept apart from *Biowire II* (two wires).
- **Split requests**: "adult cardiomyocytes" sends `adult` to `donor_age`, and "hESC-CMs" sends `hESC` to `cell_line`. Both map to CL:0000746 (CL does not distinguish cardiomyocytes by stem-cell source or by age).
- **purity_method "cTnT"** names a marker, not a method. It is mapped to *marker staining, read-out not stated* with marker cTnT. The reader may want to write the method as not stated, with the marker in a note.
- **Flags (several measures)**: "cell adhesion and orientation" (F2BCG_sem_orientation) and "cell elongation and orientation" (F2DJ_actin_observation) each name two observations.
- **"difference in vim/cTnT ratio between day 1 and day 7"**: I added a child measure *change in a marker-positive ratio between two time points* so that it is never compared with a ratio at one time point.
- **"cTnT and MLC-2v distribution / expression"** are mapped to *cardiac marker panel staining* (one judgement over both markers) rather than flagged as several measures. Either reading is defensible.
- **"Ca signal amplitude"** is from spontaneous transients. The scope of *calcium transient amplitude* says "electrically evoked", but the `pacing` key keeps spontaneous and paced values apart. The unit (ΔF or ΔF/F0) is not stated, so `expressed_as` is left out.
- **"Equilibrium contact angle"** (Table S1, data from ref. 18) does not name the liquid. I made it a synonym of *water contact angle*, following the existing synonym "contact angle".
- **Possible record issues** (not fixed): `substrate.elastic_modulus` on PDMS uses a qualifier name the PDMS term does not declare (it has `stiffness`). In S1, FITC-BSA sits in `replating_coating` although no cells are plated (it is a coating of a cell-free scaffold).

## Formula agent

- **No printed or readable inputs.** Every library-mapped derivation (MLC-2v/cTnT and vim/cTnT ratios, F4C day 1 − day 7 difference, CV, aspect ratio, Ca amplitude) has inputs that are counts or lengths the paper never prints, and the figures are not countable, so code can only check the formula against the library, not the numbers.
- **An `item` input cannot name the other item's group.** F4C's groups (`rnd`, `tcps`, …) are the F4AB groups pooled over days (`rnd_d1`, `rnd_d7`); an `item:` input looks up the same group id, so code reports "0 values for group rnd". I put the intended group in each input's `note`. The schema has no way to say "group rnd_d1 of item X".
- **F4C sign.** The paper says "the difference of vim/cTnT ratios between day 1 and day 7" without saying which is subtracted. I wrote d = r1 − r7, with r7 − r1 as an alternative.
- **CV duration written as t2 − t1.** The paper divides "a distance segment … with the duration". I wrote the duration as t2 − t1 so the formula maps to `conduction_velocity_def`. The printed 10 cm/s covers all three groups, so it is a rough output at best.
- **Circularity, viability and beat rate:** no formula is stated. Circularity is only "higher circularity closer to 1", so I added ImageJ's 4πA/P² as an alternative. I added live/(live + dead) as the alternative for viability and 1/T for beat rate. Cell and fiber alignment (FFT) are stated only by citation (c31).
- **Observation for code (not a derivation):** the printed day-1 cell areas (275 ± 57, 457 ± 124, 721 ± 373 μm², n = 6) match the Fig. 2G box half-heights × √6 (22.2·√6 = 54, 48.3·√6 = 118, 152.7·√6 = 374). So the printed ± look like SD, while the legend says the boxes are mean ± SE. The spread kinds may differ between the text and the figure.
- **Bounds:** I applied `fraction_bounds` to viability ("greater than 95%") and to vinyl conversion (92.8 %). I did not bound the MLC-2v/cTnT or vim/cTnT ratios, because vim-positive cells need not be a subset of cTnT-positive cells, and no values are printed anyway.
