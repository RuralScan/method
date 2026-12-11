/* Read-only classification decision snapshot. No observation or score is generated. */
(function(root){const data={
  "snapshot": "11 December 2026",
  "handoff_commit": "e18da72ab798ce88c9810a6f9ae2bd4e5097ad54",
  "method_commit": "0e250f6ed3b95e51c5d143eda2dc9ed0e171309d",
  "rules": [
    {
      "key": "drought",
      "label": "Drought",
      "unit": "Percent of years with agricultural drought",
      "source": "FAO ASIS, Season 1, 1984–2025; cropland or grassland",
      "bounds": [
        "0%",
        ">0% to ≤10%",
        ">10% to ≤20%",
        ">20% to ≤100%"
      ],
      "direction": "Higher drought frequency = more concern",
      "missing": "Missing years, product codes 252/253/254, unclear applicability or incomplete 42-year baseline: Not assessed.",
      "rationale": "FAO ASIS annual Season 1 Agricultural Stress Index measures percent of selected land affected in an administrative area. Count years with **strictly >30%** affected, divide by 42 complete years (1984–2025) and multiply by 100. Higher frequency means more recurrent stress. Counts 0 / 1–4 / 5–8 / 9–42 reproduce the four bands. FAO’s frequency breaks informed the 10/20 cuts. Select cropland for crop livelihoods or FAO grassland for grazing, including one declared livelihood for mixed systems. Product codes 252/253/254, missing years or unclear grazing applicability are unassessed. The delivery grid carries administrative values. Browse and a second season can matter in Kenya. [Decision, FAO catalogue and SOFA figures 5–6](../research/2026-12-06-agricultural-drought-frequency.md) · [Kenya scope](../research/2026-12-06-kenya-rangeland-check.md)",
      "displayRule": {
        "kind": "upper",
        "cuts": [
          0,
          10,
          20
        ],
        "min": 0,
        "max": 100,
        "complete": true
      }
    },
    {
      "key": "flood",
      "label": "Flood",
      "unit": "Modelled river depth (m)",
      "source": "JRC/CEMS v2.1 · RP20 · approximately 90 m cells",
      "bounds": [
        "Independently confirmed assessed dry",
        "≥0.09 m to <1 m",
        "≥1 m to <3 m",
        "≥3 m"
      ],
      "direction": "Greater depth = higher descriptive class, not a damage estimate",
      "missing": "Producer blanks: outside mapped flood footprint — coverage interpretation unresolved. Positive depth <0.09 m: shallow / unclassified. Zero requires independent dry evidence. JRC permanent-water/spurious flags: excluded.",
      "rationale": "Deeper water gives a higher descriptive class. The **global default is JRC/CEMS v2.1 RP20** (about 90 m). **Haiti defaults to World Bank RP25** (10 m horizontal resolution). Show source and event together. Match events explicitly for comparisons, e.g. RP100. Use raw depth and CEMS legend breaks, grouping the deepest classes. Zero requires independent dry evidence. Positive depth below 0.09 m stays shallow/unclassified. Producer blanks have unresolved physical meaning. JRC permanent-water/spurious flags are excluded. Google historical wetness supplies unscored context. No universal damage threshold or numerical infrastructure priority has been approved. [11 December source policy, “Event selection and depth” and “Blank cells”](../infrastructure/2026-12-10-flood-dataset-policy.md) · [CEMS legend and Haiti band check](../research/2026-11-25-flood-hazard-classes.md)",
      "displayRule": {
        "kind": "flood",
        "cuts": [
          0.09,
          1,
          3
        ]
      }
    },
    {
      "key": "erosion",
      "label": "Soil erosion",
      "unit": "Modelled annual water erosion (t/ha/year)",
      "source": "GloSEM 2012 catalogue candidate; distributed 25 km support",
      "bounds": [
        "≥0 to ≤1",
        ">1 to ≤3",
        ">3 to ≤5",
        ">5"
      ],
      "direction": "Higher annual erosion = more concern",
      "missing": "Missing, negative or nonfinite rates: Not assessed. Valid zero: Very little. The 2019 100 m release covers cropland only.",
      "rationale": "Higher modelled loss means more erosion. Borrelli et al. (2017), Fig. 1a and Results, apply seven published bands globally. RuralScan retains the first three, pools the upper four and assigns exact 1, 3 and 5 to the lower class. Valid zero means Very little. Missing, negative and nonfinite rates are unassessed. The catalogue candidate is GloSEM 2012 (distributed 25 km). The 2019 100 m release is cropland only. Catchment-average alternatives have different process coverage and spatial support. Show the actual product and support. [Source article, limits and classification](../research/2026-11-25-soil-erosion-global-classes.md) · [Later erosion-source checks](../classifications/README.md#erosion-source-limitations-retained--29-november-2026)",
      "displayRule": {
        "kind": "upper",
        "cuts": [
          1,
          3,
          5
        ],
        "min": 0
      }
    },
    {
      "key": "heat",
      "label": "Heat",
      "unit": "Mean annual days with daily Tmax >35°C",
      "source": "CHIRTS-ERA5 daily maximum air temperature · 1991–2020",
      "bounds": [
        "Exactly 0, complete baseline",
        ">0 to <14 days/year",
        "≥14 to <28 days/year",
        "≥28 days/year"
      ],
      "direction": "More hot days = more concern",
      "missing": "Incomplete daily records: Not assessed. Exactly 35°C is not a hot day. Complete 30-year baseline required.",
      "rationale": "CHIRTS-ERA5 daily maximum air temperature, 1991–2020. Count days **strictly above** 35°C (exactly 35°C excluded), divide the complete 30-year count by 30. Higher means more frequent hot days. OECD Figure 4.2 provides two- and four-week exposure breaks. These are cumulative days anywhere in a year. Use fixed cuts across countries. Incomplete daily records are unassessed. Keep the raw days/year alongside the class. The bands describe frequency; livelihood damage thresholds remain uncalibrated. [Approval, OECD figure and CHIRTS-ERA5 source](../research/2026-12-05-rural-heat-evidence.md#haiti-baseline-check-8-december-2026)",
      "displayRule": {
        "kind": "heat",
        "cuts": [
          0,
          14,
          28
        ],
        "min": 0,
        "complete": true
      }
    },
    {
      "key": "poverty",
      "label": "Rural poverty",
      "unit": "Percent below $3/day (2021 PPP)",
      "source": "World Bank GSAP Fall 2026 · Data 2024 · poor300_ln ×100",
      "bounds": [
        "Unassigned",
        "≥0% to ≤40.86%",
        ">40.86% to ≤67.17333333333333%",
        ">67.17333333333333% to ≤100%"
      ],
      "direction": "Higher area headcount within the reference income tier = more concern",
      "missing": "Missing tier membership, missing estimate or values outside 0–100%: Not assessed. Valid zero: Low. No separate Very little cutoff.",
      "rationale": "World Bank GSAP Fall 2026, sheet Data 2024, field poor300_ln (fraction ×100). Higher means a higher area headcount within the economy’s reference tier. Exact (A,B) percentages from the CSV: LIC **(40.86, 67.17333333333333)**, LMC **(5.916666666666663, 39.486666666666665)**, UMC **(0.22, 4.2700000000000005)**. Compare unrounded percentages. Approved provisional defaults use equally weighted subnational area records within FY2027 World Bank income tiers worldwide. Review suitability locally. Haiti uses LMC and a 2012 survey lined up to 2024. Values refer to all residents of each survey area. Zero is Low. No high-income default or separate Very little cutoff. Missing membership, missing estimate or values outside 0–100 are unassessed. [Full precision in rules.csv](../classifications/rules.csv) · [World Bank sources and calibration rationale](../research/2026-11-25-poverty-context-calibration.md)",
      "displayRule": {
        "kind": "poverty",
        "cuts": [
          40.86,
          67.17333333333333
        ],
        "haiti": [
          5.916666666666663,
          39.486666666666665
        ],
        "min": 0,
        "max": 100
      }
    },
    {
      "key": "food",
      "label": "Food insecurity",
      "unit": "Published IPC acute area phase",
      "source": "Integrated Food Security Phase Classification · acute area assessment",
      "bounds": [
        "Phase 1 · Minimal",
        "Phase 2 · Stressed",
        "Phase 3 · Crisis",
        "Phase 4 · Emergency / Phase 5 · Famine (mandatory Phase 5 flag)"
      ],
      "direction": "Higher published area phase = greater severity",
      "missing": "Zero, uncovered areas, insufficient evidence or inapplicable periods: Not assessed. Retain period, current/projected status, assistance and confidence fields; household Phase 5 counts and risk of famine are separate.",
      "rationale": "Higher published Integrated Food Security Phase Classification (IPC) area phase means greater severity. Preserve native labels, period, assistance/confidence fields and current/projected status. Area Phase 5 requires critical_phase_5=true. Risk of famine and household Phase 5 counts are different fields. Only applicable area Phase 1 yields Very little. Zero, uncovered areas, insufficient evidence and inapplicable periods are unassessed. For an explicitly chronic source, published levels 1/2/3/4 map in order to the four labels. Haiti uses acute assessment areas, with geometry and timing limits. Household FIES prevalence cannot use either crosswalk. [Acute approval and published phase table](../research/2026-11-27-food-insecurity-approved.md) · [Chronic rule and source](../research/2026-11-25-food-insecurity-classes.md)",
      "displayRule": {
        "kind": "codes",
        "codes": {
          "1": 0,
          "2": 1,
          "3": 2,
          "4": 3,
          "5": 3
        },
        "flag5": true
      }
    },
    {
      "key": "biodiversity",
      "label": "Biodiversity priority",
      "unit": "BII depletion (%) and distance to KBA polygon (km)",
      "source": "NHM BII v2.1.1 limited release · 2020 · 5 arc-minutes; Key Biodiversity Areas polygons",
      "bounds": [
        "Depletion ≥0% to ≤10%; outside KBA >5 km",
        "Depletion >10% to ≤20%; outside KBA ≥1.5 to ≤5 km",
        "Depletion >20% to ≤40%; outside KBA <1.5 km",
        "Depletion >40% to ≤100%; within/on KBA"
      ],
      "direction": "Higher depletion or shorter KBA distance = more concern. Combined class is the higher of two valid component classes.",
      "missing": "Missing/invalid BII, missing polygons or incomplete search coverage: combined result Not assessed. Depletion = 100 − BII. Polygon membership checked first; boundary is High. Exactly 1.5 and 5 km outside: Low.",
      "rationale": "Classify both components independently, then take the higher class. NHM Biodiversity Intactness Index (v2.1.1 limited release, 2020, five arc-minutes) gives percent remaining. Depletion = 100 − BII. Greater depletion or shorter distance raises concern. UNEP GEO-6 for Youth’s global legend informs depletion bands. For Key Biodiversity Areas, test polygon membership first. Outside, use shortest distance to the polygon, preserving 1.5 and 5 km in Low. Distances adapt IBAT’s low-input agriculture screening table. With valid data, BII=100 means zero depletion (Very little); distance zero at the boundary is High. Missing/invalid BII, unavailable polygons or incomplete search coverage leave the combined result unassessed. Haiti requires licensed coverage including a 5 km cross-border buffer. [BII source legend and rationale](../research/2026-11-26-biodiversity-loss-classes.md) · [IBAT Table 1 adaptation and access status](../conservation/README.md)",
      "displayRule": {
        "kind": "biodiversity",
        "depletion": [
          10,
          20,
          40
        ],
        "distance": [
          1.5,
          5
        ]
      }
    },
    {
      "key": "carbon",
      "label": "Carbon loss",
      "unit": "Positive soil / woody stock loss (t C/ha over separate named periods)",
      "source": "Soil: OpenLandMap v20250204 · 30 m · 2000–2005 minus 2020–2022; woody: ESA CCI Biomass v7 · nominal 1 km · 2010–2020",
      "bounds": [
        "Unassigned for both",
        "Soil >0 to ≤1.2; woody >0 to ≤1.41",
        "Soil >1.2 to ≤3.6; woody >1.41 to ≤5.17",
        "Soil >3.6; woody >5.17"
      ],
      "direction": "Higher eligible positive stock loss = higher component class. Components retain separate periods and units.",
      "missing": "Valid non-decline: unscored. Missing, invalid, unreliable change or unconfirmed woody zero/background: Not assessed. Combined pilot carbon score: Unassessed, even with two valid component classes.",
      "rationale": "Higher eligible positive loss means a larger modelled stock decline relative to fixed global positive-loss terciles. Soil: OpenLandMap v20250204 native 30 m, 0–30 cm carbon density in kg C/m³ (packed ×0.1). Compare 2000–2005 minus 2020–2022 block stocks. Loss in t C/ha = 0.3 × difference of packed values; mask 32767 first. Temporal confidence is unverified. Woody aboveground: ESA CCI Biomass v7 nominal 1 km, 2010–2020, native diff = end minus start in Mg dry matter/ha. Loss = −0.47 × diff, requiring negative diff and valid loss flag 1 or 2. Retain flag. Valid non-decline is unscored. Unconfirmed woody zero/background, invalid or unreliable change and missing data stay unassessed. No country recalibration by default. Show both dated components under Carbon loss; **combined pilot score always Unassessed**, even with two valid classes. [Soil calculation and cuts](../research/2026-12-03-soil-carbon-classification-calibration.md) · [ESA conversion and eligibility](../research/2026-12-04-woody-carbon-numerical-calibration.md) · [Pilot decision](../research/2026-12-04-combined-carbon-classification-proposal.md#approved-pilot-display)",
      "displayRule": {
        "kind": "components",
        "soil": [
          1.2,
          3.6
        ],
        "woody": [
          1.41,
          5.17
        ]
      }
    },
    {
      "key": "water",
      "label": "Water stress",
      "unit": "WRI annual baseline category (bws_cat)",
      "source": "WRI Aqueduct 4.0 · annual baseline targeting 2019 · sub-basin",
      "bounds": [
        "Code 0",
        "Code 1",
        "Code 2",
        "Code 3 or 4; qualifying special scarcity category with flag"
      ],
      "direction": "Greater demand relative to renewable supply = more concern; classify supplied category code, not rounded percentages.",
      "missing": "Missing or unrecognised categories: Not assessed. Code 0 is valid low stress. Arid/low-use (−1) or explicitly labelled physical scarcity: High with special flag. Retain bws_raw and bws_label.",
      "rationale": "WRI Aqueduct 4.0 annual baseline, sub-basin. Use bws_cat with bws_raw and bws_label retained. Demand relative to renewable supply increases with stress. The ordinary WRI bands are <10%, 10–20%, 20–40%, 40–80%, >80% (technical note p. 11). **Classify the supplied code**, including at rounded 10/20/40/80 endpoints. Code 0 is a real low-stress observation. Combine 3/4 as High and keep arid/low-use (−1) or explicitly labelled physical scarcity as High with its special flag. Missing or unrecognised categories are unassessed. The baseline targets 2019, with demand-weighted monthly stress at basin support. [WRI p. 11, native category table and special handling](../research/2026-11-25-water-stress-four-classes.md)",
      "displayRule": {
        "kind": "codes",
        "codes": {
          "0": 0,
          "1": 1,
          "2": 2,
          "3": 3,
          "4": 3,
          "-1": 3
        },
        "scarcityCode": -1
      }
    }
  ]
};if(typeof module!=="undefined"&&module.exports)module.exports=data;else root.OpportunityRuleData=data;})(typeof window!=="undefined"?window:globalThis);
