"""Public introductory reading, verified 11 December 2026. Not a synthesis corpus."""
from html import escape

GROUPS = [
    ('Definitions and standards', [
        ('United Nations Environment Assembly: agreed NbS definition (2022)', 'https://www.unep.org/en/who-we-are/about-us/intergovernmental-consultations-nature-based-solutions', 'The internationally agreed definition links ecosystem protection, restoration and management with benefits for people and biodiversity.'),
        ('IUCN: Ensuring effective nature-based solutions', 'https://iucn.org/resources/issues-brief/ensuring-effective-nature-based-solutions', 'Explains the definition and Global Standard, including safeguards against activities that harm people or nature.'),
        ('World Bank: Climate Explainer on nature-based solutions (2022)', 'https://www.worldbank.org/en/news/feature/2022/05/19/what-you-need-to-know-about-nature-based-solutions-to-climate-change', 'An accessible introduction to climate mitigation, adaptation and resilience.'),
    ]),
    ('Rural landscapes and World Bank guidance', [
        ('FAO and The Nature Conservancy: nature-based solutions in agriculture (2021)', 'https://www.fao.org/land-water/news/detail/How-can-we-produce-food-and-take-action-for-climate-and-natural-resources-/en', 'Introduces the science, adoption and finance publications, with links between agricultural production, land, water and biodiversity.'),
        ('World Bank: Growing Resilience (2025)', 'https://documents.worldbank.org/curated/en/099021625090014323/pdf/P176825-b881d19c-290e-470b-8c54-6b3823670b02.pdf', 'NbS for climate resilience in sub-Saharan Africa; useful regional context for landscape investment.'),
        ('World Bank: Assessing the Benefits and Costs of NbS for Climate Resilience (2023)', 'https://www.worldbank.org/en/news/feature/2023/05/22/assessing-the-benefits-and-costs-of-nature-based-solutions-for-climate-resilience-a-guideline-for-project-developers', 'Project-level valuation guidance and cases for work after initial scoping.'),
        ('World Bank: Catalogue of NbS for Urban Resilience (2021)', 'https://documents.worldbank.org/en/publication/documents-reports/documentdetail/502101636360985715', 'A complementary typology and examples. Its urban focus should not be treated as a rural practice definition.'),
    ]),
    ('Foundational research', [
        ('Understanding the value and limits of NbS to climate change and other global challenges (2020)', 'https://ora.ox.ac.uk/objects/uuid%3A4f15c07d-6bc9-4742-a808-d9ca960505c8', 'Seddon and colleagues examine benefits, limits and trade-offs; open access through the authors’ university repository.'),
        ('Natural climate solutions (2017)', 'https://www.pnas.org/doi/10.1073/pnas.1710465114', 'Griscom and colleagues examine land-based climate mitigation. Natural climate solutions are a climate-focused subset, not the full scope of rural NbS.'),
    ]),
]


def reading_block():
    html = '<h2 id="learn-about-nbs">Learn more about nature-based solutions</h2><p>New to NbS? Start with the definitions, then explore rural applications and investment guidance. These are background reading, not accepted suitability rules or evidence of a particular practice’s performance.</p>'
    for title, entries in GROUPS:
        html += '<h3>' + escape(title) + '</h3><ul class="reading-list">'
        for name, url, note in entries:
            html += f'<li><a href="{escape(url)}">{escape(name)}</a><p>{escape(note)}</p></li>'
        html += '</ul>'
    return html
