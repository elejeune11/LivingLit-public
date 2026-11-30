## Record reader

- **A mostly immunological paper in a hiPSC-CM field set.** Cardiomyocytes are one of three differentiated
  lineages; most of the paper measures HLA expression and immunogenic reaction. I recorded every unit of the
  paper (including hiPSC, EB and MSC units), because the brief says to work through the whole source, not
  toward a question. Many items carry no values and no test (flow cytometry histograms, live/dead images).
- **Group kind for primary and cancer cells.** hAFSCs and hADSCs are primary human donor cells; I marked them
  `native tissue` so they inherit none of the paper's hiPSC culture context. The four colon cancer lines
  (LoVo, Colo205, SW480, HT29) are neither engineered constructs nor native tissue nor another study's data;
  I left them `engineered` (the default) and gave each its own context, mostly *not stated*. The schema has no
  kind for an established cell line.
- **Units split by panel.** Figure 5, 6 and 7 each mix undifferentiated hPSCs, cardiomyocytes and (Fig. 6) EBs,
  whose context differs in many fields. I split them into F5P/F5CM, F6P/F6CM/F6EB and F7P/F7CM rather than
  writing one unit whose every group restates a dozen fields. Figures 3A–F and S1–S4 are one unit (the same
  characterisation shown for three lines over several figures).
- **Significance marks are inside a raster figure.** Figure 7 is an image; no text object carries the asterisks.
  I read each before/after bracket from the printed panel: `*P < .05` for hESCs (H9), hiPSCs (HPS0077) and
  hiPSCs (single), `**P > .05` for hiPSCs (mix-2) and (mix-5), in all six panels, which agrees with the text.
  I could not crop or zoom (writes outside the repository are refused in this session), so this reading is the
  weakest judgement in the record; the unit notes say so.
- **Multi-member sets with no single quote.** `differentiation_factors: CHIR99021 + IWR-1` and
  `supplements: B27 minus insulin + B27` are stated in two sentences each, so no one quote holds all the words
  the gate checks. I gave those values an inline anchor on the first sentence and a note naming the second.
- **`insulin_day` left *not stated*.** The protocol uses B27 minus insulin until day 7 and B27 after; the paper
  never says "insulin is added on day 7", so filling the field would be inference from another field's words.
- **`number_of_lines` left *not stated*** everywhere: counting the lines in a figure would be a computed value.
- **Platform and substrate.** For 2D culture I used the paper's own wording ("Matrigel-coated plates",
  "recombinant vitronectin-coated TCPS dishes") for `platform` and the material alone for `substrate`; the two
  therefore repeat one printed fact in two fields, which the field definitions seem to ask for but which comes
  close to the "one fact, one field" rule.
- **`preparation` left *not stated*** for flow cytometry and imaging: the paper never says how samples were
  prepared for measurement, and "dissociated cells" would be my inference from the method.
- **Passage numbers have no field**, so they are `other_conditions` on groups ("transient universal hiPSCs
  (mix-5) at passage 22"). S7's groups differ in how many times mononuclear cells were applied; the paper
  prints only the range "1-3 times", which I put as a treatment qualifier with a note per group.
- **Mononuclear cell dose printed twice.** Methods say 10⁴ mononuclear cells/cm², Results say 25 × 10⁵ cells.
  I kept the Methods value as a treatment qualifier and the Results sentence as an `other_condition` on F7P
  rather than choosing between them.
- **Two suspected errors recorded, not corrected:** the passage at which hiPSCs (mix) regain HLA class Ia
  (29 in Results, "even after 30 passages" in the Discussion), and the day of the Figure 5A measurement
  (day 14 in the legend, day 20 of differentiation in the text).
- **Videos S1–S4 are not in the folder** but two items (beating, beating after treatment) rest on them; they are
  listed in `source.missing`.
- **Claims about "no immunogenic reaction".** The paper reads a non-significant change (**P > .05) as absence of
  a reaction, and extends results obtained at passages 20–22 to "passages 10-25" and to MSCs, which were never
  treated with mononuclear cells. I judged scope and strength *overstated* on those claims rather than
  *does not follow*, since the evidence shown does point the stated way.

## Figures and data reader (unit F7P)

- Fig. 7A(a), 7B(a), 7C(a) (page 11, one raster image) plot only mean bars with error bars for before/after
  MN treatment of H9, HPS0077, hiPSCs (single), mix-2 and mix-5; no individual points, so no script was written
  and F7P is recorded under `no_points` in figures.yaml.
- The supplement (.docx) holds only Table S1 (materials); no table or released data gives the F7P values, so
  there are no data.yaml rows.
- On the render, the significance marks read as the record states (`*` for H9, HPS0077, single; `**` for mix-2,
  mix-5 in all three (a) panels).

## Figures and data reader (unit F7CM)

- Fig. 7A(b), 7B(b), 7C(b) (page 11, same raster image as F7P) plot only mean bars with error bars for
  cardiomyocytes before/after MN treatment (H9, HPS0077, single, mix-2, mix-5); no individual points, so no script
  was written and F7CM is recorded under `no_points` in figures.yaml. No table or released data gives the values
  (the supplement holds only Table S1, materials), so there are no data.yaml rows.
- On the render, the significance marks read as the record states (`*` for H9, HPS0077, single; `**` for mix-2,
  mix-5 in all three (b) panels). In 7B(b) and 7C(b) the `*` brackets for hiPSCs (single) sit at or above the top
  of the axis; this would matter only for a bar reading.

## Vocabulary agent

- **donor_age "second-trimester"** flagged *not a context*: a gestational stage is neither a number with a unit nor
  a declared state, and no flag kind fits exactly. The declared state *fetal* fits second-trimester amniotic fluid,
  but choosing it would be inferring; the reader should re-read.
- **"HLA class Ia and class II expression"** flagged *several measures* (items F5P_mix, F5P_hafsc, F5CM_H9_0077,
  S6_hla): two antigens in one item, and the panels show them separately.
- **HLA expression** (flow cytometry histograms against isotype) mapped to `measure:protein_staining` with
  qualifier `protein`. I added no flow-specific term, because method is not part of a measure. Fig. 3G (expression
  against passage) may be a % positive (`marker_positive_cells`), but the record holds no values to decide that.
- **Cytokines** (IFN-γ, IL-6 in the medium of the co-culture with mononuclear cells) mapped to
  `secreted_protein_level`. The cytokine probably comes from the added immune cells, not the cells under test; the
  term's definition ("cells secrete as part of their function") fits only loosely.
- **Cell lines**: primary hAFSC and hADSC isolates and the three Sung hiPSC lines became `adopt_own` terms. Their
  generic names (hAFSCs, hADSCs, hiPSCs (single)) got no synonyms, because they would be broader than this study's
  isolates. HPS0077 is a synonym of the already adopted CVCL_T791 (454E2).
- **colon cancer cell lines** mapped to CL:0001064 *malignant cell*, `no_ontology_term` (CL has no colon cancer cell).
- **A83-01**: ChEBI lacks it. `treatment:a83_01` already existed, so a second own id
  (`differentiation_factors:a83_01`) was needed, because own ids carry their field. One compound now has two ids.
- **ultralow attachment plates** mapped to the broader `platform:cell_aggregate`, not `embryoid_body`, because the
  value does not name EBs. Split request to substrate (`low_attachment_plate`; F6EB substrate is "not stated").
- **Split requests**: three plate values carry coating or material words (hipsc_coating, substrate); "beating after
  mononuclear cell treatment" carries treatment words. All agree with the filled fields.
- **Values the record reader may have recorded wrongly** (not fixed):
  - The colon cancer lines (Colo205, SW480, HT29, LoVo) inherit `disease_model: none` from the default context,
    which contradicts their being cancer lines.
  - Fig. 7's legend states "2 days at 37°C", but F7P/F7CM `temperature` is "not stated".
  - In F5P, groups g_hafsc_mix2 and g_hafsc_mix5 share `cell_line` "hAFSCs (mix)", so the two pools cannot be told
    apart.
  - In the H9/HPS0077 groups, substrate holds "recombinant vitronectin" (a coating), so the TCPS dish material is
    lost.
  - The treatment `density` "104 mononuclear cells/cm2" is 10⁴, with the superscript lost.

## Formula agent

- **Survival rate is the only derived quantity, and its method is stated only by citation.** Methods 2.11: "The cell survival rate of the cells was also analysed by flow cytometry after the cells were stained with 7-AAD.32,33". No formula, gating or live/dead counts are printed, so all 14 survival items get `no_formula` (completeness list), with live/(live + dead) as a labelled alternative only. I did not treat "survival rate" as a named operation like "% of baseline"; if the spec means it to be one, these should map to `part_of_whole` with the inputs not stated.
- **The by_reference input names c32 only.** The sentence cites refs 32 and 33, but an input takes one citation. c32 and c33 are both cell-culture papers from the same group; neither is obviously the source of the 7-AAD method.
- **Qualitative printed values.** "almost 100%" and "much less than 90%" are the only survival numbers. I applied `fraction_bounds` to them (code: consistent). Nothing can be rebuilt: Fig. 7 has no points and no data.
- **Bar-chart items without values.** I wrote derivations with no `output` for the ten Fig. 7A before/after comparisons so that the method gap is listed for each; code gives them "cannot check".
- **Not derivations:** IFN-γ and IL-6 production (the assay is not stated; read as measured concentrations) and the HLA flow-cytometry items (no % values printed).
