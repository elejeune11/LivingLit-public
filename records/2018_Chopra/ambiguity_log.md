## Record reader

- **Units are single panels, not whole figures.** Figures 2, 3 and 4 each mix experiments (traction force
  microscopy on polyacrylamide gels, sarcomere content from fixed or live actinin images, particle tracking of
  live cells), so one unit per quantified panel (`F2B`, `F2C`, `F2E`, `F2F`, …). Representative-image panels
  (1A, 1C-E, 1G-H, 2A, 2D, 2G, 3A, 3C, 3E-F, 4A, 4D, 4G-I, S1, S3) carry no measurement and are not units.
- **No measurement value is printed anywhere in this paper.** Every number in text, legends and tables is an n,
  a P or a context value; all means sit in bar charts and one scatter (Fig. 2C). So items carry `n` and `stats`
  but no `values`; the only panel with individual points is Fig. 2C, which the figures-and-data reader can read.
- **Fig. 1B time points could not be read.** The x-axis time points of the 96 hr course are only in the figure
  and this session could not render that page, so `F1B` has two groups (WT, A-band TTNtv+/-) and no time-point
  groups, with "over a 96 hr time course of assembly" as an `other_condition`. A figures reader that reads the
  panel will need the time points as `x` on its readings.
- **Het versus homozygous TTNtv.** The paper says "except where indicated homozygous TTNtv cells are reported";
  only Fig. 1A/1B indicate heterozygous. So `F1B` gets genotype "heterozygous A-band TTNtv" with the patient line
  MEK-111, and every later TTNtv group gets "homozygous TTNtv". The paper never states which iPSC line the
  CRISPR-edited lines (homozygous TTNtv, MYH6, MYH7, scramble, MYH9, MYH10, VCL, ACTN2-C) were made in, so their
  `cell_line` and `donor_age` are *not stated* rather than PGP1.
- **Scramble controls.** Written as genotype "scramble control" rather than the declared state *healthy control
  line*: the paper calls them "scramble (Scr) control cells", not a wild-type or healthy line. WT groups do get
  the declared state.
- **Platform and substrate are often not stated per panel.** The methods describe micropatterned PDMS-coated
  glass, plain polyacrylamide gels for TFM, and micropatterned 4 kPa polyacrylamide hydrogels, but most legends
  do not say which a panel used. TFM units get substrate "polyacrylamide gel" with platform *not stated*; the
  live-imaging units get "micropatterned substrate" + "PDMS" from the Microscopy methods; the fixed-staining
  units get *not stated* for both rather than a guess from the shape of the cells in the images.
- **Gel stiffness is by reference but has no home.** "Polyacrylamide gels of desired stiffness were made ...
  (Chopra et al., 2011)" gives no stiffness for the TFM gels; the only stiffness printed (4 kPa) belongs to the
  micropatterned hydrogels used for a movie. A stiffness qualifier cannot carry `by_reference` on its own in the
  schema (only a whole context value can), so nothing was written and the citation is recorded as
  *borrows_method*.
- **wnt_activation_days / wnt_inhibition_days hold days, not durations.** The paper prints only the days of
  addition ("Day1"; "Day3 and Day4"), so those strings are written although the fields' scope says "days of".
  A duration would have had to be computed, which the spec forbids.
- **Temperature during imaging.** Only "a temperature and CO2 equilibrated environmental microscope chamber" is
  stated, with no number, so `temperature` is *not stated* and the sentence is an `other_condition` on the three
  live-imaging units.
- **Conflicting statistics software, nowhere to put it.** The Statistics section says "GraphPad Prism 5.0" and
  the Key Resources Table says "Graphpad Prism 6". `software` on an item is the imaging/analysis software, and
  `suspected_error` must hang on a value, item or context value, so this paper-wide conflict is only logged here.
- **Fig. 3D prints three brackets that the text contradicts.** Panel 3D marks WT-MHC-α, WT-MHC-β and
  MHC-α-MHC-β as *** while the text says "Deletion of MHC-α did not impair sarcomere assembly or content".
  Recorded as three pair items with the legend's P, and the contradiction as a `suspected_error` on the
  WT-MHC-α item. The bracket positions were read from the panel; the legend itself prints one P for all.
- **Fig. 3B's P is inside the image.** "p = 0.6274" is printed in the panel, not in the legend or text; it is
  written in `stats.p` with the legend as the item's anchor and a note, since an anchor of kind *unit* would have
  lost the legend's n and test.
- **Supplementary figure S2 as a unit.** The text reports "no defects in sarcomere assembly or content" for the
  single NMM IIA and NMM IIB knockouts, citing Figures S2A and S2C, with no values and no test; recorded as two
  items with `stated_direction: none`. Its measure is written as the paper words it ("sarcomere assembly or
  content"), which is two measures in one and will need a vocabulary flag.
- **Movies carry results that are not recordable.** Movies S1-S10 are named but not in the folder (the
  supplement PDF holds only download stubs). Several statements rest on them alone (heterozygous TTNtv assembly,
  Movie S6; assembly in 3D microtissues, Movie S4; paxillin/actinin co-dynamics, Movie S8). No item was written
  for them, so they are not listed in `source.missing`; the claims that lean on them are judged *overstated* or
  *cannot judge* on presence.
- **Engineered heart microtissues and hMSCs appear only in methods and movies.** No item uses them, so the
  record's context describes single-cell 2D culture throughout (`stromal_cell`, `endothelial_cell`,
  `composition`: not applicable).
- **Two files are the same paper.** journal_version.pdf and nihms-1000013.pdf are the published article and its
  author manuscript; quotes are taken from whichever prints the wording (the manuscript keeps Greek letters and
  prints 12 μM / 5 μM where the published PDF extracts μ as m). Both are in `source.files` with a
  `version_note`; nothing is recorded twice because of it.

## Figures and data reader

- **F2C (Fig. 2C) not readable.** The scatter of RMS diastolic stress against sarcomere content (one marker per cell,
  log–log) exists only as an embedded raster image (journal_version.pdf p. 5, 2038 px over 489 pt ≈ 300 dpi; the author
  manuscript's copy is lower resolution, ≈ 150 dpi). Colour-mask blobs at native resolution: the 17 DMSO circles merge into
  5 blobs; about 13 of the 16 blebbistatin squares can be told apart (one merged pair, others hidden under triangles);
  the 11 A-band TTNtv triangles form 9 blobs (two merged pairs). The printed n (17/11/16) cannot be recovered and no
  group's markers all stand alone, so per 02-audit no points are read. There are no bars or means to read instead.
  Recorded under `no_points` (the only field that keeps the unit from being listed again), with a note that the figure
  does plot points but they are unreadable. No released data or table gives these values.

## Vocabulary agent

- **"sarcomere content" mapped to the sarcomere alignment index.** This paper's measure is "the normalized area
  under the first nonzero peak of the periodic component" of the 1D Fourier spectrum of α-actinin-2 images, which
  is what the existing term `measure:sarcomere_alignment_index` defines (first-order peak area over the spectrum
  profile). No synonym was added: "sarcomere content" is a generic phrase other papers may use for myofibril
  content or a protein amount, and a synonym must not be broader than its term. Every paper that prints the
  phrase will therefore come back to an agent. If a later paper uses it for the same FFT index, the synonym is
  worth reconsidering.
- **"average total actinin puncta displacement" mapped to the parent `measure:structure_motion`.** The methods
  say displacement vectors of each punctum were computed over time, but not whether the plotted "total
  displacement" is the first-to-last-frame vector sum (`net_displacement`) or the summed path length. The parent
  loses no comparison that the children would have allowed, and the ambiguity is not the paper's to resolve.
- **Day shorthand cannot be read as a quantity.** `wnt_activation_days` "Day1" and `wnt_inhibition_days`
  "Day3 and Day4" are stated values of quantity fields that code cannot parse, and a quantity field takes no
  terms, so the only route left was a flag. *Not a context* is the nearest kind but is not quite right: these are
  contexts, written in a shorthand. The spec's open proposal (08, "Number words and day shorthand") would settle
  this; until then the flag sends it back to the reader, who can only reprint what the paper prints.
- **`time_point` "pre-blebbistatin" / "post-blebbistatin" flagged.** Fig. 2F compares the same cells before and
  after the drug. The field is a quantity and these name a treatment phase, not a time; the paper prints no
  interval. The contrast is already carried by `treatment` (none against blebbistatin), so nothing is lost. Same
  kind-of-flag doubt as above.
- **"sarcomere assembly or content" flagged *several measures*.** The S2 items rest on one sentence that reports
  "no defects in sarcomere assembly or content" without saying which was measured; the record reader flagged this
  in advance.
- **Knockouts put on `genotype:gene_knockout` with the gene as a qualifier**, following that term's scope note,
  rather than on the gene's own variant term (`genotype:myh6_variant`, `genotype:myh7_variant`), which exist. So
  this paper's MHC-α and MHC-β knockouts will not match another paper's MYH6/MYH7 patient variants on terms, only
  through the qualifier. ACTN2-C is a C-terminal truncation that the paper calls a knockout; it is mapped as a
  knockout with `variant: C-terminal truncation` and a note.
- **`transgene:crispr_knockout_vector` added.** No transgene term covered an editing vector (the tree had
  reporters, indicators, overexpression, shRNA/siRNA, recombinase, reprogramming and empty vectors). The record
  puts lentiCRISPRv2 in `transgene` and the resulting loss of function in `genotype`, so one value is two terms
  in two fields, not a split request.
- **`genotype:scramble_control` added under `genotype:wild_type`.** The record reader deliberately avoided the
  declared state *healthy control line* for these cells; a scramble-guide arm is a distinguishable kind of
  unedited control and a comparison should be able to tell it from an unrelated healthy line.
- **MEK-111 has no Cellosaurus accession** (`lookup cellosaurus "MEK-111"`, `"MEK111"`: no hit), so it was added
  with `adopt_own`. The paper names only the patient I.D.; the line itself is unnamed. Its wild-type counterpart
  PGP1 is already `CVCL_F182`.
- **"micropatterned substrate" attached to `platform:micropatterned_culture`, not to the single-cell child.**
  The paper's imaging is of single cardiomyocytes on micropatterns, but the wording itself is generic and would
  mis-match other papers' micropatterned patches, so the synonym sits on the parent. The record's `platform`
  value therefore resolves one level broader than the experiment was.
- **`measure:adhesion_area` added for "total protocostamere (PC) area"** (paxillin-stained adhesion area per
  cell), with "protocostamere area" as a synonym — the paper's own coinage, used by nobody else so far.

## Formula agent

- **No printed values, so no outputs.** Every derivation is checked against the library by its formula alone and
  comes out *cannot check*. RMS stress (6 items, `root_mean_square`) and angular displacement (2 items,
  `difference_from_reference`) are *library: consistent*.
- **The RMS formula is printed as a sum with an ellipsis.** It is recorded as `S_RMS = sqrt(Q/n)`, with Q the
  per-cell sum |S1|² + … + |Sn|². The author manuscript's text extraction drops the square root; the journal PDF
  prints it. n (the number of vectors per cell) and the TFM reconstruction (Tseng et al., 2012) are not stated or
  by reference. TFM's own premises (a linear elastic gel and its unstated stiffness, from Chopra et al., 2011) are
  outside closed-form algebra, so no assumption report was written.
- **"Average RMS" read as the mean of per-cell RMS** (`aggregation: mean of per-sample`). The other reading, the
  RMS of the pooled vectors of all cells, is not consistent with the per-cell n.
- **Angular displacement as Δθ = θ − θ0** is my reading of the named operation. The paper gives no equation, and
  the 360° wrap is written as a labelled alternative. The construct is odd: a change of polar angle about the
  centroid is tangential motion, yet the paper calls it displacement "towards the cell center". That is an
  observation for code and readers, not a correction.
- **Sarcomere content (11 items) gets no formula.** The normalisation and the fit are stated only in words and
  through Hinson et al. (2015), so these items go on the completeness list. The two S2 items ("sarcomere assembly
  or content", flagged as several measures) and the protocostamere areas (F4B/F4C, a direct thresholded image
  measurement) have no derivation.
- **F2F "total displacement" is undefined** (net displacement or path length), so it gets no formula.
