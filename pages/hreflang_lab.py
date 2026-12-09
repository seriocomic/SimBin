"""Hreflang lab: a fixed cluster of pages under /hreflang/ with known
hreflang errors, for testing crawlers such as Screaming Frog.

Each page lists its <link rel="alternate" hreflang> entries as
(code, slug) pairs. A slug of None means the hub (/hreflang/).
"""

CORE = [("en-au", "en-au"), ("en-gb", "en-gb"), ("de-de", "de-de"), ("x-default", "en-au")]

PAGES = {
    # Healthy, fully reciprocal core set. en-au also points at the issue pages.
    "en-au": {
        "lang": "en-AU",
        "issue": "Healthy core page. Also annotates the issue pages below.",
        "alternates": CORE + [
            ("fr-fr", "fr-fr"), ("es-es", "es-es"), ("pt-pt", "pt-pt"), ("it-it", "it-it"),
            ("nl-nl", "nl-nl"), ("sv-se", "sv-se"), ("de-ch", "ch"), ("en-uk", "uk"),
            ("ja-jp", "ja-jp"),
        ],
    },
    "en-gb": {
        "lang": "en-GB",
        "issue": "Multiple Entries: lists de-de twice, for two different URLs.",
        "alternates": CORE + [("de-de", "ch")],
    },
    "de-de": {"lang": "de-DE", "issue": "Healthy core page.", "alternates": CORE},
    "fr-fr": {
        "lang": "fr-FR",
        "issue": "Missing Return Links: en-au points here, this page does not point back.",
        "alternates": [("fr-fr", "fr-fr"), ("x-default", "fr-fr")],
    },
    "es-es": {
        "lang": "es-ES",
        "issue": "Missing Self Reference: no hreflang entry for this page itself.",
        "alternates": [("en-au", "en-au"), ("x-default", "en-au")],
    },
    "pt-pt": {
        "lang": "en",
        "issue": "Missing X-Default, and the HTML lang attribute (en) does not match pt-pt.",
        "alternates": [("pt-pt", "pt-pt"), ("en-au", "en-au")],
    },
    "it-it": {
        "lang": "it-IT",
        "status": 404,
        "issue": "Non-200 hreflang URL: returns 404 but en-au annotates it.",
        "alternates": [("it-it", "it-it"), ("en-au", "en-au")],
    },
    "nl-nl": {
        "lang": "nl-NL",
        "canonical": "en-au",
        "issue": "Not Using Canonical / Non-Canonical Return Links: canonical points to en-au.",
        "alternates": [("nl-nl", "nl-nl"), ("en-au", "en-au"), ("x-default", "en-au")],
    },
    "sv-se": {
        "lang": "sv-SE",
        "noindex": True,
        "issue": "Noindex Return Links: this page is noindex but returns links.",
        "alternates": [("sv-se", "sv-se"), ("en-au", "en-au"), ("x-default", "en-au")],
    },
    "ch": {
        "lang": "fr-CH",
        "issue": "Inconsistent Language & Region Return Links: en-au calls this de-ch, it calls itself fr-ch.",
        "alternates": [("fr-ch", "ch"), ("en-au", "en-au"), ("x-default", "en-au")],
    },
    "uk": {
        "lang": "en",
        "issue": "Incorrect Language & Region Codes: en-uk is not valid (the region code is GB).",
        "alternates": [("en-uk", "uk"), ("en-au", "en-au"), ("x-default", "en-au")],
    },
    "ja-jp": {
        "lang": "ja-JP",
        "unlinked": True,
        "issue": "Unlinked hreflang URL: only reachable through hreflang, no <a> link to it.",
        "alternates": [("ja-jp", "ja-jp"), ("en-au", "en-au"), ("x-default", "en-au")],
    },
    "da-dk": {
        "lang": "da-DK",
        "issue": "Self Reference Only: the only hreflang entry is this page.",
        "alternates": [("da-dk", "da-dk")],
    },
    "fi-fi": {
        "lang": "fi-FI",
        "body_hreflang": True,
        "issue": "Outside <head>: the hreflang links sit in the <body>.",
        "alternates": [("fi-fi", "fi-fi"), ("x-default", "fi-fi")],
    },
}


def page_url(base_url, slug):
    return f"{base_url}/hreflang/{slug}/" if slug else f"{base_url}/hreflang/"


def page_context(base_url, slug):
    """Return (context, status) for a lab page. Raises KeyError for unknown slugs."""
    page = PAGES[slug]
    alternates = [
        {"code": code, "href": page_url(base_url, target)} for code, target in page["alternates"]
    ]
    context = {
        "slug": slug,
        "lang": page["lang"],
        "issue": page["issue"],
        "alternates": alternates,
        "body_hreflang": page.get("body_hreflang", False),
        "noindex": page.get("noindex", False),
        "canonical": page_url(base_url, page["canonical"]) if page.get("canonical") else "",
        "hub_url": page_url(base_url, None),
    }
    return context, page.get("status", 200)


def hub_context(base_url):
    rows = [
        {"slug": slug, "href": page_url(base_url, slug), "issue": p["issue"],
         "status": p.get("status", 200), "linked": not p.get("unlinked")}
        for slug, p in PAGES.items()
    ]
    return {"rows": rows}
