# stevesibilia-plugins

Claude plugins by Stefano Sibilia. The repository is the `stevesibilia` plugin marketplace and ships two plugins:

- `rpg-prep`: a pre-session toolkit for tabletop RPG game masters, seven skills.
- `essentials`: general-purpose skills for any task. Today it holds `scrittura-italiana`, which every RPG skill applies, so `rpg-prep` declares `essentials` as a dependency.

Eight skills:

| Skill                    | What it does                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| ------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `enhanced-avventure-rpg` | Session prep as situations, never PC scripts, in an Italian document built to be looked up at the table. Three shapes: classic (self-contained scenes, clock, clue tracker), open world (places, NPC motives, a calendar of what happens if nobody acts, revelations, challenges) and «a braccio» (the essentials for improvising). Works in an RPG Promptbook project or on a file, and has a Not the End reference. Ships `scripts/controlla.py` to check a file                                                                                                                                                                                                      |
| `revisione-avventura`    | Adversarial review of an adventure or a campaign. Picks the adventure's shape first, then attacks it with the right questions: clue paths, scenes and climax for a classic one; reachable places, paths to each revelation, calendar, motives and endings for open world and «a braccio». For every shape: logic, the golden rule, read-aloud texts that give too much away, pacing, and four simulated tables (methodical, impatient, lateral, uninterested). Reads a Promptbook project, a file or pasted text. Verifies each finding, reports in the chat with severity and root cause, then brainstorms fixes one question at a time. Does not rewrite the document |
| `campagna-rpg`           | Campaign and arc story design, the layer above a session: premise, world truths, fronts with clocks, factions, PC hooks, arcs as functions, possible endings, thread tracker. Writes a campaign project in RPG Promptbook, or a Joplin note «Campagna: <nome>» when Promptbook is not connected; `enhanced-avventure-rpg` reads it. Ships `scripts/controlla.py`                                                                                                                                                                                                                                                                                                        |
| `cronaca-di-sessione`    | Turns a session recap into an in-world chronicle in the style of medieval travel accounts, with a chronicler fitted to the milieu                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `scrittura-italiana`     | In `essentials`. Italian writing rules applied by every other skill: no em or en dash, Italian punctuation and quotes                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `suno-prompt-creator`    | General-purpose Suno prompts: songs, themes, jingles, lyrics with structure tags                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `atelier-prompts`        | Scene, place or NPC → image prompts in full sentences, written to the Promptbook board, made with Atelier after asking, or ready to paste; campaign style consistency                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `suno-prompts`           | Scene mood → ready-to-paste Suno prompts (v5.5), session cue types, campaign sonic identity                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |

The skills chain: `campagna-rpg` plans the campaign in a Promptbook project, or in a Joplin note as the fallback; `enhanced-avventure-rpg` reads it, with GDR Archive, to prepare each session, and writes the adventure in a Promptbook project or a file, with `visual:` and `mood:` fields in the appendix; `revisione-avventura` attacks the result before the table does; `atelier-prompts` and `suno-prompts` consume them. The PDF for the table is made in Promptbook, with its PDF button: no skill lays out a file.

## Install

The repository is a Claude plugin marketplace. On claude.ai, the desktop app or Cowork: **Customize → Plugins → Add marketplace**, enter `Stevesibilia/stevesibilia-plugins`, install `essentials` and `rpg-prep`, turn on **Sync automatically**. In Claude Code:

```
/plugin marketplace add Stevesibilia/stevesibilia-plugins
/plugin install rpg-prep@stevesibilia
```

Claude Code installs `essentials` with `rpg-prep`, because `rpg-prep` depends on it.

[INSTALL.md](INSTALL.md) has the details and a zip fallback for claude.ai.

## Eval coverage

Which eval in `evals/evals.json` covers which skill and shape. «None» marks a gap. The evals are prompts with an expected output, to run with a model by hand; the release workflow runs only the unit tests in `tests/`.

| Skill                    | Shape or case                                                | Evals |
| ------------------------ | ------------------------------------------------------------ | ----- |
| `enhanced-avventure-rpg` | Classic, written from a premise                              | 4     |
| `enhanced-avventure-rpg` | Classic, an existing adventure restructured                  | 5     |
| `enhanced-avventure-rpg` | Open world, Not the End one-shot                             | 11    |
| `enhanced-avventure-rpg` | Open world, real case                                        | 14    |
| `enhanced-avventure-rpg` | «A braccio», Not the End one-shot                            | 12    |
| `enhanced-avventure-rpg` | «A braccio», read-aloud texts added to an existing adventure | 15    |
| `revisione-avventura`    | Classic                                                      | 8     |
| `revisione-avventura`    | Open world                                                   | 16    |
| `revisione-avventura`    | «A braccio»                                                  | None  |
| `revisione-avventura`    | Campaign                                                     | 9     |
| `campagna-rpg`           | New campaign                                                 | 6     |
| `campagna-rpg`           | Update after sessions                                        | 7     |
| `atelier-prompts`        | Prompts in the chat                                          | 2     |
| `atelier-prompts`        | Prompts on the Promptbook board                              | 13    |
| `suno-prompts`           | Session music                                                | 3     |
| `suno-prompt-creator`    | Any                                                          | None  |
| `cronaca-di-sessione`    | Any                                                          | None  |
| `scrittura-italiana`     | Any                                                          | None  |

## Layout

```
.claude-plugin/marketplace.json    marketplace manifest
plugins/rpg-prep/
  .claude-plugin/plugin.json       plugin manifest, depends on essentials
  skills/*/SKILL.md                the seven RPG skills (+ references/, scripts/)
plugins/essentials/
  .claude-plugin/plugin.json       plugin manifest
  skills/*/SKILL.md                general-purpose skills (scrittura-italiana)
archive/skills/                    superseded skills, kept for reference
docs/similar-skills.md             similar skills found online, and what was borrowed
evals/                             eval prompts and expected outputs
tests/                             unit tests of the check script, run before each release
dist/                              zips built by CI on each tag (fallback for claude.ai)
```
