# Ganitra AI — Repository Audit (31 December 2026)

**Repository:** Suraj881711/ganitra  
**Production target:** PythonAnywhere  
**Audit type:** GitHub source, PR and Actions metadata inspection. This is not a live deployment audit.

## 1. Verified baseline

- Current main at this audit: `2d43a16ead45820e35e26c3388bbf927cd1b36e2`.
- Phase 1 PR #18 (persistent study-time and per-question timestamps) merged at that SHA.
- Full regression #737 on the Phase 1 head passed: **7,964 passed, 11 skipped, 0 failed**. Focused quality #779 passed.
- The owner separately reported a prior PythonAnywhere smoke check on the preceding main commit: homepage HTTP 200 and two quadratic API requests returned roots 2 and 3. This audit does not claim a live check of the current merge.
- PR #13 (bounded API-free local intelligence) was merged earlier at `d79f10a88f9ccbcbc392a1fa9a68daa8c4645084`.
- PR #14 was closed as superseded: its head diverged from current main (48 ahead, 156 behind), was not mergeable, and had no Actions runs. Its principal local-intelligence/provider-guard objectives are represented in the already merged PR #13/mainline; no stale PR #14 tree was merged.
- PR #15 is the academic baseline documentation proposal. This refreshed branch updates the audit and gap register against current main.

## 2. API-free runtime status

The application policy is hard-off for external AI providers. Mainline includes bounded local intelligence and provider transport guards. Provider adapter modules may remain in the repository for compatibility and isolated tests; their presence is not evidence of production provider traffic.

**Verified evidence:** PR #13 is merged; its local-intelligence tests are present in mainline. PR #18's full regression passed on its branch head. This does not by itself prove every possible runtime route has been exhaustively audited or every external network path is impossible.

**Remaining audit work:** inspect private chat, group, stream, OCR/image and fallback call paths; search all HTTP clients/direct provider URLs; test with legacy keys configured and transport functions replaced by forbidden spies; verify no test-only opt-in can reach production configuration.

## 3. Module observations and remaining gaps

- **Maths:** Flask solver routing and local mathematical computation exist. A complete topic-wise golden benchmark, all-root/domain/unit coverage and independent-verification report remain necessary.
- **Language:** English, Hindi, Hinglish and Roman Hindi handling exists. Measure spelling variations, incomplete prompts, paraphrases, mixed-language input and multi-turn context against a fixed benchmark.
- **Accounts:** SQLite account storage and password hashing/lockout mechanisms exist. Continue checking duplicate registration, session protection, recovery, CSRF and cross-account isolation.
- **Groups:** persistent group/member/post/reaction/report storage exists. Verify invite/join UX, accurate member counts, non-member reads, cross-group IDs, role permissions, pagination and socket/event authorization.
- **Progress:** Phase 1 now persists active study seconds from authenticated visible/recently-active heartbeats, stamps saved messages, and displays per-question history. Assessment-to-mistake-to-progress integration and broader metric correctness remain to be audited.
- **OCR:** local OCR is available only where the required engine/dependencies are installed. Test image/PDF parsing, handwritten notation, confidence display, correction flow and honest unavailable behavior on the actual deployment environment.
- **Hosting:** PythonAnywhere is the production target. Startup CPU, cold/warm latency, persistent database path, backup/restore and post-merge live smoke tests remain separate operational gates.

## 4. Next engineering actions

1. Finish API-free route/transport audit and prove no external provider calls at runtime.
2. Build and run a topic-wise maths golden test set; verify final values, steps, units, domains and roots.
3. Benchmark Hindi/Hinglish/Roman Hindi understanding and context retention.
4. Verify assessment, mistakes and persisted progress end-to-end.
5. Complete group membership, count, authorization and event-delivery tests.
6. Validate OCR behavior on supported deployment dependencies.
7. Measure PythonAnywhere startup/performance and test backup/restore.
8. Complete academic diagrams, traceability, reproducible test report, manual, screenshots, demo and viva material.

## 5. Limitations

This document records source/metadata evidence, not a claim that every requirement is complete. CI results apply to the exact commit/run stated above. PythonAnywhere deployment and live verification of the Phase 1 merge have not been performed by this audit. Unknown or unsupported questions, full syllabus coverage, perfect OCR and unrestricted general conversation are not claimed.
