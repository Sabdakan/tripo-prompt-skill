# Results, setup and the log

## First time for a project

Once, before the first model, in one short message:

1. **Their Tripo.** MODEL-NOTES.md already holds one reading of Tripo's screen (20.11.2026: the tabs, the AI models, their polycount limits and the button prices). Ask only what it lacks or what may have changed, or for a screenshot of the generate panel: the model versions, the modes, the texture and low-poly options with their names, the view slots of multiview, whether a text box sits beside a picture, and the credit price of each step. Write it in the "Confirmed by the user" column of MODEL-NOTES.md.
2. **The pipeline.** Who does what after Tripo: where low-poly happens, who rigs, the engine and its format, the triangle and texture budget per kind of asset, where finished files go. Read the project's docs first and ask only for what they do not say.
3. **Files.** Create `docs/tripo/prompt-log.md` in the project (format below), unless the project already has its own place for this.

Start with the easiest kind (a static prop) so the settings are settled before creatures.

## What the user may say

| They say | Do |
|---|---|
| "Tripo prompt for ..." / "3D model of ..." | The mode from SKILL.md's table, then the full answer |
| "I have this picture" (pasted) | Check it against INPUT-IMAGES.md: fine, what will hurt, the smallest fix; then the card |
| "make the pictures for Tripo" / "views for ..." | The prompt for the anchor view; then the views: Tripo's Generate Multi-Views first, Dreamina's Angles tool if they drift, one prompt per view if that drifts too. Separate pictures, never one sheet |
| "it moves", "how will it move" | The motion card (MOVING.md), then what that asks of the pictures and the Tripo card |
| "settings for ..." / "card for ..." | The Tripo card alone |
| "just text" / "quick blockout" | Text to 3D with a short prompt |
| "retexture", "the paint is wrong" | A texture prompt; geometry kept |
| "rig it", "animate" | Rig check, rig type and presets, or the project's own rigging route |
| "split it", "separate parts" | Generate in parts, or segmentation after |
| "my Tripo shows ..." | Update MODEL-NOTES.md and replan what depended on it |
| "kept", "approved", "log it" | Log the try; a fix that worked twice becomes a Lesson; list the shared set to file (FROM-2D.md) |
| "share it", "where does it go" | The shared set and its place from PROJECT-NOTES.md |

## Reading a result

When the user pastes screenshots of the model (ask for front, back, both sides, the top and the game's own camera angle), look before answering. A model the player can turn around is judged on its weakest side: the silhouette, the count of limbs, the back and the underside, thin parts, the texture's light and seams. Say what you see in one or two lines, then the fix.

**Judge in this order:** silhouette and proportions, then missing or extra parts, then surface detail, then texture. A wrong silhouette makes everything after it worthless.

**Fix the input before the prompt.** Ask "what information was missing?" before "what words should be added?".

| Seen in the model | Usual cause | Change |
|---|---|---|
| Wrong overall shape, odd proportions | Perspective or a steep view in the picture | A straight, flat view; or add a side view |
| Back or far side is flat, empty or invented | Only one view was given | Add the missing view (multiview), or let Tripo draw the views and correct them |
| Good from the front, plain or wrong from one side | That side's view was missing, weak or different from the others | Redraw that view to match; run again; paint only wrong: retexture with that view |
| The top is wrong (seen when the camera looks down) | The top is built from the four views; no top view goes in | Check the side and front views agree on widths; retexture; fix the rest in a 3D program, against the top check picture |
| The model came back cropped | The subject touched the picture's edge | Reframe: subject at 70 to 90% of the frame, a margin on all sides |
| Proportions distorted with several views | A top-down or steep view among them | Front, side and back only |
| Extra heads, merged or missing limbs | An action pose, limbs overlapping, low contrast between parts | Neutral pose, limbs apart; views; then a new try |
| Thin parts fused, broken or gone (legs, tails, ears) | Too thin in the picture | Thicker parts, wider gaps; a larger picture |
| Lumpy, melted or soft detail | Small or blurry picture; too much tiny detail | A sharper, larger picture; fewer, bigger shapes; detail to the texture |
| Hollow thing came out solid, or solid came out hollow | Cages, nets, glass | Model the frame alone; pattern as texture; "mesh complete" for holes |
| Shadows or highlights painted into the texture | Lit reference | Even light in the picture; "remove lighting"; retexture |
| Colours differ from the design | Texture followed the shape, or the text was vague | Alignment "original image"; retexture from the design's views |
| Texture seams, smeared sides | Views disagree, or the side was never shown | Consistent views; retexture with front and side references |
| A base, floor or stray pieces attached | Ground or shadow in the picture | Cut out the background; negative "no base, no ground" |
| Not symmetric where it should be | A turned view | A straight front view; "symmetrical"; force symmetry on a quad export |
| One region is wrong, the rest is good (a collapsed hand, a hole, an unwanted lump) | A local miss | Edit Mesh: box over the region, Retry Selection. If it keeps missing, fix that part in a 3D program |
| A complex model lost pieces | Too many parts for one picture and one polycount | Split into components and generate each alone; or raise the polycount |
| Thin parts disconnect, gaps close up | Polycount too low | A higher polycount, inside the model's limit (P1.0 Fast 20,000, P2.0 25,000); reduce afterwards in a 3D program |
| Faces pile up on small or hidden parts, long thin triangles | Polycount too high | A lower polycount |
| Hair, fur or wires came as cards or noise | Strands too thin to rebuild | Solid clumps in the design, or add them in a 3D program |
| Glass or chrome came back solid and dull | No stable surface to read | Expected: set the material in the engine |
| Loops ignore the joints (elbow, knee, neck) | No guidance for edge flow | A grey wireframe reference for P2.0; or add loops by hand once the silhouette is right |
| Too heavy for the game | Polycount set too high, or HD Model used | Smart Mesh (P1.0 Fast or P2.0) at the card's polycount; or reduce in a 3D program |
| Wrong material look | No material named | Name the material; or set the surface in the engine with PBR off |
| Auto-rig bends badly | Limbs fused, pose not neutral, wrong rig type | Fix the mesh first; rig check; the right type; or rig by hand on the project's skeleton |

Rules for a try:
- One change per try, named, so cause and effect stay visible.
- A structural miss gets a fresh try before any rewording. Say what a retry costs on the user's plan (table below): failed generations are refunded, and retries are free on some plans.
- On Smart Mesh P2.0, Number of Generation 4 costs the same as 1: four tries at one polycount, or, with "Use Same Polygon Count" off, four different counts in one run. On P1.0 Fast every count is its own run.
- Stop regenerating once the silhouette and the main forms are right; what is left is cleanup.
- After three tries without progress, change the route: more views, a simpler design, text for a blockout, parts made separately, or a 3D artist for that asset. Say so.
- A good shape with bad paint is a retexture, not a new model.
- Small mesh flaws are often quicker to fix in a 3D program than by regenerating; say when that is the case.

### What a redo costs

The rule: **read the price on the button before pressing it**, and record anything new in MODEL-NOTES.md. The numbers below were on the buttons on 27.11.2026, a paid plan (SETTINGS.md, "Redoing a model", has the rest).

| The fix | What it costs |
|---|---|
| A new generation, Smart Mesh, P1.0 Fast | 35 credits; the texture is a separate step afterwards |
| A new generation, Smart Mesh, P2.0 | 100 credits for 1, 2 or 4 tries; the texture is a separate step afterwards |
| A new generation, HD Model | H3.5 Preview 60, H3.1 55, H3.0 and H2.5 40, with texture at 4K, PBR and remove lighting |
| Another polycount | P2.0: put it in the same run (four counts, "Use Same Polygon Count" off). P1.0 Fast: one more run |
| Retry of a generation | Free retries: none on Free, 3 on Pro, unlimited on Max and Team (pricing page); what counts as a retry is read from the button |
| A failed generation | Nothing: credits come back within an hour |
| One bad region | Edit Mesh, Retry Selection (Smart Mesh): read the button |
| Good shape, bad paint | The Texture step again: 2K 10, 4K 20, 8K 30; or Edit's Magic brush on one patch, 5 a preview |
| Good shape, wrong topology | Retopology: 5 to 40 (SETTINGS.md, "After generation") |

## The log

`docs/tripo/prompt-log.md`:
```
# Tripo log - <project>
## Lessons            <- rules that held at least twice; read these first
- <rule> (since <date>)

## Settled cards     <- the settings that worked, per kind of asset
| Kind | Mode | Model | Triangles | Texture | After | Export |

## Log
| Date | Asset | Mode, model, settings | Input (pictures or prompt) | Result | What fixed it |
```
- Result is one of: kept, close, redo, dropped.
- When a kind's first asset is approved, its card moves to "Settled cards" and is reused unchanged for that kind.
- A fix that works twice moves up to Lessons. A Lesson that holds across projects is proposed to the user as a change to this skill.
