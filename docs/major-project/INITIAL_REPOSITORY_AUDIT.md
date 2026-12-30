# Ganitra AI — Initial Repository Audit

**Audit date:** 30 December 2026  
**Repository:** Suraj881711/ganitra  
**Production target:** PythonAnywhere (deployment not changed by this audit)  
**Audit type:** Source and GitHub metadata inspection; not a complete local test run

## 1. Repository baseline

- Default branch inspected: main
- Main commit inspected: c794ea9190f6dd3fe8d7d2ba7277f91a812012d4
- Main contains the Flask application, SQLite account/group/chat modules, solver package, local language handling, progress aggregation, OCR handling and provider adapter modules.
- A documentation-only branch was created for this academic baseline. Its draft PR is #15; it has not been merged.
- No production deployment was performed.

## 2. Active development work that must be reconciled

The repository currently has multiple open draft PRs touching overlapping API-free/local-intelligence work. They must not all be merged independently without a careful conflict and regression review.

| PR | Purpose | Initial state observed |
|---|---|---|
| #13 | Local intelligence, API-free mainline, UI/group adjustments | Open draft; branch comparison against main was diverged (122 commits ahead, 8 behind at audit time) |
| #14 | Local intelligence, quadratic fast paths and API-free regressions | Open draft; branch comparison against main was diverged (48 commits ahead, 5 behind after this audit's guard fix) |
| #9 | API-free provider contract | Open draft |
| #8 | Unified maths tutor, contextual group chat and navigation | Open draft |
| #15 | Academic project charter and requirements baseline | Open draft; documentation only |

PR #13 and #14 overlap but have materially different change sets. PR #14 is the narrower current candidate for the local-intelligence work; this is not a merge recommendation. Its full regression workflow must be observed and its branch reconciled with main before any merge decision.

## 3. API-free runtime audit

### Main-branch evidence
- ai_provider_policy.py sets EXTERNAL_AI_ENABLED = False as a code-controlled constant.
- Gemini, Groq and OpenRouter adapter modules contain JSON and SSE transport functions.
- Gemini Vision has a provider transport path and checks the provider policy.
- fallback.py and groups.py still contain legacy verified-provider orchestration seams.
- The main branch has a focused API-free test module, but that alone does not prove every route and transport path is unreachable.

### Guard defect found and corrected on the PR #14 branch
The adapter guards originally combined the policy check with an identity check against the default transport function. Replacing the transport seam could therefore bypass the disabled-policy return. The PR #14 branch has now been changed so Gemini, Groq and OpenRouter JSON/SSE adapters, and Gemini Vision, return on EXTERNAL_AI_ENABLED=False before invoking a replaced transport seam.

The existing regression in test/test_local_intelligence_mainline.py patches the transport seams, sets legacy provider keys, and asserts that no transport is called. This is the right shape of regression for the guard defect. However, the fix is **not marked verified**: the GitHub connector returned no workflow runs or combined status checks for the latest commit queried (6a10da9dfcdc948cf2def5ec711d4f049cefc4fb). CI must be observed before calling it complete.

### Remaining API-free work
- Audit every route that can reach fallback.py, ai_stream.py, gemini_vision.py and group name-call handling.
- Confirm that local intelligence runs before any legacy provider orchestration for supported bounded questions.
- Verify unsupported questions decline honestly and never attempt external calls.
- Keep provider-contract tests explicitly isolated to mocked test mode; never allow test fixtures to leak into application runtime.
- Search for alternate HTTP clients, environment overrides, direct URL calls and non-AI external services separately.

## 4. Module observations

### Mathematics
The repository contains a Flask-to-solver routing path, SymPy-based solvers and a strict quadratic fast path. A broad set of solver modules is not equivalent to a measured accuracy claim. The project needs a topic-wise golden benchmark, with exact expected outputs and tests for roots, domains, units, precision and ambiguous wording.

### Language and question understanding
The app/API import local language detection and human-text normalization modules. This is a useful foundation, but coverage must be measured across Devanagari Hindi, Roman Hindi, Hinglish spelling variation, mixed-language input, incomplete questions and contextual follow-ups.

### Accounts and security
accounts.py uses SQLite and PBKDF2-HMAC-SHA256 with per-user salts; the source also documents unique normalized account names and persistent failed-login throttling. A security test matrix is still needed for recovery, session fixation, CSRF, authorization and multi-account data isolation.

### Groups
groups.py stores group, member, post, reaction and report data in SQLite. Its module documentation still describes Gemini/Groq/OpenRouter legs as part of the normal solve route, while the current product policy is hard-off. This stale documentation must be corrected as part of the API-free cleanup. Group tests must cover pending phone invitations, invite/join user flow, member counts, membership checks and every read/write permission.

### Progress and learning
progress.py documents that its current summary derives mainly from saved chats; it explicitly identifies missing durable test-score history and study-minute data sources. Do not describe the dashboard as a complete learning analytics system until assessments and mistakes are persisted and reconciled into user-scoped progress.

### OCR
ocr.py documents optional local Tesseract support and a recoverable unavailable path when the engine is absent. gemini_vision.py exists but is blocked by the API-free policy. Therefore, do not claim server-side vision powered by an AI provider. Validate browser OCR and local OCR availability on the actual host, and show editable recognized text before solving when confidence is low.

### Hosting and operations
The repository documents configurable SQLite storage and some lazy imports. PythonAnywhere startup, CPU, request latency, database persistence, backup/restore and live endpoint health still need measured operational evidence. No deployment was attempted during this audit.

## 5. Immediate engineering actions

1. Observe CI for the API-free guard hardening commit; do not infer success from code inspection.
2. Resolve duplicate/overlapping PRs and select one authoritative development branch.
3. Fix any current full-suite failures without removing or weakening tests.
4. Add topic-wise solver correctness and verification benchmarks.
5. Complete language/context tests.
6. Complete assessment-to-mistake-to-progress integration.
7. Complete group join/member count/authorization regressions.
8. Verify OCR and PythonAnywhere operational constraints.
9. Produce reproducible test evidence and then finalize academic diagrams, report and demo.

## 6. Audit limitations

This audit used GitHub source-file and repository metadata inspection. No full repository checkout or pytest execution was available in this session. Workflow/status queries for the latest guard-fix commit returned empty results. Accordingly, this document records source observations and pending verification, not a passing test claim.
