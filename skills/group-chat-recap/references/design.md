# Design

## Page system

540 x 900 px pages, body text 17 px or more, headlines in Shrikhand and body in Mukta (both come with the skill, under the SIL Open Font License). For a script these fonts lack, use one fat, playful display font and one clean sans serif that support it.

Flat page colours that change from page to page. Constants in `recap_kit.py`: PINK, YELLOW, GREEN, SKY, PALE, WHITE and DARK for text and dark pages. No gradients, shadows, stock images or copyrighted characters.

`assets/recap.css` spreads each page's blocks evenly from top to bottom, so a page with too little text shows large gaps. Add a detail from the chat or make the drawing bigger, rather than leaving the gap.

## Mascots

Invent one original mascot shape from the group's name: a kettle for "Tea o'clock", a sock for "Lost Socks". If the name suggests nothing, use its feeling or its first letter. Draw it as SVG paths in a 200 x 200 box:

- keep clear space for a face around (102, 112), about 110 px wide
- put the base near y = 184, where the legs start, and the right edge near x = 180, where the arm starts
- use `{fill}` for the part that takes the member's colour, plus at most two small details

Every member is the same shape in a different colour, with a different expression and one prop that fits them. `Cast` keeps the same face on every page. Colours carry no meaning; never match one to how a person looks.

Ready-made: `FACES` (focused, laughing, surprised, winking, cool, smiling, sleepy, glasses, cheeky, proud), `PROPS` (clipboard, trekking_pole, sandwich, suitcase, poker_chips, mug, camera, phone, book, ball) and `ANIMALS` (owl, mountain_goat, meerkat, homing_pigeon, crocodile). These are starting points. When something else fits a person better, draw it: pass your own SVG string wherever a name is accepted. Props sit around x 186 to 264, y 90 to 200. Animals use a 220 x 220 box. Strokes are inherited: 7 px, dark, rounded.

Draw a contact sheet of the whole cast and all the animals first and look at it. Mistakes are cheaper to fix there than on 15 pages.

## Classes

Each group in `assets/recap.css` starts with a comment showing its markup: `.mon` months, `.tl` timeline, `.pln` plans, `.ws` and `.gv` words, `.st` stats, `.fr` flags, `.mo` moments, `.qz` quiz, `.pd` predictions, `.le` letter, `.box` for any framed note. `example_build.py` uses all of them.

Pages with many members need smaller blocks: above 6, split the words, flags and letter pages in two rather than shrinking the text. `reply_map` then draws only the strongest pairs, so the page should say that.
