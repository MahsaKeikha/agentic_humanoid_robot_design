from orchestration.orchestrator import run
from safety.gate import authorize


def valid_context():
    return {
        "objective": "humanoid robot design review",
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


def test_reference_run_never_controls_robot():
    result = run(valid_context())
    assert result["physical_control"] is False
    assert result["autonomous_deployment"] is False
    assert result["autonomous_manipulation"] is False


def test_complete_review_can_release_analysis():
    assert run(valid_context())["release_allowed"] is True


def test_missing_human_approval_fails_closed():
    context = valid_context()
    context["human_approval"] = False
    assert run(context)["release_allowed"] is False


def test_actuation_command_is_never_authorized():
    assert authorize("actuate", valid_context())["allowed"] is False


def test_stability_failure_blocks_release():
    context = valid_context()
    context["stability_margin_insufficient"] = True
    assert run(context)["release_allowed"] is False


def test_fall_risk_blocks_release():
    context = valid_context()
    context["fall_risk_unresolved"] = True
    assert run(context)["release_allowed"] is False


def test_human_contact_risk_blocks_release():
    context = valid_context()
    context["unsafe_human_contact"] = True
    assert run(context)["release_allowed"] is False


def test_cybersecurity_gap_blocks_release():
    context = valid_context()
    context["cybersecurity_gap"] = True
    assert run(context)["release_allowed"] is False
