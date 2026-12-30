# Career Studio | Role-Specific Interview Playbook vE.3 candidate

## Scope and release gate

Baseline: `0ab51fd56d1a64572ed9ec0cc5463dd97531dc23` (vE.2). The native GitHub Actions regression workflow succeeded on December 17, 2026. The new candidate preserves the storage namespace, backup format, rating scale, recommendation logic, batch coaching, and dashboard. The dashboard redesign is deferred. Duration is a word-count estimate at 140 WPM, not a measured recording or scoring criterion. Retry revises the current answer in place; it does not create a permanent attempt archive. Save/export a backup first if a separate snapshot is needed. Self-ratings without a transcript are allowed but labeled verbal or undocumented. New individual assessments require a nonempty answer; copied prompt snapshots are checked within the current session. A pasted assessment without a copied prompt is still supported; its origin and answer association cannot be authenticated.

## Verification status

- vE.2 source anchors and pinned Git blob hashes checked against GitHub. The local builder verifies the original file hashes before applying the patch. No live repository writes were performed.
- vE.3: 21 targeted Node assertions and 11 isolated Chromium helper-fixture assertions passed. Builder tests verified hash mismatch rejection and an eight-file ZIP with synthetic source fixtures, including nested test path and ZIP integrity. JavaScript syntax checks passed for the builder and new helper logic. These checks are not full application regression. Run the 48-scenario browser suite (42 baseline scenarios plus six new scenarios) on GitHub Actions before accepting the candidate. The new scenarios have not been executed against the complete patched application in the review environment.
- Hosted browser navigation and live microphone, clipboard, native persistence, external AI output and assistive technology testing remain pending. No WCAG compliance claim.

## Weekend acceptance checklist

Use a sample or fictional job posting and nonconfidential answers. Export your existing jobs and retain the prior commit before deployment. Test a review branch where practical. Record browser, device, result, and steps to reproduce failures.

| ID | Scenario | Expected result | Result |
|---|---|---|---|
| 01 | Deploy candidate; refresh | vE.3 candidate header; all three tabs work | Pending |
| 02 | Run GitHub Actions Browser regression | All 48 scenarios pass; Pages deploys intended commit | Pending |
| 03 | Try sample, resume saved job | Existing answers and ratings remain intact | Pending |
| 04 | Quick/Focused/Comprehensive generation | Correct question budget and core floor in prompt | Pending |
| 05 | Copy and open AI shortcuts | Clipboard works; separate provider tab; no automatic data transfer | Pending |
| 06 | Change role, posting or prep mode after generation | Visible warning; Copy/Next disabled; loading stale prompt blocked | Pending |
| 07 | Restore inputs or rebuild | Warning clears and copy/next work | Pending |
| 08 | Paste actual AI reply; malformed/truncated reply | Valid playbook loads; actionable error on malformed response | Pending |
| 09 | Self-rate without transcript | Clearly labeled no transcript; coverage follows existing policy | Pending |
| 10 | Enter answer after verbal rating, or edit self-rated answer | Previous self-rating removed; dashboard and coverage update | Pending |
| 11 | Valid individual AI feedback | Rating applied; current FIX displayed | Pending |
| 12 | Duplicate SCORE, empty FIX, invalid CRUX, blank answer | No rating applied; existing state preserved | Pending |
| 13 | Copy coaching prompt, then change answer | Old response rejected; fresh prompt accepted | Pending |
| 14 | Revise & retry | Same question and text retained; focus on answer; rating invalidated on edit | Pending |
| 15 | Estimate duration with 140 words | About 1m 00s; estimate label; no score effect | Pending |
| 16 | Case/technical vs behavioral question | Flexible guidance; no universal hard time limit | Pending |
| 17 | Batch AI coaching and changed snapshot | Valid batch applies atomically; stale/invalid batch applies nothing | Pending |
| 18 | Save, reload, import/export, recovery | Existing data preserved; failures clearly reported | Pending |
| 19 | Interview-day/advisor summary and print | Privacy defaults and freshness preserved; correct summary output | Pending |
| 20 | Keyboard-only tabs, details, buttons, retry, warnings | Logical focus order, visible focus, no trap | Pending |
| 21 | Screen reader, contrast, 200% zoom, 320/375px mobile | Labels/status announcements, readable text, no horizontal page overflow | Pending |
| 22 | Chrome, Edge, Safari, Firefox | Typed fallback; microphone permission and interruption behavior tested | Pending |

Do not promote broadly until critical defects are resolved. Roll back to the baseline commit if needed; keep exported backups separately.
