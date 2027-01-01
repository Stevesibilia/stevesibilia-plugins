# Atelier image prompts replace Midjourney prompts

Plan for `Stevesibilia/stevesibilia-plugins#3`, change `p133.c10` of control-room plan p133. Branch `feat/3-prompts-to-board`.

## Goal

The owner said on 2027-01-01: «i'm discontinuing midjourney in favor of my own tool atelier». Atelier is his image studio: it generates with models reached through OpenRouter and keeps the images in a gallery with tags and collections. RPG Promptbook and GDR Archive already take images from it.

Today the plugin ships `midjourney-prompts`, which writes Midjourney syntax (`--v`, `--sref`, `--oref`, `--no`) and knows neither Atelier nor the Promptbook board. After this change the plugin ships `atelier-prompts` instead, and no skill of the plugin mentions Midjourney.

## Decisions

1. **New skill `atelier-prompts`, in English like the skill it replaces.** The name follows `suno-prompts`. Its description also triggers on «midjourney», so an old habit lands on the new skill, which then says in one line that Atelier replaced Midjourney.
2. **`midjourney-prompts` moves to `archive/skills/`**, as earlier retired skills did. It is no longer listed in `plugin.json`, the marketplace file, the README or INSTALL.
3. **Prompt form.** English, two to five full sentences of natural description, not a keyword list. Most important first: the subject and what it does, then the setting, the light, the framing (shot type and angle), the style and the mood. Concrete detail, one idea per prompt, no quality tokens («8k», «masterpiece»). Text that must appear in the image goes in double quotes with where it sits, kept short. What to leave out is a sentence («No modern buildings.»). No Midjourney flags of any kind in the prose.
4. **The shape is data, not prose.** Outside Promptbook the skill gives the aspect ratio beside the prompt and passes it to Atelier as a parameter. Inside Promptbook it follows the board's own rule for the shape (see decision 6).
5. **Nothing about models is hardcoded.** Model names, ratios, reference limits and prices come from Atelier's `list_models` at the time of use. The skill names no model and no price. Reason: both change, and a stale number costs the owner money.
6. **Three ways to deliver, picked from what is connected:**
   - **A Promptbook project** (the adventure or campaign lives there): read `get_board` first and follow the rules it gives in `imageRules` word for word; they win over this skill where they differ. Write each prompt to the board in its category (Scenes, General, PCs, NPCs, Handouts) with `add_image_prompt`, or `update_image_prompt` for one that exists. Never rewrite a prompt that already has an image without asking.
   - **Atelier connected, no Promptbook project:** show the prompts, then offer to generate. Pass `collection_id` and `tags` so the images are filed as they are made.
   - **Neither connected:** give each prompt in a code block with its ratio on the line below, ready to paste into Atelier.
7. **Generating costs money, so the skill asks every time.** Before `generate_images` or Promptbook's `generate_image`, it states how many images, the estimated cost from `list_models` and the month's spend against the cap, and waits for a yes. A general «make the images» earlier in the chat covers that batch only.
8. **One look across a campaign: a style passage.** Two or three sentences on medium, palette and light, written once and repeated word for word at the end of every prompt of that campaign. The genre table of the old skill is kept, rewritten as sentences without flags. Once the owner has an image he loves, it is passed as a reference to later generations.
9. **A recurring face:** make the definitive portrait first, then describe the character with the same words each time and pass the portrait's Atelier image id as a reference. References are ids found with `search_images`; an image outside Atelier goes in with `add_reference_from_url` or `upload_references`.
10. **Input modes stay:** a direct description; an adventure document with `visual:` lines in its appendix and the NPCs' distinguishing marks; any other adventure text, where the skill extracts subject, setting, light and palette and says what it chose where the text is silent. Batch: one prompt per scene or place and one portrait per named NPC.
11. **Iteration names the lever pulled:** composition goes to the framing sentence or the ratio; style drift to the style passage or a reference; a wrong detail to a more concrete sentence or to a new generation with the good image as reference. The skill says which lever it used.
12. **The keys `visual:` and `mood:` do not change.** Other skills only change the name of the skill they point to.

## Departures accepted in review

- **Style passage:** one or two sentences, not two or three (decision 8), so the whole prompt stays within five sentences.
- **References on the board:** Promptbook's `generate_image` takes the board's own image ids, not Atelier ids (decision 9). The skill says so and names `attach_atelier_image` to bring an Atelier image onto a board prompt.
- **Cost unknown:** when `list_models` is not connected the skill says the cost is unknown and still waits for a yes (decision 7).
- **Archive table:** `archive/README.md` gets a row for `midjourney-prompts`, added by the architect in review.

## Rejected

- **Keeping `midjourney-prompts` beside the new skill.** The owner stopped using Midjourney; two image skills would compete for the same requests.
- **Writing the Promptbook rules into the skill.** The board gives them, and Promptbook is about to change them (`Stevesibilia/rpg-promptbook#87`).
- **Per-model prompt advice.** Nothing was measured on the owner's models, so the skill would be guessing.

## Tasks

### 1. The new skill

- [x] 1.1 Plan committed on the branch.
- [x] 1.2 Write `plugins/rpg-prep/skills/atelier-prompts/SKILL.md` from decisions 1 and 3 to 11. Keep it near the length of the old skill (80 lines); no `references/` folder unless something truly does not fit.
- [x] 1.3 Output format section with one worked example (a scene) showing the prompt, its ratio line, and the one-line note on what shot it is and where it is used at the table. The example is invented.

### 2. Retire the old skill

- [x] 2.1 `git mv plugins/rpg-prep/skills/midjourney-prompts archive/skills/midjourney-prompts`.
- [x] 2.2 Replace every pointer to `midjourney-prompts`: `enhanced-avventure-rpg/SKILL.md` (two places), `enhanced-avventure-rpg/references/profilo-classico.md`, `campagna-rpg/SKILL.md`, `campagna-rpg/references/modello.md`. Read `enhanced-avventure-rpg/references/promptbook.md` section 7 and name the new skill there.
- [x] 2.3 README (skill table and the chain paragraph), INSTALL (skill list and the flow line), `plugins/rpg-prep/.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` descriptions.

### 3. Evals and version

- [x] 3.1 `evals/evals.json`: eval 2 targets `atelier-prompts`; its expectations ask for sentence prompts, a ratio beside each, no Midjourney flags, and no generation without asking. Add one eval for a Promptbook project: the expected behaviour is to read the board first and write prompts to it.
- [x] 3.2 `plugin.json` version `0.9.0`.

### 4. Checks

- [x] 4.1 `grep -rni midjourney --exclude-dir=archive --exclude-dir=.git .` finds only the new skill's trigger words and its one line saying Atelier replaced it, plus this plan.
- [x] 4.2 `python3 -m unittest discover -s tests` still passes (22 tests).
- [x] 4.3 `evals/evals.json` parses, and every path it names exists.
- [x] 4.4 `grep -n "—\|–"` on every file touched finds nothing new in Italian text.
