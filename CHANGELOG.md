# Changelog

## vD.1 - Reliability hardening (review candidate)

- Preserve changed generated playbooks and conflicting imports as separate versions. Match unchanged questions conservatively using text, stage, competency ID, rubric and crux; ambiguous matches are not copied.
- Import legacy and current backup namespaces and validate record contents. New exports use version 2; version 1 remains supported.
- Track legacy migration completion and deletion markers; retain original legacy records.
- Preserve differing recovery drafts and save recovered work as a new version if a saved version exists. Block unsafe switching, report failed writes and expose explicit discard.
- Persist structured coaching freshness, exclude stale AI ratings, and check the answer snapshot when applying a copied coaching prompt within the session.
- Use a single unweighted assessed-question average for current quality. Retain older history without mixing scoring policies; show competency coverage and coverage in new trends.
- Normalize invalid metadata, types, confidence labels, IDs and references; reject empty usable question sets; keep quality warnings visible.
- Add keyboard tab navigation, modal focus containment, skip link, accessible labels and status messages, larger targets and contrast improvements.
- Align Career Studio wordmark, system typography, footer, favicon and companion-tool link with the Competency Interview Toolkit. Remove external font requests.
- Add reproducible Chromium tests and a GitHub Actions workflow. Update documentation for the new repository URL.

## vD - Career Studio rebrand

- Replaced Eccles branding; retained static GitHub Pages architecture and bring-your-own-AI workflow.
- Introduced separate answer quality and coverage, local-storage migration, validation, coaching parsing, accessibility and privacy improvements.

## Known limitations

See TEST_REPORT.md. Browser-local storage is not a transactional database. Use one active tab per job and export backups regularly. Live dictation, native browser storage, screen readers, cross-browser behavior and real external AI outputs require further acceptance testing. No formal WCAG conformance claim.
