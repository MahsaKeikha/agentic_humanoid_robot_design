from orchestration.orchestrator import run

context = {
    "objective": "review a simulated humanoid robot design",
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

print(run(context))
