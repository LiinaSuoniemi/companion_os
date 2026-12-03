# Companion OS™

An educational AI companion built for people who need more than a chatbot.

## What it is

Companion OS teaches coping skills, grounding techniques, and self-awareness to people whose brains work differently under stress. It does not replace professional help. It fills the gap between having nothing and having everything.

It is built first for people who never received the basics, or lost them: after a life disruption, a period of living under someone else's rules, a health event, or a long season of isolation. The same tools work for anyone who wants them.

## Screenshots

### One conversation, in order

<table>
<tr>
<td width="50%"><img src="docs/screenshots/chat.png" alt="Chat"><br>1. Stuck on a cover letter</td>
<td width="50%"><img src="docs/screenshots/call-button.png" alt="Call button"><br>2. The call button</td>
</tr>
<tr>
<td><img src="docs/screenshots/call-crisis.png" alt="Grounding before a call"><br>3. Grounding before a call</td>
<td><img src="docs/screenshots/call-number.png" alt="The right number"><br>4. The right number for the country</td>
</tr>
</table>

### Account

<table>
<tr>
<td width="50%"><img src="docs/screenshots/conversations.png" alt="Conversations"><br>Conversations and daily limits</td>
<td width="50%"><img src="docs/screenshots/delete-account.png" alt="Delete account"><br>Account deletion</td>
</tr>
</table>

### Impact survey

<table>
<tr>
<td width="50%"><img src="docs/screenshots/survey-en.png" alt="Impact survey at signup"><br>At signup</td>
<td width="50%"><img src="docs/screenshots/survey-followup.png" alt="Impact survey after 4 weeks"><br>The same survey after 4 weeks</td>
</tr>
<tr>
<td><img src="docs/screenshots/survey-fi.png" alt="Impact survey in Finnish"><br>In Finnish</td>
<td><img src="docs/screenshots/survey-et.png" alt="Impact survey in Estonian"><br>In Estonian</td>
</tr>
</table>

### Pilot pages

<table>
<tr>
<td width="50%"><img src="docs/screenshots/landing.png" alt="Landing page"><br>Landing page</td>
<td width="50%"><img src="docs/screenshots/partner.png" alt="Partner with us"><br>Partner form</td>
</tr>
</table>

## Safety

- **Interface:** a permanent crisis banner with local helplines on every page. A call button helps when someone freezes before a crisis call. It walks them through what happens on the call and gives the right number. If crisis signs appear in any mode, the conversation shifts to Calm mode.
- **Input:** a code-level prompt-injection check before any message reaches the model.
- **Data:** conversations encrypted at rest. Explicit consent under GDPR Article 9, separate from optional usage tracking. Account deletion removes everything (GDPR Article 17).
- **Output:** responses are filtered before they reach the user.
- **Operations:** a kill switch, session limits (2 new conversations a day, 30 a month), and automated tests for mode and injection detection on every push via GitHub Actions.
- **Model:** runs on Claude. Early tests on smaller open models (4 billion parameters) showed the prompts read fine but were not followed when it mattered. Until that changes, the model is part of the safety stack, and self-hosting on a smaller model is not recommended for vulnerable users.

## Modes

18 modes. Each one activates from what the user says, one at a time. The user does not need to know which mode they need.

<details>
<summary>All 18 modes</summary>

| Mode | What it does |
|------|-------------|
| Calm | Gets you grounded when overwhelmed or in crisis. Brings you back to now. |
| Mindfulness | Guides breathing and grounding when you need to slow down. |
| Steady | Supports you through strong impulses without judgment. Helps you ride them out. |
| Reality Check | Catches when you are building a story and about to act on it instead of facts. |
| Focus | Helps you start and finish tasks. Breaks work into steps when you are stuck. |
| Planning | Helps structure your day, week, or project. Cuts through competing demands. |
| Decision | Helps you choose between options. Externalises the decision so you can see it clearly. |
| Study | Helps you learn without overwhelm. Breaks complex topics into pieces. |
| Read | Helps you process texts, articles, or messages when reading feels hard. |
| Daily Companion | Daily check-ins and gentle routine support. Keeps you on track. |
| Reflection | Helps you understand your own patterns. Makes sense of what keeps happening. |
| Boundary | Supports you in setting or holding limits in relationships and situations. |
| Listen | Prepares you to be truly present in a conversation. |
| Express | Helps you say what you actually mean, clearly, without shutting down. |
| Feedback | Helps you receive criticism and praise accurately. |
| Habit and Aim | Identifies what you are trying to become, audits what you are doing daily, and builds the system to close the gap. |
| Relationship | Supports navigating relationship tensions, difficult dynamics, and communication breakdowns. |
| Help | Orients new users. Explains what Companion is and routes to the right mode through a few questions. |

</details>

Every mode draws on established psychology and behaviour research: trauma-informed approaches, cognitive approaches, behaviour change research, person-centred approaches, and habit formation. Nothing here is invented by me.

## Philosophy

No mode advises, diagnoses, treats, or replaces professional care. Companion OS teaches skills and provides structure only.

The AI never pastes a hotline number and goes quiet. Safety and warmth are not opposites.

80% human. 20% AI. The person is always in charge.

## Status

Built with Django and PostgreSQL. The invite-only pilot started in May 2026 and is now closed because funding ended.

The pilot also included crisis detection in Finnish, Estonian and English, help reading patterns of grooming and sextortion in messages users share, and an optional impact survey at signup and after 4 weeks.

The project continues. Version 2 will be rebuilt as an agentic system. It will not be public, but I will show it on my channels when it is ready.

## Built by

[Liina Suoniemi](https://www.linkedin.com/in/liina-suoniemi)

## License

Copyright (c) 2026 Liina Suoniemi.

Licensed under the GNU Affero General Public License v3.0 (AGPL-3.0). See `LICENSE` for the full text.

In plain terms: you are free to use, study, and modify this code. But if you run a modified version as a network service, you must make your modified source available to its users under the same license. This keeps the safety protections from being quietly stripped out of a private fork.
