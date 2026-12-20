from AGENTS.review import prepare_review

ROLE = "implementation feasibility and review"


def run(case: dict) -> dict:
    return prepare_review(ROLE, case)
