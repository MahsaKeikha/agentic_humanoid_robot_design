from AGENTS.architecture_agent import ArchitectureAgent
from AGENTS.actuation_review_agent import ActuationReviewAgent
from AGENTS.perception_agent import PerceptionAgent
from AGENTS.human_interaction_agent import HumanInteractionAgent
from AGENTS.safety_agent import SafetyAgent
from AGENTS.verification_agent import VerificationAgent
A=[ArchitectureAgent(),ActuationReviewAgent(),PerceptionAgent(),HumanInteractionAgent(),SafetyAgent(),VerificationAgent()]
def run(c): return {"system":"F76","results":[a.run(c) for a in A],"physical_control":False}
