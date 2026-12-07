# Madison

**Branding and marketing through conversation.** Download Madison, open it in your assistant, and say what you want to do. You don't build Madison, run a server, or need to learn a command menu.

**[Download Madison for Claude](downloads/madison.zip)**

- **Claude desktop or web:** Upload the ZIP under **Customize → Skills** if your account allows custom skills. [Claude instructions](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
- **Claude Code:** Copy the `skills/madison` folder into your project's `.claude/skills/` folder. Then ask Claude to use Madison. [Claude Code skills](https://code.claude.com/docs/en/skills)
- **Codex:** Copy the `skills/madison` folder into your project's `.agents/skills/` folder, or point Codex to the [skill instructions](skills/madison/SKILL.md) and its references. [Codex skills guide](https://learn.chatgpt.com/docs/build-skills)
- **Other assistants:** Extract the ZIP and provide the relevant skill instructions and workflow card as context. Automatic selection depends on the host.

## Try it

> Madison, help me write a creative brief. Show me what I need to decide, what you can do, and what I should check.

> Madison, audit this portfolio page. Show me what it claims, which claims have evidence, and what I should improve first.

> Madison, use the sample project and show me two versions of the landing-page message. Pause before choosing one.

## Find a task, run a tutorial, or work in Figma

- **`Madison help`** lists every command and its plain-language name.
- **`Madison tutorial`** lists examples. Try **`Madison tutorial write-a-brief`** to run the supplied example without bringing a project.
- **`Madison plan-a-page figma`** requests an editable Figma artifact instead of a local output. **`Madison tutorial plan-a-page figma`** tries it with the fictional example. Figma mode needs a connected editor and permission. If Madison can't do the requested work in Figma, it stops and explains why.

[All 25 pre-written examples](skills/madison/references/tutorials.md) · [Figma mode](skills/madison/references/figma-mode.md)

## What it helps you do

| Start here | Tasks |
|---|---|
| Research and strategy | Creative brief, audience, customer research, competitor comparison, communications audit, strategy memo, mission claims |
| Design and voice | Brand guide, visual direction, page journey, brand voice, design critique, applying brand guidelines, defending a decision |
| Content and storytelling | Write or revise copy, prove claims, adapt for a channel, tell a mission story, edit a newsletter |
| Demo, pitch and launch | Product demo, evidence-backed pitch, timed rehearsal, campaign plan, pre-launch review, results report |

Every task makes the handoff explicit: **you decide → AI helps → you check**. Madison makes drafts and highlights evidence; it does not invent proof, approve decisions, spend money, send messages, or publish.

For the class, start with the [short Chapter 0 exercise](skills/madison/references/first-run.md). Switch build paths as needed; the evidence standard doesn't change. [All workflow cards](skills/madison/references/workflows.md) · [Sources](skills/madison/references/sources.md)

**What's not included:** the legacy course and marketing automation pipelines, which stay in [Madison Original](https://github.com/nikbearbrown/madison-original). This standalone skill does not require those pipelines or a separate API key. It runs within the chat or coding assistant you already use, subject to its account and tools. Package structure was checked; live invocation across hosts has not been tested.

## Rebuild the download

Run `python3 scripts/package.py` from the repository. Use `python3 scripts/package.py --check` to validate that the committed download matches the skill source.

## Related skills

These are optional companion tools, not installed automatically. Live Figma actions need a supported client, the relevant tool access, and permission on the file.

- [Figma Web Designer](https://github.com/nikbearbrown/figma-webdesigner): Audit and wireframe a website, then hand approved designs to a coding assistant.
- [Figma App Designer](https://github.com/nikbearbrown/figma-appdesigner): Design mobile or app screens and map task, error, empty, and recovery states.
- [Figma Data Visualization](https://github.com/nikbearbrown/figma-data-visualization): Build editable charts and dashboards with checked metrics and denominators.
- [Figma to Infographics](https://github.com/nikbearbrown/figma-to-infographics): Turn sourced evidence into an editable visual explanation.
- [Figma Slides](https://github.com/nikbearbrown/figma-slides): Build native, editable presentation decks with a presentation-rule check.
- [Figma to Flowchart](https://github.com/nikbearbrown/figma-to-flowchart): Map workflows, schemas, and agent relationships in FigJam or Mermaid.
- [Figma to Godot](https://github.com/nikbearbrown/figma-to-godot): Hand Figma frames and variables to Godot as UI scenes and themes; check what carries over.

For guided practice, see the [Figma workshops](https://github.com/nikbearbrown/figma-workshops). For the semester course, see [Design Engineering](https://github.com/nikbearbrown/design-engineering).
