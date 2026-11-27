# Worked examples

Complete answers in the skill's output format, for a made-up adventure game whose camera turns all the way round the player. Budgets and names are examples: real ones come from the project. Prices are the numbers Tripo's Generate button showed on 20.11.2026; read the button again before quoting them.

---

## 1. Wooden barrel - Example game - Text to 3D

TRIPO CARD  Generator: Smart Mesh, P1.0 Fast · Polycount: 1,500 · Topology: triangles · Number of Generation: 1
            Texture: the later Texture step, standard, PBR off · After: nothing · Export: GLB, pivot at bottom centre · A try costs: 35 on the button, plus the Texture step
MOTION      steady (the game rolls and throws it only as a whole)
PICTURES    none (text)
ASSUMED     a closed barrel with a lid; it rolls in the game, so it must be round from every side

PROMPT
```
wooden barrel, stylized, rough oak staves, two dark iron hoops, bulging middle, flat round lid, a little taller than wide, symmetrical
```
NEGATIVE
```
no base, no ground, no stand
```

LOOK AT     roundness from every side · both hoops run all the way round · the lid and the bottom are flat and closed · the staves read at this polycount
IF IT COMES OUT WRONG
- A flat or lumpy side -> a new try first; then add "round from every side"
- Staves vanish at this polycount -> generate at 2,500, or keep them in the texture only
- Looks like a photo of a real barrel -> "stylized, simple large staves, hand-painted colours"

---

## 2. Windmill - Example game - Multiview to 3D, from a 2D design

Picture check (the user's design picture): a good design, and not yet a model reference. Three things will hurt the model: a cast shadow on the ground (it becomes a base), the miller and a cart standing against the wall (they fuse with the building), and the three-quarter view from above (the camera turns, so the back must be drawn, not guessed). The sails are solid boards, which is good: a lattice would melt.

Step 1, the model reference, as an edit of the approved design:
```
Using the picture as reference: redraw the same windmill as a model reference for 3D modelling: alone, without the miller and the cart, front view at eye level, filling the frame with a small margin, plain white background, even diffused lighting, no shadow under it.
Keep exactly: the design, the proportions, the colours and every detail of the windmill, its stone base and its sails.
```

Step 2, the other three views. First Tripo's own Generate Multi-Views from the model reference. If its views drift from the design, Dreamina's Angles tool from the same picture. If that drifts too, each view as its own generation with the model reference attached (shown for the left side; repeat for the right side and the back):
```
Using the picture as reference: the same windmill seen from the left side, straight on at eye level, for 3D modelling. One windmill only, the same size in the frame as in the reference.
Keep exactly: the design, the proportions, the colours and every detail of the windmill, its stone base and its sails.
Plain white background, even diffused lighting, no shadow, the whole windmill in frame with a small margin.
```
Four separate files, never one sheet.

Motion card (the sails move, so this building is a moving asset): the sails turn on an axle at the front of the cap, a full turn, all the time; the body and the base stay still; the game's code turns the sails. So the sails are drawn at rest with a clear gap between their hub and the cap, and are cut free after modelling, or made as their own model.

TRIPO CARD  Generator: Smart Mesh, P1.0 Fast · Polycount: 6,000 · Topology: triangles · Number of Generation: 1
            Texture: the later Texture step, standard, PBR off, alignment "original image", remove lighting on · After: cut the sails free in the 3D program · Export: GLB, pivot at bottom centre, bottom flattened · A try costs: 35 on the button, plus the Texture step
MOTION      rigid parts: the sails turn on the axle at the front of the cap; the game's code turns them
PICTURES    front -> Front · left side -> Left · right side -> Right · back -> Back
ASSUMED     the miller and the cart are separate models; the sails are one piece, cut free after modelling

LOOK AT     a full turn: no side looks like a back · the sails are one clean piece with a gap at the hub, not fused to the cap · the bottom is flat · the ivy on the base reads as a few big clumps · from above, at the game's angle
IF IT COMES OUT WRONG
- One side is plain or invented -> that view was weak: redraw it and run again
- The sails are fused to the cap -> Edit Mesh on that region; if it keeps missing, make the sails as their own model
- The ivy is a smooth blob -> redraw it as five or six large clumps in the design

---

## 3. Fox scout - Example game - Multiview to 3D

The views do not exist yet, so the pictures come first: four separate pictures, never one sheet.

Motion card: walks and runs on four legs, the tail swings, the head turns; it bends at the shoulders, hips, neck and tail. Animated outside Tripo on the project's shared four-legged skeleton. So: a neutral pose, every leg separate, quads.

Picture 1, the anchor (the side shows most of a four-legged animal):
```
A small cartoon fox scout seen from the left side, straight on at eye level, for 3D modelling: slim and alert, a big head about a third of its body length, large dark oval eyes, two tall pointed ears. Exactly four thick legs, standing square, spread evenly and clear of the body and of each other; one thick tail held straight out behind as a single solid shape, clear of the back legs; mouth closed.

Flat matte colour: #D9792B warm orange fur, #F2E6D0 cream chest and belly, one #3B6E8F slate blue scarf tied around the neck.

Simplified chunky forms, matte surfaces, no outlines; soft even studio shading that shows the forms; plain white background, no cast shadow, the whole fox in frame with a small margin.
```
Pictures 2 to 4: first Tripo's own Generate Multi-Views from picture 1 (trained for 3D). If its views drift, Dreamina's Angles tool from picture 1. If those drift too, make the front and the back each as its own generation with picture 1 attached:
```
Using the picture as reference: the same fox seen from the front, straight on at eye level, for 3D modelling. One fox only, the same size in the frame as in the reference.
Keep exactly: the design, the pose, the proportions, the colours and the scarf.
Plain white background, even diffused lighting, no shadow, the whole fox in frame with a small margin.
```
Picture 4, the right side: picture 1 flipped in an editor; move the scarf's knot back by hand if it sits on one side.

TRIPO CARD  Generator: Smart Mesh, P2.0 · Polycount: 5,000 (P2.0 allows up to 25,000) · Topology: quads · Number of Generation: 4, four tries at this one count; keep the best whose legs and tail hold
            Texture: the later Texture step, standard, PBR off, alignment "original image", remove lighting on · After: reduced to 2,500 in the 3D program; no rig in Tripo (the project's shared skeleton) · Export: FBX · A try costs: 100 on the button for one; read it with 4 picked
MOTION      bends: legs, neck and tail; animated on the project's shared skeleton in a 3D program
PICTURES    front -> Front · left side -> Left · right side -> Right · back -> Back
ASSUMED     the fox is small on screen and seen from every side, because the camera turns; outlines are drawn by the game's shader, so the design has none

LOOK AT     a full turn, then from above against the top check picture · four separate legs, none fused to the body or to each other · the tail is one solid piece, clear of the back legs · both ears present · left and right match · the scarf sits in the same place on every side
IF IT COMES OUT WRONG
- Legs fused or missing -> thicker legs and wider gaps in the views; a new try
- All four tries lost a leg -> one new run of 4 with "Use Same Polygon Count" off: 6,000, 8,000, 10,000 and 12,000, for the same 100 credits; keep the lowest count that held
- The top is wrong or smeared -> retexture with the front and side views as references; fix what is left in the 3D program
- Left and right differ -> mirror the left view to make the right view, so both are identical
- The tail came back as noise or loose cards -> draw it as one solid shape in the views

---

## 4. Fox scout - Example game - Retexture

The shape was kept; the paint came out glossy and too red.

TRIPO CARD  Texture again on the kept model: standard, PBR off, remove lighting on · A try costs: the Texture step's price on the button
PICTURES    front and left views of the design -> texture references

PROMPT
```
flat hand-painted colours, warm orange fur, cream chest and belly, one slate blue scarf, matte, no gloss
```

LOOK AT     the orange against the design · the cream chest · the scarf · no shine left
IF IT COMES OUT WRONG
- Still glossy -> set the surface in the engine: PBR stays off, roughness at full

---

## 5. A result round

User, with four screenshots: "close. The shape is good but the two back legs are merged into one and there's a little plate under the feet."

Answer:

Two things: a merged pair of legs and a base. Both come from the picture, not from settings. In the back view the two back legs overlap, and the side view shows a faint shadow under the feet.

Change this try (one thing): the back view. Edit prompt for it:
```
Using the picture as reference: move the two back legs apart so there is a clear gap between them, and remove the shadow under the feet.
Keep exactly: the fox, its colours, its size and the white background.
```
A changed picture is a new generation at the normal price (Smart Mesh, P2.0: 100 on the button), again four tries at the same 5,000. If the plate is still there afterwards, cut the background out of all four views.

Logged in `docs/tripo/prompt-log.md`: fox scout, try 2, "close", back legs opened in the back view.
