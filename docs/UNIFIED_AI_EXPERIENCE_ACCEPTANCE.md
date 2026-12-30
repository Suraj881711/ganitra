# Ganitra Unified AI Experience — Engineering Acceptance Contract

Status: implementation contract; not a claim that the features below are already shipped.

## Product promise

Ganitra is a general-purpose conversational AI assistant with a deliberately stronger Maths and learning experience. It must not pretend every question is answerable from its local solver. It should use configured, permissioned AI providers for broad questions, verify deterministic maths independently, disclose uncertainty, and ask a focused clarification only when missing information changes the answer.

## 1. One conversation, multiple capabilities

Every user message must be classified into a task route without forcing users to choose a mode:
- mathematical solving / mathematical explanation / proof / checking a student's working;
- general knowledge and explanations;
- personal-life questions and advice;
- coding and technical troubleshooting;
- writing, summarising, translation and brainstorming;
- science and other school subjects;
- image, handwriting and document understanding;
- follow-up, correction, or reference to prior conversation.

The classifier is a routing aid, not an answer generator. Preserve the original message and extracted constraints. Use confidence thresholds; on uncertain routing, prefer a general assistant path rather than incorrectly rejecting a non-maths question as out of scope. Do not infer private facts about the user. For personal questions, be empathetic, distinguish facts from suggestions, and apply safety boundaries for medical, legal, financial and crisis situations.

## 2. Maths must remain the strongest capability

- Route maths to deterministic domain solvers first where they genuinely support the problem.
- For unsupported or free-form maths, use configured AI reasoning providers as candidates, never as unquestioned truth.
- Parse the requested task, variables, units, constraints, domain, and expected answer form.
- Verify expressions and numeric results independently (SymPy / exact arithmetic / alternate derivation where applicable).
- Check intermediate steps for equivalence and valid transformations; detect extraneous roots and domain violations.
- If independent checks disagree, do not label the result verified. Retry with a different method/provider or explain the uncertainty.
- Preserve exact fractions and units; never silently alter the question's numbers.
- For student work, identify the first incorrect step and explain the misconception constructively.

## 3. Conversation and memory within a chat

- Resolve references such as “iska”, “uska”, “same question”, “why?”, “continue”, “make it shorter”, and “do the second one” against the correct chat's recent turns.
- Keep chat context isolated by chat ID and user ID. Never leak another chat's context.
- Retain bounded, relevant conversation history; summarise older turns when needed instead of sending unbounded transcripts.
- Distinguish a follow-up to Ganitra from a message addressed to another group member.
- If multiple candidate messages/questions are plausible, ask which one the user means rather than guessing.
- Make corrections explicit and update the active answer context when the user corrects a premise.

## 4. Group Chat: context-aware AI participant

Ganitra should behave like a thoughtful participant, not a noisy bot:
- Read recent group messages in chronological order with author, post type, reply target, and timestamps.
- Trigger on explicit @Ganitra/name mentions, replies to Ganitra, clear questions, and maths questions that the group feature promises to answer.
- Do not interrupt greetings, jokes, member-to-member conversation, reactions, or unrelated statements.
- Determine the target: current message, quoted/replied-to message, a previous unresolved question, or Ganitra's last answer.
- Use a confidence-scored decision: answer, remain silent, or ask a short clarification. Do not post multiple answers for one message.
- For a maths question, provide a concise group answer and a clear route to the detailed verified solution.
- For general/personal/coding questions explicitly directed to Ganitra, use the same general assistant capability as private chat.
- Corrections to peer answers must quote the exact claim/step and explain respectfully; do not call an answer wrong without a check.
- Persist an idempotency key / source post ID so polling, refreshes, retries, or concurrent requests cannot create duplicate bot replies.
- Enforce group membership and open-group authorization before reading posts, invoking AI, writing replies, or serving attachments.

## 5. Group Chat user experience

- Clear visual distinction between member messages, replies, system events, and Ganitra answers.
- Proper reply previews and tap-to-jump to the referenced message.
- Message timestamps, sender identity, readable spacing, responsive composer, and reliable scroll-to-latest without stealing scroll when the user is reading older messages.
- Useful reactions, edit/delete/report affordances with permission checks, attachment previews, and accessible keyboard/mobile behaviour.
- Ganitra status should be subtle (thinking / answered / needs clarification), not a permanent fake “online” indicator.
- Add lightweight typing/working feedback and graceful retry states; never make the feed feel like a static form.
- Do not add noisy animations or unsolicited bot interjections.

## 6. Navigation / menu

- One consistent information architecture across desktop and mobile.
- Learning: New Chat, Recents, Study Groups, Practice, Saved Questions, Progress.
- Workspace: My Tabs / open chats with count and New Tab.
- Account: Profile, Settings, Help, About, Logout.
- Recents and tabs must have distinct, understandable behaviour; no dead links or duplicate destinations pretending to be separate features.
- Search recents; show useful title and preview; preserve active-chat state.
- Drawer must open/close by button, outside click, Escape, and mobile navigation; focus must remain accessible.
- Every menu destination must resolve to a real route and preserve authentication/authorization.
- Use one canonical menu implementation and remove conflicting appended CSS overrides after visual regression review.

## 7. Quality gates

Required automated coverage:
- intent-routing unit tests including Hinglish, Hindi, short prompts, mixed domains, adversarial/ambiguous prompts, and false-positive maths detection;
- multi-turn reference-resolution tests with multiple chats and cross-chat isolation;
- group trigger/no-trigger matrix, reply-target resolution, idempotency, duplicate delivery and concurrent-post tests;
- authorization tests for every group read/write/attachment path;
- maths golden tests with exact answers, domain constraints, units, invalid transformations, and independent-verification disagreement;
- provider timeout, malformed response, unavailable key, rate-limit, retry and safe-fallback tests;
- menu route smoke tests, responsive layout checks, keyboard navigation and dead-link checks;
- full existing regression suite and CI green before merge.

## 8. Release rules

- Never merge directly to main as part of feature development.
- Never claim provider-backed general AI works unless the provider configuration and live request path are tested.
- Never claim group intelligence is complete based only on helper unit tests; verify end-to-end group conversations.
- Keep existing user data and working routes intact; database changes need migrations and rollback coverage.
- No production deployment until CI, security, persistence, mobile/desktop UX, and live smoke tests pass.
- Track each capability as not started / in progress / verified; do not use “100% complete” without evidence.

## Suggested implementation sequence

1. Map and unify the existing AI provider/fallback path; establish general-question acceptance tests.
2. Build intent and conversation-context routing; integrate it into private chat and attachment flows.
3. Upgrade maths verification as a hard quality gate, not a cosmetic confidence label.
4. Implement group target-resolution, trigger policy, idempotency and end-to-end tests.
5. Redesign group feed/composer and consolidate the menu against the above route contract.
6. Run full CI, security and live smoke checks; resolve every regression before release.
