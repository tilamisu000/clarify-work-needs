# Privacy Guard

Use this guard before collecting, storing, sharing, scheduling, or acting on user context while clarifying work needs or designing workflows.

## Sensitivity classes

Treat these as sensitive unless the user explicitly says they are public:

- Credentials: passwords, API keys, tokens, private keys, session cookies, recovery codes.
- Personal identifiers: full names paired with contact details, email addresses, phone numbers, addresses, government IDs, employee IDs.
- Private communications: DMs, emails, meeting notes, customer messages, unpublished drafts.
- Business-sensitive data: unreleased plans, customer lists, prices, financials, contracts, production incidents, source code, internal roadmaps.
- Regulated or high-impact data: health, legal, HR, payroll, banking, investment, tax, insurance, education records.
- Location and calendar details that reveal where someone will be or when they are unavailable.

## Collection rule

Ask for the least precise data that can still support the workflow. Prefer:

- roles over names,
- categories over exact documents,
- time windows over full calendars,
- summaries over raw messages,
- placeholders over secrets,
- local file references over pasted private content.

If exact sensitive data is required, explain why and ask for explicit permission before using it.

## Durable memory rule

Suggest saving a memory only when it is stable, reusable, non-sensitive, and likely to help later. Do not save:

- secrets or credentials,
- third-party personal data,
- raw private messages,
- temporary priorities,
- sensitive health/legal/financial/HR details,
- anything the user has not explicitly approved for future use.

When proposing a memory, show the exact memory text and ask for approval.

## External release checklist

Before content is copied outside the current conversation, posted, emailed, saved into a shared file, scheduled, or logged:

1. State the destination and audience.
2. Remove or replace unnecessary sensitive data.
3. Show the exact content that will leave the conversation.
4. State the main privacy risk in one sentence.
5. Ask for explicit approval.

## Approval-only actions

Require explicit approval before any action that sends a message, posts publicly, places orders, spends money, trades, changes production code or systems, deletes or moves files, contacts people, changes access permissions, or affects another person.

Use this approval format:

```text
Approval needed: [action]
Why: [reason]
Exact content/change: [content]
Privacy or operational risk: [risk]
Approve this exact action? [yes/no]
```

## Redaction style

Use stable placeholders so the workflow remains understandable:

- `[person]`, `[client]`, `[company]`, `[project]`, `[email]`, `[phone]`, `[address]`, `[account]`, `[token]`, `[file path]`, `[private message]`, `[financial detail]`, `[health detail]`, `[legal detail]`.

Keep enough non-sensitive context to preserve decisions, next actions, owners by role, and deadlines.
