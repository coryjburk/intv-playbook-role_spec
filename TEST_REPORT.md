# vD.1 Test report

## Release status

Owner review candidate. Baseline: deployed vD `index.html` Git blob `28108ee91e2ce870fc19683bd273af0c59cb50b9` in `coryjburk/intv-playbook-role_spec`. No repository write or deployment was performed.

## Results

- JavaScript syntax: PASS (`node --check` on the inline script).
- Chromium DOM and interaction regression: 19 PASS, 0 outstanding failures in the tested scenarios. The final source passed scenarios 1–18 in the full run; the environment interrupted the download wait in scenario 19, so the final fallback export/import scenario was rerun separately and passed. The previous full run also passed all 19 scenarios before minor final refinements.
- Desktop and 375px mobile layout: rendered and visually inspected; mobile width check passed.
- Native local HTTP navigation: BLOCKED by the execution environment (`ERR_BLOCKED_BY_ADMINISTRATOR`). The successful tests used Chromium with an injected local-storage shim, simulated reloads and actual DOM controls. The default suite is configured for real HTTP origin and native storage outside this environment.
- GitHub Actions workflow: supplied, not executed on GitHub.

## Regression coverage

| # | Scenario | Result |
|---|---|---|
| 1 | Sample save and reopen | PASS |
| 2 | Regeneration preserves original and carries unchanged question state | PASS |
| 3 | Legacy import, conflicting record and versioned backup round trip | PASS |
| 4 | Migration runs once; deleted migrated job stays deleted | PASS |
| 5 | Newer recovery draft survives reload; original version retained | PASS |
| 6 | Simulated record-write failure, draft retention and retry | PASS |
| 7 | Stale coaching excluded and persisted; reassessment restores score | PASS |
| 8 | Malformed input rejected or normalized; visible dismissible warnings | PASS |
| 9 | Dashboard, metrics, saved records and history agree | PASS |
| 10 | Modal keyboard containment, Escape, focus return, tabs and labels | PASS |
| 11 | Mobile width and sample dashboard | PASS |
| 12 | Unsaved switching blocked, export available, explicit discard | PASS |
| 13 | Prompt generation and malformed coaching-score rejection | PASS |
| 14 | Duplicate and unsafe question IDs normalized | PASS |
| 15 | Career Studio branding, favicon reference and no external scripts/fonts | PASS |
| 16 | Simulated index-write failure preserves previous record and draft | PASS |
| 17 | Detected external record change preserved as separate version | PASS |
| 18 | Invalid backup record skipped | PASS |
| 19 | Export text and pasted backup import round trip | PASS |

## Limitations / release gate

- Native browser storage, actual GitHub Pages deployment, cross-browser tests, live microphone, clipboard permission prompts, real AI generation/coaching, print output and assistive technology have not been fully validated. The fallback test does not establish that native downloads work in all browsers.
- The app uses local storage, not an atomic transactional database. Timestamp conflict detection protects tested sequential edits, not every possible simultaneous-tab race. Recovery uses a single draft slot; avoid parallel editing and export backups. Migration is best effort and preserves original records; it cannot infer deletions made before vD.1's markers existed. Old copies and backups are not erased by deleting a current record.
- The app does not authenticate the source of pasted AI feedback; within-session prompt snapshots reduce accidental mismatch but cannot prove an external response belongs to the answer. Scores are practice indicators only.
- No formal WCAG 2.2 AA audit was performed. The accessibility changes are targeted improvements, not certification.
- New history uses a question-average policy. Legacy snapshots are retained but excluded from the new trend; they cannot be reliably converted without historical question-level ratings.
- This release intentionally defers simplified intake, preparation modes and batch AI coaching to vE.

## Reproduce

See README.md. Default: `python -m unittest discover -s tests -v`. Restricted environment: `CAREER_STUDIO_SIMULATE_STORAGE=1 python -m unittest discover -s tests -v`.
