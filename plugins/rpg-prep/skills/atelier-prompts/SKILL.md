---
name: atelier-prompts
description: Write image prompts for tabletop RPG visuals (scene illustrations, NPC portraits, locations, handouts, maps, item art) and, when asked, make the images with Atelier or on the RPG Promptbook board. Use this skill whenever the user wants an image, illustration, artwork, portrait, or visual for their RPG session, asks for "atelier prompts", "image prompts" or "midjourney prompts", wants art for a scene or NPC from an adventure document, or says things like "give me visuals for scene 3", "un'immagine per questo PNG", "art for the lighthouse", "metti i prompt delle immagini in bacheca". Also trigger when processing an adventure file with "visual:" fields, or when the user wants a consistent art style across a whole campaign's images.
---

# Atelier Image Prompts for RPG Visuals

Turn scenes, NPCs and locations into image prompts, then deliver them where the user works. Atelier is the user's image studio; it replaced Midjourney, so write no Midjourney syntax even when the user says "midjourney". Prompts are **always in English**; everything else follows the conversation language.

## Prompt construction

Write **two to five full sentences** of natural description, never a keyword list, the style passage included. Most important first: the subject and what it does, then the setting, the light, the framing (shot type and camera angle), the style and the mood.

- **Concrete beats abstract.** "Cold moonlight through a broken window" says more than "dramatic lighting"; "a rust-eaten iron lantern" more than "an old lantern".
- **One idea per prompt.** If a `visual:` line packs a crowd, an interior and a storm, offer two or three prompts, one per shot.
- **No quality tokens.** Leave out "8k", "masterpiece", "highly detailed".
- **Text in the image** goes in double quotes, short, with where it sits: `A wooden sign above the door reads "LOCANDA"`.
- **What to leave out** is a sentence: "No modern buildings."
- **The shape is not prose.** Outside Promptbook, give the aspect ratio beside the prompt and pass it to Atelier as `aspect_ratio`. Wide suits scenes, portrait suits people and posters, square suits tokens and items. In Promptbook, follow the board's rule for the shape.

## Input modes

**Direct description.** Build the prompt from the user's words. Ask at most one question, and only if the answer changes the composition ("portrait or full scene?").

**Structured adventure doc.** A document from `enhanced-avventure-rpg`, on file or in Promptbook: its «Appendice: immagini e musica» has a `visual:` line under each scene or place (`### S3. Nome`, `### L3. Nome`). Use those lines and the NPCs' «Segno distintivo».

**Any other adventure text.** Take subject, setting, light and palette from the prose. Where the text is silent, choose what serves the scene and say what you chose, so the GM can correct it in a word.

**Batch.** For "all the visuals", write one prompt per scene or place and one portrait per named NPC.

## One look across a campaign

Write a **style passage** once, one or two sentences on medium, palette and light, and repeat it word for word at the end of every prompt of that campaign. Start from the campaign's own `visual:` line («Appendice: stile visivo e sonoro») if it has one, or from a preset:

| Genre                      | Style passage                                                                                                                          |
| -------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| Swashbuckling (7th Sea)    | A dramatic baroque oil painting with visible brushwork and rich, deep colors. Warm candlelight meets sea spray.                        |
| Pulp (Broken Compass)      | A 1930s pulp magazine cover with a saturated palette and screen-printed texture. Hard, bright light and a strong diagonal composition. |
| 1920s horror (Cthulhu)     | A period photograph from the 1920s in faded sepia and slate grey. Deep shadows, and something slightly wrong in the scene.             |
| Dark forest (Symbaroum)    | A dark, atmospheric fantasy painting in muted greens and ochre. Fog and thin light under ancient trees, with a grim Nordic mood.       |
| Gothic grimdark (Vileborn) | A gothic dark fantasy illustration in blackened silver and dried-blood red. Oppressive contrast of light and shadow, ornate decay.     |

Once the user has an image they love, offer to pass it as a reference to later generations.

**A recurring face.** Make the definitive portrait first. Then describe the character with the same words every time and pass the portrait as a reference: find its Atelier image id with `search_images` and put it in `reference_ids`. An image outside Atelier goes in first with `add_reference_from_url` or `upload_references`. On the Promptbook board, `generate_image` takes the board's own image ids (from `get_board`) instead; `attach_atelier_image` puts an Atelier image on a board prompt, free.

## Delivery

Pick by what is connected and where the adventure lives:

- **A Promptbook project.** Read `get_board` first and follow its `imageRules` word for word: they win over this skill wherever the two differ. Write each prompt in its category (Scenes, General, PCs, NPCs, Handouts) with `add_image_prompt`, or `update_image_prompt` for one that exists. Never rewrite a prompt that already has an image without asking.
- **Atelier, no Promptbook project.** Show the prompts, then offer to generate. Pass `aspect_ratio`, and `collection_id` and `tags` so the images are filed as they are made (`list_collections`, `create_collection`). `generate_images` returns at once: see the result with `get_generation` and `wait_seconds`.
- **Neither.** Give each prompt in a code block with its ratio on the line below, ready to paste into Atelier.

**Generating costs money: ask every time.** Before `generate_images` or Promptbook's `generate_image`, read `list_models` and state how many images, the estimated cost and the month's spend against the cap, then wait for a yes. If `list_models` is not available, say that the cost is unknown. A general "make the images" earlier in the chat covers that batch only. Take models, ratios, reference limits and prices from `list_models` each time, never from memory.

## Output format

For each visual: a title with one line on what shot it is and where it is used at the table, the prompt, its ratio.

````markdown
**Scena 3. Il faro spento** (wide establishing shot; show it when the session opens)

```
An abandoned stone lighthouse leans over jagged cliffs while waves break on the rocks below. It is night on the Italian coast in the 1920s, and cold moonlight falls through the shattered lantern room. Wide establishing shot from a low angle, seen from a boat. A period photograph from the 1920s in faded sepia and slate grey. Deep shadows, and something slightly wrong in the scene.
```

Ratio: 3:2
````

## Iteration

When the user says "too X" or "not enough Y", pull one lever and say which: composition → the framing sentence or the ratio; style drift → the style passage or a reference image; a wrong detail → a more concrete sentence, or a new generation with the good image as reference. Every new generation needs its own yes.
