# Ganitra AI — Requirements and Gap Register

**Status:** Working baseline; validate against the institute-approved format before final submission.  
**Project:** GANITRA AI: An API-Free Intelligent Mathematics Tutoring and Personalized Learning System  
**Evidence baseline:** main `2d43a16ead45820e35e26c3388bbf927cd1b36e2` (31 December 2026)

## User classes

- Student: asks questions, reviews solutions, practises, views own learning data and joins authorized groups.
- Group administrator/member: manages or participates in a group according to server-enforced permissions.
- Maintainer: maintains code, database, configuration, backups and monitoring.

## Functional requirements

| ID | Requirement | Acceptance evidence |
|---|---|---|
| FR-01 | Accept maths questions in English, Hindi, Hinglish and Roman Hindi. | Fixed language/spelling-variation benchmark |
| FR-02 | Classify supported intent and route to a suitable local solver. | Intent-to-solver tests |
| FR-03 | Return supported answers with understandable steps. | Topic benchmark checks answer and explanation |
| FR-04 | Independently verify supported answers appropriately. | Substitution, recalculation, units, domain and root tests |
| FR-05 | Clarify ambiguous input or decline unsupported input. | Ambiguity and unsupported-input tests |
| FR-06 | Preserve relevant context for supported follow-ups. | Multi-turn context tests |
| FR-07 | Persist student accounts and protect credentials. | Authentication, hashing, collision and lockout tests |
| FR-08 | Record assessment outcomes and relevant mistakes. | Assessment-to-record integration tests |
| FR-09 | Present progress derived from persisted, user-scoped data. | Metric correctness, timestamp and account-isolation tests |
| FR-10 | Restrict group content/actions to authorized members. | Non-member, cross-group and role-permission tests |
| FR-11 | Accept supported image/PDF inputs or provide honest recovery paths. | OCR fixtures, confidence and failure tests |
| FR-12 | Production runtime never calls external AI providers or requires their keys. | Transport interception and end-to-end call-path audit |

## Non-functional requirements

- NFR-01 Correctness: outputs checked against trusted expected results.
- NFR-02 Privacy: prompts, images and account data are not sent to external AI services.
- NFR-03 Security: salted password hashing, login throttling and server-side group authorization.
- NFR-04 Reliability: startup and key routes work without avoidable synchronous warm-up/resource spikes.
- NFR-05 Performance: cold-start, warm-request and solver latency measured on a defined environment.
- NFR-06 Maintainability: modules, interfaces, tests and documentation are version-controlled.
- NFR-07 Usability: errors and unsupported cases are understandable and recoverable.
- NFR-08 Portability: local and PythonAnywhere installation/database requirements are documented.

## Implementation evidence and gaps

| Area | Current evidence | Remaining action |
|---|---|---|
| API-free policy | PR #13 merged; bounded local intelligence and provider guards are in mainline. | Exhaustively audit every production route and transport with legacy keys and forbidden spies. |
| Maths engine | Local solver routing and strict quadratic fast path exist. | Build a topic-wise golden benchmark; test exactness, all roots, units, domains and unsupported cases. |
| Language | Local language detection/normalization and local answer paths exist. | Measure Roman Hindi spelling variants, incomplete prompts, paraphrases and follow-ups. |
| Accounts | SQLite accounts, salted password hashing and login throttling exist. | Test duplicate username/email/mobile behavior, recovery, sessions, CSRF and isolation. |
| Groups | SQLite group/member/post/reaction/report persistence exists. | Verify invite/join UX, pending invitations, member count/list, non-member reads, cross-group IDs and every mutation permission. |
| Progress | Phase 1 merged: authenticated active-study heartbeats, durable per-message timestamps, weekly question activity and recent question history. Full regression #737: 7,964 passed, 11 skipped, 0 failed on the Phase 1 head. | Verify assessment-to-mistake-to-progress integration, heartbeat edge cases and live deployment behavior. |
| OCR | Optional local OCR path and honest unavailable behavior exist. | Test image/PDF extraction, handwritten notation, confidence and student correction on PythonAnywhere. |
| Deployment | Configurable SQLite storage and deferred imports exist. | Measure PythonAnywhere startup/CPU/latency; verify persistent DB path, backup/restore and post-merge smoke tests. |
| Academic evidence | Charter, audit and this register are in repository documentation. | Produce architecture/database diagrams, traceability matrix, reproducible test report, manuals, screenshots, demo and final report. |

## Priority order

1. Complete API-free runtime audit and provider-transport regression coverage.
2. Establish mathematical correctness benchmarks and close solver gaps.
3. Verify language understanding, context and unsupported handling.
4. Verify assessment, mistake and progress data flows.
5. Verify group join, member count and authorization.
6. Validate OCR and deployment limitations.
7. Test security, startup performance, backups and production smoke checks.
8. Complete academic report and demonstration from verified implementation.

## Traceability rule

Every requirement must map to a source module or explicit not-implemented status, test cases and recorded evidence. A UI element, code comment, PR description or unrelated passing test alone does not prove completion.

## Risks

- Scope: unrestricted general-knowledge conversation is not a realistic promise for a deterministic API-free system; keep maths central and other knowledge bounded/tested.
- Correctness: plausible-looking steps can still be wrong; verify final values and intermediate reasoning.
- OCR: handwritten notation is difficult; show recognized text for correction when confidence is low.
- Data: SQLite needs explicit backup/restore and file-permission procedures.
- Performance: symbolic computation/image processing can exhaust limited hosting resources; apply input/time limits and measure.
- Academic integrity: report only features and results from the exact submitted commit.

## Open decisions

- Approved report template, page limits and citation style
- Guide name/designation
- Demonstration environment and access
- Exact class/board syllabus coverage to benchmark
- Required deployment/hosting annexure
