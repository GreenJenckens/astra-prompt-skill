[English](README.md) · [Русский](README.ru.md) · [Website](https://greenjenckens.github.io/astra-prompt-skill/)

![Astra Prompt](docs/cover.svg)

[![CI](https://github.com/GreenJenckens/astra-prompt-skill/actions/workflows/check.yml/badge.svg)](https://github.com/GreenJenckens/astra-prompt-skill/actions/workflows/check.yml)
[![Release](https://img.shields.io/github/v/release/GreenJenckens/astra-prompt-skill)](https://github.com/GreenJenckens/astra-prompt-skill/releases/latest)
[![MIT](https://img.shields.io/badge/license-MIT-203dc6)](LICENSE)

# Astra Prompt

Turn a rough idea or voice transcript into a copyable prompt, technical brief or Codex goal for GPT-6.3 Astra. The skill helps define what to change, what to preserve and how to check the result.

## Quick start

With Node.js, npm and Git installed, run the third-party skills CLI below. This approves a global Codex installation for your user. Back up any existing copy first.

```sh
npx --yes skills@1.12.1 add GreenJenckens/astra-prompt-skill --skill astra-6-3 -a codex -g -y
```

Start a new Codex chat. Explicit invocation is the most reliable way to select the skill.

```text
$astra-6-3 Write a short prompt. The catalog forgets my price range when I go back.
```

Example output

> Fix the price filter in the catalog. Set a range, open a product and go back. Verify the same range and matching products reappear. Check Reset still shows the full catalog. Report the changes and results.

<a id="manual"></a>
## Manual installation

Extract the [ZIP](https://github.com/GreenJenckens/astra-prompt-skill/releases/latest/download/astra-6-3.zip) and place the entire [astra-6-3](skills/astra-6-3) folder under `~/.agents/skills/` for your account or `.agents/skills/` in a repository. Verify `astra-6-3/SKILL.md`. Keep only one copy. If your client already discovers a legacy location, update it in place. Restart Codex if needed.

## Before → after

Illustrative examples. Ask for a short answer, detailed specification or autonomous brief.

| Request | Result |
|---|---|
| Audit “make it faster” only. | No workload or baseline. Specify a repeatable scenario and compare timing under identical conditions. |
| New chat. Parser fixed, empty input untested. No writes. | The parser fix is in place. Inspect empty input without writing files. Report observed behavior and remaining gaps. |

For “draft a Codex goal for flaky import tests, 45 minutes, 8 consecutive passes”

```text
/goal Stabilize import tests within 45 minutes. Reproduce the failure and compare changes under the same conditions. Preserve assertions. Stop after 8 consecutive passes, a hard blocker or the time limit. Report the streak, changes and unresolved failures.
```

## Guide

- [Briefs and handoffs](skills/astra-6-3/references/briefs.md) · Preserve decisions, attachments, constraints and evidence.
- [Autonomous tasks](skills/astra-6-3/references/execution.md) · Goals, budgets, and blockers.
- [Engineering](skills/astra-6-3/references/build.md) · frontend, backend, UI/UX, mobile, WebGL, Blender, animation, games, automation and regression checks.
- [Evidence](skills/astra-6-3/references/evidence.md) · Data analysis, research, documents, business and marketing.

- [Astra and the API](skills/astra-6-3/references/astra.md) · Persistent reasoning, reusable rules, per-turn instructions, cost estimates and migration checks.

**Audit example**

> $astra-6-3 Audit only. My Responses API prompt says “Enable Persistent in text for 45 minutes and keep effort=max.”

Look for a distinction between task budget and client settings, an explanation of incompatible options and no unsolicited rewrite.

## FAQ

**Will it execute my draft?** Drafting requests produce text. Inspect the result before use. Never include credentials.

**Which clients work?** Use a Codex client with skills. Copy ordinary prompts to ChatGPT or your API integration. Goals require client support. Persistent reasoning is configured separately.

**What can go wrong?** Automatic selection can miss a request or trigger unnecessarily. Outputs vary. Review numeric limits and permissions. [42 cases and observed results](tests/REPORT.md).

**Update or uninstall?** Back up edits and remove only the installed astra-6-3 folder. To update, install the new release and reopen Codex.

## Sources and license

[GPT-6.3 Astra](https://developers.openai.com/api/docs/guides/latest-model) · [Model & pricing](https://developers.openai.com/api/docs/models/gpt-6.3-astra) · [Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering) · [Codex Goals](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex) · [Persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning) · [Skills](https://developers.openai.com/codex/skills/) · [Prompting](https://learn.chatgpt.com/docs/prompting) · [Agent Skills](https://agentskills.io/specification) · [Evals](https://agentskills.io/skill-creation/evaluating-skills)

Independent project, unaffiliated with OpenAI. Visual review and budgeting practices informed by the Futura AI Astra 6.3 guide. Original materials under [MIT](LICENSE).
