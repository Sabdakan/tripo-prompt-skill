# Moving assets and steady ones

Decide which it is before any picture is made. It changes the pose, the parts, the generator, the polycount and the export.

## Which is it

| Kind | Examples | What Tripo must deliver |
|---|---|---|
| **Steady** | Rocks, plants, buildings, a windmill's body; also anything moved only as a whole (a rolling barrel, a thrown stone) | One solid model |
| **Moves in rigid parts** | A windmill's sails, a turret, a door, a wheel, a lid, a drawbridge | Each moving part as its own piece, cleanly separable, its turning point known |
| **Bends** | Animals, characters, many-legged creatures, tails, ropes | One model in a neutral pose, built to bend at its joints |

An asset the engine only slides, rolls or throws is steady: nothing inside it moves.

## The motion card (every moving asset, before it is drawn)

```
MOTION CARD - <asset> - v<n>
Moves: <one line each: walks; turns its head; swings its tail / the sails turn; the gate swings open>
Parts that move: <legs x4, tail, head / sails, gate>     Parts that stay: <body / walls, frame>
How each part moves: <bends at hip and knee / turns on an axle, a full turn / swings on a hinge, from shut to 90 degrees / slides along the rail>
Turning points: <where each rigid part turns, in words and marked on the design>
Who animates it: <the engine's code | a shader | a skeleton in a 3D program | Tripo's auto-rig>
Rest pose for the model: <legs square, tail clear, mouth closed / sails still, gate shut>
On screen: <hundreds at once and small / one, seen close>
```
It is kept in the asset's shared folder with its Asset Card. The design is drawn from it, and the model is checked against it.

## What each kind needs

| | Steady | Moves in rigid parts | Bends |
|---|---|---|---|
| **The design** | As it looks | Every moving part with a visible joint and a gap around it; nothing hiding the joint | Limbs thick and apart; joints visible; clothing in attached layers |
| **Pose in the pictures** | As it stands | The rest position from the motion card | Neutral: A-pose or T-pose; legs spread; nothing overlapping |
| **Generator** | Smart Mesh, P1.0 Fast | Smart Mesh, P1.0 Fast | **Smart Mesh, P2.0**: its quads and edge flow are made for rigging and bending |
| **Topology** | Triangles (P1.0 Fast has no other) | Triangles | Quads |
| **Polycount** | The budget (P1.0 Fast: 500 to 20,000) | The budget for each part | 1.5 to 2 times the budget, reduced afterwards; never so low that a joint has nothing to fold (P2.0: 500 to 25,000) |
| **Tries** | Number of Generation 1 | Number of Generation 1 | Number of Generation 4 (P2.0, same price as 1): four tries at one count, or for the first of a kind four counts ("Use Same Polygon Count" off) |
| **Parts** | None | Best: each moving part is **its own model from its own pictures** (its own budget and retries). Or one model split afterwards: Generate in Parts, or Segmentation with part completion, which rebuilds the hidden ends | None (one skin) |
| **Rig** | None | None: the engine turns the part about its turning point | The project's own skeleton in a 3D program; or Tripo: rig check, then the type (biped, quadruped, hexapod, octopod, avian, serpentine, aquatic) |
| **Export** | GLB | GLB, one file per part, or one file with named parts | FBX (keeps quads and skeleton) |

Smart Mesh is the generator for all three, because all are game assets. What changes is P2.0 with quads: pay for it only on models that bend (the button showed P2.0 at 100 credits against P1.0 Fast's 35 on 20.11.2026; read it again before quoting). On Smart Mesh the texture is a separate step after the shape is judged.

## What Tripo can be told about movement, and what it cannot

- **Tripo builds a still model. It does not take a description of how the thing moves.** The motion card reaches Tripo only through: the pose in the pictures, the parts drawn apart, the generator and topology picked, the polycount, and, if Tripo rigs it, the rig type.
- **The one exception is humanoids:** Tripo Studio announces "Humanoid Rigging & Text2Motion", movement written in words for a two-legged skeleton. Nothing like it is known for four-legged or many-legged bodies, or for machines.
- **Preset moves exist for a few skeletons only** (per the developer docs): a biped's idle, walk, run, jump, climb, dive, slash, shoot, hurt, fall and turn; one walk each for quadruped, hexapod and octopod; one "march" for serpentine and aquatic. Everything else (a gate swinging, a bite, a special attack) is animated outside Tripo.
- **Many small creatures on screen** are usually animated by the engine itself (a shader or one shared skeleton for all), not by a rig in each model. Then Tripo's rig is not used at all, and what matters is that every limb is a clean, separate shape.

## Checks for a moving model

Add these to LOOK AT for every moving asset:
- Every moving part is free of its neighbours: no web of mesh between legs, or between an arm and its frame.
- Joints have room: a gap at the hip, the armpit, the pin.
- Left and right match.
- The model stands in the motion card's rest pose.
- A rigid part is whole: its hidden end exists, and the hole it leaves in the base is closed.
- For a model that bends: the wireframe has loops around each joint, not long triangles across it.
