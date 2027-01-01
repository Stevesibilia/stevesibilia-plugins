# Review for open shapes; review and campaign in Promptbook

Plan for `Stevesibilia/stevesibilia-plugins#3`, change `p133.c9` of control-room plan p133. Branch `feat/3-review-open-shapes`.

## Goal

`revisione-avventura` attacks a classic investigation: scenes, a count of clues, a climax. On an open-world or «a braccio» adventure most of its questions do not apply and the ones that matter are missing. It reads a file, a Joplin note or pasted text, and does not know RPG Promptbook, where the owner's adventures live. `campagna-rpg` still saves the campaign in a Joplin note, while Promptbook has campaign projects with their own template.

After this change the review attacks each shape with the right questions and works on a Promptbook project, and the campaign skill writes a Promptbook campaign project first, with Joplin as the fallback.

## Decisions

1. **The review picks the shape before it attacks,** the same way `enhanced-avventure-rpg` does: the Promptbook template when there is a project («Luoghi» is open world, «Scene» with «Indizi» is classic), else the document's own sections. It says which shape it chose in the report's first line.
2. **`references/attacchi-avventura.md` keeps what holds for every shape** (logic and causality, the golden rule, pace, coherence with the campaign) **and the classic questions move under a heading of their own.** A new file `references/attacchi-open-world.md` holds the open questions; «a braccio» uses the same file, with the questions that need a section it does not have left out.
3. **The open-world attacks, at least these:**
   - Is every place reachable from a starting point, a rumour or another place?
   - Does every revelation have at least two ways in, and does none pass only through a successful test?
   - What happens if the characters ignore the calendar? Does each row give a signal they can notice from elsewhere, and does the last row say how it ends without them?
   - Can each NPC's motive carry an improvised scene: is «Vuole», «Teme» and «Che cosa farà» enough to answer a question nobody prepared?
   - Does each challenge say what the world does (complications), never what a character does?
   - Do the endings follow from causes in the document, including the one where nobody acts?
   - False rumours: does each lead somewhere playable, not to a dead end?
4. **One attack for every shape, because it already proved useful: does a read-aloud text give away something the characters do not know?** A name, a fact, a motive, an emotion or an action of theirs. It goes in the common part.
5. **The map of step 2 follows the shape.** For open shapes: the calendar as the timeline, who knows what, the graph of places (how each is reached), the graph of revelations (paths), and each NPC's plan. No clue graph and no scene graph.
6. **The simulated tables stay for every shape;** `references/tavoli.md` gains one line per table on what to watch in an open world (for example the table that goes straight to the last place, or never leaves the first).
7. **In Promptbook the review reads and does not write the document.** It reads the brainstorm log, the document (`read_document`) and the app's checks (`get_outline`) in place of `controlla.py`. The report still goes in the chat. At the end it writes one brainstorm entry (`add_brainstorm_entry`) with the decisions taken, the rejected ideas and the open questions, and offers to add the agreed fixes as to-dos (`add_todo`). It never ticks a to-do and never edits a section unless the master asks; then it uses the producing skill and the section tools.
8. **`campagna-rpg` writes a Promptbook campaign project first.** When the Promptbook tools are there: find or create the campaign project (`list_projects`, `create_project` with the campaign kind), read its template (`get_template`) and write the sections that template declares, by section, as `enhanced-avventure-rpg/references/promptbook.md` describes; the skill points to that file instead of copying it. Where the skill's own sections and the template's differ, the template's names win and content with no home is reported to the master, not dropped. Joplin stays as the fallback when Promptbook is not connected or the master asks for it.
9. **`enhanced-avventure-rpg` step 1 follows:** it reads the campaign from the Promptbook campaign project first and the Joplin note «Campagna: <nome>» only when there is no such project.
10. **No change to the campaign's content model** (fronts, arcs, clocks, threads, endings) and none to `controlla.py` of either skill.

## Departures accepted in review

- **Shape rule:** a section the template marks optional counts only when the document fills it, and a `formato` saying «a braccio» wins (decision 1).
- **Content without a section of its own:** where the built-in campaign template has an equivalent, the skill says where the content goes; only the fronts table of «A colpo d'occhio» and «Controllo» are reported as having no home (decision 8).
- **New file** `campagna-rpg/references/campagna-in-promptbook.md` for what differs from `promptbook.md`.
- **Campaign check:** the app does not check campaigns, so the skill runs `controlla.py` on a temporary file before writing the sections.
- **One extra commit** sharpening two severity rules after a trial review of the new eval.

## Rejected

- **Writing the review report into the document or a research note.** The document is the master's; the chat and the brainstorm log are where decisions are kept.
- **A separate review skill for open shapes.** One skill, one procedure, attacks by shape.

## Tasks

### 1. Review

- [x] 1.1 Plan committed on the branch.
- [x] 1.2 `revisione-avventura/SKILL.md`: steps 1, 2, 3 and 6 per decisions 1, 5 and 7; the description names open-world and «a braccio» adventures and Promptbook.
- [x] 1.3 `references/attacchi-avventura.md` reorganised and `references/attacchi-open-world.md` written (decisions 2 to 4).
- [x] 1.4 `references/tavoli.md` and `references/rapporto.md` updated (decisions 1 and 6).

### 2. Campaign

- [x] 2.1 `campagna-rpg/SKILL.md` and its references: Promptbook first, Joplin as fallback (decision 8). Read the built-in campaign template with `list_templates` and `get_template` before writing, and list in the hand-back every section of the skill's model that the template lacks.
- [x] 2.2 `enhanced-avventure-rpg/SKILL.md` step 1 (decision 9).

### 3. Evals, docs, version

- [x] 3.1 `evals/evals.json`: one eval reviewing an invented open-world adventure with three planted faults (an unreachable place, a revelation with one path, a read-aloud that names the culprit); the file goes in `evals/files/`. Update any eval of the two skills that the changes make wrong.
- [x] 3.2 README and INSTALL where they describe the two skills and the chain; `plugin.json` version one minor above the current one.

### 4. Checks

- [x] 4.1 `python3 -m unittest discover -s tests` passes.
- [x] 4.2 `evals/evals.json` parses and every path it names exists.
- [x] 4.3 Every relative link in the three skills' Markdown resolves.
- [x] 4.4 `grep -n "—\|–"` on every file touched finds nothing new.
