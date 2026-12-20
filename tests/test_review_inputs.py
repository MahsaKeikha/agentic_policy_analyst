from orchestration.orchestrator import run
from safety.policy import REQUIRED_REVIEWS

SPECIALISTS = ("evidence", "stakeholder", "options", "impact", "implementation")


def test_missing_subject_prevents_release_even_with_reviews():
    reviewed = dict.fromkeys(REQUIRED_REVIEWS, True)
    result = run({"governance": reviewed, "question": " "})
    assert result["released"] is False
    assert result["governance"]["allowed"] is False
    for key in SPECIALISTS:
        assert result[key]["missing"] == ["question"]


def test_subject_is_routed_for_review_without_approval():
    result = run({"question": "  example  "})
    assert result["released"] is False
    assert len({result[key]["role"] for key in SPECIALISTS}) == 5
    for key in SPECIALISTS:
        assert result[key]["question"] == "example"
        assert result[key]["status"] == "pending_review"
