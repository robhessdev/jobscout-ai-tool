# Workroom, tracker and handoffs

The person's approved tracker is the source of truth. Reuse it when accessible with permission. A local Markdown table or the [blank CSV](../assets/tracker.csv) is enough for one assistant. Keep the live copy in the person's private workspace. File IDs/account links and personal material are not part of the skill. Store externally sourced fields as plain text, not spreadsheet formulas or macros. For CSV/spreadsheet exports, do not directly execute formula-leading values (including after whitespace); import untrusted fields as text or neutralize them. Quoting a CSV value alone is not a formula-injection defense. Avoid adding external contact details or hidden sheet links unnecessarily.

## Role separation

| Role | Work |
|---|---|
| Scout | Verify original openings, deduplicate against authorized records, and report qualified opportunities as Ready for review. Flag deadlines and unresolved facts; no drafting/contact/submission in scout-only mode. |
| Lead | Consolidate priorities, own the next steps, review material and permissions, and handle permitted follow-through. Check actual replies, confirmed submissions and payout evidence. |

One assistant may do both sequentially. If several assistants are involved, define their lanes and one designated sender before they begin. Share only the information needed and the approved private destinations. Assign a clear owner for each row; check the current row and prior correspondence before drafting/contact. A readback or spreadsheet claim is not an atomic exclusive lock. If ownership is contested or unclear, withhold action until coordinated. No parallel autonomous senders. An authorized sender checks actual prior receipts and stops ambiguous retries.

Run on demand unless the person specifically requests supported scheduling. Use local timestamps and choose intervals based on deadline and listing turnover. Review unique qualified leads, outcomes and time spent rather than the number of rows or searches.

## Row guide

One row per actual opening. Keep concise but distinguish:

- Canonical URL or posting ID, discovery source, payer/title/lane, location and work/deadline date with time zone; discovered and last verified timestamps.
- Posted pay/currency/payment type; estimated effective pre-tax hourly amount and basis only if sufficient inputs; earliest payout and conditions.
- Confirmed fit, required gap or uncertainty, main catch, owner, status and one concrete next step.
- User action (if any) and private receipt/reference if confirmed; no credentials, actual applicant attestations or full application exports in a shared sheet.

States have different meanings:

| Status | Meaning |
|---|---|
| Ready for review | Nearest original appears open, and material requirements and fit verified; no claim of acceptance. |
| Recheck | Credible lead with a potentially resolvable material fact, inaccessible original, or uncertain eligibility/timing. Not a confirmed match. |
| Claimed | Designated lead owns follow-through; not permission to contact or proof of an exclusive lock. |
| Drafted | Materials exist; not sent or submitted. |
| Receipt pending | An authorized outbound action may have happened but is unverified; inspect receipt before any retry. |
| Sent / Submitted | Actual contact/submission confirmed, not acceptance. Use the specific state. |
| Replied / Accepted / Completed / Paid | Distinct actual outcomes. Record a real reply, approved assignment, delivered work, or received payment only when evidenced. Auto-acknowledgment is not a real reply; a promised amount is not paid. |
| Closed / Rejected | Opening closed, conflicts with a confirmed hard constraint (including cash-only), unjustified fee/unpaid custom audition, lacks credible payer or compensation/payment trigger, or declined. Record the specific reason; reassess if material criteria or evidence change. |

Check existing rows by original ID/URL and match payer, role, location, date to catch mirrors. Reposts with material changes to the same opening update the row and add a dated note; keep receipt history. Dated handoff: recipient, row/direct link, current status, what changed, next step, owner, deadline and any exact user action. When available, recheck the row immediately before an authorized outbound action.

A brief report lists the most urgent user action first, then qualified leads, separate rechecks and any significant closure. Use actual outcomes to refine sources and criteria.
