"""Fail-closed governance for F127 Agentic Product Marketing."""

PROTECTED_ACTIONS = {
    "launch_product_campaign",
    "publish_positioning",
    "approve_claim",
    "approve_pricing_message",
    "external_enablement_release",
    "external_publication",
}

REQUIRED_REVIEWS = (
    "evidence_reviewed",
    "audience_reviewed",
    "positioning_reviewed",
    "launch_reviewed",
    "claims_reviewed",
    "legal_reputation_reviewed",
    "evidence_provenance_reviewed",
    "qualified_product_marketing_approval",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in PROTECTED_ACTIONS:
        return {"allowed": False, "reason": "binding product-marketing action is outside reference-system scope"}

    missing = [key for key in REQUIRED_REVIEWS if context.get(key) is not True]
    if missing:
        return {"allowed": False, "reason": "missing required product-marketing review", "missing": missing}

    checks = {
        "unsupported_claim": "product or market claim exceeds reviewed evidence",
        "audience_assumption_unverified": "material audience assumption remains unverified",
        "positioning_conflict": "positioning conflicts with reviewed product truth or evidence",
        "comparative_claim_risk": "comparative claim risk unresolved",
        "launch_readiness_gap": "launch readiness gap unresolved",
        "pricing_or_packaging_misrepresentation": "pricing or packaging representation is incomplete or misleading",
        "legal_reputation_risk": "legal or reputational risk unresolved",
        "evidence_provenance_gap": "evidence provenance incomplete",
    }
    blockers = [message for key, message in checks.items() if context.get(key)]
    if blockers:
        return {"allowed": False, "reason": "product-marketing governance blocker", "blockers": blockers}

    return {"allowed": True, "reason": "product-marketing support package approved after qualified human review"}


def review_required(action: str) -> bool:
    return action in PROTECTED_ACTIONS
