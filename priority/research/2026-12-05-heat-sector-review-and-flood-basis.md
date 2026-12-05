# Heat guidance currency, sector transfer and flood classification basis

**Current heat proposal.** See the [rural livelihood evidence and absolute hot-day frequency bands](2026-12-05-rural-heat-evidence.md). The school-derived bands below are retained as the earlier candidate.

5 December 2026. Pete asked whether the heat proposal reflects the most modern World Bank advice, whether other sectors matter, and what the flood classification is based on. This follow-up qualifies the [heat proposal](2026-12-05-heat-frequency-classes.md); it approves no thresholds or additional variables.

## Currency and authority are different questions

The school report is cited by its publisher as **World Bank (2026)**, although its copyright page says 2025. It is a recent applied study of Rio Grande do Sul schools, not a Bank-wide standard for rural heat severity. The source remains a useful numerical precedent, but the <1 / 1–5 / >5–10 / >10 proposal should **not yet be recommended as a universal rural default**. Retain it as a candidate while sector applicability is reviewed.

A targeted primary-source check found the following broader guidance. It did not establish a newer Bank-wide four-class scheme for annual Tmax >35°C frequency. This is a bounded search finding, not proof that none exists.

| Source / currency | Relevant advice | Implication for RuralScan |
|---|---|---|
| [World Bank CCKP guidance note](https://climateknowledgeportal.worldbank.org/guidance-note), live guidance checked 5 December 2026; linked PDF dated September 2024 | Stage 1, Step 2 explicitly requires sector selection; identical temperature metrics can have different implications for health and energy. Stage 2 uses national/sector context | Source recency alone cannot validate cross-sector class transfer. Keep hazard frequency distinct from impact interpretation |
| [World Bank Handbook on Urban Heat Management in the Global South](https://www.worldbank.org/en/topic/urbandevelopment/publication/handbook-on-urban-heat-management-in-the-global-south), 2025; [official launch 28 October 2025](https://www.worldbank.org/en/news/video/2025/11/05/recording-virtual-launch-event-for-handbook-on-urban-heat-management-in-the-global-south-october-28-2025), still featured at [WUF13, May 2026](https://www.worldbank.org/en/events/2026/05/17/world-urban-forum-13) | Broader heat management covers health, jobs, services, infrastructure and local resilience | Relevant framing, but urban scope also needs rural adaptation; not evidence for the school-derived frequency cutoffs |
| [World Bank climate-screening advice](https://climatescreeningtools.worldbank.org/index.php/what-related-information-needed-screening), live guidance | Combine location, project components, sector expertise and global/local climate information | Screening should retain limitations and local follow-up rather than equate a hazard class with damage |
| [FAO/WMO Extreme heat and agriculture](https://www.fao.org/newsroom/detail/extreme-heat-is-pushing-agrifood-systems-to-the-brink-worldwide/en), released 22 April 2026 | Covers crops, livestock, forestry, fisheries and agricultural workers; responses depend on organism and exposure conditions, with compound heat/water effects | More directly relevant to rural production than a school-only precedent; supplies no transferable four annual-frequency bands in the reviewed material |
| [WHO/WMO workplace heat guidance](https://www.who.int/publications/i/9789240099814), 22 August 2025 | Occupational heat programmes and tailored protection for manual workers | Outdoor farm/forestry work must not inherit school-service susceptibility labels |

The CCKP and screening pages returned direct-access errors, but their relevant official indexed text was retrievable. No fresh downloadable version of those pages is claimed. Handbook conclusions here use its official publisher overview and publication/launch records; this is not a complete handbook review. FAO conclusions use its dated producer summary. The previously downloaded school tables remain byte-pinned in the [inspection record](heat-flood-review-20261205/inspection.json).

## Sectors to consider without expanding the nine-variable menu

These are interpretation and follow-up requirements, not instructions to build extra impact models or acquire more layers now.

| Sector / receptor | Why Tmax >35°C annual frequency is incomplete | Scoping treatment |
|---|---|---|
| Crops and agroforestry crops | Crop/variety, growth stage, event timing, night heat and water stress alter response | Retain generic heat hazard; do not label the four classes as yield-loss severity or absence of crop heat stress |
| Livestock | Species/breed, humidity, shade and water access change thermal stress | Flag livestock relevance and seek an appropriate temperature–humidity assessment downstream |
| Forestry and tree establishment | Species, establishment stage and concurrent water stress matter | Do not turn hot-day classes into tree survival or suitability exclusions |
| Rural people and outdoor workers | Humidity, radiation, wind, workload, acclimatisation and night-time recovery affect impacts | Outdoor Tmax is context only; physiological or occupational risk needs a suitable metric and local assessment |
| Buildings, schools, health facilities, roads and electricity infrastructure | Indoor conditions, materials/design, cooling, maintenance and service dependencies differ | Keep infrastructure exposure in scope; mapped heat does not establish indoor exposure, service failure or damage |

Recommendation: retain Brayden's **days with Tmax >35°C** as one simple comparable physical-hazard indicator, plus raw frequency and its period. Keep the current class candidate explicitly provisional and pause promotion to a general rural default. A shared hazard class can support multiple sectors, but its label must describe the hazard, not claim common losses. Missing data remain unassessed. Drought stays pending; national infrastructure replacements and Haiti coverage gaps stay active. No crop-season modelling or sector expansion is authorized by this note.

## What the flood classification actually measures

The proposed river layer is **modelled maximum inundation depth for a selected event**, not a completed flood-risk estimate. [JRC/CEMS v2.1](https://developers.google.com/earth-engine/datasets/catalog/JRC_CEMS_GLOFAS_FloodHazard_v2_1) uses LISFLOOD river flows and LISFLOOD-FP inundation modelling, at nominal 90 m. Brayden selected the 20-year return period: approximately 5% annual exceedance probability under the return-period model, not a regular 20-year cycle.

[CEMS methodology](https://confluence.ecmwf.int/plugins/viewsource/viewpagesrc.action?pageId=340780077) estimates return-period discharge from annual maxima, then simulates inundation with terrain and hydraulic inputs. Its static legend provides depth intervals 0.09–<1, 1–<3, 3–<10 and ≥10 m. The catalogue states that categorized bands for the return periods use that legend. RuralScan proposes collapsing the two deepest intervals, producing Low 0.09–<1, Medium 1–<3 and High ≥3 m; confirmed dry assessed land supplies None/very little. These labels are a **depth-display crosswalk**, not World Bank universal damage thresholds. Missing or masked land is not automatically dry.

Flood risk additionally depends on what is exposed and how vulnerable it is. Duration, velocity, timing relative to crops, building design and protection can matter without being represented by this depth-only classification. A 0.6 m depth is Low in the proposed display but exceeds Brayden's separate >0.5 m investment screen: Low must never be read as safe. The school report itself uses different, much shallower inundation breaks for school susceptibility, illustrating why physical-depth classes and sector damage classes must stay distinct.

GloFAS simulations cover rivers with upstream area greater than 500 km²; this layer omits pluvial and coastal processes and cannot characterize all small-catchment/flash-flood exposure. Coastal Aqueduct remains a separate scenario. Haiti domain/masks remain unverified in this review. For infrastructure, exposure overlays should retain valid hazard coverage and inventory completeness; no avoided-damage or NbS-protection claim follows.

## Search record

Targeted searches on 5 December 2026 covered World Bank heat guidance/handbooks in 2025–2026, the school-report title, CCKP sector/threshold guidance, agricultural screening, and FAO/WMO's 2026 agricultural heat review. Example exact queries: `site.worldbank.org "heat" "handbook" 2025 2026`; `site.worldbank.org "heat" "2026" "guidance note"`; `site.climateknowledgeportal.worldbank.org/guidance-note "sector" "threshold"`; `site.fao.org "Extreme heat and agriculture" 2026 report`. Only primary-source material supports the conclusions above. This is a focused currency/transfer check, not a systematic review or formal evidence-register extraction.
