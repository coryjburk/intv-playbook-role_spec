# vE.1 Test report

## Status and baseline

Development candidate. No GitHub repository changes, deployment or formal release performed. Baseline HTML Git blob: `e81d5765ed39f02bf1c8cada24e6cfdcb2f29aee`, verified against `coryjburk/intv-playbook-role_spec` main. vD.1 previously passed 19 native Chromium tests in GitHub Actions; that result does not certify vE.1.

## Results on final candidate

- JavaScript syntax: PASS (`node --check` on inline script).
- Chromium DOM and interaction regression: 28/28 scenarios passed across two executions of the final candidate. The full run was interrupted by the environment after tests 1–21 passed; tests 22–28 were rerun as a separate batch and all passed (10.520 seconds). No outstanding failures in these tested scenarios.
- Native HTTP/browser storage: BLOCKED by local execution policy (`ERR_BLOCKED_BY_ADMINISTRATOR`). All passing local scenarios used real Chromium DOM interactions with a simulated storage shim and simulated reloads. The native download check uses a fallback in simulated mode.
- Desktop (1440 × 1000) and mobile (375 × 812): rendered and inspected; no horizontal overflow at either width. Role title, full posting and sample/resume controls appear within the first mobile viewport. Build prompt remains below the fold on the tested mobile viewport.
- GitHub Actions: retains the validated Ubuntu 24.04, checkout v5 and setup-python v6 configuration. Not run for vE.1 on GitHub.

## Coverage

| # | Scenario | Result |
|---|---|---|
| 1 | Sample save and reopen | PASS |
| 2 | Regeneration preserves original and unchanged question state | PASS |
| 3 | Legacy import, conflict and backup round trip | PASS |
| 4 | Migration runs once; deleted migrated job stays deleted | PASS |
| 5 | Newer recovery draft survives reload | PASS |
| 6 | Simulated record-write failure and retry | PASS |
| 7 | Stale coaching excluded and persisted | PASS |
| 8 | Malformed input and visible warnings | PASS |
| 9 | Dashboard, saved records and history agree | PASS |
| 10 | Accessible tabs, modal keyboard containment and focus return | PASS |
| 11 | Mobile width and sample dashboard | PASS |
| 12 | Unsaved switching blocked, export and discard | PASS |
| 13 | Prompt generation and coaching validation | PASS |
| 14 | Duplicate and unsafe question IDs | PASS |
| 15 | Career Studio branding and no external runtime | PASS |
| 16 | Simulated index-write failure preserves previous record | PASS |
| 17 | External record change preserved separately | PASS |
| 18 | Invalid backup skipped | PASS |
| 19 | Backup text export/import round trip (simulated fallback) | PASS |
| 20 | First visit, collapsed advanced fields, optional walkthrough | PASS |
| 21 | All three mode prompts and core-floor budgets | PASS |
| 22 | Structured intake, validation focus and clear form | PASS |
| 23 | Mode persisted and out-of-range AI count warning | PASS |
| 24 | Resume active and saved practice | PASS |
| 25 | Resume recovery draft | PASS |
| 26 | Mobile first-viewport fields | PASS |
| 27 | Existing backup without mode remains usable | PASS |
| 28 | Invalid coaching through UI rejected without exception | PASS |

The original 19 scenarios were retained; only initial setup (walkthrough no longer auto-opens) and version assertion changed. During development, a misplaced focus change was caught by the new structured-intake test, corrected, and an invalid-coaching UI test added.

## Decisions and limitations

- Quick Prep is the default. Mode targets are prompt instructions, not a guarantee of AI output. The application does not truncate valid playbooks to meet the requested range. Mode is optional metadata, not a scoring input.
- Resume prioritizes current active practice, then recovery draft, then latest saved valid job. No new cloud storage or account system.
- Native storage, native download, real external AI generation/coaching, live microphone, clipboard permission, screen-reader, print and cross-browser behavior need acceptance testing for this candidate. No formal WCAG conformance or user-outcome claim.
- Existing vD.1 limitations remain: local storage is not atomic or encrypted; avoid parallel editing and export backups; recovery uses a single draft slot; migration is best effort; AI feedback provenance is not authenticated. Legacy history is retained but not mixed with the newer scoring policy.
- vE.2 practice recommendations, filters, focused rehearsal and batch coaching are intentionally deferred.

## Reproduce

`python -m unittest discover -s tests -v` (native default). For restricted environments: `CAREER_STUDIO_SIMULATE_STORAGE=1 python -m unittest discover -s tests -v`.

Before accepting vE.1, run the expanded suite on GitHub Actions (expect 28 tests, OK), verify the hosted version, and manually exercise a real AI-generated playbook in each preparation mode. Preserve vD.1 as a rollback point. No public release required.
