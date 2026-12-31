# Ganitra AI — Major Project Charter

**Programme:** B.Tech, Computer Science & Engineering  
**Academic session:** 2026–27  
**Institution:** Chartered Institute of Technology, Abu Road  
**Project type:** Individual Major Project  
**Title:** GANITRA AI: An API-Free Intelligent Mathematics Tutoring and Personalized Learning System  
**Project guide:** To be confirmed

## Vision

Ganitra is intended to be a mathematics-first learning application that accepts questions in English, Hindi, Hinglish and Roman Hindi; solves supported problems locally; explains methods step by step; verifies results where possible; and supports practice, mistake learning and progress tracking. Production runtime must not depend on external generative-AI providers or API keys. This charter describes intended scope, not a claim that every capability is already implemented or verified.

## Problem statement

Students may receive final answers without understanding the method, struggle to express questions in their preferred language, and repeat mistakes without targeted feedback. Conventional calculators solve narrow expressions but do not provide a complete learning workflow. Hosted AI tutors can add recurring cost, network dependency and student-data disclosure risks. This project investigates an API-free, mathematics-first tutor combining local mathematical computation, question understanding, teaching-oriented explanations, verification, practice and student learning records.

## Objectives

1. Accept maths questions in English, Hindi, Hinglish and Roman Hindi.
2. Identify supported mathematical intent and route it to a suitable local solver.
3. Explain supported answers step by step.
4. Verify answers independently where an appropriate method exists.
5. Clarify ambiguous questions and decline unsupported questions honestly.
6. Support practice, assessment, mistake recording and progress summaries.
7. Provide account-based learning and access-controlled group study.
8. Support image/PDF input where local OCR is available and reliable.
9. Keep external AI provider traffic disabled in production runtime.
10. Evaluate correctness, language handling, privacy, performance and usability with repeatable tests.

## Scope

**In scope:** student accounts/profile; maths input and solver routing; local computation/explanations; language normalization; answer verification; chat history/follow-ups; practice/quizzes; mistake records/progress; study groups; image/PDF OCR flow; security, performance and deployment checks; automated tests and academic documentation.

**Out of scope for the API-free release:** runtime calls to ChatGPT/OpenAI/Gemini/Groq/OpenRouter or other hosted AI providers; claims of human-level general conversation; claims of perfect handwritten OCR; claims of complete syllabus coverage without benchmark evidence; production deployment without separate approval.

## Technology baseline

The current source baseline uses Python/Flask, SQLite and local mathematical computation including SymPy-backed modules. Confirm final dependencies and versions against the exact submitted commit and dependency manifest.

## Quality principles

- Mathematical correctness takes priority over fluent wording.
- Do not fabricate answers when reliable local coverage is absent.
- Agreement between unverified methods is not independent verification.
- Student data must be scoped to the authenticated account and authorized group.
- Do not delete, weaken or xfail tests to obtain a green build.
- A feature is complete only when implementation, regression tests and evidence agree.
- Deployment is a separate gate after CI and smoke tests pass.

## Deliverables

1. Versioned source repository and tested release branch
2. Software Requirements Specification
3. Architecture, module and database design
4. Algorithm descriptions and verification strategy
5. Test plan, test cases and actual result evidence
6. Security and performance assessment
7. Installation and user manuals
8. Screenshots and reproducible demonstration
9. Final report, presentation and viva preparation
10. Limitations and future-work statement

## Completion gates

| Gate | Required evidence |
|---|---|
| Baseline audit | Current branch/PR/CI state and module inventory |
| Core correctness | Topic-wise benchmark and regression tests |
| API-free guarantee | Runtime call-path audit and provider-transport interception tests |
| Learning workflow | Assessment-to-mistake-to-progress integration tests |
| Platform integrity | Account isolation and group authorization tests |
| Reliability | Startup, endpoint, database and resource-use tests |
| Academic package | SRS, design, implementation, test evidence, report and demo |

## Constraints and open decisions

- College report template and formatting rules are not yet available; use a conventional B.Tech structure until supplied.
- Project guide details are pending.
- OCR depends on actual deployment environment and installed local OCR engine.
- Progress metrics must reflect persisted data; session-only or inferred metrics must not be presented as durable history.
- Exact class/board/topic coverage must be established by inspection and measured benchmarks.

## Change control

Development occurs on feature/documentation branches. Main and the live PythonAnywhere deployment are changed only after review and explicit approval. A merge does not imply deployment.
