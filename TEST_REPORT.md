# vE.2 historical test report

**Acceptance update:** The [December 17 native GitHub Actions run](https://github.com/coryjburk/intv-playbook-role_spec/actions/runs/50169665829) succeeded against the reviewed vE.2 commit `0ab51fd`. The workflow outcome is verified; individual log counts were not independently inspected. The results below are historical, not vE.3 results. See [vE.3 QA](VE3_RELEASE_QA.md).

## Status and baseline

Development candidate; no repository changes, deployment or formal release performed. Baseline HTML Git blob `a26ee047214316d6bad94775f8482df703464bfb` matches the deployed vE.1 repository source. The user supplied GitHub Actions evidence that all 28 vE.1 native Chromium tests passed. This does not certify vE.2.

## Final candidate results

- JavaScript syntax: PASS (`node --check` on inline script).
- Chromium DOM/interaction regression: 42/42 PASS, zero outstanding failures in the tested scenarios, across five separate final runs (9 + 10 + 10 + 10 + 3). A final mobile navigation CSS/label refinement was followed by a successful rerun of scenarios 11, 26 and 37. All 28 original scenarios retained; only version assertion updated. Fourteen new scenarios added.
- Native HTTP navigation: BLOCKED locally (`ERR_BLOCKED_BY_ADMINISTRATOR`). Passing local tests used real Chromium with injected storage shim and simulated reloads. Native download check uses fallback in simulated mode. GitHub Actions must run native tests for acceptance.
- Desktop and 375px mobile practice screens rendered; mobile width and print-media isolation checked. No formal accessibility certification.
- GitHub Actions configuration unchanged from validated vE.1: Ubuntu 24.04, checkout v5, setup-python v6. Not run on GitHub for vE.2.

## Regression coverage

| Test | Result |
|---|---|
| test 01 sample save reopen | PASS |
| test 02 regeneration preserves original | PASS |
| test 03 legacy import conflict and roundtrip | PASS |
| test 04 migration once and delete | PASS |
| test 05 recovery newer than saved | PASS |
| test 06 storage failure draft and retry | PASS |
| test 07 stale coaching persists | PASS |
| test 08 malformed input and visible warnings | PASS |
| test 09 score policy consistency | PASS |
| test 10 accessible tabs and modal | PASS |
| test 11 mobile layout | PASS |
| test 12 dirty switch blocked and export | PASS |
| test 13 prompt and coach validation | PASS |
| test 14 duplicate ids and unsafe keys | PASS |
| test 15 brand and no external runtime | PASS |
| test 16 failed index write keeps original | PASS |
| test 17 external record change preserves both | PASS |
| test 18 invalid import skipped | PASS |
| test 19 backup download and import | PASS |
| test 20 first visit progressive disclosure | PASS |
| test 21 mode prompt budgets | PASS |
| test 22 structured input and clear | PASS |
| test 23 mode saved and out of range warning | PASS |
| test 24 resume active and saved | PASS |
| test 25 resume recovery draft | PASS |
| test 26 mobile first fields visible | PASS |
| test 27 existing backup mode compatibility | PASS |
| test 28 invalid coaching ui no exception | PASS |
| test 29 focus navigation preserves answers | PASS |
| test 30 filters and refresh | PASS |
| test 31 recommendation uses current scores | PASS |
| test 32 batch success persistence | PASS |
| test 33 batch rejects invalid atomically | PASS |
| test 34 batch rejects changed answer or rating | PASS |
| test 35 interviewer questions optional and saved | PASS |
| test 36 summary privacy and freshness | PASS |
| test 37 summary print isolated and mobile | PASS |
| test 38 batch reset on switch | PASS |
| test 39 interviewer prompt schema | PASS |
| test 40 batch selection limits and prompt privacy | PASS |
| test 41 competency filter reserved id | PASS |
| test 42 batch storage failure preserves draft | PASS |

## Limitations and release gate

- Actual external AI generation and coaching, live microphone, clipboard permissions, native storage/downloads, cross-browser and assistive technology behavior require validation. Print-media isolation was tested; physical printing and PDF output were not independently verified.
- Batch request IDs and snapshots protect against tested mismatches, but do not authenticate the external AI or prove feedback quality. Batch prompts and view/filter selections are session-only. Batch selection is limited to five answered questions. No partial application; failed storage writes retain a draft where storage permits.
- Summary preview excludes answers and coaching notes by default; generated questions and guidance may contain personal details from intake. Users must review before sharing. Full job backup includes all personal data. Summary export is text; print/save PDF uses the browser.
- Existing local-storage limits, single recovery draft and simultaneous-tab race limitations remain. Export backups before upgrading. Older application versions may omit new optional interviewer questions when rewriting records; avoid editing with older versions after upgrading.
- Recommendation weights are a heuristic, not a validated assessment or hiring prediction. Actual user outcomes remain unmeasured.
- Shared story bank and cross-product scoring integration are excluded.

## Reproduce

`python -m pip install -r requirements-dev.txt`, `python -m playwright install chromium`, `python -m unittest discover -s tests -v`. Restricted environments: `CAREER_STUDIO_SIMULATE_STORAGE=1 python -m unittest discover -s tests -v`. Expected native result: 42 tests, OK. Review live workflow and user experience before moving to vF or formal release.
