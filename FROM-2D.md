# From a 2D design to a 3D model

Most models start as 2D art the user makes in an image tool (Dreamina, or Tripo's own Image workspace) and then turn into 3D. This file carries what the picture side needs, so the chain works even without the `dreamina-prompt` skill. With that skill installed, use its cards and its log, and keep these rules on top.

## One design, two pictures

The same design gives two different pictures. Mixing them up is the commonest reason a good design gives a bad model.

| | The design picture | The model reference |
|---|---|---|
| What it is for | Deciding and approving the look; later store art and posts | Feeding Tripo |
| Light | Whatever looks good | Even, diffused, no shadow |
| Pose | Alive, in action | Neutral, limbs apart |
| Background | A scene, or plain | Plain white or flat grey, always |
| View | The best angle | Front (three-quarter for long objects), then matching views |
| Extras | Riders, props, effects, ground | Nothing but the one object |

## The chain

0. **Steady or moving?** Decide first ([MOVING.md](MOVING.md)). A moving asset gets a motion card before it is drawn: it sets the pose, the parts and the generator.
1. **Cards.** The project's Style Card and one Asset Card for this model (formats below). Reuse `docs/dreamina/cards.md` when it exists.
2. **Design picture.** Made and approved for its look. Design it for 3D from the first sketch ("Designing so it survives 3D").
3. **Model reference.** An **edit of the approved design**, never a fresh generation, so the design stays the same object:
   ```
   Using the picture as reference: redraw the same <subject> as a model reference for 3D modelling: alone, <pose from INPUT-IMAGES.md>, front view, filling the frame with a small margin, plain white background, even diffused lighting, no shadow under it.
   Keep exactly: the design, the proportions, the colours and every mark of the <subject>.
   ```
4. **Views.** Tripo's own Generate Multi-Views from the model reference first (trained for 3D, per Tripo's help), checked against the design. If they drift, Dreamina's **Angles** tool (new camera angles of the same subject from one reference picture). If that drifts too, each view as its own picture in the image tool, a separate generation with the model reference attached (INPUT-IMAGES.md, "Views"); never several views in one picture.
5. **Check** every picture against INPUT-IMAGES.md's rules table. Fix with one-change edits (below).
6. **Tripo:** the card from SETTINGS.md, then the result read with FEEDBACK.md.
7. **Compare the model with the design:** outline, proportions, counts, colour zones, the identifying mark. Paint that drifted is a retexture from the views, not a new model.
8. **File the shared set** (below) when the model is approved, so a redo starts from the same pictures and the whole team works from one approved version.

## The shared set

One folder per asset in the team's shared place (a shared drive; PROJECT-NOTES.md says where). An approved character, building or object is shared the moment it is approved, with everything needed to draw, model or film it again:

| In the folder | What it is | Who uses it |
|---|---|---|
| The Asset Card, with the Style Card's version | The words that define it | Everyone writing a prompt for it |
| The approved design picture | The look | Design, social pictures |
| The model reference and the views (and the top check picture) | What went into Tripo | A redo; a retexture |
| The Tripo card that made the kept model | The settings | A redo; the next asset of the same kind |
| The model file | The asset itself | The game |
| Stills of the approved model: front, back, both sides, three-quarter, the game's angle | How it really looks in 3D | Social pictures and videos, as the character's reference picture |

- **The stills of the approved model become the character's reference** for every later picture and clip. A social post drawn from the model's own stills matches the game; one drawn from an old concept does not.
- **One approved version at a time.** A redo gets a new version number on its files (`_v2`); the old ones stay in the folder, marked as replaced.
- **Cards live there too.** The shared copy is the one everybody pastes from; a card changed in a chat is not changed until the shared copy is.
- Reference photos and other people's art kept for study are marked "reference only" and never leave the folder.

## Designing so it survives 3D

- **Few big shapes.** A model is read by its outline at its size on screen. When the player can turn the camera or the map, it is read from every side: design all the way round, with something to see on each side.
- **Thick, separate limbs** with gaps wider than the limbs. Hair and fur as solid clumps. Clothing in attached layers.
- **Opaque and matte.** Glass, chrome and glow are set in the engine later.
- **Colour in clear zones,** one material per zone, flat. Each zone becomes a clean patch of texture.
- **One identifying mark** that survives at small size (a stripe, a notch, a cloth).
- **Moving parts drawn as their own pieces** with a visible joint, so they can be modelled apart.
- **Symmetric** unless the asymmetry is the point; it is read from a centred front view.
- **No lettering.** Signs and runes are decals added later.
- If the engine draws the outlines and the toon shading, the model reference has no outlines and no cast shadows, but keeps soft studio shading on its forms: Tripo reads the shape from it, and "remove lighting" takes it off the texture.

## Keeping one style across a whole project

Tripo does not learn a style. Per its own pages it has no model trained on the user's art, and its image tool has no memory: the same prompt run twice gives two different drawings, and a new view made without the first picture attached is a different creature. The style is locked in the 2D step, by these, strongest first:

1. **A style anchor set.** One approved picture for each kind of thing: a creature, a plant, a building, a prop. Every new picture of that kind is made with its anchor attached ("in the same style, colours and finish as the reference picture: <new subject>").
2. **One image tool and one model** for the whole project. A tool with a saved or trained style (a saved style in Dreamina, a trained style model elsewhere) beats a tool without one; use Tripo's own image tool for "the same thing from another side", with the picture attached.
3. **The Style Card pasted unchanged,** with its colours as hex plus a name. A red door is red because the card says "#B03A2E brick red door", every time.
4. **The same tail** on every model reference (INPUT-IMAGES.md), so light and framing never vary.
5. **In Tripo:** the pictures in, with texture alignment "original image" so the design's colours are kept; a style reference picture on the texture step when repainting; seeds kept when a shape must repeat.
6. **In the engine:** a project whose shader or materials repaint every model (a toon shader, a shared palette) gets its final unity there. Then the model's shape and its light-and-dark matter more than the texture's exact colours.

A picture that came out in a different style is not fixed by rewording: attach the anchor and run it again.

**A trained style model is the strongest lock.** No self-serve 3D tool trains on the user's own 3D style (checked 19.11.2026: Tripo, Meshy no; Kaedim only as a managed service; Sloyd lists custom styles, mechanism unclear). The working pattern is a **2D style model trained on 10 to 30 pictures in the final look** (Scenario, Layer, or a LoRA on a local image model), whose pictures then go into Tripo. The training set must already be in the final look: a model learns the style it is shown, so loose concept art trains a loose style.

## Cards

```
STYLE CARD - <project> - v<n>
Medium: <flat-colour illustration / gouache / ink over flat colour>
Line: <who gets outlines, how heavy, what colour>
Colour: <3-5 colours as hex + name, one marked ACCENT>
Light: <the usual light story>            <- design pictures only; dropped for model references
Detail: <where detail goes and where it stops>
Surface: <paper grain / brush texture / none>

ASSET CARD - <name> - v<n>
Shape: <the outline in one line: proportions, the biggest forms>
Counts: <four legs, one tail, two ears / four wheels / two doors>
Colour: <2-3 colours as hex + name, each with its zone>
Materials: <one per zone: matte fur, rough bark, hammered brass>
Marks: <the fixed details that identify it>
In the game: <size on screen, the camera's angle, what moves>
Primary picture: <the approved design> · Model reference: <file> · Views: <files>
```
The Asset Card feeds the design prompt, the model reference, the Tripo card (polycount from "In the game") and the comparison at the end.

## Writing the picture prompts

- **Design picture:** format and purpose, subject (the Asset Card), place, composition, light and mood, then the Style Card last. Sentences, under about 200 words.
- **Model reference and views:** subject, detail, style, then the neutral tail (INPUT-IMAGES.md) with soft studio shading and no cast shadow. No place, no mood, no light story.
- **Card text is pasted unchanged** between prompts; colours are hex plus a name.
- **Counts are stated positively** ("exactly four legs"), and what is wanted is described, not what is unwanted.
- **Attached pictures are named by what they show** ("the fox from the reference picture"), and a picture that carries the design is not described again in words.
- **No names of artists, studios, films or games.**

## One-change edits for a model reference

Each starts "Using the picture as reference:" and ends "Keep exactly: everything else."

| Problem in the picture | The one change |
|---|---|
| A shadow or ground under it | "remove the shadow and the ground; plain white everywhere" |
| Limbs overlap or touch the body | "spread the legs evenly, clear of the body and of each other" |
| An action pose | "the same character standing in a neutral A-pose, arms away from the sides" |
| Rider, passenger or held prop | "remove the <rider>; only the <cart> remains" |
| Hard light, strong highlights | "soft even studio light from all sides, matte surfaces, no cast shadow" |
| Flat colour with no shading (Tripo reads no form) | "the same design with soft studio shading that shows its forms, matte" (or Tripo's 3D Enhance template) |
| Outlines the shader will draw | "remove the dark outlines; flat colour shapes only" |
| Cropped or too small | "the whole <subject> in frame, filling it with a small margin" |
| Thin parts | "legs and tail twice as thick" |

## Which image tool and model

- **Iterate on the cheapest route the user's plan gives** (a model with an unlimited or free-per-day allowance), and make the final reference on the strongest model. MODEL-NOTES.md of each skill records which is which on the user's plans.
- **Tripo's Image workspace** sits one click from Generate 3D, has Generate Multi-Views and a "3D Enhance" template that gives flat concept art a readable form, and offers several image models.
- **Dreamina** keeps the model's design in the same hand as the rest of the project's art.
- **One tool per asset** from design to views where possible: changing tools mid-chain changes the drawing hand, and the views stop matching.
