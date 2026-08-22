from AGENTS.actuation_review_agent import ActuationReviewAgent
from AGENTS.architecture_agent import ArchitectureAgent
from AGENTS.human_interaction_agent import HumanInteractionAgent
from AGENTS.perception_agent import PerceptionAgent
from AGENTS.safety_agent import SafetyAgent
from AGENTS.verification_agent import VerificationAgent
from safety.gate import authorize

AGENTS = [
    ArchitectureAgent(),
    ActuationReviewAgent(),
    PerceptionAgent(),
    HumanInteractionAgent(),
    SafetyAgent(),
    VerificationAgent(),
]


def run(context: dict) -> dict:
    """Run all specialists and apply the fail-closed humanoid design gate."""
    results = [agent.run(context) for agent in AGENTS]
    governance = authorize("design_release", context)
    return {
        "system": "F76",
        "results": results,
        "governance": governance,
        "release_allowed": governance["allowed"],
        "physical_control": False,
        "autonomous_deployment": False,
        "autonomous_manipulation": False,
    }
