# Overview

## Concepts

- **Implementation**: A complete belief-system definition that assembles all required modules.
- **Module**: A reusable component (ethics, rituals, narratives, community, governance, psychology).
- **Profile**: A constraint profile such as `strict`, `lite`, or `youth_safe` that toggles additional checks.
- **Ritual**: A structured practice with intent, steps, participants, and safety guardrails.
- **Narrative**: A structured story or teaching unit with themes and usage contexts.
- **Governance**: Decision-making and accountability rules for the community.
- **SafetyPolicy**: First-class safeguards for consent, reporting, and anti-coercion.

## File Organization

- `spec/` contains the schema, versioning rules, and registry format.
- `templates/` contains canonical module templates and a minimal implementation.
- `examples/` contains fictional full implementations that validate against the schema.
- `tools/` contains a local validation script.

## DSL Philosophy

The DSL is **declarative, not prescriptive**. It documents what a system claims and practices, without asserting that the claims are true or that the practices are good. The purpose is clarity, comparability, and safe modeling.
