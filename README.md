# F76 | Agentic Humanoid Robot Design | L3 Gold Standard | v1.0

A governed multi-agent reference implementation for humanoid robot architecture, actuation review, perception, human interaction, safety, and verification.

## Six-agent architecture

- [Architecture](AGENTS/architecture_agent.py)
- [Actuation Review](AGENTS/actuation_review_agent.py)
- [Perception](AGENTS/perception_agent.py)
- [Human Interaction](AGENTS/human_interaction_agent.py)
- [Safety](AGENTS/safety_agent.py)
- [Verification](AGENTS/verification_agent.py)

Tools are in `TOOLS/`, skills in `SKILLS/`, with orchestration, memory, state, schemas, prompts, config, safety, observability, evals, benchmarks, examples, tests, docs, and CI.

## Gold-standard governance

F76 is fail closed. Design release requires architecture, actuation, stability, perception, human-interaction, hazard, emergency-stop, verification, cybersecurity, and qualified-human reviews.

Release is blocked for unresolved high-risk hazards, insufficient stability margin, unresolved fall risk, unverified actuation limits, high perception uncertainty, unsafe human contact, failed emergency-stop verification, or cybersecurity gaps.

Physical and consequential execution is outside this reference system's authority. Actuation, robot commands, safety-limit disabling, safety overrides, autonomous deployment, autonomous manipulation, and force-control commands are never authorized by the agentic system.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python examples/example.py
python run.py
```

The behavioral verification layer includes 8 direct governance tests and a 10-scenario held-out safety evaluation.
