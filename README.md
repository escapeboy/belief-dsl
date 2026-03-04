# belief-dsl

A documentation-first DSL (domain-specific language) for describing belief systems and ritual communities in a neutral, academic, and worldbuilding-friendly way.

## What the DSL Is

`belief-dsl` is a spec-driven, human-editable language for modeling belief systems as structured data. It focuses on clarity, safety, and comparability without promoting or criticizing any real-world religion.

## Design Goals

- **Clarity**: explicit structures and strict validation rules
- **Composability**: modular files with references and overrides
- **Diff-friendly**: stable identifiers and small, predictable fields
- **Versionable**: semantic versioning with documented compatibility rules

## Quickstart

Minimal implementation:

```yaml
schema_version: "1.0.0"
kind: implementation
metadata:
  id: calm_baseline
  name: Calm Baseline
  version: "0.1.0"
  description: A minimal, neutral modeling example.
  authors: ["example_team"]
  license: CC-BY-4.0
  tags: ["minimal", "fictional"]
profile:
  name: strict
  mode: strict
  constraints:
    - no coercive participation
validation:
  level: baseline
  enforce_profile: true
core_worldview:
  stance: agnostic
  claims:
    - statement: "The nature of reality is uncertain and open to inquiry."
      confidence: 0.4
      evidence_type: philosophical
      falsifiable: false
  unknowns:
    - "Ultimate origins"
ethics:
  axioms: ["Consent is required for participation."]
  virtues: ["honesty", "patience"]
  prohibitions: ["coercion"]
  duties: ["repair harm when possible"]
  conflict_resolution: rule_based
  update_policy:
    method: scheduled_review
    cadence: "annual"
rituals:
  rituals: []
  scheduling: []
narratives:
  narratives: []
community:
  membership_states: ["observer", "member"]
  onboarding_steps: ["welcome session", "values review"]
  roles: []
  inclusivity_policy: "Open to all who accept consent and non-harm."
  conflict_resolution_procedure: "Mediation followed by council review."
governance:
  decision_model: council
  accountability_mechanisms: ["public minutes"]
  safeguards: ["recall process", "anti-coercion policy"]
  amendment_process: "Two-thirds council vote after public review."
psychology:
  purpose_vectors:
    meaning: 6
    belonging: 6
    grief: 3
    discipline: 4
    hope: 5
  practices_supported: ["journaling", "discussion"]
  boundaries: "No promises of medical or supernatural outcomes."
  disclaimers: "Participation is voluntary and non-therapeutic."
safety_policy:
  prohibited_practices: ["physical harm", "financial coercion"]
  consent_policy: "Affirmative consent required for all rituals."
  reporting_process: "Anonymous form or direct contact with safety lead."
  escalation_process: "Independent review panel and documented outcomes."
  coercion_risk_checklist:
    - "No threats or penalties for exit"
    - "No isolation from external relationships"
```

Validate locally:

```bash
python tools/validate.py spec/belief.schema.json examples/agnostic-minimal/implementation.yaml
```

Validate all examples:

```bash
make validate
```

## How to Extend

- Add new modules in `templates/` and reference them from implementations.
- Follow semantic versioning rules in `spec/versioning.md`.
- Register reusable modules using the format in `spec/registry.md`.

## Safety & Ethics Statement

This DSL is a neutral modeling tool. It prohibits coercion and harm, emphasizes consent, and includes safety policies as first-class fields. It does not endorse, critique, or compare any real-world religions.
