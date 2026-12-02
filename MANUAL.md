# How to use the Tripo prompt skill

This is your guide. The skill prepares what Tripo needs (the pictures, the words, the settings) and reads the result with you. You make the model in Tripo. Claude makes no models and no pictures.

---

## The one idea to remember

**In Tripo, the picture is the prompt.** Tripo builds what it can see and guesses the rest. A clean picture with a plain background, even light and all parts visible gives a good model with no words at all. A messy picture cannot be saved by any wording. So most of this skill's work is getting the picture right.

---

## The short version

1. Say **what the asset is, how the game sees it, and what you already have**.
2. You get a **Tripo card** (the settings), a note on **which picture goes where**, and a prompt if one is needed.
3. Make the model. **Turn it and look** at the points the skill lists.
4. Come back with a **verdict and screenshots from four sides**. One thing is changed per try. When it is right, say **"kept"**.

---

## 1. Asking

Five things, one line each:

| # | Tell me | Example |
|---|---|---|
| 1 | The project | My adventure game |
| 2 | The asset and its kind | The windmill, a building |
| 3 | How the game sees it | 3D, the camera turns all the way round, about 120 px tall on screen |
| 4 | Does it move? | The sails turn; the body does not |
| 5 | What you have | The approved design picture (paste it), or nothing yet |

**Good:** "Tripo prompt for my adventure game: the fox scout, a creature, small on screen, seen from every side because the camera turns. It walks and runs. I have the design picture from Dreamina (pasted)."

**Weak:** "Make a cool 3D fox." It works, but I must guess the size on screen and the budget, and those decide the settings.

**Paste the picture you plan to upload.** I check it before you spend credits: what is fine, what will hurt the model, and the smallest fix.

---

## 2. What you get back

```
TRIPO CARD   the settings to pick: tab and AI model, polycount, how many tries, texture, what to do after, export, the price
PICTURES     which picture goes in which slot
ASSUMED      what I chose for you
PROMPT       only for text mode or a retexture: copy the whole block
LOOK AT      what to check while turning the model
IF IT COMES OUT WRONG   the likely problems and the one thing to change
```

If the pictures do not exist yet, you first get a prompt for making them in Dreamina, then the card.

---

## 3. Which route

| You have | Route | Good for |
|---|---|---|
| Nothing, and the object is simple and common | Text to 3D | Rocks, barrels, crates, quick blockouts |
| One approved design picture | Image to 3D | Props, buildings, vehicles |
| Front, side and back views | Multiview to 3D | Creatures, characters, anything seen from all sides |
| A model with the right shape and wrong paint | Retexture | Fixing colour, gloss, baked shadows |

When in doubt, more views beat more words. Views are front, left, right and back.

**If the player can turn the camera or the map, every model is seen from all sides.** Then nothing has a "back": give four views to everything that is not the same all the way round, and judge the model by a full turn.

**Why no top view goes into Tripo.** Tripo has four slots (front, left, right, back) and none for the top, and its own help says a top-down view fights the other views and distorts the model. The four views already fix the width, length and height. Still draw the top as a **check picture**: it is not uploaded, but the model's top is compared with it.

**Which generator.** Tripo Studio has two tabs. What the screen showed on 27.11.2026 (a paid plan):

| Tab, AI Model | For | Polycount | Generate button |
|---|---|---|---|
| Smart Mesh, P1.0 Fast | Game assets that do not bend; triangles only | 500 to 20,000 (default 5,000) | 35 credits |
| Smart Mesh, P2.0 | Game assets that will be rigged and bent; quads | 500 to 25,000 (default 5,000) | 100 credits, the same for 1, 2 or 4 tries |
| HD Model, H3.5 Preview (new) | Printing and close-up art; a detailed source | 500 to 5,000,000 | 60 credits |
| HD Model, H3.1 | Printing and close-up art | 500 to 2,000,000 | 55 credits with texture at 4K, PBR and remove lighting |

For a game, use Smart Mesh. Its panel has no texture settings: you texture the model in a separate step afterwards, once the shape is right. Prices change, so the button is the truth.

**Which polycount.** Your project's budget, never above the model's limit. Thin legs and tails break when the count is too low. On P2.0, "Number of Generation: 4" costs the same as 1, and "Customize Poly Counts" lets you choose:
- **"Use Same Polygon Count" on:** four tries at one count. Use it when you know the count; keep the best of the four.
- **Off:** each of the four gets its own count. Use it for the first model of a kind: for example the budget, 1.5, 2 and 3 times it. Keep the lowest count that held every leg, and use that count for the rest of the kind.

---

## 3b. Redoing a model, and what it costs

| Case | Cost, per Tripo's pages |
|---|---|
| A new generation | The price on the button: Smart Mesh P1.0 Fast 35, P2.0 100; HD Model H3.5 Preview 60, H3.1 55 with texture (read 27.11.2026) |
| Four tries at once | P2.0, "Number of Generation: 4": the same 100 credits as one try, at one polycount or at four |
| Another polycount | P2.0: in the same run. P1.0 Fast: one more run |
| New paint only | Texture: 2K 10, 4K 20, 8K 30 credits; one patch with the Magic brush, 5 |
| The generation failed | Nothing: credits come back within an hour |
| You retry a generation | Free retries: 3 on Pro, unlimited on Max and Team |
| One area is wrong | Edit Mesh: draw a box over it and retry only that area |
| The shape is good, the paint is bad | Texture again: the shape is kept |
| You change the picture, the views or the polycount | A new generation at the normal price |
| You want an earlier version back | Edit history: 7 days on Pro, permanent on Max |

Tripo does not define exactly what counts as a free retry, and its two price lists disagree. The button shows the cost before you press it: read it, and tell me when it differs from the numbers above, so the skill quotes real numbers from then on.

---

## 3c. When the model starts as your 2D art

This is the usual case, and one idea makes it work: **the picture you like and the picture Tripo needs are two different pictures of the same design.**

| | Your design picture | The model reference for Tripo |
|---|---|---|
| Light | Whatever looks good | Even, no shadow |
| Pose | Alive, in action | Neutral, limbs apart |
| Background | A scene | Plain white or grey |
| Extras | Riders, props, effects | Nothing but the one object |

The steps:
1. Make and approve the **design picture** as usual.
2. Ask me: **"model reference from this design"** (paste it). You get an edit prompt that redraws the same design clean for Tripo, keeping its shape, colours and marks.
3. Make the **views** (front, left, right, back), in this order. First Tripo's own **Generate Multi-Views** from your model reference. If its views drift from the design, Dreamina's **Angles** tool, which makes new camera angles of the same subject from one picture. If that drifts too, ask me: **"views for it"**, and you get one edit prompt per view. Each view is its own picture, never several in one picture.
4. Paste the pictures for a check, then make the model.
5. Afterwards I compare the model with your design: outline, proportions, counts, colours.

Design for 3D from the first sketch: few big shapes, thick separate limbs, flat colour in clear zones, one mark that identifies it, nothing see-through.

Use your cheapest image route for the tries and your best model for the final reference. Tell me which models are free or unlimited on your plans and the skill will plan around them.

---

## 3d. Sharing an approved model with the team

When a character, building or object is approved, its whole set goes into one folder in the team's shared drive, so everybody works from the same approved version:

- its card (the words that define it),
- the approved design picture,
- the model reference and the views that went into Tripo,
- the Tripo card that made it,
- the model file,
- stills of the finished model from every side.

The stills matter most for the rest of the team: whoever makes social pictures and videos uses them as the character's reference, so the posts match the game. Say **"approved"** or **"share it"** and I list what goes in the folder and where.

---

## 4. Telling me how it came out

1. **Verdict:** kept / close / wrong.
2. **Screenshots:** front, back, both sides, the top, and the view your game uses. Paste them in the chat.
3. **What is right and what is wrong, as you see it:** "shape is good, two back legs are merged, there is a plate under the feet".

Judge in this order: the outline first, then missing or extra parts, then surface detail, then paint. If the outline is wrong, nothing after it matters.

| Say this | Not this |
|---|---|
| "close: back legs merged, plate under the feet; shape is right" | "it's bad" |
| "the back is flat and empty" | "make it more detailed" |
| "paint is glossy and too orange, shape is fine" | "fix the colours" |

Most fixes are to the picture, not to the words. I will usually answer with a small edit to one of your pictures.

---

## 5. Phrases the skill understands

| You say | You get |
|---|---|
| "Tripo prompt for ..." | The route, the card, and a prompt if needed |
| "check this picture for Tripo" | What is fine, what will hurt, the smallest fix |
| "make the views for ..." | One prompt per view: separate pictures made from your approved one, never one sheet |
| "card for a small prop" | The settings alone |
| "quick blockout" | A short text prompt |
| "the paint is wrong" | A retexture prompt; the shape is kept |
| "split it into parts" | The parts route |
| "rig it" | The rig type and moves, or your project's own rigging route |
| "my Tripo shows ..." | The skill's notes corrected, plans adjusted |
| "kept" / "log it" | The try logged; a card that worked is saved for that kind of asset |

---

## 6. The right order of work

1. **Setup (once).** Tell me what your Tripo screen offers: models, modes, the low-poly and texture options, the view slots, and what each step costs in credits. A screenshot is fastest.
2. **Start with a static prop.** It is the cheapest way to settle the settings.
3. **Settle one card per kind** (prop, building, creature). When the first asset of a kind is approved, its card is saved and reused unchanged.
4. **Creatures last**, from views, in a neutral pose.
5. **Judge the bare shape before paying for texture, and the textured model before low-poly and rig.** Cheap steps first.

---

## 7. Habits that give better models

- **Plain background, even light, no shadow.** A shadow becomes a base under the model.
- **Whole object, centred, one object only.** Riders, held items and passengers are separate models.
- **Neutral pose for anything with limbs.** Legs and arms apart, nothing overlapping. Pose it later on a skeleton.
- **Thicker than life.** Thin legs, tails and straps break. Draw them thick.
- **Views must match.** Same pose, size, colours and light in every view; each view is its own picture, made from the approved one.
- **Flat colour in the design.** Painted shadows end up in the texture.
- **A new try before a new prompt.** Results vary; when the shape is wrong, generate again first.
- **Good shape, bad paint: retexture.** Do not throw away a good shape.

---

## 8. When something keeps going wrong

| Problem | Tell me | What I will do |
|---|---|---|
| The back is always wrong | "the back is flat" + screenshot | Add a back view, or have Tripo draw the views for you to correct |
| Legs merge or vanish | "legs merged" | Thicker legs, wider gaps, a neutral pose |
| A plate or lump under the model | "there is a base" | Remove the shadow or cut out the background |
| Shadows in the paint | "paint has shadows" | Even light, "remove lighting", or a retexture |
| Too heavy, or ruined by low-poly | "too many triangles" / "low-poly broke it" | A different budget or reduction route |
| Three tries and no progress | "still wrong" | A different route: more views, a simpler design, parts, or a 3D artist for that one |

---

## 8b. Letting the assistant run a model for you (optional)

If Tripo Studio's MCP is connected, the assistant can run a model for you: upload your pictures, make the model, texture it, and save the file into your folder. The whole chain runs as one command from a written plan ([CHAIN.md](CHAIN.md)).

1. You install the client and sign in once.
2. Before anything runs, it shows you every step with its price and the total. Nothing starts until you say yes.
3. If the plan changes after your yes (another setting, another picture), it asks again.

Re-running a plan never pays twice.

## 8c. After the model is made: Blender (with or without Tripo)

Ask for this part when a model is made (by Tripo or anything else) and has to become a finished game asset: "fix this model", "rig the mechanism", "put the crew at work", "make the game-size copy", "build this building part by part". The rules are in [BLENDER.md](BLENDER.md). The short of them:

- everything moves like the real world, and nothing that moves gaps or scratches (checked before every video);
- every asset is detailed, the detail put into the pictures first;
- a fault is fixed on the model, measured first, never by making the model again from new pictures;
- a complicated building is made part by part, each its own model, then joined, its joints the same size;
- you see every change (stills first, then a captioned video) and nothing goes into the game before your yes.

## 9. What the skill does not do

- It does not make models or pictures itself. It operates Tripo only through a plan you approved (8b).
- It knows Tripo's screen only as read on 20.11.2026 (a free-plan account), plus Tripo's own pages. Tell it when your screen shows other names, limits or prices.
- It does not replace cleanup: small mesh flaws are often quicker to fix in a 3D program, and it will say so.
- It follows your project's rules on generated models: what may ship, what must be logged or declared.

---

## Where things live

- The skill: `~/.claude/skills/tripo-prompt/`. Type `/tripo-prompt` to use it.
- Your own projects' rules (budgets, folders, who makes what): a `PROJECT-NOTES.md` file beside the skill. When it exists, it is read first and its rules win over the skill's defaults.
- Per project, created on first use: `docs/tripo/prompt-log.md` (tries, lessons, and the settled card for each kind of asset).
- It works together with the `dreamina-prompt` skill: this one says what the picture must be, that one writes the prompt for it.
