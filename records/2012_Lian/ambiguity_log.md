## Record reader

- **Differentiation factors or treatment.** Molecules of the differentiation (CH, BIO, activin A, BMP4, IWP, and DMSO as its vehicle in Fig. 2B) are `differentiation_factors`, also when their dose is compared. CH on undifferentiated hPSCs in mTeSR1 (Figs. 1, S1, S2F) and dox, SB and DMH1 are `treatment`. The brief allows either reading.
- **Dox-induced β-catenin knockdown** is Wnt inhibition by the paper's account, but the record keeps it as `treatment: dox` (time as a qualifier) plus `transgene`; `wnt_inhibition_days` is *not stated* there.
- **insulin_day** is *not stated*: the paper prints "RPMI/B27-insulin" then "RPMI/B27" from day 7, but no sentence says insulin is added on a day.
- **B27 in two phases.** No field holds a medium that changes during culture: `supplements: B27` with a qualifier `initial: RPMI/B27-insulin` (FBS 20% then 2% for EBs).
- **Dose and time levels from axes.** Many levels are anchored to axis text as extracted by PyMuPDF (the number and the "(μM)" or "(hours)" of the axis are joined). Fig. S4B's axis prints no unit, so its dox times are plain numbers and will not match "36 h" elsewhere.
- **0 μM or no-dox groups** are written `none`.
- **Abbreviations.** Wording is CH, dox and SB because the quotes must hold the words; CH = CHIR99021, SB = SB431542.
- **Marks assigned by looking at the rendered page.** Which bar a # or * belongs to is not in the text: Fig. 2F (purity days 1–4, yield days 1–2), Fig. 3D, Fig. 5A, Fig. 6A (# taken as MF20 only; it may stand for both bars of a pair), Fig. S3A, Fig. S4A. Unmarked pairs have P *not stated*. Fig. S3B's legend defines # but no mark is drawn. Fig. S2C marks are over both knockdown lines in both cell lines. All should be checked.
- **Fig. 1E.** The text prints 76% at 15 μM; the plotted bar looks nearer 73. Not a reading, so not recorded as a suspected error; the figure reader should compare.
- **Fig. 5A.** The text says complete block "greater than 2 μM"; the 2 μM bar is also marked # and looks near zero.
- **Fig. 5B / S5.** Fig. 5B names ishcat-2, Fig. S5 names ishcat-1; written as printed, suspected error on S5. S5's legend gives inhibitor concentrations as ranges, so its groups carry none. Whether the activin A/BMP4 arm received dox is unclear; dox at 36 h is in `other_conditions`.
- **Fig. 1D** plots a ratio of two groups. Items are pairs (scramble, shcat-2) per dose; no values are printed.
- **Fig. 1B main effects** (mesendoderm genes) pool d2–d4; the text does not say which days it compares. The comparison is mine. The direction is the text's.
- **Fig. 2B and 6A averages.** "an average of 50%" and "IWP4 or IWP2 ... 87%" are printed for two groups at once (`over`). n is not stated for Fig. 2B or S3A.
- **Fig. 6F.** "***" at 3 Hz does not name its comparison; written as 3 Hz against 1 Hz. Fig. 4E shows no mark; the Methods' Kruskal–Wallis/Dunn's test was not attached to it.
- **Fig. 6E.** 32/35 and 3/35 are printed as 91.5% and 8.5%, which do not round from the counts: suspected errors. The sentence says only "small molecule protocol"; put under the 19-9-11 unit.
- **Movie S3** (ishcat-2) and Fig. 4B ("Scanning electron microscopy" in text, transmission in legend) are cross-references that show something else.
- **Fig. S6B** names CHIR98014 on the figure and CH98014 in the legend; the legend wording is used.
- **Table S1 EB columns** do not say which protocol or Gsk3 inhibitor; context left *not stated*. Groups in Table S1 marked ND are omitted. The EB columns do not say how the EBs were made.
- **purity context** is stated only for Fig. 4 and TXT1 ("up to 98%"); elsewhere purity is the measure and the field is *not stated*.
- **Gel and image panels.** Genes shown only as bands without a sentence (ISL1, CTNNB in Fig. 1B; six genes in Fig. 3E; WNT8A, WNT3A, NOGGIN in Fig. 5C) are items with no value and no direction.
- **hESC lines** (H9, H13, H14) are in scope of `cell_line` although the field says hiPSC.

## Vocabulary agent

- **dox.** Code's synonym DOX is doxorubicin (CHEBI:28748), so "dox" was silently matched to it. Overridden by a stored mapping to doxycycline (CHEBI:50845). The same wording in other doxycycline papers would mis-match.
- **CH, SB, scramble, hESC medium, conditioned medium.** Mapped for this paper only, with no synonym: too short or too generic. "scramble" also names siRNA controls.
- **d0, d1, d2, d3, d4, d5, d8.** Flagged *not a context* only because the gate needs a mapping or a flag and a quantity takes no terms. The values are good; `quantity_value` refuses one digit after a letter (d15 parses only through its second digit, so d15 and d5 are treated differently by accident). Writing "day 0" or fixing the parser resolves them. Until then Fig. 1B and Fig. 3E early days cannot be compared.
- **Oct4 / Isl1 / Nanog expression.** Text is mapped without case, so "OCT4 expression" (RT-PCR, Figs. 1B, 3E) and "Oct4 expression" (immunofluorescence, Fig. S2D) are one value; likewise ISL1 and NANOG (Fig. 1F). Flagged *several measures*; the record should write the staining items as "... staining". The RT-PCR items are blocked meanwhile.
- **"Oct4 and Isl1 expression against reporter GFP"** (S1C): flagged *several measures*.
- **IMR90C4** taken as IPS(IMR90)-4 (CVCL_C437): the name is not in Cellosaurus; Yu 2007 is the paper's citation. **6-9-9** taken as iPS-DF6-9-9T.B (CVCL_K057), the only line in the release with this number in its name family.
- **BIO-acetoxime** is not in ChEBI (only a 5-nitro analogue): own term. **IWPs** as a class is not in ChEBI: mapped to Wnt signalling inhibitor. **Gsk3 inhibitor** is added to CHEBI:91092, which already has GSK-3β inhibitor; Gsk3 also covers GSK-3α.
- **Beating clusters.** New platform term for microdissected, replated clusters; the differentiation itself was a monolayer, and Fig. 4B's "beating clusters" has the same treatment in Methods. Preparation "beating cardiomyocyte clusters" repeats the platform; mapped to live cells.
- **Scope of platform.** The "cell-culture dish" of the differentiation is mapped to 2D culture; the paper calls the same protocol monolayer elsewhere, not filled from there.
- **shRNA constitutive / inducible** are qualifiers, with the construct name; target is CTNNB1 for β-catenin. Gene qualifiers use CTNNB1 for "CTNNB" and "β-catenin" and NKX2-5 for "NKX2.5"; T and NOGGIN are left as printed.
- **Proliferation index** is mapped to cell number relative to the input (% of baseline); no term for fold growth in one culture. **Survival index** to surviving fraction of seeded cells.
- **Smad phosphorylation** is mapped to protein level with epitope *phosphorylated*, since no total-protein division is stated.
- **TCF/LEF reporter GFP** (read from images) is mapped to reporter activity rather than presence of fluorescence, because the text speaks of promoter activity.
- **spontaneously contracting coordinated sheets** is mapped to presence of beating (coordination dropped).

## Formula agent

- **Fig. 6E percentages pass although they do not round.** 32/35 = 91.43 and 3/35 = 8.57 against printed 91.5 and 8.5. Counts are treated as printed to the last digit (±0.5 cells), so the rebuilt interval holds the printed value and code says *consistent*. The record's suspected errors stand. Counts should be exact.
- **35 as a sum.** The text prints 32/35; 35 is rebuilt as the sum of the three printed counts (`part_of_whole_three`), because n is not a value path.
- **Yield.** No sentence gives a formula. The printed unit "cTnT+ cells per input iPSC" is taken as a named operation, also for Figs. 2F and S3B, whose axes say "# CMs/hPSC". Count times purity is a labelled alternative only; no number of cells is printed.
- **Fig. 4E/6F.** "fractional changes ... obtained by normalizing" reads as a ratio or a relative change; the axis "Normalized APD" decided for the ratio, the relative change is an alternative.
- **Fig. 4C** fractions among cTnT+ cells are derivations; other flow cytometry percentages (positive cells of all cells) are left as measured.
- **Quantitative PCR (Figs. 1D, 2E, S2C).** ACTB is the endogenous control in Methods and Table S2 also lists GAPDH quantitative primers; no Ct formula is stated, so S2C and 2E have *no formula*. Fig. 1D is mapped as a ratio from its legend.
- **Fig. S5.** "relative to" the total Smad band is a ratio; a further normalisation, if any, is not stated. The vocabulary agent's line that no total-protein division is stated does not hold for Fig. S5: its legend states one. Fig. 5B (blots) has no derivation.
- **Table S1** gives mean and SD (n three) of a measured percentage, with no derived quantity stated, so it has bounds only. "greater than" and "less than" values get no bound entry.
