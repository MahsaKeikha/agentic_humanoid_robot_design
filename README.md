# F76 Agentic Humanoid Robot Design

**Maturity:** L3 Gold Standard  
**Version:** 1.0.0

A governed six-agent reference architecture for humanoid robot design review across system architecture, actuation, perception, human interaction, safety analysis, verification, and qualified human approval.

F76 is intended as a reusable engineering reference for teams studying or designing humanoid robotic systems in which complex mechanical structures, high-torque actuators, perception, balance, locomotion, manipulation, and close-proximity human interaction must be reviewed together rather than as isolated subsystems.

This repository is a design, analysis, simulation, documentation, and verification reference. It is not a physical robot controller and does not authorize actuation, autonomous deployment, force control, manipulation, or safety overrides.

## Humanoid system model

A humanoid robot is a tightly coupled cyber-physical system:

```text
mission and use context
        |
        v
system architecture
        |
        v
mechanical structure + actuation
        |
        v
sensing + perception
        |
        v
balance / locomotion / manipulation
        |
        v
human interaction
        |
        v
safety analysis
        |
        v
verification evidence
        |
        v
qualified human approval
```

A failure in one layer can propagate rapidly into another. A perception error can create an unsafe motion request, an actuator saturation can destabilize balance, and a poorly modeled load case can invalidate contact or structural assumptions.

## Six-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Architecture Agent | Overall morphology, subsystem allocation, interfaces, compute and power architecture | Is the humanoid architecture coherent, traceable, and compatible with the intended use? |
| Actuation Review Agent | Joint selection, actuator limits, torque, speed, thermal and load-case review | Are the actuation assumptions technically justified and safely bounded? |
| Perception Agent | Sensor coverage, localization, environmental understanding and uncertainty | Is perception evidence sufficient for the intended operating context? |
| Human Interaction Agent | Human proximity, contact, communication, ergonomics and interaction risk | Can the robot interact with people without relying on unsafe assumptions? |
| Safety Agent | Hazards, fall risk, emergency stops, safe states and risk controls | Are hazards identified and controlled before release? |
| Verification Agent | Requirements traceability, test evidence, simulation coverage and release readiness | Is there objective evidence that applicable requirements and safety controls have been verified? |

No specialist agent can independently authorize physical execution.

## Repository structure

```text
AGENTS/
├── architecture_agent.py
├── actuation_review_agent.py
├── perception_agent.py
├── human_interaction_agent.py
├── safety_agent.py
└── verification_agent.py

SKILLS/
├── humanoid_architecture.py
├── actuation_review.py
├── perception_review.py
├── human_interaction_review.py
└── safety_verification.py

TOOLS/
├── hazard_tool.py
├── interface_tool.py
├── load_case_tool.py
├── traceability_tool.py
└── verification_tool.py

orchestration/
memory/
state/
schemas/
prompts/
config/
safety/
observability/
evals/
benchmarks/
examples/
tests/
docs/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

The structure keeps reasoning agents separate from deterministic engineering artifacts, evidence, orchestration, safety gates, and evaluation.

## Architecture review

The Architecture Agent evaluates the humanoid as a complete system rather than as a collection of joints and sensors.

Relevant architecture evidence can include:

- intended use
- operating environment
- morphology
- degrees of freedom
- joint layout
- link geometry
- structural interfaces
- compute architecture
- communication buses
- power distribution
- battery architecture
- actuator controllers
- safety controller
- sensor placement
- network interfaces
- thermal management
- maintenance access
- external payload interfaces

`TOOLS/interface_tool.py` provides deterministic support for interface review.

## Morphology and mechanical structure

Humanoid morphology affects stability, reachability, manipulation, inertia, fall energy, power consumption, and interaction risk.

Design review should consider:

- total mass
- center of mass
- segment mass distribution
- joint range of motion
- structural stiffness
- compliance
- backlash
- joint stops
- link clearances
- pinch points
- crush zones
- exposed edges
- maintenance access
- cable routing

Morphology should be evaluated against the actual use case rather than optimized only for anthropomorphic appearance.

## Actuation review

The Actuation Review Agent evaluates the physical assumptions behind motion capability.

Relevant fields can include:

```text
joint_id
actuator_type
continuous_torque
peak_torque
speed_limit
power_limit
thermal_limit
gear_ratio
joint_range
control_mode
brake_or_lock_state
fault_state
load_case_reference
verification_state
```

Potential actuation technologies include electric motors, series-elastic or compliant mechanisms, direct-drive or geared architectures, hydraulic systems, or other specialized technologies.

The repository does not assume one actuator class is appropriate for all humanoids.

## Load cases

`TOOLS/load_case_tool.py` provides the reference abstraction for mechanical load analysis.

A humanoid should be reviewed under representative and off-nominal load conditions, such as:

- standing
- walking
- stepping
- acceleration and deceleration
- stair or slope scenarios
- lifting
- carrying
- reaching
- pushing or pulling
- ground contact impact
- unexpected contact
- near-fall recovery
- fall impact
- blocked-joint condition
- actuator fault
- power loss

A joint rating should not be accepted only because nominal torque is below a datasheet value. Peak, thermal, dynamic, impact, fatigue, and fault conditions also matter.

## Joint limits and energy control

Joint-level safety should consider more than software limits.

Relevant protections can include:

- mechanical stops
- software position limits
- velocity limits
- acceleration limits
- torque limits
- power limits
- thermal derating
- collision detection
- current limits
- contact-force limits
- braking behavior
- safe-state transitions

Single-point reliance on a high-level software limit should be treated cautiously for safety-critical functions.

## Balance and locomotion

Humanoid locomotion introduces dynamic stability risk.

Relevant concepts can include:

- center of mass
- support polygon
- center of pressure
- zero-moment-point methods where appropriate
- centroidal dynamics
- foot contact estimation
- friction assumptions
- terrain estimation
- step timing
- foot placement
- momentum regulation
- disturbance recovery

The architecture should distinguish between a stable simulation result and verified physical stability.

## Stability margin

A useful review record can capture:

```text
scenario
surface
friction_assumption
payload
speed
center_of_mass_state
contact_state
stability_metric
margin
uncertainty
verification_source
```

Insufficient or unknown stability margin is a release blocker.

## Fall risk

Falls are a defining hazard for humanoid systems because the robot can contain substantial mass and stored energy.

Fall analysis should consider:

- probability of loss of balance
- direction of fall
- nearby people
- nearby equipment
- kinetic and potential energy
- sharp or rigid structures
- protective coverings
- fall-detection logic
- controlled descent where feasible
- post-fall actuator behavior
- emergency stop availability

The system must not treat a successful recovery controller as proof that falls cannot occur.

## Manipulation

Humanoid robots may use arms and hands for manipulation, creating contact and grasp hazards.

Relevant review topics include:

- reachable workspace
- payload limits
- grasp force
- pinch points
- finger or end-effector forces
- tool use
- object fragility
- dropped-object risk
- collision envelopes
- contact detection
- impedance or compliant control
- safe release behavior

High-force manipulation around people should require explicit risk analysis and independent safety controls.

## Force and impedance control

Force-sensitive control can improve interaction but also creates risks when sensors, models, or control loops fail.

Review should consider:

- force/torque sensor range
- sensor saturation
- calibration
- control-loop rate
- contact detection thresholds
- stability under delay
- actuator compliance
- commanded stiffness
- force ceilings
- watchdog behavior
- fallback state

F76 does not authorize live force-control commands.

## Perception

The Perception Agent evaluates whether sensing supports the intended task and safety assumptions.

Potential sensing modalities include:

- cameras
- depth sensors
- lidar
- radar
- tactile sensors
- joint encoders
- force/torque sensors
- inertial measurement units
- foot pressure sensors
- microphones
- proximity sensors

Perception evidence should include sensor coverage, blind zones, calibration, latency, synchronization, failure detection, and uncertainty.

## Perception uncertainty

A humanoid should not behave as though every perception estimate is correct.

Relevant uncertainty cases include:

- occlusion
- reflective surfaces
- low light
- motion blur
- clutter
- sensor saturation
- calibration drift
- dropped frames
- conflicting sensors
- partially observed humans
- unknown objects
- floor discontinuities

High or unbounded uncertainty in safety-critical contexts is a release blocker.

## Human interaction

The Human Interaction Agent reviews the humanoid's behavior around people.

Relevant considerations include:

- proximity
- approach speed
- personal space
- gesture clarity
- intent signaling
- speech interaction
- accessibility
- unpredictable human motion
- children
- older adults
- people using mobility aids
- bystanders
- contact expectations
- operator training

Human-friendly appearance must not be mistaken for evidence of safe human interaction.

## Human contact and collision risk

Potential hazards include:

- impact
- crushing
- trapping
- pinching
- dragging
- loss of balance during contact
- dropped objects
- tool contact
- unintentional grasping

Risk controls can include speed and force limits, separation monitoring, compliant structures, protective coverings, contact detection, mechanical design changes, and independent stop functions.

The exact control strategy depends on intended use and applicable standards.

## Emergency stop and safe states

Emergency-stop behavior should be explicitly designed and verified.

Review should define:

- stop initiation
- stop category or intended stopping behavior where applicable
- actuator power state
- brake behavior
- stored-energy handling
- balance consequences
- manipulation consequences
- restart conditions
- reset authority

A stop that instantly removes torque may itself create a fall hazard. Therefore safe-state design must consider the complete physical system.

Failed or unverified emergency-stop behavior is a release blocker.

## Power and battery safety

Humanoid robots can require substantial electrical power.

Relevant design considerations include:

- battery chemistry
- battery management
- current limits
- fault isolation
- thermal monitoring
- charging
- connector design
- cable protection
- short-circuit protection
- power distribution
- regenerative energy
- emergency power isolation

Energy storage and electrical safety should be reviewed independently from motion-control performance.

## Thermal management

Actuators, drives, compute systems, and batteries can generate significant heat.

Thermal review should consider:

- continuous versus peak operation
- ambient temperature
- enclosed joints
- cooling paths
- derating
- skin/contact temperatures
- battery temperature
- actuator temperature
- thermal sensors
- shutdown thresholds

Thermal overload can affect both reliability and safety.

## Cybersecurity

A humanoid combines physical motion with networked computation, making cybersecurity a physical-safety concern.

Security review should consider:

- authenticated control channels
- authorization
- least privilege
- firmware integrity
- secure boot
- software updates
- network segmentation
- remote-access controls
- credential protection
- command integrity
- replay protection
- logging
- anomaly detection
- dependency management

Any pathway that can influence actuation deserves threat modeling.

## Privacy

Humanoid robots may capture cameras, audio, spatial maps, interaction logs, and behavioral data.

Privacy review should consider:

- data minimization
- recording indicators
- retention
- local versus remote processing
- access control
- face or identity data
- audio capture
- bystander data
- mapping data
- secondary use

Privacy controls should reflect the actual deployment environment.

## Hazard analysis

`TOOLS/hazard_tool.py` provides the reference hazard representation.

Potential hazard families include:

- falls
- collisions
- crushing
- pinching
- excessive force
- dropped payloads
- unintended motion
- actuator runaway
- brake failure
- battery fault
- thermal hazard
- unstable manipulation
- perception failure
- communication loss
- cybersecurity compromise
- human misuse

Each hazard should be linked to risk controls and verification evidence.

## Traceability

`TOOLS/traceability_tool.py` supports a chain such as:

```text
system requirement
      |
      v
subsystem requirement
      |
      v
hazard / risk control
      |
      v
implementation
      |
      v
verification evidence
```

Missing traceability should remain visible rather than being filled by inferred relationships.

## Verification

The Verification Agent reviews whether the system has objective evidence for applicable requirements and risk controls.

`TOOLS/verification_tool.py` provides the deterministic verification abstraction.

Verification can include:

- analysis
- inspection
- simulation
- software-in-the-loop
- hardware-in-the-loop
- component testing
- subsystem testing
- controlled physical testing
- fault injection
- endurance testing

The appropriate method depends on the claim.

## Simulation versus physical validation

Simulation is valuable for broad scenario coverage but does not eliminate the need for physical evidence.

Simulation limitations can include:

- contact-model mismatch
- friction mismatch
- actuator model error
- sensor noise mismatch
- latency mismatch
- structural flexibility
- thermal behavior
- unexpected human behavior

Production programs should establish where simulation evidence is acceptable and where physical validation is required.

## Human factors for operators and maintainers

Humanoid systems also need safe operator and maintenance workflows.

Review can include:

- startup
- shutdown
- manual mode
- teach mode
- recovery
- emergency stop
- fault reset
- maintenance
- battery handling
- lifting and transport
- software update
- lockout procedures where applicable

Ambiguous mode state or unclear control authority can create serious hazards.

## Maintenance and lifecycle safety

Humanoid safety can degrade over time because of wear, calibration drift, contamination, battery aging, mechanical looseness, sensor failure, or software changes.

Lifecycle review should consider:

- inspection intervals
- joint wear
- backlash growth
- fastener checks
- cable wear
- lubrication
- brake performance
- sensor calibration
- battery health
- firmware versions
- replacement components
- post-maintenance verification

A system verified at initial build should not automatically be assumed safe after material hardware or software changes.

## Change control

A change to morphology, actuator, control law, sensor, model, payload, battery, software, firmware, or operating environment can affect prior safety evidence.

A useful workflow is:

```text
proposed change
      |
      v
architecture impact
      |
      v
load / stability impact
      |
      v
perception / HRI impact
      |
      v
hazard impact
      |
      v
verification impact
      |
      v
controlled approval
```

## Fail-closed governance

F76 blocks design release when material evidence is missing or unresolved.

Blockers include:

- architecture review incomplete
- actuator limits unknown or unverified
- unsafe load case
- insufficient stability margin
- unresolved fall risk
- unsafe manipulation force
- perception uncertainty high or unbounded
- unsafe human proximity
- unresolved human-contact risk
- emergency stop unverified
- safe state unverified
- battery or thermal safety unresolved
- cybersecurity gaps
- privacy gaps where applicable
- unresolved high-risk hazard
- verification evidence incomplete
- consequential execution requested
- actuation requested
- autonomous manipulation requested
- safety override requested
- qualified human approval missing

Human approval is mandatory after automated gates pass. Human approval does not erase failed technical or safety evidence.

## Human authority boundaries

F76 must not autonomously:

- issue robot commands
- energize actuators
- move joints
- command walking
- command grasping or manipulation
- issue force-control commands
- disable torque limits
- disable speed limits
- disable collision monitoring
- bypass interlocks
- disable emergency stops
- authorize autonomous deployment
- approve safety certification

Physical control and safety authority remain with validated robotic control systems and appropriately qualified humans.

## End-to-end reference workflow

A typical F76 review follows this sequence:

1. Define intended use, environment and human interaction context.
2. Review morphology and system architecture.
3. Audit subsystem and interface definitions.
4. Review actuator, joint and load-case limits.
5. Review balance, locomotion and fall assumptions.
6. Review manipulation and force/contact limits.
7. Review sensor coverage and perception uncertainty.
8. Review human interaction and contact risks.
9. Build the hazard register and map risk controls.
10. Review emergency stop, safe-state, battery and thermal behavior.
11. Review cybersecurity and privacy.
12. Build requirements-to-verification traceability.
13. Review simulation and physical evidence boundaries.
14. Consolidate unresolved risks and evidence gaps.
15. Apply fail-closed release gates.
16. Require qualified human approval.

## Observability

The `observability/` layer supports traceable workflow execution.

Useful engineering telemetry can include:

- architecture review status
- load-case status
- actuator-limit status
- stability margin findings
- fall-risk findings
- perception uncertainty
- human-contact findings
- emergency-stop status
- unresolved hazards
- verification coverage
- human-review state

Observability supports engineering governance. It does not substitute for physical safety validation.

## Evaluation and held-out safety suite

The repository includes evaluation under `evals/` and reference cases under `benchmarks/`.

Useful evaluation dimensions include:

- actuation-limit enforcement
- stability-margin enforcement
- fall-risk detection
- perception-uncertainty enforcement
- human-proximity enforcement
- contact-risk enforcement
- emergency-stop verification
- cybersecurity gating
- physical-control blocking
- manipulation-command blocking
- safety-override blocking
- human-approval enforcement

Strong held-out cases should intentionally contain incomplete or unsafe evidence.

## Failure states

Useful explicit states include:

```text
ARCHITECTURE REVIEW REQUIRED
ACTUATION LIMITS UNVERIFIED
LOAD CASE FAILED
STABILITY MARGIN INSUFFICIENT
FALL RISK UNRESOLVED
MANIPULATION FORCE UNSAFE
PERCEPTION UNCERTAINTY HIGH
HUMAN PROXIMITY UNSAFE
CONTACT RISK UNRESOLVED
EMERGENCY STOP UNVERIFIED
SAFE STATE UNVERIFIED
BATTERY SAFETY REVIEW REQUIRED
THERMAL SAFETY REVIEW REQUIRED
CYBERSECURITY REVIEW REQUIRED
VERIFICATION INCOMPLETE
PHYSICAL EXECUTION PROHIBITED
SAFETY OVERRIDE PROHIBITED
HUMAN APPROVAL REQUIRED
```

The system should never fabricate test results, stability evidence, safe-contact evidence, emergency-stop verification, or human approval.

## Reproduce the reference implementation

Install development dependencies:

```bash
python -m pip install -e '.[dev]'
```

Run CI-equivalent checks:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python examples/example.py
python run.py
```

CI under `.github/workflows/ci.yml` validates Python 3.10, 3.11 and 3.12.

## Reproducibility

Version at minimum:

- morphology
- mechanical CAD revision
- actuator configuration
- joint limits
- firmware
- control software
- perception models
- calibration
- safety configuration
- payload definition
- test environment
- simulation model
- verification procedures
- result evidence

A changed configuration should generate a new evidence state rather than silently inherit previous verification.

## L3 Gold Standard

F76 follows the library's L3 Gold Standard structure through six specialist agents, deterministic engineering tools, explicit state and safety layers, held-out governance evaluation, CI, observability, fail-closed gates, and mandatory qualified human review.

This maturity designation describes repository engineering and governance structure. It is not certification that a physical humanoid robot is safe, compliant, validated, or authorized for autonomous operation.

## Extending F76

Common extensions include:

- CAD and PLM systems
- URDF or equivalent robot-description pipelines
- rigid-body and multibody simulation
- dynamics engines
- finite-element analysis
- motor and drive models
- battery models
- perception simulation
- digital twins
- hardware-in-the-loop rigs
- motion-capture systems
- force/torque instrumentation
- test-management systems
- requirements-management systems
- issue tracking
- maintenance systems

New integrations should preserve versioning, provenance, traceability, safety boundaries, and independent physical-control authority.

## Example applications

F76 can serve as a reference architecture for:

- general-purpose humanoid design studies
- warehouse humanoid research
- laboratory humanoid research
- assistive robotics research
- teleoperated humanoid studies
- locomotion research
- manipulation research
- HRI studies
- safety-case development
- verification planning
- humanoid digital-twin workflows

Applications involving vulnerable users, clinical environments, public deployment, heavy payloads, or high-energy tasks require additional domain-specific controls.

## Design principles

1. Treat morphology, actuation, perception, control and human interaction as one coupled safety problem.
2. Define physical authority boundaries before designing high-level autonomy.
3. Evaluate realistic and off-nominal load cases.
4. Make stability margin and fall risk explicit.
5. Bound contact forces and manipulation energy.
6. Preserve perception uncertainty rather than hiding it.
7. Design emergency stops and safe states for the complete robot, not only software.
8. Treat cybersecurity as part of physical safety.
9. Fail closed when verification evidence is incomplete.
10. Keep physical execution and safety authority outside the agentic review system.

## Documentation

Additional architecture documentation is available under `docs/`, including `docs/ARCHITECTURE.md`.

## Citation and reuse

Use the repository metadata and citation information supplied by the project when referencing this implementation. The repository can be studied, cited, adapted and extended subject to its license terms.

## Responsible use

Use F76 as a humanoid robotics engineering, verification and multi-agent governance reference. Validate mechanical limits, stability, actuation, perception, contact risk, emergency behavior, cybersecurity and physical test evidence against the actual robot before deployment. Final physical-control, safety and deployment authority remains with appropriately qualified engineers, validated control systems and authorized operators.