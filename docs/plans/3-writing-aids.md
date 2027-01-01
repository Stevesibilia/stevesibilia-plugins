# Writing aids: read-aloud, context prose, challenge depth, real cases

Plan for `Stevesibilia/stevesibilia-plugins#3`, change `p133.c8` of control-room plan p133. Branch `feat/3-writing-aids`.

## Goal

Since 0.8.0 `enhanced-avventure-rpg` names the right sections for an open-world adventure, but says little about how to write the parts that make the published Not the End investigations playable from the page: the text read aloud, the context prose, the depth of a challenge, the look of supporting characters, the lists for making a hero at the table. It says nothing about an adventure built on a real case.

Measured on the owner's own adventure before and after a rewrite (counts only): read-aloud for places went from 10-38 words to 56-75, for challenges from 6-37 to 55-73; context prose was six lines against two or three pages in the published investigations; «Approfondimenti» ran 65-85 words for three NPCs and 6-33 for the others. The skill must get the second result the first time.

## Decisions

1. **One new reference, `references/scrittura.md`, read for every profile** when the skill writes or rewrites text, and named in step 4 of `SKILL.md`. The one-line rules in `SKILL.md` stay; the craft goes in the reference. Reason: the rules hold for scenes, places and challenges alike, so they do not belong to a profile.
2. **Read-aloud, the full set of criteria:**
   - only what is seen, heard or smelled; no name or fact the characters do not know;
   - «voi» for perception only, never for an emotion or an action of the characters;
   - one detail that asks for a reaction, and one that is understood only later;
   - 45 to 80 words;
   - what the narrator needs to know stays in a separate field, never in the box;
   - a challenge with an NPC gets one too: what the characters perceive when they meet that person.
3. **Every invented detail is listed to the master.** After writing or rewriting read-aloud text, the skill lists the details it made up (a smell, an object, a sound), so the master can accept or cut each one. In Promptbook the list goes in the closing brainstorm entry as well.
4. **Rewriting an adventure that has no read-aloud** is a named case: add the boxes, change nothing else, list the invented details.
5. **Context prose has no word target.** The owner's rule is that each section is as long as it needs. The reference gives the content instead: the situation as the characters find it, what is really going on, who brings the case, who gains and who loses, each under a short `###` title, in prose a narrator can read once before play. It warns against the two failures seen: six lines that only restate the synopsis, and a wall of text that hides who wants what.
6. **Supporting characters get a side note on looks and manner,** 25 to 60 words, in «Contesto» or in the place where they are met: what one sees first, how they speak, one habit. Not a table row.
7. **«Approfondimenti» is a full paragraph for every challenge,** not only the main ones: what the NPC knows, what they want, what they do under pressure, and what changes if the characters come back. Guide: 60 words or more.
8. **«Voce d'apertura»:** first person, one character, 70 to 135 words, signed; it sets tone and stakes and gives away nothing the players must discover. The reference says when to leave it out (a table that starts in the middle of the action).
9. **«Tratti, risorse e nomi suggeriti»:** for Not the End, short lists by archetipi, qualità and abilità, then risorse and nomi, fitted to the setting; for other systems the equivalent lists in that system's terms, or nothing.
10. **Real and plausible cases get their own reference, `references/casi-reali.md`,** read when the adventure is built on a real event, a real place or a precise historical moment:
    - research first, with sources; in Promptbook the notes go in the project's research (`add_research_topic`, `save_research_note`), elsewhere in a list at the end of the chat;
    - check dates and materials against the sources, and tell the master each mismatch between the fiction and the record, so he chooses: fix it, or keep it and list it as invented;
    - the section «Storico e inventato»: two short lists;
    - real victims and their families: no real name of a victim or a private person without asking the master; no invented guilt put on a real private person; public figures only for what is on record;
    - ask the table's limits once when the case involves real deaths.
11. **`controlla.py` gains two warnings, no new error:** a challenge (`###` under «Sfide») without a `> [!leggi]` box, in the open-world and a-braccio profiles; and an «Approfondimenti» field under 40 words. Warnings only: a master may want a bare challenge.
12. **Examples are invented.** No sentence of the owner's adventures goes in the repository. The existing `esempio-open-world.md` may be cited and, where it breaks a rule of this plan, fixed.

## Rejected

- **A word target for context prose** (the brief suggested 500 to 700): the owner said length is not a constraint.
- **Putting the craft in each profile file:** three copies that drift.
- **An error for a missing read-aloud in a challenge:** the a-braccio profile allows a bare one.

## Departures accepted in review

- **Bare challenges:** the open-world profile already warned on them, so the new part of the first warning is a-braccio; the length of a box is still checked only in open-world.
- **Short «Approfondimenti»:** the warning runs in all three profiles, classic included; a missing field does not warn.
- **`esempio-open-world.md`:** it gained four side notes and a longer one for Calvi, fuller «Approfondimenti», and lost an action of the heroes in the L4 box.
- **A-braccio:** its «Contesto» keeps the 150-300 words, and the profile says a challenge may stay without read-aloud text; the checker still warns.
- **«Voce d'apertura»:** section 2 of `profilo-open-world.md` keeps its 70-135 words, so the number is in two places.
- **«Storico e inventato» in the classic profile:** `casi-reali.md` says the «sezione fuori modello» warning is expected; the checker did not change for it.
- **Eval 14:** it uses a real event with no victims, the theft of the Mona Lisa in 1911; the planted mismatch is the day the theft was noticed.

## Tasks

### 1. References

- [x] 1.1 Plan committed on the branch.
- [x] 1.2 Write `references/scrittura.md` in Italian from decisions 2 to 9, with one short invented example per part (a read-aloud done badly and done well; a side note; an «Approfondimenti» paragraph).
- [x] 1.3 Write `references/casi-reali.md` in Italian from decision 10, with an invented example of a mismatch found in research.

### 2. Skill and profiles

- [x] 2.1 `SKILL.md`: step 4 points to `scrittura.md`; step 1 points to `casi-reali.md` when the premise is a real case; step 6 gains the list of invented details (decision 3); the rewrite case (decision 4) goes where step 3 speaks of an adventure already written. Keep `SKILL.md` under 125 lines.
- [x] 2.2 `profilo-open-world.md` and `profilo-a-braccio.md`: sections 3, 9 and 11 point to `scrittura.md` instead of repeating it; «Approfondimenti» and the side notes follow decisions 6 and 7.
- [x] 2.3 Check `esempio-open-world.md` against decisions 2, 6 and 7 and fix what fails, changing as little as possible.

### 3. Checker

- [x] 3.1 `scripts/controlla.py`: the two warnings of decision 11.
- [x] 3.2 `tests/test_controlla.py`: tests for both warnings, and that the classic profile does not get the first one.
- [x] 3.3 Both examples still give 0 errors; report their warnings.

### 4. Evals and version

- [x] 4.1 `evals/evals.json`: one eval for a real case (expects sources, the «Storico e inventato» lists and the mismatches told to the master) and one for rewriting an adventure without read-aloud (expects boxes of 45 to 80 words, nothing else changed, the invented details listed). The input adventure for the second is invented and goes in `evals/files/`.
- [x] 4.2 `plugin.json` version `0.10.0`; README row for `enhanced-avventure-rpg` if its text needs it.

### 5. Checks

- [x] 5.1 `python3 -m unittest discover -s tests` passes.
- [x] 5.2 `controlla.py` on both examples with their profile: 0 errors.
- [x] 5.3 `evals/evals.json` parses and every path it names exists.
- [x] 5.4 `grep -n "—\|–"` on every file touched finds nothing new.
- [x] 5.5 Every relative link in the skill's Markdown resolves.
