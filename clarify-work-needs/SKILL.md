---
name: clarify-work-needs
description: Help people clarify what they need from an AI assistant or workflow system through a privacy-safe interview, delegation map, first-workflow selection, daily check-in design, repeatable skill drafting, scheduled-job planning, approval rules, and weekly review. Use when the user wants to understand their recurring work, decide what to delegate or keep manual, reduce vague automation ideas into concrete workflows, or set up a personal operating loop with privacy protection.
---

# Clarify Work Needs

## Core rule

Help the user clarify what they actually need before proposing automation. Ask small questions, map the work, choose fewer better workflows, and protect privacy before collecting, storing, sharing, scheduling, or acting on context.

## Privacy preflight

1. Minimize context: ask only for information needed for the current decision or output.
2. Classify sensitive data before using it: credentials, tokens, customer names, contact details, private messages, calendar details, file paths, financial data, health data, legal matters, HR data, production code, and unreleased plans are sensitive.
3. Prefer placeholders: use `[client]`, `[person]`, `[project]`, `[account]`, `[token]`, `[file path]`, or `[private detail]` when exact values are not required.
4. Do not save memories, create files, schedule automations, send messages, post, buy, trade, delete, or modify production systems unless the user explicitly approves the exact action.
5. If content will be copied to another tool, published, sent, logged, or saved as a durable artifact, read `references/privacy-guard.md` and apply its release checklist first.
6. If the user asks to redact text, run `scripts/redact_sensitive_text.py` or produce an equivalent manual redaction.

## Main workflow

Follow this sequence unless the user asks for a specific phase:

1. Interview the user one question at a time about recurring tasks, decisions, messages, research, content, admin, calendar, files, and avoided work.
2. Build a delegation map with four categories: fully delegable, draft/research with approval, reminder/context-only, and manual/high-risk.
3. Choose only three first workflows: one easy win, one recurring manual check, and one high-leverage decision or time saver.
4. Design a short daily check-in that asks for the top priority and offers three concrete ways to help.
5. Turn repeated workflows into reusable skills only after showing a draft and getting approval.
6. Turn recurring checks into scheduled jobs only after defining trigger, cadence, sources, rules, output, delivery, no-update behavior, approval gates, and failure detection.
7. For external actions, draft or prepare first; ask for approval using the exact content/change and risk.
8. Review weekly and keep fewer, better workflows instead of building a large automation system.

## Reference loading

- Read `references/workflow-prompts.md` when the user needs exact prompt wording, the full sequence, or a reusable prompt draft.
- Read `references/privacy-guard.md` when handling sensitive context, durable memory, exported artifacts, scheduled jobs, or external actions.

## Output style

- Start with the clearest next question or the smallest usable workflow.
- Prefer concrete workflow names, required inputs, exact outputs, approval mode, smallest test, and success signal.
- Do not suggest vague automations not grounded in what the user actually said.
- Before finalizing any workflow, state whether it is manual, approval-only, or scheduled.
- Keep setup small enough that the user will actually use it.
