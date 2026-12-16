# Changelog

## vD - Career Studio rebrand and reliability release

- Replaced Eccles branding with Career Studio visual identity adapted from the interview-competency reference repository.
- Preserved static single-page architecture, GitHub Pages compatibility and bring-your-own-AI workflow.
- Separated answer quality, practice coverage and competency coverage.
- Added migration support for existing browser-local vC records.
- Added playbook normalization and question-level matching before restoring assessments.
- Prevented known sample-loading overwrite behavior by restoring saved sample state.
- Made persistence failures visible and retained recovery drafts.
- Strengthened validation for malformed playbooks, question IDs, competency references and weighting.
- Required exact coaching score labels and all coaching feedback fields.
- Marked coaching feedback outdated when practice answers change.
- Improved tab semantics, keyboard navigation, focus management and status announcements.
- Corrected privacy language and refreshed user documentation.

## Known limitations

- Browser speech recognition behavior and provider-side audio handling vary by browser and were not tested with a live microphone in this release environment.
- This release does not claim formal WCAG 2.2 AA conformance.
- The one-time migration is best effort. Users should export a backup before changing versions or clearing browser data.
- Local storage is not encrypted, synced or guaranteed to persist by the browser.
