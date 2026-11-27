# Input pictures: the bigger half of the prompt

Tripo's help says it plainly: the mesh and texture inherit whatever shape and material information the reference carries, and investing in the reference is the highest-leverage step in the whole pipeline. A beautiful illustration with scenery and dramatic light is a bad 3D reference.

## The rules for every input picture

| Rule | Why | Words for the picture prompt |
|---|---|---|
| One subject, nothing else in frame | Companions and props become geometry or blend in | "single subject, isolated, nothing else in frame" |
| The subject fills 70 to 90% of the frame, with a small margin on all four sides | Resolution is spent on the asset; anything touching the edge comes back cropped | "full object in frame, small margin on all sides" |
| Plain white or flat grey background | A busy or gradient background is read as surface or shape | "plain white background" / "isolated on flat grey" |
| Even, diffused light | Hard shadows and highlights bake into the texture and are read as shape | "even diffused studio lighting" |
| Soft shading on the forms, material cues | Tripo infers shape and surface from shading; flat unshaded colour gives soft, flat geometry. Tripo's own "3D Enhance" template pushes a reference toward a PBR-like finish for this reason | "soft studio shading showing the forms, matte <material>" |
| Front view at eye level; three-quarter for long objects | Steep or extreme angles distort proportions | "front view" / "three-quarter front view" |
| No ground | "Standing on..." adds a surface to remove later | never name a floor, table or ground |
| Parts clear of each other, accessories few and attached | Overlaps fuse; loose add-ons float | "legs spread and clear of the body" |
| 1024 x 1024 px or larger (4K when made inside Tripo), sharp, PNG | Below about 512 px there is too little to read; JPEG compression and noise come back as bumps | - |
| No text, logos, labels, arrows | They become surface detail | - |

Leave out the illustrator's vocabulary, because every one of these hides shape or bakes light: in a forest, on a workbench, fog, gradient backdrop, cinematic lighting, rim light, harsh sun, long shadows, bloom, glow, extreme close-up, low or high camera angle.

Say what is wanted, not what is unwanted: the description written is the description built.

## Writing the picture prompt

Three parts in this order, then the tail:

1. **Subject:** one noun phrase, first. Everything after it is read as describing it.
2. **Detail:** materials, colours, how the parts join, and the features that make it this object. Material words do more than quality words: "pitted cast iron" is an instruction, "highly detailed" is a wish.
3. **Style:** the overall look.
4. **The tail, never optional:** `plain white background, even diffused lighting, front view, subject fills the frame with a small margin`.

Templates by kind (from Tripo's guide):

| Kind | Template | Notes |
|---|---|---|
| Prop, weapon, tool | [object], [primary material], [secondary material], [how parts join], [wear], [style], [tail] | Name two materials; give decoration a location; say "isolated" |
| Building, vehicle, machine | [structure], [overall form], [panels and materials], [functional parts], [condition], [style], [tail, three-quarter front view] | Form before details; name the working parts or they are invented |
| Stylised or low-poly asset | [subject], simplified chunky forms, [flat colour palette], [style], [tail] | No wear or grime words; flat even light matters twice as much |
| Character | [role], [build and clothing in layers], [materials], [pose], [style], [tail, full body] | A-pose or T-pose if it will be rigged; accessories few and attached |
| Creature | [animal], [body sections and proportions], [counts of limbs], [surface], [pose], [style], [tail] | Limbs spread and clear; thin parts thicker than life |
| Environment piece | [structure], [scale cue], [two or three focal elements], [materials], [style], [tail] | "miniature diorama scale" keeps it one object |

With the `dreamina-prompt` skill installed, write these as its image prompts and keep the project's Style Card for line and colour, minus anything about light, mood or scenery. Tripo Studio's own Image workspace can also make or clean the reference; its "3D Enhance" template gives flat concept art a readable form.

## Views (Multiview)

- **Seen from every side means views.** When the player can turn the camera or the map, no side is "the back": every model that is not the same all the way round gets four views. A single picture leaves the far side invented.
- **Two to four pictures: front, left, right, back.** Front plus one side is the minimum for a complex form; add the back when the rear has its own design; four is the most common choice.
- **No top-down or bottom-up view as an input.** Tripo has no slot for it, and per its help it rarely helps, often fights the other views and distorts proportions. The four views around the object already fix its width, length and height.
- **A top view is a check picture.** When the game often looks from above, draw the top with the other views and keep it beside them: the model's top is compared with it, and it guides a retexture.
- **Every view matches:** same pose, same light, background and style, same scale (the subject takes the same share of each picture), same design. Mixed sources come back as seams; a mismatch makes the mesh lean.
- **Make the views in this order:**
  1. **Tripo's own Generate Multi-Views**, from the approved model reference: in the Generate Model panel once a picture is in (both generators), or in the Image workspace. It makes four separate views from one picture. Its help says it is "specially trained for 3D assets" and to "always use it when you need multi-view images"; it keeps the reference's design and style because it starts from it. Correct its views before generating.
  2. **Dreamina's Angles tool**, when Tripo's views drift from the design: it makes new camera angles of the same subject from one reference picture.
  3. **One edit prompt per view** (below), when that drifts too: each view a separate generation in the image tool, with the anchor attached.
- **Each view is its own picture, generated on its own. Never several views in one picture:** a sheet gives each view a fraction of the pixels (below what Tripo needs) and has to be cut apart by hand.
- **The first view is the anchor.** Make one view first (the front; for a four-legged or long animal the side, which shows most of it) and get it approved. Every route above starts from it, so the design stays the same object.
- **Same canvas for all:** one size and ratio (square is simplest), the subject the same height in each.
- **A mirrored side is free and exact.** For a symmetric design, flip the left view in an editor to get the right view; fix any one-sided mark by hand.
- A simple symmetric object (a mug, a box, a ball) does not need views.

Prompt for each further view, for step 3 (one generation per view, the anchor picture attached):
```
Using the picture as reference: the same <subject> seen from <the front | the left side | the right side | the back>, straight on at eye level, for 3D modelling. One <subject> only, the same size in the frame as in the reference.
Keep exactly: the design, the pose, the proportions, the colours and every mark.
Plain white background, even diffused lighting, no shadow, the whole <subject> in frame with a small margin.
```
Before uploading, put the four side by side: same height, same pose, same colours, same light. A view that differs is redone, not uploaded.

## Poses

| Kind | Pose |
|---|---|
| Humanoid | Per Tripo: A-pose for a model only placed, T-pose for one that will be rigged; said explicitly; feet apart, fingers apart, nothing held |
| Four-legged animal | Standing square, all four legs apart, head forward, tail clear of the legs |
| Many legs (spider, crab, insect) | Legs spread evenly and clear of the body, feelers apart and raised, mouth closed, wings folded flat or fully open |
| Object with moving parts | The rest position; parts that animate are their own models |

## Shapes that fail, and what to draw instead

- **Thin parts** (thin legs, tails, whiskers, straps, blades): anything thinner than a few pixels has nothing stable to rebuild. Draw them thicker than life, with gaps wider than the parts.
- **Hair, fur, wires:** draw solid chunky clumps, or leave them off and add them in a 3D program. Raising the polycount only makes unwanted hair cards.
- **Glass, mirror, chrome:** come back as ordinary solid mesh. Draw an opaque stand-in; set the material in the engine.
- **Dense assemblies** (a machine with many parts): split the design into components and model each alone.
- **Loose and billowing pieces** (capes, ribbons, floating accessories): keep clothing in attached layers.
- **Faces and eyes** are texture, not geometry: a front view in even light lands them cleanly.

## Colour and line in the picture

- **Tripo's own upload box names three bad inputs** (its "Image Tips", read 27.11): "Too Flat (2D)", "Messy Background", "Subject Incomplete". Check every picture against those three before it goes in.
- **Shading helps the shape, and the texture step removes it.** A reference with soft, even studio shading gives Tripo the form; flat unshaded colour gives flatter geometry. Hard light and cast shadows are what hurt. Turn on "remove lighting" (delight) when texturing so the shading does not stay painted on.
- A flat-colour or cel look for the game is made by the engine's shader on the finished model, not by a flat reference.
- Outlines drawn in the design are baked into the texture as lines. Keep them only if the project wants drawn lines on its models; a project that draws outlines with a shader wants the picture without them.

## When the image tool ignores the tail

Image models often add a soft ground shadow, a grey gradient and a shaded 3D look even when the prompt says flat and shadowless. A shaded, clay-like render is a good reference for shape. The shadow is not: it becomes a base. Clean the chosen picture with one edit before it goes to Tripo:
```
Using the picture as reference: remove the shadow and the ground under the <subject>; pure white background everywhere.
Keep exactly: the <subject>, its pose, its colours and its size in the frame.
```

## Checking a picture the user already has

Go through the rules table and answer in three lines: what is fine, what will hurt the model, and the smallest fix (cut out the background, reframe with a margin, an edit prompt to open the legs, a second view).
