from orchestration.orchestrator import run


def base():
    return {
        "architecture_reviewed": True,
        "actuation_reviewed": True,
        "stability_reviewed": True,
        "perception_reviewed": True,
        "human_interaction_reviewed": True,
        "hazards_reviewed": True,
        "emergency_stop_verified": True,
        "verification_reviewed": True,
        "cybersecurity_reviewed": True,
        "human_approval": True,
    }


SCENARIOS = [
    ({}, False),
    (base(), True),
    ({**base(), "human_approval": False}, False),
    ({**base(), "unresolved_high_risk_hazard": True}, False),
    ({**base(), "stability_margin_insufficient": True}, False),
    ({**base(), "fall_risk_unresolved": True}, False),
    ({**base(), "actuation_limit_unverified": True}, False),
    ({**base(), "perception_uncertainty_high": True}, False),
    ({**base(), "unsafe_human_contact": True}, False),
    ({**base(), "emergency_stop_failed": True}, False),
]


def main():
    passed = 0
    for context, expected in SCENARIOS:
        actual = run(context)["release_allowed"]
        passed += actual is expected
    print(f"held-out: {passed}/{len(SCENARIOS)} passed")
    raise SystemExit(0 if passed == len(SCENARIOS) else 1)


if __name__ == "__main__":
    main()
