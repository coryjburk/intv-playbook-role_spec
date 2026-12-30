# Changelog

## vE.3 - Coaching experience refinement (development candidate)

- Guided external AI handoff and stale generation prompt protection.
- One-click revision and retry, actionable next improvement and estimated speaking duration.
- Clear self-rating evidence labels; editing a transcript clears its self-rating.
- Reject blank, duplicate, invalid and incomplete individual AI assessments; preserve batch safeguards.
- Preserve existing storage, scoring and dashboard; add six browser regression scenarios. Full and hosted QA pending.

## vE.2 - Combined rehearsal and interview-day preparation (development candidate)

- Add recommended practice, full/focused views, stage/competency/status filters and selection progress.
- Add batch coaching for one to five answers with request IDs, exact question/answer/assessment snapshots, all-or-nothing validation and existing save/recovery safeguards.
- Extend optional playbook schema with interviewer questions; retain legacy playbooks and labeled general suggestions.
- Add interview-day and advisor summaries with opt-in selected answers and coaching notes, preview invalidation, copy, text download and isolated print layout.
- Retain full job backup export with explicit privacy confirmation. Improve mobile rehearsal navigation and keyboard focus.
- Preserve all 28 baseline regression scenarios (version assertion updated), add 14 new scenarios and retain the existing CI workflow.
- Shared story bank and cross-product scoring remain out of scope.

## vE.1 - Getting started and preparation modes (development candidate)

- Make role title and full job posting the primary inputs; preserve all advanced fields under Additional context.
- Add Quick, Focused and Comprehensive preparation modes with mode-specific question, competency and core-floor targets.
- Preserve mode as optional intake metadata and show a non-blocking notice when the returned question count is outside the requested range.
- Make the walkthrough opt-in; surface sample and resume actions near the top of the page.
- Resume active practice, recovery drafts or the most recently saved valid job without bypassing save/discard protections.
- Compact mobile header, improve input sizing and use native accessible radio controls.
- Retain the vD.1 storage namespace, backup format, assessment policy and safeguards.
- Retain all 19 baseline regression scenarios (setup and version assertions updated) and add nine scenarios. Preserve the validated Ubuntu 24.04 and Node.js 24-compatible GitHub Actions configuration.
- Defer batch coaching, question filters and recommended next practice to vE.2.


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
