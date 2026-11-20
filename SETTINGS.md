# The Tripo card: model, polycount and every other setting

Names are Tripo Studio's where its help pages give them, and the developer docs' otherwise. Use what the user's screen shows and record it in MODEL-NOTES.md.

## Which generator

Tripo Studio has two, and its help page draws the line itself:

| | **Smart Mesh** | **HD Model** |
|---|---|---|
| Made for | Game assets, real-time apps, web 3D | 3D printing, sculptures, visual art |
| Polygons | 5,000 by default. P1.0 Fast: 500 to 20,000 triangles. P2.0: 500 to 25,000 quads (seen on the screen, 20.11) | 500 to 2 million, quads or triangles |
| Credits (button, 20.11) | P1.0 Fast 35; P2.0 100; texture is a separate step | 55 with texture at 4K, PBR and remove lighting |
| Speed | Seconds | Minutes |
| Gives | Clean, light topology that is easy to edit, rig and animate | Maximum geometric detail |
| Fix one area | Edit Mesh regenerates a selected region | - |

- **A game asset is Smart Mesh**, generated straight at the polycount it needs. No separate low-poly step.
- **Smart Mesh P2.0** (an add-on with a higher price) adds native quads and better edge flow. Worth it for models that will be rigged and bent; not needed for a rock or a building.
- **HD Model** is for a hero asset shown close in a render or trailer, for printing, or as a detailed source that is reduced afterwards (Retopology with Smart Lowpoly). For an ordinary game asset it costs more steps for no gain.

## Polycount

The project's budget wins. Without one:

| Asset on screen | Triangles |
|---|---|
| Small background prop | 500 to 2,000 |
| Prop or building the player looks at | 3,000 to 10,000 |
| Small creature, many on screen | 2,000 to 5,000 |
| Main character or boss seen close | 10,000 to 30,000 |

What Tripo's help says happens at the edges:
- **Too low:** forms simplify, thin parts disconnect, fingers, straps and gaps collapse into one surface.
- **Too high:** extra faces pile up on hidden surfaces and small parts; hard surfaces get long thin triangles.

How to choose in practice:
- **Four tries at one count.** Smart Mesh's "Number of Generation: 1 / 2 / 4" (members) gives four results at the **same** polycount: the screen has one polycount for all four (seen 20.11). Use it to pick the best of four at one count. A spread over several counts is one run per count, each at the full price. So: one run of 4 at the count most likely to hold (for thin legs, 1.5 to 2 times the budget), keep the best, reduce afterwards; raise the count and run again only if every one of the four lost parts.
- **Thin parts need room.** A creature with thin legs, ears or a tail is safer generated at 1.5 to 2 times the game budget and reduced afterwards in a 3D program, where the reduction can be steered. A chunky prop can be generated at the budget itself.
- A model that lost pieces is often short of polygons, or holds too many parts for one budget: raise the count, or split it into components and generate each alone.

## Texture

| Setting | Choice |
|---|---|
| Texture | On, unless the model is painted elsewhere |
| PBR | Colour, metal, roughness and normal maps. Turn it on only if the engine's material uses those maps. A toon or flat-shaded game that sets its own roughness and ignores normal maps needs colour only |
| HD texture, 8K | For assets seen close in a render. A game that caps textures at 1024 or 2048 px gains nothing from them |
| Style reference | An approved picture steering the paint style, with a text prompt |
| Remove lighting | On whenever the reference is shaded (the normal case: shading helps the shape, and this keeps it off the texture) |
| Alignment | "Original image" keeps the design's colours; "geometry" when picture and model disagree |

## Other generation settings

| Setting | Choice |
|---|---|
| Topology | Triangles for static assets going straight to the engine. Quads (P2.0) for models edited or rigged in a 3D program |
| AI Complete | A toggle at generation for an input that is not a clean cut-out; fills what the picture does not show |
| Generate in parts | Separate parts for a model whose pieces move or swap (a windmill's sails, armour plates). Texture afterwards |
| Symmetry | Read from the input, not a switch: a centred, front-facing picture gives a symmetric model |
| Auto size | Real-world metres. Off when the project sets its own scale |
| Edge-flow reference (P2.0) | A grey clay picture with a black wireframe drawn on it tells P2.0 where the loops run. Only for characters that bend at joints; start the polycount near the density drawn |

## Agentic Canvas: the same steps for every asset of a kind

Tripo Studio's node canvas (launched 2026-11) runs a whole chain, from the pictures to the export, as one workflow:
- **Build one workflow per kind** (a static model; a creature) once: generator, polycount, texture, remove lighting, export. An Agent in the canvas can plan it from a sentence ("a game-ready model from these four views, Smart Mesh at 6,000 triangles, colour texture only, GLB"), or nodes are placed by hand.
- **Reuse it:** replace the input pictures and rerun; downstream steps pick up the new input. Save a copy per asset, or run several inputs as a batch.
- **Cost:** the plan and any rearranging are free; each node costs what the same step costs in the normal workspace, shown before it runs; failed nodes are refunded.
- **AI 3D Lab** (a node added after a node with an output): inspects geometry, repairs holes and artifacts, **assembles separately generated parts into one model**, adds detail. Credits vary by task, shown before confirming.
- The same settings on every asset of a kind is itself a way to keep the set consistent.
- For a single model or a quick texture edit, the normal 3D Workspace is faster.

## After generation

1. **Look first** (FEEDBACK.md). Stop regenerating once the silhouette and the main forms are right.
2. **Edit Mesh** for one bad region: drag the box over it, Retry Selection, save. Not for a polycount problem.
3. **Texture** (or retexture).
4. **Segmentation / part completion**, only if parts are needed after all.
5. **Rig**, only if Tripo rigs it: rig check, then the type (biped, quadruped, hexapod, octopod, avian, serpentine, aquatic, others). Many projects rig on their own shared skeleton instead.
6. **Export.**

## Export

| Going to | Format | Notes |
|---|---|---|
| Godot, web | GLB | PBR textures inside; small. May triangulate quads |
| A 3D program for rigging, Unity, Unreal | FBX | Keeps quads, skeleton and texture references |
| Printing | STL or 3MF | Geometry only |

- Tripo exports Y-up. Check scale on import; set facing and scale once, in the engine or the 3D program.
- **DCC Bridge** sends a model in one click, with materials and scale set, to Blender 4.1+, Godot 4.6+, Unity, Unreal and others. The bridge add-on is installed in the tool and stays running during the transfer.
- For anything that stands on the ground: pivot at bottom centre, bottom flattened, when the export step offers it.

## Redoing a model, and what it costs

Tripo's pages say:

| Case | Cost |
|---|---|
| A generation fails | Nothing: credits come back within an hour |
| Retry of a generation | "Free retry": none on Free, 3 on Pro, unlimited on Max and Team (pricing page). What counts as a retry is not defined in the help pages: the button shows the cost before it is pressed |
| Several results from one request | Subscribers: "Number of Generation" 1, 2 or 4, all at the same settings and polycount. The pricing page says for the same credit cost; read the button with 4 picked |
| One bad region | Edit Mesh, Retry Selection (Smart Mesh) |
| Good shape, bad paint | Texture again: the shape is kept |
| A changed input (new picture, new views, other polycount) | A new generation at the normal price |
| Going back | Edit history: 1 day on Free, 7 days on Pro, permanent on Max |

Credit prices on Tripo's two own pages disagree (read 2026-11-19): the pricing page lists HD Generate 15, Smart Mesh 35 (P2.0 +65), Texture 10 (PBR +5, HD +10, style reference +5), Retopology 5 (Smart Lowpoly +30, quads +5), Segmentation 5, Auto Rig 20; the help page lists Generate 25 and Segmentation 40. The number on the button is the truth: read it once and write it in MODEL-NOTES.md. Web-app credits are not API credits.

Order the work so cheap steps come first: judge the bare shape before texturing, and the textured model before anything else.
