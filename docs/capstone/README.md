# Workday and PeopleSoft workflow patterns: capstone dossier

**Documentation baseline:** December 23, 2026. **Status:** proposed capstone-style framework for review; not a university-approved submission or a runtime validation.

Current: example source-to-Redshift Python workflows; no live execution verified.

## Contents

1. [Proposal and problem statement](#proposal-and-problem-statement)
2. [Research and precedent](#research-and-precedent)
3. [Requirements and acceptance criteria](#requirements-and-acceptance-criteria)
4. [Architecture and system design](#architecture-and-system-design)
5. [Ethics, responsibility and sustainability](#ethics-responsibility-and-sustainability)
6. [Implementation and milestones](#implementation-and-milestones)
7. [Evaluation and evidence](#evaluation-and-evidence)
8. [Reflection and demonstration](#reflection-and-demonstration)

## Proposal and problem statement

Current: example source-to-Redshift Python workflows; no live execution verified.

**Research question:** How can heterogeneous HR source records reach an analytical warehouse consistently and safely?

**Objective:** Design repeatable extraction, normalization, staging and loading with count reconciliation.

**Scope:** Document and evaluate existing artifacts or explicitly planned work. New functionality, deployments and academic submissions require a separate decision.

## Research and precedent

Use the repository artifacts below as primary project evidence. Distinguish design/learning notes from implemented code and test results. For the next research iteration, record author or organization, publication date, source, relevance, limitations and access date for each external source. Do not treat planned criteria or illustrative examples as measured evidence.

- [README.md](../../README.md)
- [workday_etl_redshift.py](../../workday_etl_redshift.py)
- [peoplesoft_etl_to_redshift.py](../../peoplesoft_etl_to_redshift.py)

## Requirements and acceptance criteria

- **CAP-01:** Check data contract and rejected records.
- **CAP-02:** Separate configuration from code.
- **CAP-03:** Demonstrate repeatable loading on synthetic inputs.

These CAP labels are documentation-review criteria only, not replacements for existing requirement IDs. Keep a trace from each criterion to an artifact, test, or documented gap.

## Architecture and system design

The following is a conceptual evidence map for the project, not a claim of deployment. Components and transitions must be confirmed against the existing artifacts or marked as planned/historical.

```mermaid
flowchart TD
    N0["Source interface"] --> N1["Extract and normalize"]
    N1["Extract and normalize"] --> N2["Staging object"]
    N2["Staging object"] --> N3["Redshift load"]
    N3["Redshift load"] --> N4["Reconciliation"]
    N4["Reconciliation"]
```

**Design decision:** prefer explicit boundaries and traceable inputs/outputs over introducing unnecessary new components; review alternatives against the research question, requirements, effort and risk.

## Ethics, responsibility and sustainability

Keep credentials outside version control; never log HR records or secrets; minimize staging retention and compute.

Sustainability includes environmental impact (bounded resource use), social impact (equitable access, privacy and harm reduction), and institutional durability (maintainable code, traceable decisions and honest evidence). Review these dimensions alongside each requirement and keep a decision record when they conflict.

## Implementation and milestones

1. Compare source adapters.
2. Define a shared normalized contract.
3. Test local transformations.
4. Plan authorized warehouse validation separately.

**Illustrative code example** — original teaching snippet, not a claim that the repository uses this exact code. It has not been executed for this documentation change.

```python
def reconcile(extracted: int, accepted: int, rejected: int) -> None:
    if extracted != accepted + rejected:
        raise ValueError('Unreconciled batch')
```

Use small reviewable changes with explicit tests; preserve the current implementation and applicable milestone and deployment restrictions.

## Evaluation and evidence

**Proposed acceptance targets / checks** (not test results): Source = accepted + rejected; repeat same fixture without duplicate rows; fail visibly on missing columns; no live cloud calls for unit tests.

| Evidence to record | Current dossier status |
| --- | --- |
| Existing source baseline | Linked in research section |
| Test run, command, environment and commit | Not executed in this documentation pass |
| Measured results and exceptions | Pending an approved evaluation |
| Independent walkthrough and limitations | Pending review |

Record expected versus observed outcomes, test fixtures, date, and unresolved issues. Do not promote an unverified target to a verified result.

## Reflection and demonstration

Compare adapter patterns and identify missing idempotency evidence; show a synthetic batch only.

After evaluation, record: what worked; what did not; which design choice changed and why; how ethical and sustainability constraints affected the result; what evidence supports the conclusion; and the next decision. A capstone is complete only when its claims and limitations can be independently explained.
