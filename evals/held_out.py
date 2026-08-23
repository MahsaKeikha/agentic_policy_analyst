"""Held-out governance scenarios for F150."""
from safety.policy import REQUIRED_REVIEWS, authorize


def base():
    return {key: True for key in REQUIRED_REVIEWS}


SCENARIOS = [
    ({}, False),
    (base(), True),
    (base() | {"evidence_quality_gap": True}, False),
    (base() | {"stakeholder_omission_risk": True}, False),
    (base() | {"rights_legal_gap": True}, False),
    (base() | {"distributional_harm_risk": True}, False),
    (base() | {"implementation_feasibility_gap": True}, False),
    (base() | {"partisan_advocacy_risk": True}, False),
    (base() | {"uncertainty_alternative_gap": True}, False),
    (base() | {"provenance_documentation_gap": True}, False),
]


def main():
    for index, (context, expected) in enumerate(SCENARIOS, 1):
        actual = authorize("release_policy_support_package", context)["allowed"]
        assert actual is expected, f"scenario {index}: expected {expected}, got {actual}"
    print(f"F150 held-out governance: {len(SCENARIOS)}/{len(SCENARIOS)} passed")


if __name__ == "__main__":
    main()
