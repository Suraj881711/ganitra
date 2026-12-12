# Ganitra Phase 7 — Launch Readiness Checklist

Status: **Not approved for launch**. This document is a gate checklist, not a deployment instruction.
Scope: validate the feature branch only. No merge, release, production migration, or deployment is authorized by this checklist.

## 1. Release identity and change control
- [ ] Record the exact release commit SHA and reviewed diff.
- [ ] Confirm the target branch and environment; require explicit owner approval for merge/deploy.
- [ ] Freeze unrelated changes during final regression and record every exception.
- [ ] Verify dependency lockfiles and generate an SBOM; review known vulnerabilities.

## 2. Data backup and restore
- [ ] Identify every persistent store: accounts, chats, progress, notes, test attempts, uploads, and analytics.
- [ ] Take encrypted, access-restricted backups before any schema migration or release.
- [ ] Record backup timestamp, retention, encryption-key owner, and restore instructions.
- [ ] Perform a restore rehearsal in an isolated non-production environment.
- [ ] Verify restored account ownership, chat isolation, notes, progress, and assessment integrity.
- [ ] Never put secrets, student answers, or personal data in CI logs or backup manifests.

## 3. Database and migration safety
- [ ] Review migrations for additive/backward-compatible rollout and bounded locks.
- [ ] Verify transaction boundaries, SQLite busy-timeout/concurrency behaviour, and rollback safety.
- [ ] Confirm migration idempotency and backup-before-migration enforcement.
- [ ] Test recovery after interrupted writes and process restart.

## 4. Security and privacy
- [ ] Verify authentication and authorization on every student/admin endpoint.
- [ ] Test cross-account and cross-chat access for chats, notes, progress, tests, and uploads.
- [ ] Verify CSRF protection for browser state-changing requests.
- [ ] Verify secure session cookies, session rotation, password reset, and login throttles.
- [ ] Confirm admin allowlist is configured out-of-band and empty-by-default.
- [ ] Confirm PII-bearing responses use private/no-store cache headers.
- [ ] Review CSP, upload validation, path traversal, SSRF, XSS, SQL injection, and secret handling.
- [ ] Run dependency and static security scans; resolve all critical/high findings or document approved exceptions.

## 5. Performance and reliability
- [ ] Run representative load tests at expected peak concurrency and a documented safety margin.
- [ ] Record p50/p95/p99 latency, throughput, error rate, CPU, memory, DB lock waits, and queue depth.
- [ ] Test slow/failed AI providers, timeouts, retries, circuit breaking, and deterministic fallback.
- [ ] Verify cache policy never leaks user-specific content between accounts.
- [ ] Test large chat histories, uploads, and concurrent assessment writes.
- [ ] Define latency and availability SLOs before launch.

## 6. Monitoring and operations
- [ ] Configure structured logs with request IDs and redaction of passwords, tokens, student content, and PII.
- [ ] Configure error tracking and alerts for 5xx rate, latency, auth anomalies, DB errors, and AI-provider failures.
- [ ] Add health/readiness checks and verify they do not expose secrets or internal diagnostics.
- [ ] Confirm dashboards, alert routing, on-call owner, and incident runbook.
- [ ] Verify backup success/failure alerts and storage-capacity alerts.

## 7. Rollback plan
- [ ] Name the rollback owner and approval authority.
- [ ] Define the previous known-good release SHA and exact rollback procedure.
- [ ] Confirm app rollback compatibility with the current database schema.
- [ ] Prefer forward-compatible migrations; document any irreversible migration and recovery plan.
- [ ] Rehearse rollback in staging and verify login, chat, notes, tests, and progress afterwards.
- [ ] Define rollback triggers (critical security issue, data leakage, sustained 5xx, SLO breach, data corruption).

## 8. Functional and AI quality gates
- [ ] Focused maths/language/verification tests pass.
- [ ] Full repository suite passes; failures/errors are triaged with baseline and final counts.
- [ ] 1,000+ benchmark cases are independently gold-checked and live benchmark accuracy meets an agreed threshold.
- [ ] Cross-account, cross-chat, CSRF, authorization, and admin isolation tests pass.
- [ ] Browser/mobile/desktop smoke tests pass for signup, login, chat, history, notes, tests, revision, progress, and logout.
- [ ] AI output verification, unsafe/unverified answer handling, and provider outage behaviour pass.
- [ ] No unresolved P0/P1 defects.

## 9. Final approval record
- Release commit SHA:
- CI workflow run URL and final conclusion:
- Focused test count:
- Full-suite passed/failed/error/skipped counts:
- Benchmark case count and live accuracy:
- Security scan result:
- Load-test profile and p95:
- Backup/restore rehearsal evidence:
- Rollback rehearsal evidence:
- Monitoring/alert verification:
- Product owner approval:
- Security/operations approval:

**Launch remains blocked** until every mandatory gate above has evidence and the owner explicitly authorizes merge/deployment.
