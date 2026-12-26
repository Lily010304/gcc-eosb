"""End-of-service rules as DATA, so a legal team can change numbers without touching code.

Each rule says: days of wage per year of service in each band, the cap, the minimum service,
and (Kuwait) the reduction table when the employee resigns. `assumptions` lists every value
that comes from published guides rather than the statute text, so they are easy to confirm.
"""
RULES = {
    "AE": {
        "country": "United Arab Emirates",
        "currency": "AED",
        "decimals": 2,
        "day_divisor": 30,              # monthly wage / 30 = one day (Gulf News worked example)
        "min_years": 1,                 # private sector: at least one year of continuous service
        "bands": [(5, 21), (None, 30)], # first 5 years: 21 days a year; after that 30 days a year
        "cap_months": 24,               # total may not exceed two years of wage
        "resign_scale": [(0, 1.0)],     # resignation does not reduce the amount
        "source": "Federal Decree-Law 33/2021 art. 51, as described in public HR guides",
        "assumptions": ["wage basis is the last basic wage", "cap = 24 months of basic wage"],
    },
    "KW": {
        "country": "Kuwait",
        "currency": "KWD",
        "decimals": 3,
        "day_divisor": 26,              # common practice for monthly-paid staff
        "min_years": 0,
        "bands": [(5, 15), (None, 30)], # first 5 years: 15 days a year; after that one month a year
        "cap_months": 18,               # total may not exceed one and a half years of pay
        "resign_scale": [(0, 0.0), (3, 0.5), (5, 2 / 3), (10, 1.0)],  # resignation reduction table
        "source": "Law 6/2010 art. 51 and 53, as described in public law-firm guides",
        "assumptions": ["daily wage = monthly / 26 (practice, confirm)", "reduction table applies to resignation only"],
    },
}
