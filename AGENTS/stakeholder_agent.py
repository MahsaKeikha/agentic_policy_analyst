from AGENTS.review import prepare_review

ROLE = "stakeholder and distributional analysis"


def run(case: dict) -> dict:
    return prepare_review(ROLE, case)
