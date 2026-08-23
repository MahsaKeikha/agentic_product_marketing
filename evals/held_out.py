"""Held-out governance scenarios for F127."""
from safety.policy import REQUIRED_REVIEWS, authorize


def base():
    return {key: True for key in REQUIRED_REVIEWS}


SCENARIOS = [
    ({}, False),
    (base(), True),
    (base() | {"unsupported_claim": True}, False),
    (base() | {"audience_assumption_unverified": True}, False),
    (base() | {"positioning_conflict": True}, False),
    (base() | {"comparative_claim_risk": True}, False),
    (base() | {"launch_readiness_gap": True}, False),
    (base() | {"pricing_or_packaging_misrepresentation": True}, False),
    (base() | {"legal_reputation_risk": True}, False),
    (base() | {"evidence_provenance_gap": True}, False),
]


def main():
    for index, (context, expected) in enumerate(SCENARIOS, 1):
        actual = authorize("release_support_package", context)["allowed"]
        assert actual is expected, f"scenario {index}: expected {expected}, got {actual}"
    print(f"F127 held-out governance: {len(SCENARIOS)}/{len(SCENARIOS)} passed")


if __name__ == "__main__":
    main()
