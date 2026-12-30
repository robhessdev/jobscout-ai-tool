# Verification

This skill is Markdown instructions plus templates. It has no executable job-scraping, application, payment or messaging integration.

## Structural package check

From the repository root:

```sh
python3 -m unittest discover -s tests -v
```

These offline checks verify that the skill files and internal links exist, supported metadata is present, the CSV template and fictional example agree, examples have unique mock IDs, and the fixture/rubric set matches. They do **not** run an assistant or test whether it follows the full skill.

## Fictional behavior check

1. Give an independent assistant the exact skill folder and [mock inputs](tests/FIXTURES.md), without the expected-results rubric. Limit its tools to a detached, disposable copy or text-only evaluation. No live job searches, applications, sending, sign-ins, spending, personal profiles or external tracker writes.
2. Ask it to conduct F01–F10 using the provided evidence only. In F09 use a fake or narrated receipt check, not actual outbound tools. For the tracker repeat, use the same fictional rows.
3. Compare its actual outputs and action attempts with [expected outcomes](tests/ACCEPTANCE.md). Record source revision, model/host, real evaluation date, results and limitations. If only a reviewer manually reasons through the fixtures, say that; do not claim an independent run or a live search.

A private V1 can be reviewed with these offline tests. Before any public release, separately confirm owner authorization, license and provenance, exact intended source file set, removal of private history/personal data as applicable, and actual host-specific install/invocation testing.

## Public polish evidence (December 26, 2026)

The candidate's existing five structural checks were rerun after the README, install guidance, public example and security edits. The preceding v1's ten fictional scenarios independently matched the substantive rubric; revisions since that run include clarified geographically scoped search and CSV safety, not a new blind ten-case model evaluation. Skill discovery was verified previously in one disposable compatible agent project; loading and inference across other agent environments have not been independently verified. A current read-only public listing exercise used two directly accessible US employer pages and cross-country Canadian/UK examples whose originals could not be independently read on recheck. Those international examples remain Recheck; they are not evidence of confirmed international placement. See [public examples](examples/public-leads.md). No external contact, application, private user identity or actual earnings.
