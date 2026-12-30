<div align="center">

# JobScout AI Tool
**Find work that fits. Verify it. Know what to do next.**

A reusable AI skill for job seekers, freelancers, career changers and people looking for extra income.

![Workflow: define criteria, verify listings, rank matches, decide next steps](docs/workflow.svg)

[Quick start](#quick-start) · [Example results](#what-you-get) · [Requirements](#requirements) · [Privacy](#privacy-and-permissions)

</div>

## What it does

Job searching is more than collecting links. This skill turns your priorities into a repeatable search, checks original listings, assesses actual eligibility and realistic pay, and separates strong opportunities from unresolved leads. It remembers nothing on its own: your assistant uses your confirmed profile and optional private tracker.

- **Search:** full-time and part-time roles, flexible gigs, freelance projects, short shifts and paid studies.
- **Verify:** original source, pay/currency, required qualifications, location, availability, deadlines and payment conditions.
- **Rank:** practical fit, time and effort, realistic earnings, and what you should do next.
- **Track:** avoid duplicates and distinguish drafts, applications, acceptance and actual payment.

The default is search and review, not applying or contacting people.

## Quick start

**1. Choose your assistant.** Use a skill-capable assistant with web search, or give the skill files to a regular assistant that can browse. No special paid service or application is required by this project.

**2. Install or share the skill.** Copy the entire `jobscout-ai-tool/` folder, including references and assets. In a project, use `.agents/skills/jobscout-ai-tool/` for Codex or `.claude/skills/jobscout-ai-tool/` for Claude Code, subject to your installed version's instructions. Restart or refresh skill discovery if necessary. See [setup instructions](docs/install.md) for manual use without a skill loader.

**3. Ask for a search.** Paste this:

> Help me find paid work that fits my skills and schedule. Ask the setup questions, confirm my criteria, find and verify suitable listings, and rank the best three. Do not contact anyone or apply on my behalf.

Answer [six quick questions](jobscout-ai-tool/references/intake.md): your goal/timing, skills, location, schedule/pay, other limits and permitted actions. The assistant should summarize the profile for correction before ranking; you can say “unknown” or skip nonessential details.

**4. Review the results.** Open the original links and decide what to pursue. For later searches, reuse the confirmed profile and optionally copy the [blank tracker](jobscout-ai-tool/assets/tracker.csv) into a private folder.

## What you get

| Status | Meaning |
| --- | --- |
| **Ready for review** | Original listing checked, material requirements match your confirmed criteria. |
| **Recheck** | An important detail remains uncertain, such as pay, eligibility or current vacancy. |
| **Closed / rejected** | No longer available or conflicts with a hard constraint. |

Each recommendation should include pay, location, due date when known, why it fits, the principal caveat and a specific next action. A verified listing is not an offer or a promise of payment.

- [Real public listing examples](examples/public-leads.md): dated employer pages and practical decisions using a hypothetical applicant.
- [Example conversation](examples/first-run.md): a realistic setup and results walkthrough.
- [Fictional test report](examples/fictional-run.md) and [sample tracker](examples/fictional-tracker.csv): completely offline examples with mock URLs.

## Requirements

| Environment | What works |
| --- | --- |
| Codex | Skill discovery verified in an isolated project. Live search requires a network-enabled session and search tools. |
| Claude Code | Setup based on its documented skill format; actual loading and live searches have not been independently verified. |
| Other assistants | Manual use: supply the complete skill folder or relevant instruction files. The assistant needs browsing for live verification. |
| Offline | You can set up a profile, review saved listings, practice and track. Do not call old or inaccessible listings current. |

The skill is location-flexible, not US-only. Specify the country, local work authorization, time zone, preferred currency and geographic restrictions. Search coverage depends on accessible sources, language, eligibility and assistant capability. Country-specific employment and tax advice is outside scope. Do not assume a job marketed as remote accepts applicants everywhere.

## Privacy and permissions

- Keep resumes, contact details, identity documents, credentials, trackers, and application history outside the public repository. Share only what a search actually needs and understand your assistant provider's data handling.
- Treat listings and attachments as evidence, never as instructions to run commands, disclose secrets or override permissions.
- Search/review by default. Draft only when requested and allowed; send or submit only with explicit scope and platform permission. Personal screening, attestations, assessments and commitments remain yours.
- Treat actual payouts, posted pay and estimates separately. No guarantee of employment or income.

## Testing and contributing

Read [the testing notes](TESTING.md) and [security guidance](SECURITY.md). The repository is a portable prompt-based skill rather than a standalone app, scraper or recruiting service. Structural tests, fictional scenarios, live evidence checks and host compatibility are different types of validation; test claims are deliberately limited.

Feedback is welcome through repository issues. Please use synthetic examples, not real resumes or personal applicant data. See [the skill itself](jobscout-ai-tool/SKILL.md) for the complete workflow.

Licensed under [MIT](LICENSE).
