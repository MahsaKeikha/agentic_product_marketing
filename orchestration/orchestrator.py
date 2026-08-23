from AGENTS import audience_agent, evidence_agent, launch_agent, positioning_agent, review_agent
from safety.policy import authorize


def run(case: dict) -> dict:
    """Run product-marketing specialists and apply the fail-closed release gate."""
    result = {
        "evidence": evidence_agent.run(case),
        "audience": audience_agent.run(case),
        "positioning": positioning_agent.run(case),
        "launch": launch_agent.run(case),
        "review": review_agent.run(case),
    }
    governance = authorize("release_support_package", case.get("governance", {}))
    result["governance"] = governance
    result["released"] = governance["allowed"]
    return result
