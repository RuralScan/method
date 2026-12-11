# Use the Rural Scan table colours

Use the analytical table ID and a short title together wherever a figure, recipe or notebook refers to the data model. The colour pair identifies the table family. Give review state, confidence and suitability scores their own explicit labels. [Data model](../data-model/spec.md)

| ID | Label for a reader |
|---|---|
| T0 | Practice definition |
| T1 | Input datasets |
| T2 | Climate risk formulation |
| T3 | Responses to hazards by farming system |
| T4 | Suitability mappings |
| T5 | Opportunity-space indicators |
| T6 | Practice scorecard |
| T7 | Geographic context |

The shared stylesheet supplies the eight original table colours and the evidence-register colour. Use the register style with the actual register ID, such as SRC or EV. Use the parent table colour for a subdivision and retain its full ID, such as T6E for economic profiles. [Shared stylesheet](tables.css) · [Original schema diagram and colour definitions](https://github.com/CIAT/nbs_ruralscan/blob/157a26c2729c05cccf2b1d9374a63e28c97acac6/docs/erd.html#L32-L43)

## Label a figure

For the terrace example, label the steps **SRC · Terrace manual**, **EV · Rainfall observation, PDF p. 129** and **T4 · Bench terraces, annual precipitation**. Caption the decision in words. The reported 200–600 mm/year describes where the benches were observed. The compiled row retains the observation and leaves the numerical score unassigned. [Worked terrace example](../handbook/read-a-suitability-recipe.md)

Import the stylesheet into your document and apply a table ID to a label. Use normal-weight body copy outside the label. The text and border remain legible when background printing is turned off.

```html
<link rel="stylesheet" href="design/tables.css">
<span data-ruralscan-table="T4">T4 · Suitability mappings</span>
```

For plotted series, place the table ID and unit in the legend or direct labels. Distinguish overlapping series by line style or marker shape. For maps, label scored, excluded and unknown areas separately and include the spatial resolution. A caption for counts should identify the release, counted unit and whether categories overlap.

## Flood exposure integration preview

[Open Section 3.5 in the visual methodology](visual-method/03-opportunity.html?tab=5#flood) for Opportunity space infrastructure exposure and optional Hotspot priority. This is a review artifact, not the deployed seven-stage visual methodology or an executable analytical release.

Controls demonstrate the 10 December 2026 source-role policy: JRC globally, World Bank revised June 2021 for Haiti, and Google historical wetness as unscored supporting evidence. Following Pete’s 11 December decision, selecting Haiti defaults to World Bank RP25 and selecting global defaults to JRC RP20. Model and return period appear on both surfaces and the exposure summary. These defaults are not a matched-return-period country comparison. RP100 remains selectable for the matched-model example; explicit unsupported source/event combinations remain unavailable. Raw-depth inspection uses invented samples only; no department totals are attributed to an opportunity footprint.

The optional priority starts off. Requesting it keeps scoring unavailable until comparable hazard/inventory coverage, a denominator, an accepted aggregation rule and duplicate-concern handling are established. Source comparison and Google never add weights. No runtime binding or deployment is included.

Serve the repository locally (`python3 -m http.server 8894 --bind 127.0.0.1`) and open `/design/flood-exposure.html`. Run presentation-state checks with `node --test design/flood-exposure.test.cjs`. Review source/event transitions, evidence toggles and the disabled scoring gate in a browser. The related method policy is being reviewed separately; versioned methodology-reference files are unchanged.

### Section 3.5 layout review · 11 December 2026

The preview now follows Sections 3.2–3.4 of the existing visual methodology: numbered teal heading, flat styling and shared typography, compact controls, four aligned infrastructure map panels, shared legend, opportunity outline, figure caption, depth-class selection and Table/Plot summary. Supporting interpretation and source details sit below the figures in expandable notes.

The four panels use deliberately non-geographic authored fixtures: one asset symbol or road segment per Low/Medium/High class, plus one unresolved record. The table and plot summarize these fixtures only. Road segments are not kilometres, populated-area records are not people, and the sample layout does not change with source/event. Actual source geometry and opportunity-footprint results remain unconnected. Context/event labels and scoring holds remain intact. This changes the review preview, not the published seven-stage site.

### Hazard subsections · 11 December 2026

Section 3.5 now opens with an overview and linked subsections: **3.5.1 Flood** contains the existing river-flood preview; **3.5.2 Fire**, **3.5.3 Landslides** and **3.5.4 Strong winds** are explicitly unassessed placeholders. Direct earthquake and volcanic hazards are outside this NbS screen; associated landslide pathways require process-specific evidence and do not imply protection from the initiating event. Placeholder hazards supply no results or priority contributions. Existing flood controls and Section 5.2 scoring holds are unchanged.

### Geographic figure styling · 11 December 2026

The panels now use Haiti department geometry in a two-column layout with muted land/sea, internal boundaries, dark opportunity outlines, blue depth bands and asset-specific symbols. Flood ribbons, opportunity outlines and four asset records per panel remain authored fixtures, not analysis. The fixed Haiti map is independent of context/event controls. This supersedes the non-geographic layout above.

Boundary provenance: OpenStreetMap contributors / Wambacher via geoBoundaries gbOpen; represented year 2017; [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). [Source geometry](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/HTI/ADM1/geoBoundaries-HTI-ADM1_simplified.geojson); [metadata](https://www.geoboundaries.org/api/current/gbOpen/HTI/ADM1/). `flood-map-boundaries.js` is a projected display derivative distributed under the same ODbL licence. Attribution appears below the maps.

### Shared opportunity footprint correction · 11 December 2026

The independent Haiti footprint is replaced. Section 3.5 now reuses the exact Sierra Leone default selected cells and dissolved cell-edge outline from Sections 3.1–3.3: planted silvoarable agroforestry, baseline, Very high + High, seed 20261031. The snapshot contains 1,097 selected cells; source-file SHA-256 values are recorded with the display geometry. Country and district boundaries retain geoBoundaries gbOpen v6 CC-BY 4.0 attribution. This supersedes the Haiti/ODbL display derivative above.

Depth colours and four asset marks remain illustrative. They do not convert the synthetic climate index to published flood depth. A Haiti context selection withholds maps and summaries because no matching opportunity footprint is connected, while retaining the approved World Bank RP25 policy controls. This standalone snapshot is not synchronized with controls on the separately deployed seven-stage site; it matches that site's stated default footprint.

### Separate tab panels · 11 December 2026

Overview, Flood, Fire, Landslides and Strong winds now show one panel at a time. Top-level Opportunity space, Optional priority and Sources also use separate panels. Hash links and browser Back select the corresponding panel; arrow keys, Home and End navigate tabs. Switching panels preserves source/event and summary settings. Numbers remain visible.

### Exposed amounts and electricity · 11 December 2026

The default map now shows exposed amounts per shared 5 km cell, with a separate legend and unit for each panel: road km, school counts, health-facility counts, people and electricity-line km. The Flood depth alternative remains available. Cell values and schematic line traces are explicitly authored examples in `exposure-display.js`; they are not downloaded inventories, inferred capacities or flood calculations. Map and summary use the same cell values and selected depth classes. Unknown exposure is amber with dark hatching, distinct from zero, filtered-out classes and land outside the opportunity space. Symbols can be switched off and are explained below every panel; facility symbols denote occupied cells, not one symbol per facility.

Electricity lines were missing from the preview, not removed from scope. The existing Haiti review retains the OSM line/minor_line/cable fallback with completeness, voltage and operator holds. Substations, generation capacity, customers served and service disruption are not inferred. Facility capacity requires a defined measure and suitable data; this preview uses counts. The critical-infrastructure chat was consulted at Pete's request. Section 5 eligibility gates remain unchanged.

Critical-infrastructure consultation confirmed on 11 December: reviewed electricity scope covers routes (km); substations/transformers and generation facilities remain acquisition gaps. A separate Electrical sites placeholder makes this visible. No validated Sierra Leone electricity inventory was supplied. Real population exposure requires a selected population product and within-cell allocation method; facility measures remain record counts until identity and duplicate checks are resolved. Example colour breaks are presentation choices, not approved classifications.

Readability refinement: sample road/electricity traces are on by default; sample facility symbols are optional and off by default. Traces and symbols are illustrative annotations, not a complete inventory display. Pixel colours and the common summary retain all authored cell amounts.

### Water context and illustrative flood corridors · 11 December 2026

Rokel linework comes from Natural Earth's public-domain 1:10m rivers/lake-centrelines GeoJSON (retrieved 11 December 2026; file hash in `flood-water-context.js`). Other drawn watercourses and two lake shapes are explicitly schematic additions, not surveyed hydrography. The generalized Natural Earth extract did not supply the smaller lakes/waterways needed for the layout. Sea follows the existing country boundary and is labelled Atlantic Ocean.

`waterContextCells` places display-only depth bands near the drawn river/lake edges, with a separate authored unknown-coverage patch. This is a visual fixture, not a distance-to-water hazard method, a JRC result or a change to approved thresholds. Land beyond the invented flood corridors is explicitly zero exposure in the example; this is not an inference from source NoData. Lake-interior cells are permanent water and have no example inventory. The same opportunity cells and outline are retained. No coastal flooding is inferred. Maps and summaries use the same revised fixture.

Source: https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_10m_rivers_lake_centerlines.geojson ; terms: https://www.naturalearthdata.com/about/terms-of-use/ .

### Map legibility update — 11 December

Cell colours now carry infrastructure amounts without sample asset symbols or road/power traces. Every panel identifies the selected opportunity-space outline and grey land outside it. Water remains cartographic context; grey land does not mean no hazard.

## Section 3.4 classification and narrative preview

[Open Section 3.4](section-3.4.html) · [Methods and integration record](section-3.4-integration.md). The nine-problem selector displays approved class meanings, source choices, exact boundary notes and a source sidebar. Planted silvoarable agroforestry narratives are verbatim fields from the pinned historical T6 snapshot, explicitly not accepted under the current synthesis workflow. No effect rating or score is newly calculated. The dashboard table-generation workflow is untouched.

Rebuild the presentation snapshot with `python3 design/build-section-3.4.py /absolute/path/to/evidence/publication/review-queue.json`. The output includes source hashes and the evidence checkout revision. Snapshot content is display-only, not runtime configuration; changes to approved decisions must be made by their owning workflow.

## Integrated visual methodology review

[Section 3.4 in the visual methodology](visual-method/03-opportunity.html?tab=4#tp-4) is now the primary review route. The former standalone 3.4 URL redirects here. Existing table columns, filter, sorting, thumbnail maps and C.5 example controls are preserved. Each problem opens sources and class boundaries in the existing drawer; narrative details expand underneath its row. The drawer distinguishes the applied synthetic C.5 boundaries from the approved native-unit rules.

The archived v2.2.1 visual-method surface is copied into this method-owned review branch with local dependencies and navigation, leaving the retired CIAT checkout untouched. See [snapshot provenance](visual-method/README.md). This is a local/review integration, not a publication or runtime deployment. Latest Section 3.5 is integrated into the same page, with independent hazard tabs, shared opportunity cells/outline, source controls, amount maps and infographic. Both former standalone URLs redirect to this page. Other copied stages retain their baseline behaviour; the optional priority preview remains gated within 3.5.

### Electrical infrastructure mock-up

[Electrical sites and components](visual-method/03-opportunity.html?tab=5#electrical-mockup) demonstrates reporting categories and uncertainty states only. Real Artibonite diagnostic results were removed from the visual methodology at Pete’s request. No actual asset counts, record IDs or department results appear in this panel.

Electrical sites and generators/components now have illustrative per-cell maps, legends and count summaries alongside roads, schools and other assets. All values are invented mock-up records, not an actual inventory. Both categories share opportunity-space selection and depth filters; site/component counts remain separate.


## Final native-unit walkthrough — 11 December 2026

C.5 and the integrated visual methodology now share `opportunity-classification-rules.js` and `native-opportunity-display.js`. The latter classifies **invented native-unit observations**, not source data. Sections 3.2–3.4 and project-risk flood classes use exact approved endpoints. Soil and woody carbon stay separate; no combined pilot score is produced. IPC Phase 5, Aqueduct special scarcity, incomplete observations, shallow unclassified flood and missing coverage retain distinct meanings.

The old 0–100 settings no longer control these maps. Source-reference country switching does not turn the Sierra Leone geometry into Haiti observations. Future hazard projections and actual source coverage remain unassessed; infrastructure scoring remains held. Exposed asset-count colour breaks in 3.5 remain illustrative display bins, distinct from the approved flood-depth classes.

Validation: `node --test design/*test.cjs`; browser walkthrough of all seven stages, C.5, 3.4 and 3.5; practice switching and shared boundaries. Review PR #184 (follow-up to merged #179); no merge or publication.
