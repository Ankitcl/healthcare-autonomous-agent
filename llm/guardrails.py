ALLOWED_RISKS = [

    "LOW",
    "MEDIUM",
    "HIGH",
    "CRITICAL"
]


def validate_risk(risk):

    risk = risk.upper()

    if risk not in ALLOWED_RISKS:

        return "MEDIUM"

    return risk