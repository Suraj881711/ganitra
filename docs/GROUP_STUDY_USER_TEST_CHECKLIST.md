# Ganitra Group Study + Maths Keyboard — User Test Checklist

Use this checklist after running the feature branch locally or on a staging deployment. Test with two separate accounts/devices wherever a second member is required. Do not use production student data.

## 1. Start the test build

1. Open the repository and select branch `feature/group-platform-completion`.
2. Pull/clone that branch (do not use `main` for this test).
3. Create a Python virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .venv\\Scripts\\Activate.ps1
   # macOS/Linux:
   source .venv/bin/activate
   pip install -r requirements.txt
   pip install -r test/requirements.txt
   ```
4. Configure the same environment variables required by your existing Ganitra setup; use a test-only secret key and test database.
5. Start the app using the repository's existing documented Flask entry point.
6. Run the automated suite: `pytest -q`.

## 2. Account and access checks

- [ ] Sign up with a new test account.
- [ ] Sign out and sign back in.
- [ ] Open Group Study while signed in.
- [ ] Confirm a signed-out visitor cannot use protected group actions.
- [ ] Use a second test account in another browser/private window.

## 3. Group lifecycle

- [ ] Create a personal group.
- [ ] Create a Ganitra group (if enabled for the account).
- [ ] Confirm the creator is shown as a member/admin.
- [ ] Copy an invite code and join from the second account.
- [ ] Confirm a wrong/expired invite is rejected with a clear message.
- [ ] Send a group message from each account and refresh both views.
- [ ] Reply to a post and add/remove an emoji reaction.
- [ ] Pin a post as the group admin.
- [ ] Try pinning as a regular member; it must be denied.
- [ ] Create a poll, vote, and confirm invalid option indexes are rejected.
- [ ] Create a task and mark it complete as a member.
- [ ] Leave the group and confirm membership-only actions stop working.
- [ ] Confirm non-members cannot set presence, create polls/tasks, vote, or pin posts.
- [ ] Close a test group (if owner controls are available) and confirm closed-group actions are rejected.

## 4. Maths + Emoji keyboard — desktop

- [ ] Open the main AI chat and focus the message composer.
- [ ] Confirm normal laptop typing still works without opening the Maths panel.
- [ ] Open the Maths panel and switch through Basic Maths, Algebra, Calculus, Geometry, and Advanced.
- [ ] Search for a symbol and insert it at the cursor.
- [ ] Insert a formula snippet (fraction, root, integral, summation, limit, matrix, power/subscript, derivative).
- [ ] Check backspace, space, newline, recent symbols, and favourites.
- [ ] Open the separate emoji panel and insert an emoji.
- [ ] Repeat the same checks in Group Study chat.
- [ ] Send a message containing both normal text and maths symbols; verify the received message.
- [ ] Check formula rendering. LaTeX source snippets need a compatible math renderer in the receiving message view.

## 5. Resources and assignments

- [ ] Upload a PDF/image/text/CSV/DOCX/XLSX/PPTX resource as a group member.
- [ ] Confirm unsupported file extensions and files over 5 MB are rejected.
- [ ] Confirm non-members cannot upload or download group resources.
- [ ] Download an uploaded resource as a member and verify its contents.
- [ ] Create an assignment as the group admin with instructions and a due date.
- [ ] Submit an answer as a member and confirm a second submission updates the first.
- [ ] Confirm a non-member cannot submit and an expired deadline rejects a submission.
- [ ] Review and grade a submission as admin; confirm the member sees grade and feedback.
- [ ] Confirm non-admin members cannot grade and closed groups reject new submissions.

## 6. Maths + Emoji keyboard — mobile

- [ ] Open the app on a real phone or a narrow mobile browser.
- [ ] Tap the composer and confirm the normal OS ABC keyboard appears for ordinary typing.
- [ ] Type ordinary English text.
- [ ] Open Maths and confirm the symbol panel appears as a bottom sheet without replacing the normal ABC keyboard permanently.
- [ ] Switch all five Maths phases and insert symbols at the intended cursor position.
- [ ] Open the separate emoji panel and insert an emoji.
- [ ] Close the panel and continue ordinary typing.
- [ ] Repeat in Group Study chat.
- [ ] Check that the bottom sheet is not hidden behind the phone keyboard and that send controls remain reachable.

## 7. Responsive and regression checks

- [ ] Test desktop width and mobile width (at least 360 px).
- [ ] Check there is no horizontal page overflow.
- [ ] Check buttons and tabs are reachable by touch and keyboard.
- [ ] Check existing AI chat, sign-in, and other pages still load.
- [ ] Check browser console and Flask terminal for JavaScript errors, 4xx/5xx responses, or tracebacks.
- [ ] Refresh after sending a message and verify expected persistence.
- [ ] Verify the original Ganitra logo is unchanged.

## 8. Report a problem

For each failure, record:
- Device + browser and screen width.
- Account role (owner/admin/member/non-member).
- Exact page and steps to reproduce.
- Expected result vs actual result.
- Screenshot or short screen recording (hide phone numbers, passwords, invite secrets, and personal data).
- Any browser-console or server-terminal error text.

## Test boundary

This checklist is for user-led functional/browser testing. A passing pytest run does not replace two-account browser testing, mobile-device testing, accessibility review, production database/storage configuration, security review, or deployment verification. Keep the feature branch separate from `main` until the user accepts the test results.
