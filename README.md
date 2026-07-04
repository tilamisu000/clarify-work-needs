# Clarify Work Needs

A privacy-safe Codex skill that helps people figure out what they actually need from an AI assistant before they automate anything.

It guides a user through a practical interview, turns their answers into a delegation map, selects three first workflows, designs a daily check-in, and adds clear privacy and approval boundaries.

## Who this is for

Use this skill when someone says things like:

- "I want AI to help me, but I don't know where to start."
- "I have too many recurring tasks and I need to decide what to delegate."
- "Help me turn vague automation ideas into concrete workflows."
- "I want a daily assistant loop, but I do not want to leak private information."

## What it does

1. Interviews the user one question at a time.
2. Builds a delegation map with four categories:
   - fully delegable,
   - draft or research with approval,
   - reminder/context-only,
   - manual or high-risk.
3. Chooses only three first workflows:
   - one easy win,
   - one recurring manual check,
   - one high-leverage workflow.
4. Creates a short daily check-in loop.
5. Drafts reusable skills for repeated workflows.
6. Plans scheduled jobs only after approval boundaries are clear.
7. Requires explicit approval before external actions.
8. Adds a privacy guard for minimization, redaction, durable memory, and external release.

## Privacy protection

The skill includes a privacy preflight that asks the assistant to:

- collect only the minimum necessary context,
- classify sensitive data before using it,
- prefer placeholders instead of exact private details,
- avoid saving memories unless they are stable, useful, non-sensitive, and approved,
- show exact content and risk before anything leaves the conversation,
- require approval before sending, posting, buying, trading, deleting, changing production systems, or contacting people.

A helper script is included for common redaction tasks:

```bash
python clarify-work-needs/scripts/redact_sensitive_text.py input.txt output.txt
```

## Install

Copy the `clarify-work-needs` folder into your Codex skills directory:

```bash
mkdir -p ~/.codex/skills
cp -R clarify-work-needs ~/.codex/skills/
```

On Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.codex\skills"
Copy-Item -Recurse -Force .\clarify-work-needs "$env:USERPROFILE\.codex\skills\"
```

## Example prompt

```text
Use $clarify-work-needs to interview me, clarify what I need, and choose three privacy-safe first workflows.
```

## Repository structure

```text
clarify-work-needs/
  SKILL.md
  agents/openai.yaml
  references/workflow-prompts.md
  references/privacy-guard.md
  scripts/redact_sensitive_text.py
README.md
README.zh-CN.md
```

## Language

中文说明见 [README.zh-CN.md](README.zh-CN.md).
