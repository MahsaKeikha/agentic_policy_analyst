from AGENTS.review import prepare_review

ROLE = "policy option design"


def run(case: dict) -> dict:
    return prepare_review(ROLE, case)
