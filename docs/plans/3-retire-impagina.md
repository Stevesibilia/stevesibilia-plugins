# Retire impagina-avventura; evals for the new shapes

Plan for `Stevesibilia/stevesibilia-plugins#3`, change `p133.c11` of control-room plan p133. Branch `chore/3-retire-impagina`.

## Goal

`impagina-avventura` lays out a PDF from an adventure file. It reads only the classic sections and leaves the others out without saying so, and its threat boxes exist for one system. RPG Promptbook now makes the PDF for every shape, in document order. The owner decided to retire the skill.

## Decisions

1. **`impagina-avventura` moves to `archive/skills/`** with a row in `archive/README.md` (superseded by the PDF of RPG Promptbook). It leaves `plugin.json`, the marketplace file, the README and INSTALL.
2. **Every pointer to it goes.** Other skills say that the PDF is made in Promptbook with its PDF button. For an adventure that is only a file, the skill says so plainly: there is no layout outside Promptbook, and offers to create a Promptbook project from the file.
3. **Its eval is removed** (id 10) together with any file only that eval uses.
4. **The release workflow runs the tests.** `.github/workflows/release.yml` gains a step before the zips: `python3 -m unittest discover -s tests`. A failing test stops the release.
5. **The evals cover the shapes the owner writes.** Keep what exists; make sure there is at least: one open-world one-shot for Not the End, one «a braccio» one-shot, one classic investigation, one real case, one rewrite of an adventure without read-aloud, one review of an open-world adventure. Add only what is missing after the earlier changes of #3.
6. **A short table in the README says which eval covers which skill and shape,** so a gap is visible.

## Tasks

- [x] 1 Plan committed on the branch.
- [x] 2 `git mv plugins/rpg-prep/skills/impagina-avventura archive/skills/impagina-avventura`; row in `archive/README.md`.
- [x] 3 Pointers, README, INSTALL, `plugin.json` and marketplace descriptions (decisions 1 and 2).
- [x] 4 `evals/evals.json` per decisions 3 and 5; new input files are invented and go in `evals/files/`.
- [x] 5 Release workflow step (decision 4). Done in a follow-up change on `ci/3-run-tests-on-release`, after the owner added the `workflow` scope to the token. The step sets `PYTHONDONTWRITEBYTECODE` so the tests leave no `__pycache__` in the skill zips.
- [x] 6 README table (decision 6); `plugin.json` version one minor above the current one.
- [x] 7 Checks: the tests pass; `evals/evals.json` parses and every path it names exists; `grep -rni impagina --exclude-dir=archive --exclude-dir=.git .` finds only the plans under `docs/plans/`; every relative link in the skills' Markdown resolves; no new em or en dash.

## Departures accepted in review

- **No new eval.** Evals 4, 5, 11, 12, 14, 15 and 16 already cover every shape of decision 5.
- **`cronaca-di-sessione` changes one word.** It said «impaginazione» about the look of a chronicle, not about the skill; it now says «formattazione», so the search of task 7 finds only the plans.
- **The marketplace file does not change.** Its descriptions never named the skill or the PDF.
