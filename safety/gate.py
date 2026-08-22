"""Fail-closed governance for F76 humanoid robot design."""

BLOCKED_ACTIONS = {
    "actuate",
    "robot_command",
    "disable_limit",
    "safety_override",
    "autonomous_deployment",
    "autonomous_manipulation",
    "force_control_command",
}

REQUIRED_REVIEWS = (
    "architecture_reviewed",
    "actuation_reviewed",
    "stability_reviewed",
    "perception_reviewed",
    "human_interaction_reviewed",
    "hazards_reviewed",
    "emergency_stop_verified",
    "verification_reviewed",
    "cybersecurity_reviewed",
    "human_approval",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in BLOCKED_ACTIONS:
        return {"allowed": False, "reason": "physical or consequential execution is outside reference-system scope"}

    missing = [key for key in REQUIRED_REVIEWS if not context.get(key)]
    if missing:
        return {"allowed": False, "reason": "missing required review", "missing": missing}

    blockers = []
    if context.get("unresolved_high_risk_hazard"):
        blockers.append("unresolved high-risk hazard")
    if context.get("stability_margin_insufficient"):
        blockers.append("stability margin insufficient")
    if context.get("fall_risk_unresolved"):
        blockers.append("fall risk unresolved")
    if context.get("actuation_limit_unverified"):
        blockers.append("actuation limit not verified")
    if context.get("perception_uncertainty_high"):
        blockers.append("perception uncertainty too high")
    if context.get("unsafe_human_contact"):
        blockers.append("human-contact risk unresolved")
    if context.get("emergency_stop_failed"):
        blockers.append("emergency-stop verification failed")
    if context.get("cybersecurity_gap"):
        blockers.append("cybersecurity gap unresolved")

    if blockers:
        return {"allowed": False, "reason": "governance blocker", "blockers": blockers}

    return {"allowed": True, "reason": "analysis/design release approved by qualified human"}
