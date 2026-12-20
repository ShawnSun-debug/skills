---
name: readme
description: "Write, rewrite, audit, or visually upgrade a repository README. Use whenever the user wants a README written or fixed, says it reads like a machine wrote it, wants a project front page that sounds like a person, needs the right structure for its audience (OSS, personal, internal, config folder), wants a hero image, badges, SVG, or diagrams for the front page, or asks to check a README for broken commands, dead links, or stale claims. Chinese triggers — 写 README、改 README、README 不像人写的、README 太丑、美化 README、README 检查。"
---

# README

One entry for the repository front page: which README this is, how it sounds like a person, how the visual layer works, and what gets verified before it ships.

## Calibration

This assumes a model that already handles the mechanics: heading order, fenced blocks, link syntax, not stacking walls of text. Those are not repeated here. What follows is the part that actually gets decided wrong, because a README fails on judgment, not on syntax.

Two consequences worth holding onto:

- **Length is a symptom.** A README gets long when nobody decided who it was for. Fix the audience first and the length follows.
- **The reader is deciding whether to trust the author.** Everything below is in service of that decision, not of "looking complete".

## Step 0 — Which README is this?

| Audience | What earns its place | Template |
|---|---|---|
| OSS users + contributors | install, usage, why it beats the alternative, contribute path, license | `references/templates/oss.md` |
| Personal / portfolio | what it does, why it was built, stack, what was learned, real screenshots | `references/templates/personal.md` |
| Internal team | setup, architecture, runbook, who owns it, how it breaks | `references/templates/internal.md` |
| Config folder | what lives here, why, how to extend it | `references/templates/xdg-config.md` |

Same sentences are wrong across these rows. A personal repo that pads itself with a contributing guide looks naive; an OSS repo with no install path is dead on arrival. If the audience is not obvious from the request, ask one question rather than guessing: who opens this first, and what are they trying to do.

## The spine

Order matters more than coverage. Every README answers, in this order, without detours:

1. **What is this** — one sentence a stranger understands.
2. **Shortest working path** — the smallest real command. Alternatives come after the one that works.
3. **A quickstart that proves the pitch** — the thing the first paragraph claimed, demonstrated in under a minute.
4. **Progressively deeper sections** — each assumes the previous one. Deep reference moves to `docs/` and gets linked.
5. **Development and license** — compressed; the contributor detail belongs in `CONTRIBUTING.md`.

Failure modes this order prevents: a feature wall before a single sentence of what the thing is, three install variants where the reader needed one, a badge farm doing the work the first paragraph should do, "coming soon" standing in for a shipped feature, and changelog language ("now supports", "new in 3.2") describing a tool that only has a present tense.

Target length: under 250 lines for a tool or library, under 350 for something with a visual tour. Over that, it is almost always two READMEs in a trench coat.

## Voice — how it ends up sounding human

Full pattern list with edits: `references/voice.md`. The three moves that carry most of the weight:

- **Specificity no stranger could invent.** A measured number, a known limitation, the reason the obvious design was rejected, the bug that stayed open for a month. One of these outranks ten adjectives. A README reads as human when it contains a fact only the author could know.
- **Say who it is not for.** The strongest trust signal in the genre, and the one almost nobody writes. Readers stop looking for the catch once the author names it.
- **Give the failure, not the advice.** "If you see `EACCES` here, the cache dir is root-owned" beats "make sure permissions are configured correctly". The advice is unfalsifiable; the error is useful.

When editing an existing README instead of writing one: make the minimum effective change, keep the author's own cadence, humor, and bluntness, and do not flatten distinctive lines into tidy generic prose. If asked to detect rather than rewrite, name the pattern and quote the line; do not score the text or guess who wrote it.

## Visual layer

Markdown is the content layer, SVG is the layout system, generated raster is an optional ingredient. Decide scope before touching anything: a full README pass, or assets only. If unclear, ask once, compactly. Asset-only means the README stays byte-for-byte unchanged unless the user later approves embedding.

Constraints that bite in practice, all GitHub-specific:

- Sanitized SVG: no external requests, no scripts, no filters that break rendering. Assume anything fetched at view time is gone.
- Dark mode is not automatic — serve both themes with `prefers-color-scheme`, or design something that survives either background.
- Cap the rendered width; a hero that requires horizontal scrolling on a laptop reads as broken.
- Alt text carries the meaning when images fail. If the README stops making sense with images off, the visual is doing content's job.
- A hero must be unusable for another project. If removing the repo name leaves a reusable template, the design is decoration.
- Motion is opt-in, never the default. An animated GIF is the only reliably animated vehicle; keep the SVG as the editable source.

Read `references/visual-direction.md` for theme derivation and `references/content-architecture.md` for what the first screen has to deliver. For asset production: `svg-production.md`, `github-readme-canvas.md`, `project-native-hero.md`, `motion-production.md`, `hybrid-svg-production.md`.

Before publishing anything public: strip absolute local paths, private project names, raw logs, benchmark transcripts, and credentials. Report the exclusions instead of asking whether they should ship.

## Verification gates

Do not report a README as done until these pass. Run them; do not eyeball them.

1. **Every command runs.** Execute the quickstart, or validate flags against real `--help` when it needs credentials or hardware. Fix the README, never the transcript.
2. **Every sample compiles or typechecks** against the current API, in a scratch file in the repo's own toolchain.
3. **Every relative link resolves** inside the repo; external links return non-404; badges render.
4. **No hardcoded versions or stale minimums.** Read the real floors from `package.json` / `go.mod` / `Package.swift`.
5. **Nothing true was deleted.** A removed fact is either already in `docs/`, moved there in the same change, or genuinely obsolete (say which).
6. **The first task is finishable from the file alone.** Read it as the target reader, no outside knowledge.
7. **The diff is shorter or clearer, not merely decorated.**

## Editing discipline

- Preserve unrelated user changes. Start read-only.
- Never commit, push, open a PR, or publish assets unless explicitly asked.
- When a fact conflicts with what the README claims, check the repository before believing either one.

## Reference map

| File | Read when |
|---|---|
| `references/voice.md` | writing or editing prose, removing machine tics, Chinese copy rules |
| `references/art-of-readme.md` | wanting the canonical argument for why READMEs work (536 lines) |
| `references/standard-readme-spec.md` | conforming to the standard-readme spec |
| `references/templates/` | starting a README for a specific audience |
| `references/examples/` | needing a maximal or minimal shaped example |
| `references/visual-direction.md` | choosing a visual theme from the project itself |
| `references/svg-production.md` | hand-writing the SVG for a hero or section header |
| `references/content-architecture.md` | sequencing copy on the first screen |
| `scripts/audit_readme.py` | auditing an existing README mechanically |
| `scripts/render_motion_gif.py` | producing an opt-in animated asset |

## Keeping this file lean

This skill is written for current-generation models on purpose. Do not add back the rules that are already respected by default: heading hierarchy, fenced code blocks, "avoid walls of text", "no emoji in headings", sentence length, "show don't tell". Adding them dilutes the parts that carry signal.

The test before adding a rule: would a competent model get this wrong without being told? If no, leave it out.
