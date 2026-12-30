# Role-Specific Interview Playbook | Career Studio

**vE.3 | Coaching experience refinement | Development candidate**

[Open the live tool](https://coryjburk.github.io/intv-playbook-role_spec/) (the deployed version may differ from this development package). · [Competency Interview Toolkit](https://coryjburk.github.io/interview-competency/)

**Prepare for your next interview.** Turn a job posting into a tailored practice plan, rehearse answers, and review the evidence with optional AI coaching.

Career Studio is a free, account-free, browser-based interview preparation tool. It runs as a static website on GitHub Pages and uses a bring-your-own-AI workflow: the application creates prompts, while the user chooses whether and where to submit them to an external AI service.

## Quick start

1. Open the hosted application over HTTPS using the live-tool link above.
2. Enter the role title and full job posting. Choose a preparation mode (Quick Prep is the default). Expand **Additional context** for company, level, interview round, structured job details or background. Select **Build my prompt**.
3. Copy the prompt into an AI assistant you choose. Ask for JSON only if the response includes extra commentary.
4. Paste the AI-generated JSON into **Rehearse & Refine** and load the playbook.
5. Start recommended practice, choose one question at a time, or use the full playbook. Rate answers against the rubric and optionally request individual or batch AI coaching.
6. Review questions to ask your interviewers and preview an interview-day or advisor summary.
7. Save the job. Export regular backups before changing browsers or clearing site data.

External AI is optional for using an already-generated playbook and for self-rating. AI provider accounts, limits, privacy terms and data handling are independent of this application.

## Preparation modes

| Mode | Requested questions | Estimated practice time | Best for |
|---|---:|---|---|
| Quick Prep (default) | 5–8 | 15–30 minutes | Essentials and imminent interviews |
| Focused Prep | 12–20 | 45–90 minutes | A particular interview round or targeted preparation |
| Comprehensive | 25–50 | Multiple sessions | A broader interview loop |

The mode changes the generation prompt's question budget, competency range and minimum core-question count. The core floor is included in the total. When an interview round is provided, the prompt prioritizes it, especially in Quick and Focused Prep. External AI may not follow these targets exactly. When the current prompt's response is loaded, a count outside the selected range produces a dismissible quality notice, not a rejection or truncation. The sample and previously generated or imported playbooks remain usable regardless of count. Mode is stored as optional intake metadata in new saved jobs and backups; older records remain compatible and the intake defaults to Quick Prep if no mode was stored. It does not change scoring or question identity.

## Getting started and returning

- First-time visitors can start immediately; the walkthrough remains available on demand.
- **Try a sample** opens a five-question demonstration without external AI.
- **Resume practice** returns to the active playbook first, then an available recovery draft, then the most recently saved valid job. The button is disabled when there is nothing to resume. Existing save/discard safeguards remain in place.
- The full posting takes precedence over structured summary, responsibilities and skills fields. Use those fields in Additional context if you do not have a full posting.
- If you edit intake or change preparation mode after building a prompt, the copy and next-step controls are blocked until you rebuild or restore the original inputs. Loading is also blocked while the current prompt is outdated. External AI replies are not authenticated; use the reply to the current prompt.

## Three areas

| Area | Purpose |
|---|---|
| **Describe the job** | Enter company, role, level, interview stage, job details and optional candidate/company context. Generate a prompt for any AI assistant. |
| **Rehearse & Refine** | Load the AI's JSON playbook, review questions by interview stage, answer by typing or supported speech recognition, assess answers, and optionally apply individual or batch AI coaching; review preparation summaries. |
| **Saved jobs** | Save jobs in this browser, resume practice, search, duplicate, print, export/import backups and export a full job backup. |

## Rehearsal and interview-day preparation

- **Start recommended practice** selects up to three questions in the highest-priority competency. The heuristic combines role weight, rating gaps and competency coverage. It is not a validated prediction. A fully assessed playbook can still receive a review suggestion.
- **Full playbook** and **One question at a time** share the same answers, ratings and coaching state. Filters combine stage, competency and status; choose Refresh results after rating/editing to avoid hiding the current question unexpectedly. Navigation and filter selections are session-only.
- **Batch AI coaching:** write answers, select one to five, build and copy the prompt, paste the AI's strict JSON reply, then apply. The app checks the request ID, exact set of question IDs, rating labels, required feedback fields and the current question/answer/assessment snapshots. Invalid or changed batches apply nothing. Pending batch prompts are session-only; rebuild after reopening a job. The app cannot authenticate an external AI response. Individual coaching remains available.
- **Questions to ask:** new generation prompts request tailored interviewer questions with audience and rationale. Older playbooks show labeled general alternatives. These are suggestions, not employer-confirmed information.
- **Interview-day and advisor summaries:** preview actual current ratings, coverage, priorities and interviewer questions. Select specific personal answers and optionally their coaching notes. No answers or notes are included by default; generated questions and guidance may still contain personal details from the intake. Review the preview before sharing. Copy, download text or print/save as PDF. Changes invalidate the preview; regenerate it. The separate full job backup includes all personal answers and notes and is intended for recovery or explicitly authorized sharing.

See [User manual](USER_MANUAL.md) and [FAQ](FAQ.md) for detailed guidance.

## Assessment and score interpretation

The dashboard deliberately separates three concepts:

- **Answer quality:** the average rating of questions that have actually been assessed, normalized to 0–100. It is not a prediction of interview performance, employability or hiring success.
- **Practice coverage:** assessed questions divided by all questions in the loaded playbook.
- **Competency coverage:** competencies with at least one assessed question divided by all listed competencies.

Unassessed questions do not count as zero in answer quality. As a result, answer quality must always be read alongside coverage. Competency quality bars show assessed responses within each competency. All current answer-quality displays use the same unweighted question average; competency weights are preparation priorities, not multipliers in the score. New history snapshots include coverage and use the same scoring policy. Older history remains in records but is not plotted with the new policy.

Ratings can be self-assessed or AI-assessed. AI feedback is generated by an external service and is not an independently validated evaluation. Editing an answer after coaching marks the stored assessment as outdated until it is refreshed. Outdated AI ratings are excluded from current quality and coverage. You can still self-rate the revised answer; older AI notes remain labeled outdated. Self-ratings without a transcript are labeled verbal or undocumented and remain part of the existing self-assessment scoring policy. Editing or deleting a transcript clears its self-rating. Individual AI coaching requires a nonempty answer and one complete, unambiguous assessment. A copied prompt is tied to its answer snapshot within the session.

## Question confidence

- **Anchored:** drawn from the supplied job posting or a real interview question the user supplied.
- **Likely:** inferred from role, level and general interview patterns. It is a preparation hypothesis, not a claim about an employer's actual interview process.

Model answers are scaffolds, not scripts. Adapt them to your own experience and use the rubric, crux and common trap to strengthen your answer.

## Data, storage and privacy

- The application has no application backend, account system, analytics integration or embedded AI API.
- Saved jobs and recovery drafts are stored in the current browser's local storage when available. They are not synced, and the app does not encrypt them.
- Browser data can be removed by clearing site data, using private browsing, browser storage eviction or device loss. Export backups regularly.
- When you copy a prompt or answer into an external AI service, that provider receives the submitted content and handles it under its own terms and settings.
- Browser speech recognition may transmit audio to the browser or speech-recognition provider. Availability and processing vary by browser.
- Ordinary hosting providers may process web request data. Do not submit confidential employer information, trade secrets or sensitive personal details.
- Exported backups and advisor-sharing files can contain job descriptions, answers, ratings and coaching notes. Protect them accordingly.

## Saved versions and recovery

- Loading a changed playbook for the same role creates a new version. Save it explicitly. The previous version remains available in Saved jobs. Unambiguous matches on question text, competency ID, stage, rubric and crux can carry practice state forward; changed or ambiguous questions start without ratings. History starts fresh for the new version.
- Reopening an identical saved playbook restores that version. Importing a conflicting record creates a separate copy rather than overwriting existing work.
- Unsaved practice blocks switching to another playbook until you save or explicitly discard changes. Export the current job using **Share with advisor** or **Download backup** before discarding if storage is unavailable.
- If saving fails, the application attempts to keep a recovery draft. A failure of both writes means changes exist only in the current tab. Resume a recovery draft or discard it explicitly. If a saved version also exists, saving recovered work creates a separate version.
- Delete removes the selected current-namespace version. Legacy source records are retained for migration safety; deleting in this app does not erase older copies or exported backups. Avoid editing the same job in multiple tabs simultaneously.
- **Reuse role for another company** keeps the role title, level and interview round but clears employer-specific content. Paste the new posting and context before generating.

## Browser support

Use a current desktop or mobile browser. Clipboard and speech-recognition features generally work best on an HTTPS-hosted site in supported browsers. Dictation support varies; typed answers remain available. If clipboard access is blocked, select and copy the displayed prompt manually.

## Backups and legacy data

The application supports JSON export/import. vD.1 includes a tracked, best-effort migration from the prior `eccles_playbook_v1::` browser-storage namespace to `career_studio_playbook_v2::`. Existing legacy records are copied, not deleted. Keep a backup before upgrading. If the browser blocks storage or quota is exceeded, export from the current session before closing the tab.

Legacy backup files remain importable when they use the prior `eccles-playbook-backup` format. New exports use `career-studio-playbook-backup` version 2. Version 1 backups from either namespace can be imported. The new repository path is on the same GitHub Pages origin, so browser storage can be shared by paths using the same namespace. Do not assume a new repository path isolates local data. Use backups when moving between origins or devices.

## Troubleshooting

| Problem | Suggested action |
|---|---|
| The loader says the prompt was pasted | Paste the AI's JSON response, not the prompt sent to the AI. |
| JSON is malformed or incomplete | Ask for JSON only, then regenerate or continue the response and paste the complete object. |
| Some questions or competencies are missing | Review the validation notes and ask the AI to regenerate a complete schema-compliant playbook. |
| Coaching score is rejected | Ask the AI to return the exact rating label and all requested assessment fields. |
| Save fails or storage is unavailable | Keep the tab open and export the current playbook/backup where possible. |
| Dictation is unavailable | Type your response. Check microphone permission and use HTTPS. |
| A previous coaching result is outdated | Re-run coaching after editing the practice answer. |

## Accessibility

The interface includes keyboard-focus indicators, semantic controls, reduced-motion support, live feedback announcements and keyboard navigation for the main tabs and walkthrough. Accessibility should be validated in the browsers and assistive technologies used by your audience; this README does not claim formal WCAG conformance.

## Deployment

The project remains a static HTML application and is compatible with GitHub Pages. Place the complete `index.html` file at the root of the Pages source branch or configure Pages to publish the directory containing it. No build step, package manager or server is required. The application uses system fonts and the included local favicon. No third-party runtime scripts or font requests are needed. Upload `index.html` and `favicon.svg` together, plus the documentation and test files if maintaining the repository.

## Development and testing

The included browser regression suite is independent of the application runtime. With Python 3.11+ installed:

```sh
python -m pip install -r requirements-dev.txt
python -m playwright install chromium
python -m unittest discover -s tests -v
```

The default test mode serves the app locally and uses real Chromium browser storage. In restricted environments, `CAREER_STUDIO_SIMULATE_STORAGE=1` runs the real DOM and interactions with an injected storage shim and simulated reloads. This mode is not a substitute for native storage acceptance. The included GitHub Actions workflow runs the default mode on pushes, pull requests and manual dispatch. It preserves the previously validated Ubuntu 24.04, checkout v5 and setup-python v6 configuration. The accepted vE.1 baseline passed 28 native-browser tests in GitHub Actions. The vE.2 candidate added 14 scenarios (42 total). The December 17, 2026 [native regression workflow](https://github.com/coryjburk/intv-playbook-role_spec/actions/runs/50169665829) succeeded against commit `0ab51fd`. vE.3 adds six scenarios (48 total); full regression and hosted acceptance remain pending. See [TEST_REPORT.md](TEST_REPORT.md).

## Release

- **vE.3:** Guided AI handoff, prompt freshness guard, one-click revise and retry, suggested next improvement, stricter individual coaching parser, self-rating evidence labels and invalidation, estimated speaking time. No new storage schema, scoring scale, backend or dashboard redesign. See [vE.3 QA](VE3_RELEASE_QA.md).

- **vE.2:** Combined rehearsal and interview-day preparation: recommendations, focus mode, filters, batch coaching, interviewer questions and selective summaries. Development candidate; no formal release.

- **vE.1:** Simplified intake, preparation modes, optional walkthrough, resume practice, mobile-first entry and expanded regression coverage. Development candidate, not a formal public release.

- **vD.1:** Version preservation, legacy import repair, tracked migration, draft recovery, stale assessment exclusion, consistent scoring, schema validation, visible warnings, accessible keyboard controls and shared Career Studio branding.

- **vD:** Career Studio visual identity; assessment metric separation; storage namespace migration; safer playbook normalization and question reconciliation; stricter coaching parsing; storage failure handling; accessibility and privacy copy improvements.
- **vC:** Prior Career Studio-independent role-specific interview playbook.

Created by Cory Burk · Career Studio · © 2026 Cory Burk.
