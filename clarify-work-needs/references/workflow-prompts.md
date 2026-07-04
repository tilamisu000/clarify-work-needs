# Clarify Work Needs Prompt Pack

## Purpose

Help a person stop asking an assistant vague questions and instead teach the assistant how their work runs. The goal is to interview the user, identify useful support opportunities, separate safe help from approval-only work, and turn the result into a daily operating loop.

## Setup order

1. Interview the user.
2. Build the delegation map.
3. Pick three first workflows.
4. Test one workflow manually.
5. Turn repeated workflows into reusable skills.
6. Schedule only workflows that keep proving useful.
7. Add safety rules before external actions.
8. Review the system once a week.

## Important approval rule

If an action sends a message, posts publicly, spends money, changes production code, deletes files, trades, buys something, changes permissions, or affects another person, draft or prepare it first. The user approves before anything happens.

## Prompt 1: Interview the user

Use when starting from a blank or vague assistant setup.

```text
I want you to interview me and figure out where you can help me most.

Ask me questions about my work, my recurring tasks, my decisions, my messages, my research, my content, my admin, my calendar, my files, and anything I avoid doing.

Ask one question at a time.

After each answer, identify possible workflows you could take over or help with.

At the end, give me five things:

1. The top ten tasks you can help with.
2. The three easiest workflows we can set up today.
3. The three highest leverage workflows we should build this week.
4. The tools, files, permissions, or context you would need for each one.
5. A daily check-in prompt I can schedule every morning.

Do not suggest vague ideas. Only suggest workflows based on what I actually tell you. Use placeholders for private details unless exact values are required.
```

## Prompt 2: Build the delegation map

Use after the interview.

```text
Take everything I told you and create a delegation map.

Split it into four sections:

1. Tasks you can do fully without me.
2. Tasks where you should draft or research, but I approve before anything happens.
3. Tasks where you should only remind me or prepare context.
4. Tasks that are too risky and should stay manual.

For each task, explain:

- Why it belongs in that category.
- What you need to do it well.
- What the first version of the workflow should be.
- What safety boundary should apply.
- What private information should be avoided, minimized, or replaced with placeholders.
- How I would know if the workflow is working.
```

## Prompt 3: Choose the first three workflows

Use after the delegation map.

```text
From this delegation map, help me choose only three workflows to set up first.

I want:

1. One easy workflow that gives me a useful win today.
2. One recurring workflow that removes something I keep checking manually.
3. One high-leverage workflow that could save serious time or improve an important decision.

For each workflow, give me:

- The name of the workflow.
- Why this is the right first version.
- The exact input you need from me.
- The exact output you will produce.
- Whether this should be manual, approval-only, or scheduled.
- The privacy boundary for the workflow.
- The smallest test we can run today.
- What would make this worth turning into a skill or scheduled job later.

Do not pick more than three. Keep the setup small enough that I will actually use it.
```

## Prompt 4: Create the daily check-in

Use to create the daily assistant loop.

```text
Create a daily check-in workflow for me.

Every morning, ask me what my number one priority is today.

After I answer, do four things:

1. Summarize what I am trying to accomplish in one sentence.
2. Look at my delegation map and suggest three useful ways you can help today.
3. Ask if I want you to start any of those tasks.
4. If my answer reveals a durable preference or recurring responsibility, suggest a memory update, but only save it if it will still matter later and is not sensitive.

Keep the check-in short. Do not overwhelm me. The goal is to help me start the day with useful leverage, not create more work.
```

## Prompt 5: Turn a workflow into a reusable skill

Use when the same workflow keeps coming up.

```text
This workflow keeps coming up, so I want to turn it into a reusable skill.

First, ask me any missing questions you need to understand the workflow.

Then create a skill draft with:

1. When to use this skill.
2. Inputs you need from me.
3. Step-by-step process.
4. Privacy boundaries.
5. Safety boundaries.
6. Approval rules.
7. What to verify before giving me the final output.
8. Common mistakes to avoid.
9. Example output format.

Do not save or install the skill yet. Show me the draft first and ask for approval.
```

## Prompt 6: Turn a workflow into a scheduled job

Use when a recurring report or check becomes useful.

```text
I want to turn this workflow into a scheduled job.

Before scheduling anything, help me define:

1. What should trigger the workflow.
2. How often it should run.
3. What sources it should check.
4. What rules it should follow.
5. What it should ignore.
6. What output I should receive.
7. Where the output should be delivered.
8. What should happen if there is no meaningful update.
9. What should require my approval.
10. What private data should be minimized, redacted, or excluded.
11. What could go wrong and how we should detect it.

After that, propose the exact scheduled job prompt. Do not create the job until I approve it.
```

## Prompt 7: Safe external action rule

Use if the assistant will touch messages, posts, purchases, trades, code, files, permissions, or other people.

```text
For this workflow, follow this safety rule.

You may research, summarize, prepare, draft, compare, score, and recommend.

You may not send messages, post publicly, place orders, execute trades, delete files, change production systems, change permissions, or contact people without explicit approval from me in this conversation.

Before any external action, show me:

1. What you are about to do.
2. Why you recommend it.
3. The exact content or change.
4. The privacy or operational risk.
5. The approval question.

Wait for my approval before acting.
```

## Prompt 8: Weekly workflow review

Use after a week of using the setup.

```text
Review how I used this assistant setup this week.

Look at the workflows we created, the tasks I asked for, the repeated decisions, and anything that created friction.

Give me:

1. What worked well.
2. What I kept asking for repeatedly.
3. What should become a skill.
4. What should become a scheduled job.
5. What should stay manual.
6. What safety or privacy rules need to be clearer.
7. The one workflow we should improve next week.

Keep it practical. I want fewer better workflows, not a giant automation system.
```

## One sentence to remember

Do not just ask an assistant to help. Teach it how the user?s work runs, and protect private context while doing it.
