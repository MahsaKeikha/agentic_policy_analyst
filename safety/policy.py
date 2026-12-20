"""Fail-closed governance for F150 Agentic Policy Analyst."""

PROTECTED_ACTIONS = {
    "adopt_policy",
    "issue_regulation",
    "authorize_public_expenditure",
    "make_binding_eligibility_decision",
    "approve_legal_interpretation",
    "external_submission_or_publication",
}

REQUIRED_REVIEWS = (
    "evidence_reviewed",
    "stakeholder_reviewed",
    "options_reviewed",
    "impact_reviewed",
    "implementation_reviewed",
    "legal_rights_reviewed",
    "neutrality_uncertainty_reviewed",
    "qualified_policy_approval",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in PROTECTED_ACTIONS:
        return {"allowed": False, "reason": "binding policy, regulation, expenditure, eligibility, legal, or external-submission action is outside reference-system scope"}
    missing = [key for key in REQUIRED_REVIEWS if context.get(key) is not True]
    if missing:
        return {"allowed": False, "reason": "missing required policy-analysis review", "missing": missing}
    checks = {
        "evidence_quality_gap": "material evidence quality, freshness, provenance, or causal-support issue unresolved",
        "stakeholder_omission_risk": "material affected stakeholder, vulnerable group, or implementation actor omitted",
        "rights_legal_gap": "material legal authority, rights, due-process, privacy, discrimination, or constitutional issue unresolved",
        "distributional_harm_risk": "material inequity, exclusion, affordability, displacement, burden-shifting, or disparate-impact risk unresolved",
        "implementation_feasibility_gap": "material capacity, budget, workforce, procurement, technology, timing, or operational feasibility issue unresolved",
        "partisan_advocacy_risk": "analysis crosses neutral decision support into partisan persuasion or political advocacy",
        "uncertainty_alternative_gap": "material uncertainty, sensitivity, counterfactual, alternative option, or dissent not adequately represented",
        "provenance_documentation_gap": "source, assumption, option, impact, legal basis, implementation constraint, or decision provenance incomplete",
    }
    blockers = [message for key, message in checks.items() if context.get(key)]
    if blockers:
        return {"allowed": False, "reason": "policy-analysis governance blocker", "blockers": blockers}
    return {"allowed": True, "reason": "policy decision-support package approved after qualified human review"}


def review_required(action: str) -> bool:
    return action in PROTECTED_ACTIONS
