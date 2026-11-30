## Record reader

- **Reference of Fig. 2B.** The legend names ALG as the reference for all panels, but B marks ALG itself and leaves PS unmarked. Pairs recorded against PS, each with a suspected error; alternative: the legend is right and the marks on ALG are wrong.
- **Fig. 2D bracket.** One *** bracket joins ALG to a bracket drawn from NHS to 12.5. Recorded as four pairs against ALG (legend: differences compared to ALG); it could also mean one test of ALG against the pooled four, or only its two end groups.
- **Fig. 4D reference.** The legend names no reference group. Recorded as ALGTYR against PS at each time, because PS is unmarked and ALG is at 0; inferred from the marks.
- **n and spread.** No n and no meaning of ± is stated anywhere; every claim's replication is *cannot judge*.
- **± and ° are lost in extraction.** Values keep "±" and "°" as seen on the page; anchors avoid them.
- **Surface chemistry** has no field of its own: written as `substrate` (tyramine amount as qualifier). Adsorbed protein (FCS, laminin) is written as `treatment`, "Native" as `none`.
- **Fig. 2D with protein.** Methods do not give the protein for the compression test; `treatment` is *not stated*, so code sees no stated contrast there.
- **Platform of Fig. 2C PS** is not stated (zeta potential is described for spherical ALG only), so pairs of PS against ALG also differ by an unknown.
- **Comparisons in words without a test** (softer than EDC/NHS gels, zeta potential and adsorption against tyramine amount, beating frequency, uniformity) are pairs, omnibus or main-effect items with no P. A general "no test, in words" form would fit better.
- **S3 Matrigel amounts.** Methods list 0, 2.2, 4.3, 6.5, 8.7 μg/cm2 and the legend 0–100%; only 25% = 2.2 is printed together, so groups carry percentages and only M25 the amount (`other_conditions`).
- **Days** are days after seeding on the scaffold; differentiation day is not stated.
- **hiPSC wording.** The paper calls the cells human pluripotent stem cell-derived cardiomyocytes and hiPSC-CMs (Cor.4U) alike.
- **MSC and cell-free units** have no home for MSC medium (`cm_medium` is for cardiomyocytes): kept in `other_conditions`.
- **Tyramine amount in Figs. 1, 3B, 4, S2, S3** is not stated; no qualifier.
- **Left out:** the reagent spectra EDC, NHS and TYR in Fig. 1 (not samples); the Fig. 2A scheme; S1 (fabrication method). Day 1 images named in Methods are not shown.

## Figures and data reader

- **Fig. 2C** (PDF p. 5, raster image): box plots for every group, native and with protein; no individual points, so `no_points` and no script. The detached dashes beyond some whiskers (e.g. native NHS, 2.5 with protein) are taken as extreme-value marks; the legend does not define box, whiskers or dashes.
- **Data for Fig. 2C:** no released data file; the supplement .docx has no tables or zeta potentials.
- **Fig. 2D** (PDF p. 5): box plots for every group, including 12.5 with protein; no individual points, so `no_points` and no script. A small faint mark above the native 12.5 whisker, near the n.s. bracket, may be an extreme-value mark; not read. The legend does not define box or whiskers.
- **Fig. 3A** (PDF p. 5, raster image): one bar with an upward error bar per group (axis "Absorbance", no unit); no individual points, so `no_points` and no script. The legend does not define bar or error bar, and gives no n.
- **Fig. 4A–D** (PDF p. 6, raster image): A–C are micrographs; D has one bar with a two-sided error bar per group ("Adherent cells [%]"; ALG at 0 without error bars); no individual points, so `no_points` and no script. The legend does not define bar or error bar, and gives no n. No released data file holds D; the supplement .docx has no tables.

## Vocabulary agent

- **Supplement not read.** Text extraction of the .docx was not permitted in this job; S2 and S3 values were mapped from the record's quotes and the main text.
- **"native tissues"** flagged *several conditions*: one wording for the human liver and the human heart groups. The existing term is heart only; the reader should write each tissue.
- **"cell adhesion and spreading"**, **"cell adhesion and contraction"** flagged *several measures*.
- **"structured"** is mapped to grooved surface (gel embossed by a PDMS stamp while gelling), not micropatterned lines, although the paper says μ-contact printing. Groove or line dimensions are not given in the main text.
- **"planar"** is 2D culture, not unpatterned 2D culture (the paper's words are planar and smooth).
- **"adherent cells"** is mapped to attachment efficiency because Fig. 4D's axis is in %; the denominator is not stated.
- **"freeze-dried"** samples were then dissolved for NMR; dried material sample is the nearest term, although its scope says measured dry.
- **"ALG + TYR (−EDC/NHS)"** is plain alginate with a qualifier (tyramine did not bind); its contrast with ALG rests on that qualifier.
- **"laminin adsorption"** is immunofluorescence images only; it shares adsorbed protein amount with the Ellman assay (the key requires method).
- **"uniformity of contraction"** has its own term: beating uniformity grades the extent of beating in one construct. The paper does not define it.
- **"MSCs"** is the general CL class. The Wharton's jelly source (CL:0002568) is in `other_conditions`, so it was not used.
- **Matched by code, imprecise:** contact angles are captive air bubbles in NaCl, but water contact angle is defined by a droplet; elastic modulus is compressive (compressive modulus is narrower).
- **Polystyrene** is standard cell culture treated (scope: culture plate), but the record's "polystyrene" matches the fabricated polymer. The reader may restate it.
- **Ids not found:** laminin (ChEBI has no protein entry), so an own term. Split requests: "ALG" and "alginate" in platform to substrate (already filled).

## Formula agent

- **Modulus as a slope.** "Slope of the stress–strain curve (10–30% of strain)" is written E = ds/de and mapped to `linear_elastic_stress_strain` (its statement names E as the slope). Its `does_not_apply` excludes a tangent modulus from a curved plot; whether the curve is straight from 10 to 30% is not stated. `ratio_def` would fit the slope alone but carries no assumptions.
- **Small strain** is reported by quotes (10–30% window, 35% reached) without a numeric limit: these strains are not value paths in the record, and no limit is stated by the paper.
- **Area.** How stress was formed is not stated. Scaffold diameter and height (13 mm, 1.4 mm) are printed, but no force is, so no stress step is written.
- **One modulus derivation per item and group** repeats the same step (ALG four times); the spec does not say whether one per measure would do. `F2D_protein` with protein has no printed value, so no output.
- **Not derived here:** `F2D_range` (a rounded summary range) and the cited moduli (PS, liver, heart).
- **"Up to five times more"** (Fig. 3A) is mapped to a ratio; (a − b)/b is the labelled alternative. Bars only, no reading, so neither can be rebuilt.
- **Adherent cells [%]** (Fig. 4D) and **beats/min** (Fig. 4G): methods give counting only; formula *not stated*. `F4_spread` ("high adhesion rates") is left as words.
- **34.9° and −12.1 mV "over all surfaces"** (`F2B_protein`, `F2C_protein`): averaging over the six surfaces is not stated and no per-surface values are printed; no derivation written.
- **No bounds:** no fraction or percentage is printed as a value.
