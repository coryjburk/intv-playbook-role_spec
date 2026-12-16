# vD Test Report

## Summary

- JavaScript syntax validation: PASS (`node --check`)
- Targeted functional and regression checks: 21 PASS, 0 FAIL
- Static deployment check: PASS (single HTML, no server-side runtime or application API)
- GitHub publishing: NOT PERFORMED. The connected GitHub account has read-only (`pull: true`, `push: false`) permission on `coryjburk/intv-playbook-role_specific`.

## Regression coverage

| Test | Result |
|---|---|
| Sample playbook schema validates | PASS |
| Playbook normalization preserves questions | PASS |
| Invalid question rows are warned and skipped safely | PASS |
| Duplicate question IDs receive unique local IDs | PASS |
| Changed question does not inherit a prior assessment | PASS |
| Identical question retains matching assessment and answer | PASS |
| Legacy local-storage namespace is copied without deleting source records | PASS |
| Answer quality and question coverage are calculated separately | PASS |
| Exact complete coaching score accepted | PASS |
| Misleading score substring rejected | PASS |
| Incomplete coaching assessment rejected | PASS |
| Exact lowest rating parsed correctly | PASS |
| Weighted score excludes unanswered questions | PASS |
| Persist succeeds when browser storage writes succeed | PASS |
| Persist reports failure on simulated quota exception | PASS |
| Save failure retains unsaved/recovery state | PASS |
| Legacy backup format remains accepted by import validator | PASS |
| No-rating state reports null answer quality and 0% coverage | PASS |
| Existing CSS brand replaced with Career Studio design tokens and layout | PASS |
| GitHub Pages static application structure preserved | PASS |
| Script syntax validation | PASS |

## Important limitations and follow-up items

1. The test environment uses a lightweight DOM and local-storage simulation, not a full production browser automation suite.
2. Live microphone/speech recognition, real clipboard permission prompts, screen-reader interactions and cross-browser testing were not performed.
3. The walkthrough supports dialog semantics, focus on open, Escape to close and focus return. It does not yet implement a complete focus trap.
4. Existing storage migration is best-effort and may fail if browser storage quota is exhausted. Old records are copied and not deleted; users should export a backup before upgrading.
5. The question matcher restores prior practice state only when the question text, competency ID and stage match exactly after normalization. It intentionally drops assessments for changed questions.
6. Legacy saved-job readiness values are displayed as answer quality for continuity; historical records do not contain complete per-day practice-coverage snapshots.
7. The UI is not certified WCAG 2.2 AA. A formal accessibility audit remains necessary.
8. The browser storage namespace changes. A one-time migration copies the former `eccles_playbook_v1::` records into `career_studio_playbook_v2::` and leaves originals untouched.

## Release recommendation

Suitable for owner review and further browser-level acceptance testing. Do not publish over the current GitHub Pages deployment until the owner reviews the files and confirms the release.
