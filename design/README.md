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

[Open the standalone preview](flood-exposure.html) for Opportunity space infrastructure exposure and optional Hotspot priority. This is a review artifact, not the deployed seven-stage visual methodology or an executable analytical release.

Controls demonstrate the 10 December 2026 source-role policy: JRC globally, World Bank revised June 2021 for Haiti, and Google historical wetness as unscored supporting evidence. Following Pete’s 11 December decision, selecting Haiti defaults to World Bank RP25 and selecting global defaults to JRC RP20. Model and return period appear on both surfaces and the exposure summary. These defaults are not a matched-return-period country comparison. RP100 remains selectable for the matched-model example; explicit unsupported source/event combinations remain unavailable. Raw-depth inspection uses invented samples only; no department totals are attributed to an opportunity footprint.

The optional priority starts off. Requesting it keeps scoring unavailable until comparable hazard/inventory coverage, a denominator, an accepted aggregation rule and duplicate-concern handling are established. Source comparison and Google never add weights. No runtime binding or deployment is included.

Serve the repository locally (`python3 -m http.server 8894 --bind 127.0.0.1`) and open `/design/flood-exposure.html`. Run presentation-state checks with `node --test design/flood-exposure.test.cjs`. Review source/event transitions, evidence toggles and the disabled scoring gate in a browser. The related method policy is being reviewed separately; versioned methodology-reference files are unchanged.

### Section 3.5 layout review · 11 December 2026

The preview now follows Sections 3.2–3.4 of the existing visual methodology: numbered teal heading, flat styling and shared typography, compact controls, four aligned infrastructure map panels, shared legend, opportunity outline, figure caption, depth-class selection and Table/Plot summary. Supporting interpretation and source details sit below the figures in expandable notes.

The four panels use deliberately non-geographic authored fixtures: one asset symbol or road segment per Low/Medium/High class, plus one unresolved record. The table and plot summarize these fixtures only. Road segments are not kilometres, populated-area records are not people, and the sample layout does not change with source/event. Actual source geometry and opportunity-footprint results remain unconnected. Context/event labels and scoring holds remain intact. This changes the review preview, not the published seven-stage site.
