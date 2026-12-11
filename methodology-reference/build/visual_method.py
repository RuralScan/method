"""Explicit crosswalk from analytical modules to illustrative user-facing screens."""

from html import escape


MODULE_SCREENS = {
    "M0": "01-setup.html", "M1": "03-opportunity.html",
    "M2": "05-hotspots.html", "M2b": "04-risk.html",
    "M3": "03-opportunity.html", "M4": "05-hotspots.html",
    "M5": "06-comparison.html", "M6": "07-next.html",
}
STAGE_CHAPTERS = [
    [("m0-setup", "M0 · Setup and scope")],
    [("scoping-walkthrough", "Scoping walkthrough"), ("practices.html", "Practice definitions")],
    [("m1-suitability", "M1 · Suitability"), ("m3-characterisation", "M3 · Characterisation")],
    [("m2b-project-risk", "M2b · Investment risk")],
    [("m2-climate-risk", "M2 · Livelihood risk"), ("m3-characterisation", "M3 · Priority inputs"), ("m4-hotspots", "M4 · Hotspots")],
    [("m5-scorecard", "M5 · Scorecard and response")],
    [("m6-handoff", "M6 · Implementation hand-off")],
]
STAGE_NOTES = [
    "Set the objective, practice and geography before analysis.",
    "Explore practice definitions and evidence before choosing what to map. This is a user step, not a separate analytical module.",
    "M1 identifies candidate locations; M3 describes what those locations intersect.",
    "Screen threats to the investment separately from livelihood need; the screen is not added to a priority score.",
    "M2 supplies climate-related livelihood need, M3 prepares the priority inputs, and M4 combines the selected priorities.",
    "Compare effects, confidence and indicative costs on a common basis.",
    "Carry assumptions, gaps and local feasibility questions into the scoping brief.",
]


def stage_gallery(stages, base):
    cards = []
    for i, ((screen, name, _slug), chapters, note) in enumerate(zip(stages, STAGE_CHAPTERS, STAGE_NOTES, strict=True), 1):
        image = "assets/visual-method/" + screen.replace(".html", ".jpg")
        links = " · ".join(
            f'<a href="{slug if slug.endswith(".html") else "ch-" + slug + ".html"}">{escape(label)}</a>'
            for slug, label in chapters
        )
        cards.append(
            f'<article class="stage-card"><h3>Stage {i} · {escape(name)}</h3>'
            f'<p>{escape(note)}</p><p class="stage-links"><a href="{base + screen}">Open visual method ↗</a>'
            f' · <a href="{image}">Enlarge screen grab</a></p>'
            f'<p class="stage-chapters"><strong>Read the method:</strong> {links}</p>'
            f'<figure><a href="{base + screen}" aria-label="Open visual method: {escape(name)}">'
            f'<img src="{image}" alt="{escape(name)} screen: {escape(note)} Illustrative example data." '
            'width="1251" height="1200" loading="lazy"></a>'
            f'<figcaption>{escape(name)} in the visual method. Screen grab; example data, not a pilot result.</figcaption>'
            '</figure></article>'
        )
    return '<div class="stage-gallery">' + "".join(cards) + '</div>'

# Chapter order is editorial; analytical module identifiers remain unchanged.
CHAPTER_SCREENS = {
    'scope-and-framework': ('03-opportunity', '03-opportunity.html', 'Opportunity space', 'See how the framework becomes a candidate footprint and a scoping view.'),
    'scoping-walkthrough': ('01-setup', '01-setup.html', 'Setup and the seven-stage journey', 'Start with Setup, then follow the screen-to-chapter links in this walkthrough.'),
    'm0-setup': ('01-setup', '01-setup.html', 'Setup', 'Choose the practice, geography and scenario that define the calculation.'),
    'm1-suitability': ('config-suitability', '00-config.html?tab=2', 'C.2 Suitability functions', 'Inspect how an input becomes a suitability response. The depicted curves and numbers are examples, not accepted calibration.'),
    'm3-characterisation': ('03-opportunity', '03-opportunity.html', 'Opportunity space', 'Select the candidate footprint, then inspect people, land, livelihood concerns and infrastructure exposure.'),
    'farming-systems-and-data': ('config-datasets', '00-config.html?tab=1', 'C.1 Input datasets', 'Inspect global defaults and context-specific dataset replacements. The pictured dataset choices are illustrative.'),
    'm2-climate-risk': ('05-hotspots', '05-hotspots.html', 'Priority hotspots', 'Livelihood climate risk supplies a need layer for this screen; it is separate from risk to the investment.'),
    'm2b-project-risk': ('04-risk', '04-risk.html', 'Project risk', 'Inspect hazards and operational conditions that threaten the proposed investment.'),
    'm4-hotspots': ('05-hotspots', '05-hotspots.html', 'Priority hotspots', 'Combine selected concerns inside the opportunity footprint, keeping the inputs and user priorities visible.'),
    'm5-scorecard': ('06-comparison', '06-comparison.html', 'NbS comparison', 'Read response evidence and indicative costs alongside the concerns being addressed.'),
    'm6-handoff': ('07-next', '07-next.html', 'Next steps', 'Carry assumptions, missing information and feasibility questions into the hand-off.'),
    'implementing-the-method': ('07-next', '07-next.html', 'Next steps and scoping brief', 'The screen illustrates a hand-off; it does not demonstrate a completed country application.'),
}


def chapter_visual(slug, base):
    image, screen, name, note = CHAPTER_SCREENS[slug]
    asset = 'assets/visual-method/' + image + '.jpg'
    height = 1100 if image.startswith('config-') else 1200
    return ('<aside class="chapter-visual" aria-label="Connection to the visual methodology">'
            '<h2 id="visual-method-screen">See this in the visual method</h2>'
            f'<p><a href="{base + screen}">Open {escape(name)} ↗</a> · '
            f'<a href="{asset}">Enlarge screenshot</a></p><p>{escape(note)}</p>'
            f'<figure class="chapter-screen"><a href="{base + screen}">'
            f'<img src="{asset}" width="1251" height="{height}" loading="lazy" '
            f'alt="{escape(name)} in the visual methodology; illustrative screen, not a pilot result."></a>'
            f'<figcaption>{escape(name)}. Visual-method v2.2.1 screen captured 11 December 2026. '
            'Illustrative values and controls; the written method and accepted records govern an application.</figcaption></figure></aside>')


def infrastructure_visual():
    url = 'https://ruralscan.github.io/method/wireframe/flood-exposure.html#opportunity'
    asset = 'assets/visual-method/infrastructure-exposure.jpg'
    return (f'<p><a href="{url}">Open the current infrastructure-exposure integration preview ↗</a> · '
            f'<a href="{asset}">Enlarge screenshot</a></p>'
            f'<figure class="chapter-screen"><a href="{url}"><img src="{asset}" width="1228" height="1100" loading="lazy" '
            'alt="Infrastructure exposure preview with Haiti and World Bank RP25 selected; example depths, no calculated exposure totals."></a>'
            '<figcaption>Infrastructure exposure within opportunity space. Standalone integration preview captured 11 December 2026; '
            'separate from the seven-stage mock-up. Example depths demonstrate controls, not a runtime result or a damage estimate.</figcaption></figure>')
