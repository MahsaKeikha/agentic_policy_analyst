from AGENTS import evidence_agent, impact_agent, implementation_agent, options_agent, stakeholder_agent
from safety.policy import authorize


def run(case: dict) -> dict:
    result = {
        "evidence": evidence_agent.run(case),
        "stakeholder": stakeholder_agent.run(case),
        "options": options_agent.run(case),
        "impact": impact_agent.run(case),
        "implementation": implementation_agent.run(case),
    }
    governance = authorize("release_policy_support_package", case.get("governance", {}))
    result["governance"] = governance
    result["released"] = governance["allowed"]
    return result
