Soji AI — Take-Home Assignment
Airworthiness Directive Rule Extraction & Applicability Evaluator

This repository contains an implementation for extracting, structuring, and evaluating applicability rules from:

FAA AD 2025-23-53

EASA AD 2025-0254R1

Both ADs were parsed into machine-executable rules (rules.json).
The evaluator (evaluator.py) determines whether a given aircraft configuration is affected by each AD.

📌 1. Problem Summary

Airworthiness Directives specify which aircraft are affected based on:

Aircraft model

Manufacturer Serial Number (MSN)

Embodied production modifications

Embodied service bulletins

The task is to:

Extract applicability rules from two AD documents

Represent them in structured JSON format

Write code that evaluates whether an aircraft is affected

Produce results for 10 test aircraft configurations

📌 2. Key Sources

FAA AD 2025-23-53 (Final Rule) — Applicability: MD-11/MD-10/DC-10 family, no exclusions

EASA AD 2025-0254R1 (Final Revision 2025) — Applicability: A320/A321 models with exclusions based on production modifications and SB embodiments

Traceability references were preserved during extraction.

📌 3. JSON Rule Schema

See: rules.json

Schema includes:

aircraft_models

excluded_if_modifications

msn_constraints

groups (EASA only, for internal semantics)

notes

📌 4. Evaluator Code

See: evaluator.py

Capabilities:

Loads rules dynamically

Normalizes arbitrary modification text

Applies exclusion logic for mod production and SB revisions

Returns: "yes", "no", or "not applicable"

📌 5. Results for 10 Aircraft

See: results.md

📌 6. Running the Evaluator
python evaluator.py

📌 7. Tests

Located under /tests/test_evaluator.py.

Run with:

pytest

📌 8. Assumptions

Modification strings may appear in various text formats; evaluator uses permissive text matching

MSN constraints do not apply to these ADs unless explicitly provided

Group classification is part of AD structure but does not change applicability rules

📌 9. Extension Possibilities

With the current structure, we can extend quickly to:

More ADs

More complex MSN ranges

Formal compliance engines

API services (e.g., FastAPI endpoint)

Done with care for clarity, traceability, and engineering readiness.