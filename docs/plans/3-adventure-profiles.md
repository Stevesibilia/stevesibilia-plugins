# Adventure profiles, Promptbook workflow, Not the End reference

Plan for `Stevesibilia/stevesibilia-plugins#3`, change 1 of 5. Branch `feat/3-adventure-profiles`. Tracker: control-room plan p133, change `p133.c5`.

## Goal

`enhanced-avventure-rpg` writes one shape today: the classic investigation with scenes, a clock and a clue tracker. It never mentions RPG Promptbook, where the owner's adventures live, or Not the End, the system the owner runs most.

After this change the skill writes three shapes, picks the right one, works inside a Promptbook project, and knows Not the End well enough to write a correct challenge.

The owner's words on the aim: the skill must be able to create adventures correctly. He writes mostly open-world and «a braccio» one-shots for Not the End. Kulthos, Vileborn, Coriolis and Outgunned adventures must not get worse.

## Decisions

1. **Three profiles, one file each.** `classico` (scenes, clock, clue tracker), `open-world` (places, NPC motives, a calendar of what happens if nobody acts, revelations with several paths, challenges) and `a-braccio` (the open-world list cut to its core). Reason: the owner named these as the shapes he writes. Each profile is a reference file, so `SKILL.md` stays short and only the chosen profile is loaded.
2. **`SKILL.md` keeps only what holds for every profile:** the golden rule, the workflow, how to pick a profile, and the writing principles that do not depend on the shape. Everything about scenes, the clock, the clue tracker and the three-clue rule moves to `references/profilo-classico.md` with no change of substance. Reason: today these rules force an open-world adventure into scenes and clues.
3. **The Promptbook template wins over the profile.** When the adventure is a Promptbook project, the skill reads the project's template (`get_template`) and writes the sections, scene fields, ids and callouts that template declares. The profile files describe intent and content; the template names the parts. A section the profile wants and the template lacks cannot be added through the connector, which refuses a new heading of the same level inside a section edit (measured in rpg-promptbook at 1a9c00d). The skill says which parts are missing and proposes update_project_template when a newer version of the project's own template declares them, and otherwise asks the master to add the headings in the app, then fills them; a different template needs a new project, which the master decides. The skill never changes a template unasked. Reason: the owner said Promptbook must support the work, not cage it, and templates already differ per project.
4. **Picking a profile without a project:** ask when unclear. Defaults: Not the End gives `open-world`; a request for light prep or «a braccio» gives `a-braccio`; investigation systems with published mysteries (Kulthos, Il Richiamo di Cthulhu) give `classico`.
5. **One document format: Promptbook's.** Every profile writes a YAML front matter header (`titolo`, `sottotitolo`, `sistema`, `formato`, `durata`, `giocatori`, `ambientazione`, `tempi`, `linguetta`, `autore`) instead of `# Titolo` plus bold lines, and callouts instead of plain quotes: `> [!leggi]` for read-aloud, `> [!documento] Titolo` for a handout, `> [!riquadro] Titolo` for a box, `> [!riquadro|laterale] Titolo` for a side note. `sistema` is always filled. Reason: all four of the owner's real documents already use this form, and the old form is what two tools mis-read. A plain Markdown viewer shows a callout as a quote, so files outside Promptbook lose nothing.
6. **Read-aloud is 45 to 80 words** (not «2-4 frasi») and exists for scenes, places and challenges. It holds only what is perceived: no name or fact the characters do not know, no emotion or action of theirs. «Voi» is allowed for perception only. Reason: the owner's real texts run 40 to 95 words; the published Not the End challenges run 45 to 85.
7. **Pregenerated characters depend on the system and are written on request for Not the End.** The rule «legame, segreto, domanda aperta» stays for the classic profile and for support-cast one-shots. For Not the End a pregenerated hero follows the manual's creation only (see the reference in task group 3). In every case they remain player characters under the golden rule.
8. **Not the End gets its own reference, `references/sistema-not-the-end.md`.** It gives structure, scales and page numbers, and never reproduces the manual's text (the books are CC BY-NC-SA; the skill cites, it does not copy).
9. **Vocabulary follows the system.** In a Not the End document write «eroi» and «narratore», never «PG» and «master»; the reactions table opens with «Se gli eroi…». Other systems keep their own terms. Inside the skill's own instructions «PG» and «master» stay.
10. **In Promptbook the app's checks replace the script.** After writing, the skill calls `get_outline` and reads the errors and warnings per section. `controlla.py` is only for a file outside Promptbook.
11. **`controlla.py` becomes profile-aware** (details in task group 4). Reason: it fails three valid adventures out of four today, and cannot see a missing read-aloud in an open-world document.
12. **Joplin stays as a fallback only.** Context comes first from Promptbook (brainstorm log, seed and inspiration, research notes, the campaign project) and GDR Archive. The line about the Joplin note «Campagna: <nome>» stays, after those. Delivery: Promptbook when a project exists or the master wants one, otherwise a file. Reason: the owner retired Joplin for adventures; `campagna-rpg` still writes there until a later change.
13. **Challenges in today's Promptbook have no id.** Under «Sfide» a challenge is `### <Nome>`, cited from a place as `→ Sfide: <Nome>` (the marker is the template's). An id such as `S1.` in the heading breaks the reference: Promptbook cuts a reference at the first «. ». Ids come with a later Promptbook change. Also, the synopsis section must be the first section, so «Voce d'apertura» goes right after «Dettagli dell'indagine». Both facts were measured against `promptbook-format` on 2026-12-31.
14. **The skill no longer offers impagina-avventura at delivery:** Promptbook makes the PDF, and the owner retires that skill in a later change.

## Rejected

- **A profile per game system.** Shapes and systems are independent: a Kulthos adventure can be open world.
- **Dropping `controlla.py` now.** Files outside Promptbook still need a check, and `revisione-avventura` calls it.
- **Copying the connector's tool instructions into the skill.** The Promptbook MCP server sends them; the skill names the steps and points there, so the two cannot drift.
- **Shipping a Promptbook template JSON in the skill.** Templates are the owner's account data and change through the app.

## Not touched

`revisione-avventura`, `impagina-avventura`, `campagna-rpg`, `cronaca-di-sessione`, the three prompt skills, `plugins/essentials`, `INSTALL.md`, the release workflow. Later changes of #3 cover them. Do not fix them here, even where they are wrong.

## Files

All under `plugins/rpg-prep/skills/enhanced-avventure-rpg/` unless a path says otherwise.

| File                                          | Action                                                                                                              |
| --------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| `SKILL.md`                                    | rewrite per decisions 2 to 13; new `description`                                                                    |
| `references/modello.md`                       | rename to `references/profilo-classico.md`; add the skeleton steps moved out of `SKILL.md`; apply decision 5        |
| `references/esempio.md`                       | rename to `references/esempio-classico.md`; apply decision 5 to its header and callouts, no other change of content |
| `references/profilo-open-world.md`            | new                                                                                                                 |
| `references/profilo-a-braccio.md`             | new                                                                                                                 |
| `references/esempio-open-world.md`            | already on the branch, written by the architect. Do not edit its content                                            |
| `references/sistema-not-the-end.md`           | new                                                                                                                 |
| `references/promptbook.md`                    | new                                                                                                                 |
| `scripts/controlla.py`                        | profile-aware                                                                                                       |
| `tests/test_controlla.py` (repository root)   | new, `unittest`, standard library only                                                                              |
| `evals/evals.json`                            | two new evals, ids 11 and 12; update the expected output of 4 and 5 where decision 5 changes it                     |
| `plugins/rpg-prep/.claude-plugin/plugin.json` | version `0.8.0`; description mentions the profiles                                                                  |
| `README.md`                                   | the `enhanced-avventure-rpg` row and the «skills chain» paragraph                                                   |

Update every link to the renamed files. `grep -rn "modello.md\|esempio.md" plugins evals README.md docs` must show only the new names, apart from `campagna-rpg`'s own `references/modello.md` and `references/esempio.md`, which are different files and stay.

## Content of the new references

Write them in Italian and apply `scrittura-italiana` (no em or en dash, «» quotes). Wording is yours; the content below is fixed.

### `profilo-open-world.md`

The sections, in this order, with what each holds. `esempio-open-world.md` shows every one of them; point to it.

1. **Dettagli dell'indagine.** Three numbered fields: «Di cosa parla» (with when to use it), «Dove si svolge», «Quali tematiche esplora» (2 to 4 bullets). 60 to 180 words.
2. **Voce d'apertura** (optional). A first-person monologue of one character, signed with name and role. 70 to 135 words. It may be read to the players.
3. **Contesto.** Prose, not lists, under short `###` titles: the situation, what is really going on, who brings the case to the characters, who gains and who loses. As long as it needs. For each NPC who matters, a side note (`> [!riquadro|laterale] Nome`) of 25 to 60 words on looks and manner.
4. **PNG: moventi e scopi.** A table: PNG, Vuole, Teme, Che cosa farà. This is what lets the narrator improvise; every NPC who can act on the story has a row.
5. **Se nessuno interviene.** A table by time: Quando, Che cosa accade, Che cosa si nota. These are the fixed points of the story: they depend on NPCs, never on the characters' choices.
6. **Rivelazioni e colpi di scena.** A table: #, Rivelazione, Strade per arrivarci. Each revelation has at least two ways in, pointing at places and challenges. No clue tracker and no minimum of three clues.
7. **Punti di partenza.** Where the characters can begin, and a table of rumours marked vera, vera a metà or falsa.
8. **Luoghi.** `### L1. Nome` each: read-aloud; «Che posto è»; «In gioco»; «Chi c'è» (with `→ Sfide: Nome` for a challenge found here); «Cosa si può scoprire»; «Come cambia nel tempo» when the calendar touches it; a reactions table when useful. Minor tests of the place go in a side note (`> [!riquadro|laterale] Prove`), not in a challenge.
9. **Sfide.** One `###` each (see decision 13): read-aloud; «Dove»; «Difficoltà e pericolo delle prove» (a list, one action per line, with its reason and its exceptions); «Possibili sventure»; «Possibili complicazioni»; «Approfondimenti» (prose: what the NPC knows, wants and does under pressure); one side note titled «Obiettivi», «Informazioni» or «Conseguenze». A full challenge for what matters; a side note in the place for the rest.
10. **Come può finire.** Outcomes and what causes them, including what happens if nobody acts. No climax scene.
11. **Optional, at the end:** «Tratti, risorse e nomi suggeriti»; «Pregenerati» (on request); «Storico e inventato» for an adventure built on a real case (two short lists: what is historical, what is invented). «Appendice: immagini e musica» as in the classic profile, under the place's heading.

Also state: the golden rule applies unchanged; no scene order, no climax, no clue tracker; places are found from starting points, rumours and other places, so every place must be reachable from at least one of them.

For systems other than Not the End the same sections hold; «Sfide» becomes the section for threats or opponents in that system's terms, with the system's own sheet fields.

### `profilo-a-braccio.md`

The open-world list cut to: Dettagli, Contesto (short), PNG: moventi e scopi, Punti di partenza, and a few places or challenges. Everything else is optional. Say what it is for (a one-shot run mostly by improvising) and what it must still have: every NPC's motive, at least one read-aloud to open, and no character actions.

### `sistema-not-the-end.md`

Facts to state, with these page references. «Core» is _Not the End, Manuale di gioco_ (2020); «Echoes» is the Echoes compendium; «Black Dahlia» is the _NtE Stories_ module. Do not quote the books beyond a heading or a label.

- **Terms** (Core pp. 18-19, 59-60): token, sacchetto, eroe, narratore, tratto, prova, estrarre, successo, complicazione, sventura, adrenalina, confusione, uscire di scena, sfida, obiettivo, profondità, lezione, cicatrice.
- **Difficulty** (Core p. 114): facilissimo 1, facile 2, normale 3, difficile 4, difficilissimo 5, quasi impossibile 6; «impossibile» is an automatic failure and has no number. The number is the count of negative tokens added to the bag.
- **Danger** (Core p. 115): per niente pericoloso (no number), poco 4, abbastanza 3, molto 2, moltissimo 1. The number is how many negative tokens drawn take the hero out of the scene. The published adventures also write «estremamente pericoloso» for 1.
- **How to write a test:** in a sentence, as the books do: «entrare di nascosto è difficile (4 b) e abbastanza pericoloso (esci di scena estraendo 3 b)». «b» stands for the token. An exception goes in the same sentence: «Diventa facile (2 b) se…». The word and the number must agree with the scales above.
- **Structure of a challenge** (Echoes pp. 89-91 and the investigations from p. 104; Core pp. 119-121 for the five questions): the fields of point 9 above.
- **Objectives and depth** (Core p. 131): bassa 1-3 successes, media 4-6, alta 7-10.
- **Sfida avanzata** (Core pp. 126-127): one or two special ways to spend or draw tokens; use it for the final confrontation only when it adds something.
- **Hero creation, for pregenerated heroes** (Core pp. 27-28): a sentence that describes the hero; one archetipo, three qualità, four abilità; three to five risorse; a name; and the sheet's box «Per cosa sono disposto a rischiare?». Nothing else: no bond, no secret, no open question.
- **Suggested traits, resources and names** (as in Black Dahlia pp. 14-15): lists by archetipi, qualità, abilità; risorse; nomi.
- **Preparing a mystery** (Echoes pp. 84-87, Black Dahlia p. 6): no clue is hidden behind a test; a timeline of events that happen whatever the heroes do; several culprits, suspects, places and false leads.
- **What the published adventures do not have, and the owner keeps anyway:** the motives table, the calendar, the revelations with paths.

### `promptbook.md`

Steps, naming the connector's tools. Tell the reader that the Promptbook MCP server sends the detailed instructions and that they win over this file.

1. Find or create the project (`list_projects`, `get_project`, `create_project`).
2. Before inventing: `get_brainstorm_log`, `get_inspiration`, `list_research`.
3. `get_template` for the project's template: its sections, scene fields, id prefixes, callouts and reference marker decide the names (decision 3).
4. Write by section: `read_document`, then `replace_section` with the hash read, `edit_section` for a small change, `replace_sections` for several, `add_scene` for a new scene or place. Keep the column marks (`{principale}`, `{laterale}`) on headings and labels that have them.
5. Check with `get_outline`: report errors and warnings to the master as information. Checks never block an edit.
6. Decision 13: challenges without id; «Voce d'apertura» after the synopsis section.
7. At the end `add_brainstorm_entry` (ideas, decisions, rejected ideas with why, open questions) and `add_todo` for what is left. Never tick a to-do item, never rewrite a seed that has text.
8. Image and music prompts belong to the board (`get_board`), not to this skill.

Read the tools' own descriptions before writing this file (they are deferred tools named `mcp__claude_ai_promptbook__*`; load schemas with the tool search). Do not call any tool that writes: it is the owner's live account.

## `controlla.py`

- **Interface:** `controlla.py <file> [--profilo classico|open-world|a-braccio]`. Exit code as today.
- **Detection without the flag:** a `## Luoghi` section gives `open-world`; a `## Scene` section together with a `## Indizi` section that holds at least one table row gives `classico`; anything else gives `a-braccio`. Print the profile used on the first line.
- **Input forms accepted in every profile:** YAML front matter or the old `# Titolo` header; a column mark (`{principale}` or `{laterale}`) after a heading or a bold label is ignored when matching names; read-aloud is a `> [!leggi]` callout, and in `classico` also a plain quote (old documents).
- **Every profile, errors:** forbidden dashes; a bold field with no blank line before it; `visual:` or `mood:` outside the appendix.
- **`classico`:** every check it has today, unchanged in result for a document in the old form.
- **`open-world`, errors:** no place under «Luoghi»; no section whose name starts with «PNG». **Warnings:** a place or a challenge without read-aloud; read-aloud under 40 or over 95 words; a challenge without «Difficoltà e pericolo»; no «Se nessuno interviene»; no «Rivelazioni»; `sistema` empty; «PG» or «master» in a document whose `sistema` is Not the End; a Not the End test whose word and number disagree with the scales (for example «difficile (3 b)»).
- **`a-braccio`:** the common errors; warnings for an empty `sistema` and for no section whose name starts with «PNG».
- `SKILL.md` tells Claude to pass `--profilo`, since it knows which profile it wrote.

## Risks

- **A classic document passes because it was detected as `a-braccio`.** Expected for a file that lost its «Indizi» table; the explicit flag covers it. Do not add heuristics beyond the three rules above; report a case that seems wrong.
- **The owner's real adventures are unpublished and the repository is public.** Never copy any of their text into the repository, a test, an eval or a commit message. Tests use `references/esempio-classico.md`, `references/esempio-open-world.md` and short invented snippets built inside the test.
- **A rename breaks a link** in another skill or in `evals/`. The grep in «Files» is the check.
- **Something in this plan contradicts the code or a file you read.** Ask the architect; do not work around it.

## Tasks

Each group is one commit and leaves `python3 -m unittest discover -s tests` green from the repository root.

### 1. Classic profile and format

- [x] 1.1 Rename `modello.md` and `esempio.md`; fix every link
- [x] 1.2 `profilo-classico.md`: add the skeleton steps moved from `SKILL.md`; front matter header and callouts (decision 5); read-aloud length (decision 6)
- [x] 1.3 `esempio-classico.md`: header to front matter, quotes to callouts, nothing else

### 2. Open-world and a-braccio profiles

- [x] 2.1 `profilo-open-world.md`
- [x] 2.2 `profilo-a-braccio.md`

### 3. Not the End and Promptbook references

- [x] 3.1 `sistema-not-the-end.md`
- [x] 3.2 `promptbook.md`

### 4. The check script

- [x] 4.1 `controlla.py`: flag, detection, accepted input forms
- [x] 4.2 Open-world and a-braccio checks
- [x] 4.3 `tests/test_controlla.py`: both examples give zero errors; a classic document with two clues for a revelation fails; an open-world document with no place fails; a wrong Not the End number warns; a column mark does not hide a section

### 5. The skill

- [x] 5.1 `SKILL.md` body: golden rule, pregenerated characters (decision 7), workflow with profile choice and Promptbook, common writing principles, checks, delivery
- [x] 5.2 `description`: says it writes classic, open-world and «a braccio» adventures, in Promptbook or as a file, for any system including Not the End; keeps the Italian trigger phrases and adds «avventura open world», «one-shot a braccio», «indagine per Not the End»
- [x] 5.3 `SKILL.md` is at most 130 lines

### 6. Evals, version, README

- [x] 6.1 `evals/evals.json`: id 11, an open-world Not the End one-shot from a short premise; id 12, an «a braccio» one-shot. Expected outputs name the sections, the challenge fields, the scales, «eroi» and «narratore», no clue tracker, read-aloud length
- [x] 6.2 `plugin.json` to `0.8.0`
- [x] 6.3 `README.md`

### 7. Verify and hand back

- [x] 7.1 `python3 -m unittest discover -s tests`
- [x] 7.2 `controlla.py` on both examples: zero errors each
- [x] 7.3 The five real adventures, outside the repository (see below): zero errors each
- [x] 7.4 `grep -rn "—\|–" plugins/rpg-prep/skills/enhanced-avventure-rpg` shows only the lines that name the forbidden characters
- [x] 7.5 Format the Markdown you touched with `npx --yes prettier@3 --write <files>`, then rerun 7.1 and 7.2
- [x] 7.6 Hand back with the literal output of 7.1 to 7.4

## Verification on real adventures

The owner's five adventures are in `/home/steve/miglioramenti-avventure.zip`, folder `pacchetto-miglioramenti/casi/`. Extract the zip into a new empty folder under your scratch directory, never inside the repository, and run Python with `-I`. Expected with detection: `dispersi.md` and `dispersi-prima.md` as `open-world`, `senza-titolo-kulthos.md` as `classico`, zero errors for all five. `dispersi-prima.md` must show more read-aloud warnings than `dispersi.md`. Before this change the script printed: Dispersi 9 errors, Fair Play 7, Il Brevetto 16, Kulthos 0.

The architect checked `esempio-open-world.md` against today's Promptbook with a draft of the open-world template: zero errors, zero warnings, and the PDF builds.
