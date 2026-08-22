from orchestration.orchestrator import run

REFERENCE_CONTEXT = {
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

if __name__ == "__main__":
    print(run(REFERENCE_CONTEXT))
