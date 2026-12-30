# Career Studio | FAQ and limitations

**vE.3 development candidate** · [User manual](USER_MANUAL.md) · [Open the tool](https://coryjburk.github.io/intv-playbook-role_spec/)

## Is the tool free? Do I need AI?
The application is free and account-free. An external AI assistant is needed to generate a new personalized playbook or AI coaching, but the sample, imported playbooks, self-ratings, recommendations and summaries work without an AI account. External providers may impose limits or charges.

## Are the questions guaranteed to appear in my interview?
No. Most are inferred from the supplied role and context. Anchored questions reflect supplied evidence, not a guarantee. Interviewer questions are suggestions; check their relevance.

## What do the ratings mean?
The 0–4 practice scale measures your assessed responses against the supplied rubric. Answer quality excludes unassessed and outdated AI ratings. Editing an answer clears its self-rating. A self-rating without a transcript is labeled verbal or undocumented. Estimated speaking duration is advisory and does not affect scores. Coverage reports how many questions have current ratings. Neither predicts hiring outcomes or validates capability.

## Why did my filter results not change immediately?
The selection is stable while you practice. Click Refresh results after rating or editing. This prevents the current question from unexpectedly disappearing. Clear filters restores the full selection.

## Why was an individual assessment rejected?
The answer must be nonempty, and the response must include exactly one usable SCORE, WHY, STRENGTH, FIX and CRUX line. CRUX must say Hit or Missed with an explanation. If you copied a prompt and then changed the answer, request fresh feedback.

## Why was a batch assessment rejected?
Check that the response is strict JSON, contains the exact request ID and one complete assessment per selected question, and uses an exact rating label. If an answer or assessment changed, build a fresh batch. Pending batches are not saved across playbook switches or reloads. No partial batch is applied.

## Can I share only selected answers with an advisor?
Yes. Preview an advisor summary and opt in to specific answers and optionally coaching notes. Default summaries omit answers and notes, but generated content may still contain personal context. Review before sharing. Full job backups contain all answers and notes.

## Where is my data stored?
Local browser storage when available. It is not encrypted by the application or synced. Clearing site data or changing devices can remove access. Back up before upgrades. Different pages on the same origin can share the same storage namespace. External AI receives whatever you paste; speech recognition may send audio to the browser provider.

## What if storage, microphone or clipboard fails?
Keep the tab open and export or copy a backup if storage fails. Type answers if dictation is unavailable. Select and copy displayed prompts manually if clipboard access is blocked. Use HTTPS and check browser permissions.

## Is this a validated hiring assessment or accessible certification?
No. This is a practice tool, not a validated hiring instrument. Chromium regression tests cover selected keyboard and mobile behaviors; cross-browser, screen-reader, live microphone and formal WCAG validation remain pending. See [TEST_REPORT.md](TEST_REPORT.md).
