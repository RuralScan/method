// Read-only display snapshot; no analytical rules are executed here.
window.SECTION34 = {
  "variables": [
    {
      "visual_key": "drought",
      "variable_id": "drought_hazard",
      "label": "Drought",
      "metric": "Drought — agricultural drought frequency",
      "classes": [
        "0%",
        ">0% to 10%",
        ">10% to 20%",
        ">20% to 100%"
      ],
      "decision": "**Approved 6 December.** One score for the assessed livelihood. Use cropland for crops or grassland for grazing. Count years when >30% of the selected land type experienced FAO agricultural drought in Season 1. Require all 42 years (1984–2025). Missing data, no season or no applicable land are unassessed. [Rationale, livestock applicability and binding limits](research/2026-12-06-agricultural-drought-frequency.md)",
      "source": "FAO Annual Agricultural Stress Index, Season 1, 1984–2025; cropland or grassland.",
      "support": "Years with >30% affected / 42 × 100; administrative values delivered on a 30-arcsecond grid. All 42 valid years required.",
      "sourceNote": "priority/research/2026-12-06-agricultural-drought-frequency.md",
      "mechanism": "In Isiolo County communities in Kenya, households rated agroforestry important during drought, a farmer said deep-rooted mango trees get water from deep down, others said trees do not dry up fast and keep producing fruit when there is no rain, and 74% of respondents had planted trees with drought in mind; the study concludes that agroforestry can and does build livelihood resilience to drought, citing deep root systems that use a greater soil volume for water [ev_t3_drought_importance_quandt17_8, ev_t3_drought_deeproots_quandt17_7, ev_t3_drought_farmerquote_quandt17_12, ev_t3_drought_intentional_quandt17_14, ev_t3_drought_conclusion_quandt17_10, ev_t3_drought_roots_quandt17_2, ev_t3_drought_lh_quandt17_1]. In a French walnut-based alley-cropping system, an imposed spring drought cut full-sun pea yield by 22% while the alley-cropped yield rose 12 to 20% relative to its own rainfed baseline, though alley-cropped pea still yielded less overall than the full-sun control in both rainfall regimes [ev_drought_hazard_blan22_3]. In an eastern Canadian soybean intercrop, experimentally induced drought caused crop losses in the monocrop only [ev_drought_hazard_ipccar6ch5_4].",
      "conditions": "This row rolls up all planted-silvoarable evidence for the drought_hazard outcome; none of the units gives a size for the benefit. The Kenyan household link to perceived drought held in Burat but not in Kinna, and one Kenyan unit only states that agroforestry has been proposed for resilience rather than measuring it [ev_t3_drought_perception_quandt17_5, ev_t3_drought_lh_quandt17_1]. The French and Canadian units are high-income temperate evidence from a single season or trial each — the French result is a cushioned loss relative to the system's own rainfed baseline, not a yield advantage over full sun, and the Canadian result is reported second-hand in an IPCC chapter — so together with the Kenyan household evidence the row's transfer sits out of a close match for the LIC/LMIC target as a whole [ev_drought_hazard_blan22_3, ev_drought_hazard_ipccar6ch5_4].",
      "limits": "",
      "applicability": {
        "aezs": {
          "semi_arid": 1,
          "unknown": 2
        },
        "countries": [
          "CAN",
          "FRA",
          "KEN"
        ],
        "farming_systems": {
          "cropping_rainfed": 2,
          "mixed_crop_livestock": 1
        },
        "income_groups": {
          "high": 2,
          "lower_middle": 1
        },
        "n_sources_in_scope": 3,
        "target": {
          "income_group": "lic_lmic"
        },
        "transfer_class": "out_of_context",
        "weight_share_in_context": 0.479
      },
      "record": "agroforestry__planted_silvoarable__drought_hazard",
      "evidence": [
        {
          "id": "ev_t3_drought_lh_quandt17_1",
          "source": "quandt_resilience_2017",
          "citation": "Quandt, A. et al. (2017). The role of agroforestry in building livelihood resilience to floods and drought in semiarid Kenya. Ecology and Society.",
          "url": "https://doi.org/10.5751/es-09461-220310",
          "locator": "2",
          "state": "not recorded"
        },
        {
          "id": "ev_t3_drought_roots_quandt17_2",
          "source": "quandt_resilience_2017",
          "citation": "Quandt, A. et al. (2017). The role of agroforestry in building livelihood resilience to floods and drought in semiarid Kenya. Ecology and Society.",
          "url": "https://doi.org/10.5751/es-09461-220310",
          "locator": "2",
          "state": "not recorded"
        },
        {
          "id": "ev_t3_drought_perception_quandt17_5",
          "source": "quandt_resilience_2017",
          "citation": "Quandt, A. et al. (2017). The role of agroforestry in building livelihood resilience to floods and drought in semiarid Kenya. Ecology and Society.",
          "url": "https://doi.org/10.5751/es-09461-220310",
          "locator": "4",
          "state": "not recorded"
        },
        {
          "id": "ev_t3_drought_deeproots_quandt17_7",
          "source": "quandt_resilience_2017",
          "citation": "Quandt, A. et al. (2017). The role of agroforestry in building livelihood resilience to floods and drought in semiarid Kenya. Ecology and Society.",
          "url": "https://doi.org/10.5751/es-09461-220310",
          "locator": "5",
          "state": "not recorded"
        },
        {
          "id": "ev_t3_drought_importance_quandt17_8",
          "source": "quandt_resilience_2017",
          "citation": "Quandt, A. et al. (2017). The role of agroforestry in building livelihood resilience to floods and drought in semiarid Kenya. Ecology and Society.",
          "url": "https://doi.org/10.5751/es-09461-220310",
          "locator": "8",
          "state": "not recorded"
        },
        {
          "id": "ev_t3_drought_conclusion_quandt17_10",
          "source": "quandt_resilience_2017",
          "citation": "Quandt, A. et al. (2017). The role of agroforestry in building livelihood resilience to floods and drought in semiarid Kenya. Ecology and Society.",
          "url": "https://doi.org/10.5751/es-09461-220310",
          "locator": "9",
          "state": "not recorded"
        },
        {
          "id": "ev_t3_drought_farmerquote_quandt17_12",
          "source": "quandt_resilience_2017",
          "citation": "Quandt, A. et al. (2017). The role of agroforestry in building livelihood resilience to floods and drought in semiarid Kenya. Ecology and Society.",
          "url": "https://doi.org/10.5751/es-09461-220310",
          "locator": "9",
          "state": "not recorded"
        },
        {
          "id": "ev_t3_drought_intentional_quandt17_14",
          "source": "quandt_resilience_2017",
          "citation": "Quandt, A. et al. (2017). The role of agroforestry in building livelihood resilience to floods and drought in semiarid Kenya. Ecology and Society.",
          "url": "https://doi.org/10.5751/es-09461-220310",
          "locator": "6",
          "state": "not recorded"
        },
        {
          "id": "ev_drought_hazard_ipccar6ch5_4",
          "source": "ipcc_ar6_wg2_ch5_2022",
          "citation": "(2023). Food, Fibre and Other Ecosystem Products. Climate Change 2022 – Impacts, Adaptation and Vulnerability.",
          "url": "https://www.cambridge.org/core/services/aop-cambridge-core/content/view/16B2DB8BEC0790EA6DB2856CD8897DFF/stamped-9781009325837c5_713-906.pdf/food-fibre-and-other-ecosystem-products.pdf",
          "locator": "72",
          "state": "not recorded"
        },
        {
          "id": "ev_drought_hazard_blan22_3",
          "source": "walnut_alley_drought_shade_winterpea_2021",
          "citation": "Blanchet et al. (2021). Interactions between drought and shade on the productivity of winter pea grown in a 25‐year‐old walnut‐based alley cropping system. Journal of Agronomy and Crop Science.",
          "url": "https://agritrop.cirad.fr/597986/",
          "locator": "7",
          "state": "not recorded"
        }
      ]
    },
    {
      "visual_key": "flood",
      "variable_id": "flood_hazard",
      "label": "Flooding",
      "metric": "Flooding — JRC river-inundation depth, RP20",
      "classes": [
        "Confirmed not flooded within assessed coverage",
        "≥0.09 to <1 m",
        "≥1 to <3 m",
        "≥3 m"
      ],
      "decision": "**Approved 8 December for the 20-year river event.** Classify raw depth in metres. In the [Haiti check](research/2026-11-25-flood-hazard-classes.md#haiti-check-of-the-rp20-depth-classes), the Earth Engine category band grouped Low and Medium together. Missing coverage, unresolved shallow values, permanent water and flagged spurious depths are unassessed. Return period must be stated. [Evidence](research/2026-11-25-flood-hazard-classes.md)",
      "source": "JRC / CEMS raw river-inundation depth; global RP20. Haiti override: World Bank revised June 2021 RP25.",
      "support": "Metres; JRC approximately 90 m, Haiti World Bank 10 m. Keep selected model/event visible. Different defaults are not a matched-event comparison.",
      "sourceNote": "priority/infrastructure/2026-12-10-flood-dataset-policy.md",
      "mechanism": "Household case studies in Isiolo County, Kenya, conclude that agroforestry can and does build livelihood resilience to floods and drought [ev_t3_flood_conclusion_quandt17_11]. The quote does not describe a physical process by which trees reduce flood impact [ev_t3_flood_conclusion_quandt17_11].",
      "conditions": "The evidence is a single conclusion sentence from one Kenyan study (lower-middle income, semi-arid, mixed crop-livestock) inside the LIC/LMIC target, resting on what interviewees reported rather than a measured flood loss, so it gives no size [ev_t3_flood_conclusion_quandt17_11]. It speaks of agroforestry in general rather than a planted silvoarable design [ev_t3_flood_conclusion_quandt17_11].",
      "limits": "",
      "applicability": {
        "aezs": {
          "semi_arid": 1
        },
        "countries": [
          "KEN"
        ],
        "farming_systems": {
          "mixed_crop_livestock": 1
        },
        "income_groups": {
          "lower_middle": 1
        },
        "n_sources_in_scope": 1,
        "target": {
          "income_group": "lic_lmic"
        },
        "transfer_class": "in_context",
        "weight_share_in_context": 1.0
      },
      "record": "agroforestry__planted_silvoarable__flood_hazard",
      "evidence": [
        {
          "id": "ev_t3_flood_conclusion_quandt17_11",
          "source": "quandt_resilience_2017",
          "citation": "Quandt, A. et al. (2017). The role of agroforestry in building livelihood resilience to floods and drought in semiarid Kenya. Ecology and Society.",
          "url": "https://doi.org/10.5751/es-09461-220310",
          "locator": "9",
          "state": "not recorded"
        }
      ]
    },
    {
      "visual_key": "erosion",
      "variable_id": "soil_erosion_risk",
      "label": "Soil erosion",
      "metric": "Soil erosion — modelled soil loss, t/ha/year",
      "classes": [
        "0–1",
        ">1–3",
        ">3–5",
        ">5"
      ],
      "decision": "**Approved.** Retain first three published erosion bands and combine higher bands; upper-inclusive endpoints. Not a universal soil-specific safe-loss threshold. Cropland-only and catchment products retain their separate limitations. [Rationale](research/2026-11-25-soil-erosion-global-classes.md)",
      "source": "GloSEM: broad global context and finer cropland candidates; source depends on land-system coverage.",
      "support": "Modelled soil loss, tonnes/ha/year. GloSEM 1.3 2019 is cropland-only; do not fill forest or other land with cropland estimates.",
      "sourceNote": "priority/research/2026-11-26-soil-erosion-binding.md",
      "mechanism": "Trees combined with crops, as alley cropping or contour hedgerow intercropping, protect the soil surface with living plants, litter and mulch and bind it with extended fine roots. A review compiling plot and field studies against sole crops found silvoarable agroforestry cut soil loss by 66% on average and water loss by 43% [ev_erosion_hazard_zhu19_2, ev_runoff_reduction_zhu19_2]. The same Nigerian alley-cropping model also projects soil loss directly: over a 20-year horizon on a sloping field, 2 m-spaced Leucaena alley cropping gives the lowest predicted cumulative soil loss of the systems compared (2.5 t/ha), against 17.8 t/ha for the traditional short-cycle bush fallow it is compared with; 4 m spacing follows at 9.9 t/ha, still below the no-till (14 t/ha) and bush-fallow controls [ev_erosion_hazard_ehui90_1, ev_erosion_hazard_ehui90_2, ev_erosion_hazard_ehui90_3]. On a steep hillslope in Laguna, the Philippines, a randomised trial of contour hedgerows (Desmanthus virgatus) on maize-mungbean alleys found annual soil loss fell step-wise with each added practice: from 124 t/ha/yr under the farmer's up-and-down-slope tillage, to 40 t/ha/yr once contour hedgerows and contour tillage were added, to 3 t/ha/yr once the hedgerow trimmings and crop residues were also spread as mulch, to 0.2 t/ha/yr once zero tillage was added on top of hedgerows and mulch; the hedgerow-plus-contour-tillage treatment alone also produced only about half as much annual runoff as the farmer's practice [ev_erosion_hazard_paningbatan95_1, ev_erosion_hazard_paningbatan95_2, ev_erosion_hazard_paningbatan95_3, ev_runoff_reduction_paningbatan95_4]. In Jiangxi Province, China, a randomised trial intercropping peanut with Choerospondias axillaris trees on a sloping field found mean soil loss per rainfall event fell by 25.3% with younger trees and by 32.0% with older trees compared with mono-cropped peanut [ev_erosion_hazard_wei07_1, ev_erosion_hazard_wei07_2].",
      "conditions": "The review-based average rests on a single review whose percentages are averages of compiled study reductions, not weighted meta-analytic effects, and which gives no country or income-group breakdown [ev_erosion_hazard_zhu19_2]. The newer field and modelled evidence now carries most of the weight in this row and points the same way: in Nigeria, a modelled 2 m alley-cropping system gives the lowest predicted 20-year cumulative soil loss of the systems compared, and in the Philippines, a hillside field trial found soil loss fall from 124 to 40 t/ha/yr once contour hedgerows and contour tillage were added to the farmer's practice, falling further to 3 and then 0.2 t/ha/yr as mulch and zero tillage were added on top [ev_erosion_hazard_ehui90_1, ev_erosion_hazard_paningbatan95_1, ev_erosion_hazard_paningbatan95_2, ev_erosion_hazard_paningbatan95_3]. The Nigerian erosion figures are modelled, not measured, running a simplified USLE-based erosion model calibrated to plot-level erosion rates from the same research station, and the model's own ranking shows erosion as time-dependent: initial erosion rates are lower under no-till than under the 4 m alley, with the alley only overtaking by the end of the 20-year horizon. The Philippines result is bundled: each successive treatment adds a co-practice (contour tillage, then mulch from the hedgerow trimmings and crop residues, then zero tillage) on top of the hedgerows, so the hedgerow-alone share of the reduction cannot be separated from the tillage and mulch changes that go with it, and even the hedgerow-plus-contour-tillage treatment is still called 'considerable' soil loss by the authors, not yet a tolerable rate. Both the Philippines and Nigeria results sit inside the LIC/LMIC target; the Chinese trial is upper-middle-income evidence. The same Chinese trial found a reversal on runoff: mean runoff per event was higher in both tree-intercropped treatments than in mono-cropped peanut, even though soil loss was lower — the authors attribute the higher runoff to surface seals and crusts forming on the untilled soil under and between the tree rows, while tillage of the peanut area itself raised infiltration there; the engine counts this as measured harm for some adopters [ev_runoff_reduction_wei07_3]. In China, mean soil loss per rainfall event fell with both younger and older intercropped trees against mono-cropped peanut, but mean runoff per event was higher in both tree treatments than in the mono-crop — a reversal the authors attribute to surface seals forming on the untilled soil near the trees rather than to the trees raising runoff generally [ev_erosion_hazard_wei07_1, ev_erosion_hazard_wei07_2].",
      "limits": {
        "ids": [
          "ev_runoff_reduction_wei07_3"
        ],
        "n_sources": 1,
        "n_units": 1
      },
      "applicability": {
        "aezs": {
          "unknown": 4
        },
        "countries": [
          "CHN",
          "NGA",
          "PHL"
        ],
        "farming_systems": {
          "cropping_rainfed": 3,
          "unknown": 1
        },
        "income_groups": {
          "lower_middle": 1,
          "unknown": 1,
          "upper_middle": 2
        },
        "n_sources_in_scope": 4,
        "target": {
          "income_group": "lic_lmic"
        },
        "transfer_class": "adjacent",
        "weight_share_in_context": 0.2
      },
      "record": "agroforestry__planted_silvoarable__soil_erosion_risk",
      "evidence": [
        {
          "id": "ev_runoff_reduction_zhu19_2",
          "source": "zhu_2019",
          "citation": "Zhu et al. (2019). Reductions in water, soil and nutrient losses and pesticide pollution in agroforestry practices: a review of evidence and processes. Plant and Soil.",
          "url": "https://hal.science/hal-02490364/",
          "locator": "22",
          "state": "not recorded"
        },
        {
          "id": "ev_erosion_hazard_zhu19_2",
          "source": "zhu_2019",
          "citation": "Zhu et al. (2019). Reductions in water, soil and nutrient losses and pesticide pollution in agroforestry practices: a review of evidence and processes. Plant and Soil.",
          "url": "https://hal.science/hal-02490364/",
          "locator": "22",
          "state": "not recorded"
        },
        {
          "id": "ev_erosion_hazard_paningbatan95_1",
          "source": "lal_alley_erosion_hilly_philippines_1995",
          "citation": "Paningbatan et al. (1995). Alley cropping for managing soil erosion of hilly lands in the Philippines. Soil Technology.",
          "url": "https://doi.org/10.1016/0933-3630(95)00019-4",
          "locator": "4",
          "state": "not recorded"
        },
        {
          "id": "ev_erosion_hazard_paningbatan95_2",
          "source": "lal_alley_erosion_hilly_philippines_1995",
          "citation": "Paningbatan et al. (1995). Alley cropping for managing soil erosion of hilly lands in the Philippines. Soil Technology.",
          "url": "https://doi.org/10.1016/0933-3630(95)00019-4",
          "locator": "4",
          "state": "not recorded"
        },
        {
          "id": "ev_erosion_hazard_paningbatan95_3",
          "source": "lal_alley_erosion_hilly_philippines_1995",
          "citation": "Paningbatan et al. (1995). Alley cropping for managing soil erosion of hilly lands in the Philippines. Soil Technology.",
          "url": "https://doi.org/10.1016/0933-3630(95)00019-4",
          "locator": "4",
          "state": "not recorded"
        },
        {
          "id": "ev_runoff_reduction_paningbatan95_4",
          "source": "lal_alley_erosion_hilly_philippines_1995",
          "citation": "Paningbatan et al. (1995). Alley cropping for managing soil erosion of hilly lands in the Philippines. Soil Technology.",
          "url": "https://doi.org/10.1016/0933-3630(95)00019-4",
          "locator": "6",
          "state": "not recorded"
        },
        {
          "id": "ev_erosion_hazard_ehui90_1",
          "source": "kang_econ_erosion_alley_notill_nigeria_1990",
          "citation": "Ehui et al. (1990). Economic analysis of soil erosion effects in alley cropping, no-till and bush fallow systems in South Western Nigeria. Agricultural Systems.",
          "url": "https://doi.org/10.1016/0308-521x(90)90013-g",
          "locator": "7",
          "state": "not recorded"
        },
        {
          "id": "ev_erosion_hazard_ehui90_2",
          "source": "kang_econ_erosion_alley_notill_nigeria_1990",
          "citation": "Ehui et al. (1990). Economic analysis of soil erosion effects in alley cropping, no-till and bush fallow systems in South Western Nigeria. Agricultural Systems.",
          "url": "https://doi.org/10.1016/0308-521x(90)90013-g",
          "locator": "7",
          "state": "not recorded"
        },
        {
          "id": "ev_erosion_hazard_ehui90_3",
          "source": "kang_econ_erosion_alley_notill_nigeria_1990",
          "citation": "Ehui et al. (1990). Economic analysis of soil erosion effects in alley cropping, no-till and bush fallow systems in South Western Nigeria. Agricultural Systems.",
          "url": "https://doi.org/10.1016/0308-521x(90)90013-g",
          "locator": "7",
          "state": "not recorded"
        },
        {
          "id": "ev_erosion_hazard_wei07_1",
          "source": "antecedent_soilmoist_runoff_erosion_alley_2007",
          "citation": "Wei et al. (2007). Effects of antecedent soil moisture on runoff and soil erosion in alley cropping systems. Agricultural Water Management.",
          "url": "https://doi.org/10.1016/j.agwat.2007.08.007",
          "locator": "5",
          "state": "not recorded"
        },
        {
          "id": "ev_erosion_hazard_wei07_2",
          "source": "antecedent_soilmoist_runoff_erosion_alley_2007",
          "citation": "Wei et al. (2007). Effects of antecedent soil moisture on runoff and soil erosion in alley cropping systems. Agricultural Water Management.",
          "url": "https://doi.org/10.1016/j.agwat.2007.08.007",
          "locator": "5",
          "state": "not recorded"
        },
        {
          "id": "ev_runoff_reduction_wei07_3",
          "source": "antecedent_soilmoist_runoff_erosion_alley_2007",
          "citation": "Wei et al. (2007). Effects of antecedent soil moisture on runoff and soil erosion in alley cropping systems. Agricultural Water Management.",
          "url": "https://doi.org/10.1016/j.agwat.2007.08.007",
          "locator": "5",
          "state": "not recorded"
        }
      ]
    },
    {
      "visual_key": "heat",
      "variable_id": "heat_stress_hazard",
      "label": "Heat stress",
      "metric": "Heat — mean annual days with Tmax >35°C, 1991–2020",
      "classes": [
        "Zero exceedances, complete record",
        ">0 to <14 days/year",
        "≥14 to <28 days/year",
        "≥28 days/year"
      ],
      "decision": "**Approved for cross-country scoping.** OECD two- and four-week exposure breaks, with RuralScan endpoint and grouping conventions. The [Haiti check](research/2026-12-05-rural-heat-evidence.md#haiti-baseline-check-8-december-2026) found all four classes in complete records. Show raw frequency. Livelihood severity remains uncalibrated. [Rural evidence and approved display rule](research/2026-12-05-rural-heat-evidence.md)",
      "source": "CHIRTS-ERA5 daily maximum temperature, baseline 1991–2020.",
      "support": "Mean annual days with Tmax >35°C. Complete-record zero only; frequency is not a calibrated livelihood-loss estimate.",
      "sourceNote": "priority/research/2026-12-05-rural-heat-evidence.md",
      "mechanism": "The only unit for this family's heat-stress mitigation is a single cited finding: in a German poplar alley-cropping system, air temperature on hot summer days was 3.4°C lower than in a sole wheat system [ev_microclimate_buffering_dobhal24_4]. In semi-arid Kenya, dispersed Grevillea robusta trees over maize lowered the maize's own seasonal mean maximum growing-point temperature by 2.5 to 6.0 degrees C compared with unshaded sole maize, depending on the season [ev_microclimate_buffering_lott09_5].",
      "conditions": "This cell is data deficient: the German unit is a second-hand citation (Dobhal et al. citing Kanzler et al. 2019), not a measurement this register holds directly, and the review names no replication — a second independent source or a directly measured finding would let this cell state a class [ev_microclimate_buffering_dobhal24_4]. It is also high-income temperate German evidence, outside the LIC/LMIC target, so the row transfers out of context [ev_microclimate_buffering_dobhal24_4]. That Kenyan cooling was measured on a dispersed-tree system that also cut maize grain yield severely in the same seasons, so the cooler microclimate did not translate into a production benefit there [ev_microclimate_buffering_lott09_5].",
      "limits": "",
      "applicability": {
        "aezs": {
          "temperate_europe": 1,
          "unknown": 1
        },
        "countries": [
          "DEU",
          "KEN"
        ],
        "farming_systems": {
          "cropping_rainfed": 2
        },
        "income_groups": {
          "high": 1,
          "lower_middle": 1
        },
        "n_sources_in_scope": 2,
        "target": {
          "income_group": "lic_lmic"
        },
        "transfer_class": "in_context",
        "weight_share_in_context": 0.806
      },
      "record": "agroforestry__planted_silvoarable__heat_stress_hazard",
      "evidence": [
        {
          "id": "ev_microclimate_buffering_dobhal24_4",
          "source": "dobhal_2024",
          "citation": "Dobhal et al. (2024). Global assessment of production benefits and risk reduction in agroforestry during extreme weather events under climate change scenarios. Frontiers in Forests and Global Change.",
          "url": "https://www.frontiersin.org/journals/forests-and-global-change/articles/10.3389/ffgc.2024.1379741/pdf",
          "locator": "5",
          "state": "not recorded"
        },
        {
          "id": "ev_microclimate_buffering_lott09_5",
          "source": "lott_2009_cited",
          "citation": "Lott et al. (2009). Understorey microclimate and crop performance in a Grevillea robusta-based agroforestry system in semi-arid Kenya. Agricultural and Forest Meteorology.",
          "url": "https://www.cifor-icraf.org/publications/downloads/Publications/PDFS/JA09020.pdf",
          "locator": "4",
          "state": "not recorded"
        }
      ]
    },
    {
      "visual_key": "poverty",
      "variable_id": "rural_poverty",
      "label": "Rural poverty",
      "metric": "Rural poverty — share below $3/day, 2021 PPP",
      "classes": [
        "No justified separate cutoff",
        "≤ first income-tier cut",
        "> first and ≤ second cut",
        "> second cut"
      ],
      "decision": "**Income-tier design and numerical provisional defaults approved, 2 December 2026.** LIC: 40.86 / 67.17%; LMC: 5.92 / 39.49%; UMC: 0.22 / 4.27% (rounded here). Fixed area-record terciles; contextual review required. All-population rates are not rural-only estimates. [Full precision and rationale](classifications/README.md#poverty)",
      "source": "World Bank GSAP Fall 2026; poor300_ln, estimates aligned to 2024; $3/day, 2021 PPP.",
      "support": "Fraction × 100. Published subnational survey areas; all population, not rural-only. Select FY2027 income-tier reference.",
      "sourceNote": "priority/research/2026-11-25-poverty-context-calibration.md",
      "mechanism": "Trees planted in rows with arable crops moderately raise income, mainly through fertiliser-tree soil fertility effects, intercrop diversification, and eventual timber or fruit harvests on top of the annual crop. Net revenue from a Gmelina-mango-pigeon pea intercrop in India was reported as up to 2.66 times higher than the pigeon pea sole crop [ev_economic_return_biswas22_1], and alley cropping with Acacia senegal in Sudan raised sorghum net revenue from 501 to 558 Sudanese pounds per hectare [ev_economic_return_fadl13_4]. Eucalyptus timber intercropped with field crops in India gave a benefit-cost ratio of 3.5 to 1, compared with 1.3 to 1 for agricultural crops alone [ev_economic_return_ram11_4], and alley cropping in Nigeria returned a net present value of 1755 Nigerian naira per hectare, more than the no-till and other alley-cropping comparators [ev_economic_return_ehui90_7]. In farmer-managed trials in western Kenya, improved fallows gave a seasonal net gain of $22.33 per acre with tephrosia and $19.96 with crotalaria compared with using no inputs [ev_economic_return_place05_4, ev_economic_return_place05_5]. Fertiliser trees also protect farmers against drought-year crop failure: in Zambia, a farmer who had planted fertiliser trees lost only 90 US dollars in sunk cost when a crop failed, against 164 US dollars for a farmer who had invested in inorganic fertiliser [ev_economic_return_chaudhury11_1]. Fuelwood is counted here as an indirect measure of poverty: a systematic review (Castle et al.) reports, citing a Kenyan agroforestry programme, that agroforestry led to significant reductions in fuelwood purchases, with 49 percentage points fewer households buying firewood in Lower Nyando and 4 points fewer in Middle Nyando [ev_t6_ecosvc_firewood_castle21_12].",
      "conditions": "The benefit depends on which intercrop combination and management regime is used, and is not universal. A meta-analysis found that crop-fruit tree intercropping in China had a negative effect on productivity [ev_household_income_castle21s_2], and the same Indian Gmelina trial's higher net returns were measured against a high-cost mango sole crop, so the size of the gain depends on the alternative crop chosen [ev_economic_return_biswas22_2]. In Nigeria, net present value for sweet orange monocropped or intercropped was negative for the monocrop and for one intercrop combination, and positive only with cassava and maize or with chilli pepper and amaranthus [ev_economic_return_aiyel01_1]. Alley cropping with nitrogen-fixing trees and mulch from multi-purpose trees was profitable in land- and labour-abundant conditions [ev_economic_return_korm99_5] but, as the same source separately records, not where land is a scarce resource [ev_economic_return_korm99_6]. An improved-fallow system in Malawi stayed profitable, with a value-cost ratio above 4.0, only while fertiliser prices were low; when fertiliser prices rose, the comparable rotation fell to a value-cost ratio at or below 2.5 [ev_economic_return_snapp10_1]. Adoption of improved fallows and biomass transfer in Kenya remained too small in area after six years to produce a significant household-level welfare impact [ev_household_income_place05_2]. Most of the quantified gains are from low- and lower-middle-income countries in sub-Saharan Africa and South Asia, with one upper-middle-income harm finding from China. The fuelwood finding is second-hand and measures money no longer spent on firewood, not a rise in income [ev_t6_ecosvc_firewood_castle21_12].",
      "limits": {
        "ids": [
          "ev_economic_return_biswas22_2",
          "ev_economic_return_korm99_6",
          "ev_household_income_castle21s_2"
        ],
        "n_sources": 3,
        "n_units": 3
      },
      "applicability": {
        "aezs": {
          "semi_arid": 1,
          "sub_humid_tropics": 1,
          "unknown": 12
        },
        "countries": [
          "CHN",
          "CMR",
          "ETH",
          "IND",
          "KEN",
          "MOZ",
          "MWI",
          "NGA",
          "SDN",
          "ZMB"
        ],
        "farming_systems": {
          "cropping_irrigated": 2,
          "cropping_rainfed": 6,
          "tree_perennial": 1,
          "unknown": 5
        },
        "income_groups": {
          "lic_lmic": 1,
          "low": 4,
          "lower_middle": 9,
          "unknown": 1,
          "upper_middle": 2
        },
        "n_sources_in_scope": 14,
        "target": {
          "income_group": "lic_lmic"
        },
        "transfer_class": "in_context",
        "weight_share_in_context": 0.777
      },
      "record": "agroforestry__planted_silvoarable__rural_poverty",
      "evidence": [
        {
          "id": "ev_t6_income_timebenefit_castle21_6",
          "source": "castle_sr_2021",
          "citation": "Castle, S. E. et al. (2021). The impacts of agroforestry on agricultural productivity, ecosystem services, and human well‐being in low‐ and middle‐income countries: A systematic review. Campbell Systematic Reviews.",
          "url": "https://doi.org/10.1002/cl2.1167",
          "locator": "23",
          "state": "not recorded"
        },
        {
          "id": "ev_t6_ecosvc_firewood_castle21_12",
          "source": "castle_sr_2021",
          "citation": "Castle, S. E. et al. (2021). The impacts of agroforestry on agricultural productivity, ecosystem services, and human well‐being in low‐ and middle‐income countries: A systematic review. Campbell Systematic Reviews.",
          "url": "https://doi.org/10.1002/cl2.1167",
          "locator": "26",
          "state": "not recorded"
        },
        {
          "id": "ev_household_income_castle21s_2",
          "source": "castle_sr_2021",
          "citation": "Castle, S. E. et al. (2021). The impacts of agroforestry on agricultural productivity, ecosystem services, and human well‐being in low‐ and middle‐income countries: A systematic review. Campbell Systematic Reviews.",
          "url": "https://doi.org/10.1002/cl2.1167",
          "locator": "22",
          "state": "not recorded"
        },
        {
          "id": "ev_household_income_castle21s_4",
          "source": "castle_sr_2021",
          "citation": "Castle, S. E. et al. (2021). The impacts of agroforestry on agricultural productivity, ecosystem services, and human well‐being in low‐ and middle‐income countries: A systematic review. Campbell Systematic Reviews.",
          "url": "https://doi.org/10.1002/cl2.1167",
          "locator": "23",
          "state": "not recorded"
        },
        {
          "id": "ev_household_income_castle21s_5",
          "source": "castle_sr_2021",
          "citation": "Castle, S. E. et al. (2021). The impacts of agroforestry on agricultural productivity, ecosystem services, and human well‐being in low‐ and middle‐income countries: A systematic review. Campbell Systematic Reviews.",
          "url": "https://doi.org/10.1002/cl2.1167",
          "locator": "23",
          "state": "not recorded"
        },
        {
          "id": "ev_household_income_castle21s_6",
          "source": "castle_sr_2021",
          "citation": "Castle, S. E. et al. (2021). The impacts of agroforestry on agricultural productivity, ecosystem services, and human well‐being in low‐ and middle‐income countries: A systematic review. Campbell Systematic Reviews.",
          "url": "https://doi.org/10.1002/cl2.1167",
          "locator": "23",
          "state": "not recorded"
        },
        {
          "id": "ev_household_income_reed17_1",
          "source": "reed_2017",
          "citation": "Reed et al. (2017). Trees for life: The ecosystem service contribution of trees to food production and livelihoods in the tropics. Forest Policy and Economics.",
          "url": "https://researchonline.jcu.edu.au/54001/1/54001%20Reed%20et%20al%202017.pdf",
          "locator": "5",
          "state": "not recorded"
        },
        {
          "id": "ev_household_income_reed17_2",
          "source": "reed_2017",
          "citation": "Reed et al. (2017). Trees for life: The ecosystem service contribution of trees to food production and livelihoods in the tropics. Forest Policy and Economics.",
          "url": "https://researchonline.jcu.edu.au/54001/1/54001%20Reed%20et%20al%202017.pdf",
          "locator": "5",
          "state": "not recorded"
        },
        {
          "id": "ev_household_income_reed17_3",
          "source": "reed_2017",
          "citation": "Reed et al. (2017). Trees for life: The ecosystem service contribution of trees to food production and livelihoods in the tropics. Forest Policy and Economics.",
          "url": "https://researchonline.jcu.edu.au/54001/1/54001%20Reed%20et%20al%202017.pdf",
          "locator": "5",
          "state": "not recorded"
        },
        {
          "id": "ev_household_income_ieg20_3",
          "source": "ieg_ethiopia_slmp_ppar_2020",
          "citation": "Independent Evaluation Group (2020). Project Performance Assessment Report: Ethiopia - Sustainable Land Management Project I and II. Report No. 153559. October 14, 2020. World Bank.",
          "url": "https://documents.worldbank.org/curated/en/126731603826296434/pdf/Ethiopia-Sustainable-Land-Management-Project-I-and-II.pdf",
          "locator": "32",
          "state": "not recorded"
        },
        {
          "id": "ev_household_income_place05_2",
          "source": "place_2005_ifpri_rr142",
          "citation": "Research Institute (IFPRI) (2005). The impact of agroforestry-based soil fertility replenishment practices on the poor in Western Kenya Report. .",
          "url": "https://cgspace.cgiar.org/server/api/core/bitstreams/1354959a-d6d1-4534-90ae-cf7c45bc72c7/content",
          "locator": "8",
          "state": "not recorded"
        },
        {
          "id": "ev_economic_return_place05_3",
          "source": "place_2005_ifpri_rr142",
          "citation": "Research Institute (IFPRI) (2005). The impact of agroforestry-based soil fertility replenishment practices on the poor in Western Kenya Report. .",
          "url": "https://cgspace.cgiar.org/server/api/core/bitstreams/1354959a-d6d1-4534-90ae-cf7c45bc72c7/content",
          "locator": "79",
          "state": "not recorded"
        },
        {
          "id": "ev_economic_return_place05_4",
          "source": "place_2005_ifpri_rr142",
          "citation": "Research Institute (IFPRI) (2005). The impact of agroforestry-based soil fertility replenishment practices on the poor in Western Kenya Report. .",
          "url": "https://cgspace.cgiar.org/server/api/core/bitstreams/1354959a-d6d1-4534-90ae-cf7c45bc72c7/content",
          "locator": "79",
          "state": "not recorded"
        },
        {
          "id": "ev_economic_return_place05_5",
          "source": "place_2005_ifpri_rr142",
          "citation": "Research Institute (IFPRI) (2005). The impact of agroforestry-based soil fertility replenishment practices on the poor in Western Kenya Report. .",
          "url": "https://cgspace.cgiar.org/server/api/core/bitstreams/1354959a-d6d1-4534-90ae-cf7c45bc72c7/content",
          "locator": "79",
          "state": "not recorded"
        },
        {
          "id": "ev_economic_return_chaudhury11_1",
          "source": "chaudhury_2011_icraf_wp_zambia_honduras",
          "citation": "Chaudhury et al. (2011). Climate change adaptation and social protection in agroforestry systems: enhancing adaptive capacity and minimizing risk of drought in Zambia and Honduras. .",
          "url": "https://apps.worldagroforestry.org/downloads/Publications/PDFS/WP11269.pdf",
          "locator": "14",
          "state": "not recorded"
        },
        {
          "id": "ev_economic_return_snapp10_1",
          "source": "snapp_2010_econ",
          "citation": "Snapp et al. (2010). Biodiversity can support a greener revolution in Africa. Proceedings of the National Academy of Sciences.",
          "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC2996441/pdf/pnas.201007199.pdf",
          "locator": "3",
          "state": "not recorded"
        },
        {
          "id": "ev_economic_return_aiyel01_1",
          "source": "aiyelaagbe_2001_econ",
          "citation": "Aiyelaagbe (2001). Productivity of an Intercropped Sweet Orange Orchard in Southwestern Nigeria. Biological Agriculture &amp; Horticulture.",
          "url": "NA",
          "locator": "2",
          "state": "not recorded"
        },
        {
          "id": "ev_economic_return_aiyel01_2",
          "source": "aiyelaagbe_2001_econ",
          "citation": "Aiyelaagbe (2001). Productivity of an Intercropped Sweet Orange Orchard in Southwestern Nigeria. Biological Agriculture &amp; Horticulture.",
          "url": "NA",
          "locator": "2",
          "state": "not recorded"
        },
        {
          "id": "ev_economic_return_aiyel01_3",
          "source": "aiyelaagbe_2001_econ",
          "citation": "Aiyelaagbe (2001). Productivity of an Intercropped Sweet Orange Orchard in Southwestern Nigeria. Biological Agriculture &amp; Horticulture.",
          "url": "NA",
          "locator": "2",
          "state": "not recorded"
        },
        {
          "id": "ev_household_income_aiyel01_4",
          "source": "aiyelaagbe_2001_econ",
          "citation": "Aiyelaagbe (2001). Productivity of an Intercropped Sweet Orange Orchard in Southwestern Nigeria. Biological Agriculture &amp; Horticulture.",
          "url": "NA",
          "locator": "6",
          "state": "not recorded"
        },
        {
          "id": "ev_economic_return_fadl13_4",
          "source": "fadl_2013_econ",
          "citation": "Fadl (2012). Influence of Acacia senegal agroforestry system on growth and yield of sorghum, sesame, roselle and gum in north Kordofan State, Sudan. Journal of Forestry Research.",
          "url": "NA",
          "locator": "4",
          "state": "not recorded"
        },
        {
          "id": "ev_economic_return_fadl13_5",
          "source": "fadl_2013_econ",
          "citation": "Fadl (2012). Influence of Acacia senegal agroforestry system on growth and yield of sorghum, sesame, roselle and gum in north Kordofan State, Sudan. Journal of Forestry Research.",
          "url": "NA",
          "locator": "4",
          "state": "not recorded"
        },
        {
          "id": "ev_economic_return_fadl13_6",
          "source": "fadl_2013_econ",
          "citation": "Fadl (2012). Influence of Acacia senegal agroforestry system on growth and yield of sorghum, sesame, roselle and gum in north Kordofan State, Sudan. Journal of Forestry Research.",
          "url": "NA",
          "locator": "4",
          "state": "not recorded"
        },
        {
          "id": "ev_economic_return_korm99_5",
          "source": "kormawa_1999_econ",
          "citation": "Kormawa et al. (1999). ECONOMIC EVALUATION OF USING MULCH FROM MULTI-PURPOSE TREES IN MAIZE-BASED PRODUCTION SYSTEMS IN SOUTH-WESTERN NIGERIA. Experimental Agriculture.",
          "url": "NA",
          "locator": "6",
          "state": "not recorded"
        },
        {
          "id": "ev_economic_return_korm99_6",
          "source": "kormawa_1999_econ",
          "citation": "Kormawa et al. (1999). ECONOMIC EVALUATION OF USING MULCH FROM MULTI-PURPOSE TREES IN MAIZE-BASED PRODUCTION SYSTEMS IN SOUTH-WESTERN NIGERIA. Experimental Agriculture.",
          "url": "NA",
          "locator": "8",
          "state": "not recorded"
        },
        {
          "id": "ev_economic_return_biswas22_1",
          "source": "adhikary_2022_econ",
          "citation": "Biswas et al. (2022). Agroforestry offers multiple ecosystem services in degraded lateritic soils. Journal of Cleaner Production.",
          "url": "",
          "locator": "5",
          "state": "not recorded"
        },
        {
          "id": "ev_economic_return_biswas22_2",
          "source": "adhikary_2022_econ",
          "citation": "Biswas et al. (2022). Agroforestry offers multiple ecosystem services in degraded lateritic soils. Journal of Cleaner Production.",
          "url": "",
          "locator": "5",
          "state": "not recorded"
        },
        {
          "id": "ev_economic_return_wang23_1",
          "source": "li_2022_econ",
          "citation": "Wang et al. (2023). Juvenile plumcot tree can improve fruit quality and economic benefits by intercropping with alfalfa in semi-arid areas. Agricultural Systems.",
          "url": "",
          "locator": "7",
          "state": "not recorded"
        },
        {
          "id": "ev_economic_return_tonye95_1",
          "source": "tonye_1995_econ",
          "citation": "Tonye et al. (1995). Agronomic and economic evaluation of methods of establishing alley cropping under a maize/groundnut intercrop system. Agriculture, Ecosystems &amp; Environment.",
          "url": "NA",
          "locator": "7",
          "state": "not recorded"
        },
        {
          "id": "ev_economic_return_ehui90_7",
          "source": "kang_econ_erosion_alley_notill_nigeria_1990",
          "citation": "Ehui et al. (1990). Economic analysis of soil erosion effects in alley cropping, no-till and bush fallow systems in South Western Nigeria. Agricultural Systems.",
          "url": "https://doi.org/10.1016/0308-521x(90)90013-g",
          "locator": "12",
          "state": "not recorded"
        },
        {
          "id": "ev_economic_return_ram11_4",
          "source": "ram_2011_cited",
          "citation": "Ram J, Dagar JC, Lal K, Singh G, Toky OP, Tanwar VS, Dar SR, Chauhan MK (2011). Biodrainage to combat waterlogging, increase farm productivity and sequester carbon in canal command areas of northwest India. Current Science 100(11):1673-1680.",
          "url": "https://www.currentscience.ac.in/Volumes/100/11/1673.pdf",
          "locator": "7",
          "state": "not recorded"
        }
      ]
    },
    {
      "visual_key": "food",
      "variable_id": "food_insecurity",
      "label": "Food insecurity",
      "metric": "Food insecurity — applicable IPC acute area phase",
      "classes": [
        "Phase 1, Minimal",
        "Phase 2, Stressed",
        "Phase 3, Crisis",
        "Phase 4, Emergency; Phase 5, Famine"
      ],
      "decision": "**Approved for acute assessments.** Preserve native labels; mandatory Phase 5 flag. Acute and chronic assessments remain distinct; earlier chronic 1/2/3/4 mapping is retained for applicable chronic sources. FIES percentages cannot use these phase classes. [Approval and limitations](research/2026-11-27-food-insecurity-approved.md)",
      "source": "Applicable IPC acute area-phase assessment; retain native phase and assessment period.",
      "support": "Haiti inspected period: September 2026–February 2027. Phase 5 flag mandatory. Acute, chronic and FIES prevalence are different measures.",
      "sourceNote": "priority/research/2026-11-27-food-insecurity-approved.md",
      "mechanism": "Planted fertilizer trees and improved fallows are expected to improve food security by raising staple yields. A systematic review cites a Malawi study in which adopters of fertilizer trees were more food secure owing to significantly higher maize yields, with food crop value up 35%, and a Zambian matched comparison finding a 1.069 month increase in the number of months per year with enough grown food [ev_t6_foodsec_ferttree_castle21_8, ev_t6_foodsec_synthesis_castle21_9, ev_food_security_castle21s_3].",
      "conditions": "This cell is data deficient, not evidence of no effect. Every unit comes from one systematic review reporting earlier studies second-hand, and the same review cites a Kenyan improved-fallow study that found no significant results on nutritional measurements [ev_food_security_castle21s_2]. A second independent source, or a measured finding taken from the original studies, would let this cell state a class.",
      "limits": "",
      "applicability": {
        "aezs": {
          "unknown": 1
        },
        "countries": [
          "KEN",
          "MWI",
          "ZMB"
        ],
        "farming_systems": {
          "unknown": 1
        },
        "income_groups": {
          "lic_lmic": 1,
          "lower_middle": 1
        },
        "n_sources_in_scope": 1,
        "target": {
          "income_group": "lic_lmic"
        },
        "transfer_class": "in_context",
        "weight_share_in_context": 1.0
      },
      "record": "agroforestry__planted_silvoarable__food_insecurity",
      "evidence": [
        {
          "id": "ev_t6_foodsec_ferttree_castle21_8",
          "source": "castle_sr_2021",
          "citation": "Castle, S. E. et al. (2021). The impacts of agroforestry on agricultural productivity, ecosystem services, and human well‐being in low‐ and middle‐income countries: A systematic review. Campbell Systematic Reviews.",
          "url": "https://doi.org/10.1002/cl2.1167",
          "locator": "25",
          "state": "not recorded"
        },
        {
          "id": "ev_t6_foodsec_synthesis_castle21_9",
          "source": "castle_sr_2021",
          "citation": "Castle, S. E. et al. (2021). The impacts of agroforestry on agricultural productivity, ecosystem services, and human well‐being in low‐ and middle‐income countries: A systematic review. Campbell Systematic Reviews.",
          "url": "https://doi.org/10.1002/cl2.1167",
          "locator": "25",
          "state": "not recorded"
        },
        {
          "id": "ev_food_security_castle21s_2",
          "source": "castle_sr_2021",
          "citation": "Castle, S. E. et al. (2021). The impacts of agroforestry on agricultural productivity, ecosystem services, and human well‐being in low‐ and middle‐income countries: A systematic review. Campbell Systematic Reviews.",
          "url": "https://doi.org/10.1002/cl2.1167",
          "locator": "24",
          "state": "not recorded"
        },
        {
          "id": "ev_food_security_castle21s_3",
          "source": "castle_sr_2021",
          "citation": "Castle, S. E. et al. (2021). The impacts of agroforestry on agricultural productivity, ecosystem services, and human well‐being in low‐ and middle‐income countries: A systematic review. Campbell Systematic Reviews.",
          "url": "https://doi.org/10.1002/cl2.1167",
          "locator": "25",
          "state": "not recorded"
        }
      ]
    },
    {
      "visual_key": "biod",
      "variable_id": "biodiversity_priority",
      "label": "Biodiversity priority",
      "metric": "Biodiversity priority — higher of BII depletion and KBA proximity classes",
      "classes": [
        "BII depletion ≤10%; KBA >5 km",
        "BII depletion >10–20%; KBA 1.5–5 km",
        "BII depletion >20–40%; KBA outside but <1.5 km",
        "BII depletion >40%; within/on KBA boundary"
      ],
      "decision": "**Approved: classify each input, then take the higher.** Depletion = 100 − BII. Exact 1.5 km belongs to Low; exact 5 km also Low. Both inputs must be available; missing is Not assessed. BII is coarse context; distances are screening conventions, not ecological effect thresholds. [BII rationale](research/2026-11-26-biodiversity-loss-classes.md), [combined rule and KBA rationale](conservation/README.md)",
      "source": "BII 2020 provisional coarse context (approximately 10 km) and Key Biodiversity Areas geometry.",
      "support": "Depletion = 100 − BII; combine with KBA distance by taking higher class. Both inputs required; KBA access/geometry remains a separate binding check.",
      "sourceNote": "priority/conservation/README.md",
      "mechanism": "On red and lateritic soils in Jhargram, West Bengal, India, an agri-horti-silviculture system of Gmelina arborea and grafted mango trees with pigeon pea grown in the alleys had the highest earthworm diversity of the systems compared, with a Simpson's diversity index of 0.62 against 0.41 in sole pigeon pea [ev_biodiversity_outcome_biswas22_1]. Tree prunings and leaf fall were kept in the field.",
      "conditions": "The strong class rests on a single trial and a single taxon: earthworm diversity is a soil-biodiversity indicator, not a measure of wider farm or landscape biodiversity, and statistical significance of the difference is not reported [ev_biodiversity_outcome_biswas22_1]. The system was fertilised and given need-based irrigation at tree establishment, so the result applies to managed alley systems on degraded lateritic soils in lower-middle-income settings; further studies, on other taxa, are needed before this reads as a general effect.",
      "limits": "",
      "applicability": {
        "aezs": {
          "unknown": 1
        },
        "countries": [
          "IND"
        ],
        "farming_systems": {
          "cropping_rainfed": 1
        },
        "income_groups": {
          "lower_middle": 1
        },
        "n_sources_in_scope": 1,
        "target": {
          "income_group": "lic_lmic"
        },
        "transfer_class": "in_context",
        "weight_share_in_context": 1.0
      },
      "record": "agroforestry__planted_silvoarable__biodiversity_priority",
      "evidence": [
        {
          "id": "ev_biodiversity_outcome_biswas22_1",
          "source": "adhikary_2022_econ",
          "citation": "Biswas et al. (2022). Agroforestry offers multiple ecosystem services in degraded lateritic soils. Journal of Cleaner Production.",
          "url": "",
          "locator": "7",
          "state": "not recorded"
        }
      ]
    },
    {
      "visual_key": "carbon",
      "variable_id": "carbon_sequestration_potential",
      "label": "Carbon loss",
      "metric": "Carbon loss — modelled stock decline per declared pool and period",
      "classes": [
        "Unassigned; no justified cutoff",
        "Eligible positive loss ≤ component Q1",
        "> component Q1 and ≤ Q2",
        "> component Q2"
      ],
      "decision": "**Global-tercile approach and both component numerical classes approved.** Woody bands use the verified ESA v7 complete-grid reference. See component table below for exact cuts, periods and status. Show each class with its period and quality limitations. The [approved pilot decision](research/2026-12-04-combined-carbon-classification-proposal.md#approved-pilot-display) leaves the combined score **Unassessed**, including where both classes are available.",
      "source": "Soil: OpenLandMap v20250204, 0–30 cm; woody aboveground: ESA CCI v7, nominal 1 km.",
      "support": "t C/ha over stated periods. Soil: 2000–2005 minus 2020–2022 blocks; woody: 2010–2020. Components separate; combined pilot score Unassessed.",
      "sourceNote": "priority/research/2026-12-04-combined-carbon-classification-proposal.md",
      "mechanism": "In planted silvoarable systems (crops grown alongside deliberately planted trees), tree litter and root inputs raise soil organic carbon under the tree-crop system relative to cropland without trees. A global review found conversion from cropland to agroforestry generally increased soil carbon storage, and a legume-diversified intercrop trial in Malawi showed a trend toward higher soil carbon under the tree-crop system.",
      "conditions": "The signal is not universal: a Niger trial found no significant difference in soil carbon or nitrogen between the tree-based system and the conventional comparison after four years, and the Malawi result itself was only a trend (P = 0.10), not a conventional statistically significant difference. Evidence comes from only a small number of countries (India, Malawi, Niger), so transfer beyond them is uncertain.",
      "limits": "",
      "applicability": {
        "aezs": {
          "unknown": 4
        },
        "countries": [
          "IND",
          "MWI",
          "NER"
        ],
        "farming_systems": {
          "cropping_rainfed": 4
        },
        "income_groups": {
          "low": 2,
          "lower_middle": 1,
          "mixed": 1
        },
        "n_sources_in_scope": 4,
        "target": {
          "income_group": "lic_lmic"
        },
        "transfer_class": "in_context",
        "weight_share_in_context": 0.503
      },
      "record": "agroforestry__planted_silvoarable__carbon_sequestration_potential",
      "evidence": [
        {
          "id": "ev_soil_organic_carbon_snapp10_1",
          "source": "snapp_2010_econ",
          "citation": "Snapp et al. (2010). Biodiversity can support a greener revolution in Africa. Proceedings of the National Academy of Sciences.",
          "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC2996441/pdf/pnas.201007199.pdf",
          "locator": "3",
          "state": "not recorded"
        },
        {
          "id": "ev_soil_organic_carbon_ma20_3",
          "source": "ma_2020",
          "citation": "Ma et al. (2020). Carbon accumulation in agroforestry systems is affected by tree species diversity, age and regional climate: A global meta‐analysis. Global Ecology and Biogeography.",
          "url": "https://doi.org/10.1111/geb.13145",
          "locator": "8",
          "state": "not recorded"
        },
        {
          "id": "ev_soil_organic_carbon_biswas22_1",
          "source": "adhikary_2022_econ",
          "citation": "Biswas et al. (2022). Agroforestry offers multiple ecosystem services in degraded lateritic soils. Journal of Cleaner Production.",
          "url": "",
          "locator": "9",
          "state": "not recorded"
        },
        {
          "id": "ev_soil_organic_carbon_bado21_1",
          "source": "bado_2021_econ",
          "citation": "Bado et al. (2021). Improving agricultural productivity using agroforestry systems: Performance of millet, cowpea, and ziziphus-based cropping systems in West Africa Sahel. Agriculture, Ecosystems &amp; Environment.",
          "url": "",
          "locator": "8",
          "state": "not recorded"
        }
      ]
    },
    {
      "visual_key": "water",
      "variable_id": "water_stress",
      "label": "Water stress",
      "metric": "Water stress — Aqueduct native baseline category",
      "classes": [
        "WRI Low",
        "WRI Low-medium",
        "WRI Medium-high",
        "WRI High/Extremely high; arid/low-use or physical scarcity with flags"
      ],
      "decision": "**Approved.** Preserve published categories and merge highest bands; do not recreate equality from rounded percentages. Missing stays unknown. [Evidence and rationale](research/2026-11-25-water-stress-four-classes.md)",
      "source": "WRI Aqueduct 4.0 baseline annual; bws_raw, bws_cat, bws_label.",
      "support": "Basin support; baseline targets 2019. Use producer category, not rounded ratios. Preserve arid/low-use and physical-scarcity flags.",
      "sourceNote": "priority/research/2026-11-25-water-stress-four-classes.md",
      "mechanism": "In rainfed cropland, the measured evidence points both ways depending on whether water-use efficiency or soil moisture itself is measured. At Sadore in the Nigerien Sahel, Ziziphus mauritiana trees in millet fields raised the rainwater-use efficiency of millet by 17 to 47% depending on fertiliser treatment, and of a millet/cowpea intercrop by 11 to 17% [ev_rain_water_productivity_bado21_1, ev_rain_water_productivity_bado21_2]. In a long-running Gliricidia + maize trial at Makoka, Malawi, system water-use efficiency (above-ground biomass including the tree, per unit of seasonal water use) was strongly and significantly higher in every season for gliricidia-based systems than for sole maize or maize-pigeonpea [ev_rain_water_productivity_chirwa07_1, ev_rain_water_productivity_chirwa07_2, ev_rain_water_productivity_chirwa07_3, ev_rain_water_productivity_chirwa07_4, ev_rain_water_productivity_chirwa07_5, ev_rain_water_productivity_chirwa07_6]. At the same site, available soil water was also greater in the gliricidia+maize+pigeonpea system at the peak of the recharge phase in two seasons, attributed to increased infiltration and reduced soil evaporation, and higher below 60 cm in the second season's May reading [ev_soil_moisture_chirwa07_10, ev_soil_moisture_chirwa07_8]. In a German alley-cropping trial in a drought year, soil water content remained lower on the open field than in the alley-cropping system [ev_soil_water_retention_majaura25_1]. In Jiangxi Province, China, a peanut-tree alley-cropping trial found the profile-mean (0-150 cm) soil water potential drier in both tree-intercropped treatments than in mono-cropped peanut or either tree monoculture, consistent with tree-crop competition for water, with the difference larger in the dry season [ev_soil_moisture_wei07_4].",
      "conditions": "Against this, at the start of the cropping season available soil water was generally lower in the tree-based Makoka systems, consistent with the trees depleting moisture through the dry season, and the March-to-August decline was most pronounced in the gliricidia-based treatments [ev_soil_moisture_chirwa07_2, ev_soil_moisture_chirwa07_3, ev_soil_moisture_chirwa07_4, ev_soil_moisture_chirwa07_5]; several other season-level readings found no significant difference [ev_soil_moisture_chirwa07_1, ev_soil_moisture_chirwa07_6, ev_soil_moisture_chirwa07_7, ev_soil_moisture_chirwa07_9, ev_soil_moisture_chirwa07_11], and the authors conclude that gliricidia pruned before and during the cropping season does not provoke undue competition for water with the associated crop. In France, a walnut-alley trial found a depth split: soil water in the plough layer was drier under the trees than the full-sun control through spring, while at depth (50 cm or more) soil water dynamics were very similar between the two systems [ev_soil_moisture_blan22_4, ev_soil_moisture_blan22_5]. The water-use-efficiency figures are total above-ground biomass of trees and crops together per unit of water use, not grain per unit of water, so the tree's own biomass lifts the tree-system values; the Niger figures, by contrast, count crop biomass only per mm of rainfall, so they show the crop itself using rain more efficiently with trees nearby [ev_rain_water_productivity_chirwa07_1, ev_rain_water_productivity_bado21_1]. The German and French units are high-income temperate evidence, each from a single season and site, outside the LIC/LMIC target; the Niger and Malawi evidence (low income) sits inside it, which is why this row transfers in_context overall. This Chinese result is the deciding addition for this row: benefit and harm/no-effect units in this sub-practice were already close in weight, split between the water-use-efficiency gains (which credit the tree's own biomass, not just the crop's) and the direct soil-moisture readings that show trees depleting water at the start of the season. Adding this one further harm reading — drier soil profiles under intercropped trees than under mono-cropped peanut — is now enough to tip the balance from a row that read a moderate net benefit into one where neither side has enough weight to set a direction, which is why the class changes to conflicting evidence rather than staying a moderate gain. This is upper-middle-income Chinese evidence, consistent with the row's existing transfer.",
      "limits": {
        "ids": [
          "ev_soil_moisture_blan22_4",
          "ev_soil_moisture_chirwa07_2",
          "ev_soil_moisture_chirwa07_3",
          "ev_soil_moisture_chirwa07_4",
          "ev_soil_moisture_chirwa07_5",
          "ev_soil_moisture_wei07_4"
        ],
        "n_sources": 3,
        "n_units": 6
      },
      "applicability": {
        "aezs": {
          "unknown": 5
        },
        "countries": [
          "CHN",
          "DEU",
          "FRA",
          "MWI",
          "NER"
        ],
        "farming_systems": {
          "cropping_rainfed": 5
        },
        "income_groups": {
          "high": 2,
          "low": 2,
          "upper_middle": 1
        },
        "n_sources_in_scope": 5,
        "target": {
          "income_group": "lic_lmic"
        },
        "transfer_class": "adjacent",
        "weight_share_in_context": 0.437
      },
      "record": "agroforestry__planted_silvoarable__water_stress",
      "evidence": [
        {
          "id": "ev_soil_water_retention_majaura25_1",
          "source": "majaura_2025_barley_alley_cropping_drought_year",
          "citation": "Majaura et al. (2025). High and dry: Barley (Hordeum vulgare) yield benefits from tree presence in a temperate alley cropping system during a drought year. Agroforestry Systems.",
          "url": "https://link.springer.com/content/pdf/10.1007/s10457-025-01267-9.pdf",
          "locator": "10",
          "state": "not recorded"
        },
        {
          "id": "ev_rain_water_productivity_chirwa07_1",
          "source": "chirwa_2007_gliricidia_soil_water_malawi",
          "citation": "Chirwa et al. (2006). Soil water dynamics in cropping systems containing Gliricidia sepium, pigeonpea and maize in southern Malawi. Agroforestry Systems.",
          "url": "",
          "locator": "6",
          "state": "not recorded"
        },
        {
          "id": "ev_rain_water_productivity_chirwa07_2",
          "source": "chirwa_2007_gliricidia_soil_water_malawi",
          "citation": "Chirwa et al. (2006). Soil water dynamics in cropping systems containing Gliricidia sepium, pigeonpea and maize in southern Malawi. Agroforestry Systems.",
          "url": "",
          "locator": "6",
          "state": "not recorded"
        },
        {
          "id": "ev_rain_water_productivity_chirwa07_3",
          "source": "chirwa_2007_gliricidia_soil_water_malawi",
          "citation": "Chirwa et al. (2006). Soil water dynamics in cropping systems containing Gliricidia sepium, pigeonpea and maize in southern Malawi. Agroforestry Systems.",
          "url": "",
          "locator": "6",
          "state": "not recorded"
        },
        {
          "id": "ev_rain_water_productivity_chirwa07_4",
          "source": "chirwa_2007_gliricidia_soil_water_malawi",
          "citation": "Chirwa et al. (2006). Soil water dynamics in cropping systems containing Gliricidia sepium, pigeonpea and maize in southern Malawi. Agroforestry Systems.",
          "url": "",
          "locator": "6",
          "state": "not recorded"
        },
        {
          "id": "ev_rain_water_productivity_chirwa07_5",
          "source": "chirwa_2007_gliricidia_soil_water_malawi",
          "citation": "Chirwa et al. (2006). Soil water dynamics in cropping systems containing Gliricidia sepium, pigeonpea and maize in southern Malawi. Agroforestry Systems.",
          "url": "",
          "locator": "6",
          "state": "not recorded"
        },
        {
          "id": "ev_rain_water_productivity_chirwa07_6",
          "source": "chirwa_2007_gliricidia_soil_water_malawi",
          "citation": "Chirwa et al. (2006). Soil water dynamics in cropping systems containing Gliricidia sepium, pigeonpea and maize in southern Malawi. Agroforestry Systems.",
          "url": "",
          "locator": "6",
          "state": "not recorded"
        },
        {
          "id": "ev_soil_moisture_chirwa07_1",
          "source": "chirwa_2007_gliricidia_soil_water_malawi",
          "citation": "Chirwa et al. (2006). Soil water dynamics in cropping systems containing Gliricidia sepium, pigeonpea and maize in southern Malawi. Agroforestry Systems.",
          "url": "",
          "locator": "1",
          "state": "not recorded"
        },
        {
          "id": "ev_soil_moisture_chirwa07_2",
          "source": "chirwa_2007_gliricidia_soil_water_malawi",
          "citation": "Chirwa et al. (2006). Soil water dynamics in cropping systems containing Gliricidia sepium, pigeonpea and maize in southern Malawi. Agroforestry Systems.",
          "url": "",
          "locator": "11",
          "state": "not recorded"
        },
        {
          "id": "ev_soil_moisture_chirwa07_3",
          "source": "chirwa_2007_gliricidia_soil_water_malawi",
          "citation": "Chirwa et al. (2006). Soil water dynamics in cropping systems containing Gliricidia sepium, pigeonpea and maize in southern Malawi. Agroforestry Systems.",
          "url": "",
          "locator": "5",
          "state": "not recorded"
        },
        {
          "id": "ev_soil_moisture_chirwa07_4",
          "source": "chirwa_2007_gliricidia_soil_water_malawi",
          "citation": "Chirwa et al. (2006). Soil water dynamics in cropping systems containing Gliricidia sepium, pigeonpea and maize in southern Malawi. Agroforestry Systems.",
          "url": "",
          "locator": "6",
          "state": "not recorded"
        },
        {
          "id": "ev_soil_moisture_chirwa07_5",
          "source": "chirwa_2007_gliricidia_soil_water_malawi",
          "citation": "Chirwa et al. (2006). Soil water dynamics in cropping systems containing Gliricidia sepium, pigeonpea and maize in southern Malawi. Agroforestry Systems.",
          "url": "",
          "locator": "6",
          "state": "not recorded"
        },
        {
          "id": "ev_soil_moisture_chirwa07_6",
          "source": "chirwa_2007_gliricidia_soil_water_malawi",
          "citation": "Chirwa et al. (2006). Soil water dynamics in cropping systems containing Gliricidia sepium, pigeonpea and maize in southern Malawi. Agroforestry Systems.",
          "url": "",
          "locator": "6",
          "state": "not recorded"
        },
        {
          "id": "ev_soil_moisture_chirwa07_7",
          "source": "chirwa_2007_gliricidia_soil_water_malawi",
          "citation": "Chirwa et al. (2006). Soil water dynamics in cropping systems containing Gliricidia sepium, pigeonpea and maize in southern Malawi. Agroforestry Systems.",
          "url": "",
          "locator": "7",
          "state": "not recorded"
        },
        {
          "id": "ev_soil_moisture_chirwa07_8",
          "source": "chirwa_2007_gliricidia_soil_water_malawi",
          "citation": "Chirwa et al. (2006). Soil water dynamics in cropping systems containing Gliricidia sepium, pigeonpea and maize in southern Malawi. Agroforestry Systems.",
          "url": "",
          "locator": "7",
          "state": "not recorded"
        },
        {
          "id": "ev_soil_moisture_chirwa07_9",
          "source": "chirwa_2007_gliricidia_soil_water_malawi",
          "citation": "Chirwa et al. (2006). Soil water dynamics in cropping systems containing Gliricidia sepium, pigeonpea and maize in southern Malawi. Agroforestry Systems.",
          "url": "",
          "locator": "8",
          "state": "not recorded"
        },
        {
          "id": "ev_soil_moisture_chirwa07_10",
          "source": "chirwa_2007_gliricidia_soil_water_malawi",
          "citation": "Chirwa et al. (2006). Soil water dynamics in cropping systems containing Gliricidia sepium, pigeonpea and maize in southern Malawi. Agroforestry Systems.",
          "url": "",
          "locator": "11",
          "state": "not recorded"
        },
        {
          "id": "ev_soil_moisture_chirwa07_11",
          "source": "chirwa_2007_gliricidia_soil_water_malawi",
          "citation": "Chirwa et al. (2006). Soil water dynamics in cropping systems containing Gliricidia sepium, pigeonpea and maize in southern Malawi. Agroforestry Systems.",
          "url": "",
          "locator": "14",
          "state": "not recorded"
        },
        {
          "id": "ev_rain_water_productivity_bado21_1",
          "source": "bado_2021_econ",
          "citation": "Bado et al. (2021). Improving agricultural productivity using agroforestry systems: Performance of millet, cowpea, and ziziphus-based cropping systems in West Africa Sahel. Agriculture, Ecosystems &amp; Environment.",
          "url": "",
          "locator": "7",
          "state": "not recorded"
        },
        {
          "id": "ev_rain_water_productivity_bado21_2",
          "source": "bado_2021_econ",
          "citation": "Bado et al. (2021). Improving agricultural productivity using agroforestry systems: Performance of millet, cowpea, and ziziphus-based cropping systems in West Africa Sahel. Agriculture, Ecosystems &amp; Environment.",
          "url": "",
          "locator": "7",
          "state": "not recorded"
        },
        {
          "id": "ev_soil_moisture_blan22_4",
          "source": "walnut_alley_drought_shade_winterpea_2021",
          "citation": "Blanchet et al. (2021). Interactions between drought and shade on the productivity of winter pea grown in a 25‐year‐old walnut‐based alley cropping system. Journal of Agronomy and Crop Science.",
          "url": "https://agritrop.cirad.fr/597986/",
          "locator": "11",
          "state": "not recorded"
        },
        {
          "id": "ev_soil_moisture_blan22_5",
          "source": "walnut_alley_drought_shade_winterpea_2021",
          "citation": "Blanchet et al. (2021). Interactions between drought and shade on the productivity of winter pea grown in a 25‐year‐old walnut‐based alley cropping system. Journal of Agronomy and Crop Science.",
          "url": "https://agritrop.cirad.fr/597986/",
          "locator": "11",
          "state": "not recorded"
        },
        {
          "id": "ev_soil_moisture_wei07_4",
          "source": "antecedent_soilmoist_runoff_erosion_alley_2007",
          "citation": "Wei et al. (2007). Effects of antecedent soil moisture on runoff and soil erosion in alley cropping systems. Agricultural Water Management.",
          "url": "https://doi.org/10.1016/j.agwat.2007.08.007",
          "locator": "4",
          "state": "not recorded"
        }
      ]
    }
  ],
  "poverty": [
    {
      "context_value": "LIC",
      "low_upper": "40.86",
      "medium_upper": "67.17333333333333",
      "classification_id": "poverty_wb_lic",
      "status": "proposed"
    },
    {
      "context_value": "LMC",
      "low_upper": "5.916666666666663",
      "medium_upper": "39.486666666666665",
      "classification_id": "poverty_wb_lmc",
      "status": "proposed"
    },
    {
      "context_value": "UMC",
      "low_upper": "0.22",
      "medium_upper": "4.2700000000000005",
      "classification_id": "poverty_wb_umc",
      "status": "proposed"
    }
  ],
  "evidence_sha256": "d4bb043190cb4dddfab869ecc45828082767a40dc87b246eeee01afd0b57f09d",
  "evidence_revision": "03a9549b182387ddef29de2f87c746d4c58bb216",
  "classification_sha256": "4f9380d3ef27a6f85d3c8fa2af5da3795b73766a07df1981ee05e570e7535c08",
  "historical_rows_accepted": false
};
