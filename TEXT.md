# Text prompts: text-to-3D, negative and texture prompts

Text to 3D first draws its own picture from the words, then builds the model from that picture. It suits simple, common objects. For anything with a design, use pictures (INPUT-IMAGES.md).

## The formula

**Object, then style, then material, then form, then proportions.** Short keywords separated by commas, not sentences.

| Part | What to write | Example |
|---|---|---|
| Object | One noun phrase, first | "wooden barrel" |
| Style | One anchor: low-poly, stylized, cartoon, realistic, hand-painted | "stylized" |
| Material | Named surfaces, with how they take light | "rough oak staves, dull iron hoops" |
| Form | The silhouette and the parts | "bulging middle, two hoops, flat round lid" |
| Proportions | Sizes of parts against each other | "a little taller than wide" |
| Symmetry | When wanted, say it | "symmetrical" |

- Per Tripo's docs the prompt takes up to 1,024 characters. Short works better: the subject and its two or three strongest features carry the result; long lists of features add little and start to conflict.
- **Material over light.** Describe reflectivity as a property of the surface (matte, polished, brushed, oxidised). Never describe the lighting.
- **Colour:** one or two colours, each on a large area. More than two is better painted later.
- **One object.** Two subjects in a prompt give one or the other, or a blend.
- Leave out: scenes, backgrounds, poses in action, mood words (epic, dramatic), camera words, quality words (4k, masterpiece).

Good, in the docs' own words: "A low-poly medieval wooden treasure chest with iron hinges and a rusty lock." Bad: "A box."

Tripo's own guide puts the same thing in three parts: **subject, then detail (materials, construction, wear), then style**, and adds two rules: material words do more work than quality words ("pitted cast iron" is an instruction, "highly detailed" is a wish), and describe the target, not the thing to avoid. Change one thing per attempt: rewriting the whole prompt tells nothing about which word mattered.

## Templates

```
<object>, <style>, <material 1>, <material 2>, <form and parts>, <proportions>, symmetrical
```
Examples:
```
wooden barrel, stylized, rough oak staves, two dark iron hoops, bulging middle, flat round lid, a little taller than wide, symmetrical
```
```
clay pot, stylized, smooth matte terracotta, thick rolled rim, three raised bands, wide opening
```
```
round wooden shield, stylized, planked oak, thick iron rim, central iron dome, four rivets
```

## Negative prompt

Up to 255 characters per the docs; keep it to a few words, and only for what has actually appeared:

- Clutter: `no base, no ground, no background`
- Duplicates: `single object, no duplicate parts, no extra limbs`
- Light baked in: `no shadows, no reflections`

A long negative list does not help. A cleaner picture or a new try does more.

## Text alongside a picture

Per the API docs, text and picture inputs are separate modes. Some Tripo screens offer a text box next to the picture: when the user's screen has one, use it only for what the picture cannot show: the material ("matte leather"), the style anchor, "symmetrical", or what the hidden side is ("flat plain back"). Confirm on first use and record it in MODEL-NOTES.md.

## Texture prompt (retexture)

When the shape is right and the paint is wrong, keep the model and texture it again (on Smart Mesh, texture is always its own step after generation):

- **Text:** the surface, not the object: `worn dark leather with scratches`, `flat hand-painted colours, warm orange fur, cream belly, no gloss`.
- **Style picture:** one of the project's approved pictures can steer the paint style together with the text.
- **Reference pictures:** the design's own views (front required, two or more) give the closest match to the design.
- Keeping the geometry seed and changing the texture seed gives a new texture on the same shape.
- Turn on "remove lighting" when the reference has painted shadows, unless the drawn look is the point: for inked art with drawn highlights leave it off, or the skin loses the ink and highlights (SETTINGS.md, "Remove lighting").

## From a design to words

When a design picture exists but the user wants text mode (a quick, cheap blockout), read the picture and write only what defines the silhouette: the object, its three biggest shapes, its materials. Details come from the picture route later.
