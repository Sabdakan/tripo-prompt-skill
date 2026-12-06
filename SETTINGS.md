# The Tripo card: model, polycount and every other setting

Names are Tripo Studio's where its help pages give them, and the developer docs' otherwise. Use what the user's screen shows and record it in MODEL-NOTES.md.

## Which generator

Tripo Studio has two, and its help page draws the line itself:

| | **Smart Mesh** | **HD Model** |
|---|---|---|
| Made for | Game assets, real-time apps, web 3D | 3D printing, sculptures, visual art |
| Polygons | 5,000 by default. P1.0 Fast: 500 to 20,000 triangles. P2.0: 500 to 25,000 quads (seen on the screen, 20.11 and 27.11), and since 05.12 also triangles, 500 to 50,000 | H3.1, H3.0, H2.5: 500 to 2 million, quads or triangles (quads up to 50,000). H3.5 Preview: up to 5 million, no topology choice |
| Credits (button, 27.11) | P1.0 Fast 35; P2.0 100 for 1, 2 or 4 tries; texture is a separate step | H3.5 Preview 60 (struck price 130); H3.1 55; H3.0 and H2.5 40; each with texture at 4K, PBR and remove lighting |
| Speed | Seconds | Minutes |
| Gives | Clean, light topology that is easy to edit, rig and animate | Maximum geometric detail |
| Fix one area | Edit Mesh regenerates a selected region | - |

- **A game asset is Smart Mesh**, generated straight at the polycount it needs. No separate low-poly step.
- **Smart Mesh P2.0** (an add-on with a higher price) adds native quads and better edge flow. Worth it for models that will be rigged and bent; not needed for a rock or a building.
- **HD Model** is for a hero asset shown close in a render or trailer, for printing, or as a detailed source that is reduced afterwards (Retopology with its Smart Mesh switch). For an ordinary game asset it costs more steps for no gain.
- **H3.5 Preview** (new on 27.11) promises "faithful forms ... for 3D printing and game asset workflows", but it has no topology or low-count setting: for a game it is a detailed source to reduce, like H3.1, until a test says otherwise.

HD Model's price moves with its settings (H3.1, read 27.11; default 55 = Ultra Mesh Quality on, texture 4K, PBR on, remove lighting on, triangles):

| Change | Button |
|---|---|
| Ultra Mesh Quality off | 40 |
| Texture off | 30 |
| Texture 2K / 8K | 45 / 65 |
| PBR off, or remove lighting off | 50 each |
| Quads | 60 |
| Generate in Parts on | 60 |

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
- **Four tries for the price of one (P2.0).** "Number of Generation: 1 / 2 / 4" costs the same for 1, 2 or 4 (seen 27.11, a paid plan; P1.0 Fast has no such choice). Under it, "Customize Poly Counts" opens the Topology panel: with **"Use Same Polygon Count"** on, the four share one count; turned off, Model 01 to Model 04 each take their own count (500 to 25,000). Two ways to use it:
  - **Four tries at one count** when the count is known: the best of four, for the same price.
  - **A spread of four counts** when it is not (a first model of a kind, thin legs): for example the budget, 1.5 times, 2 times and 3 times it. Keep the lowest count that held every part; that count becomes the kind's card.
  - Raise the counts and run again only if every one of the four lost parts.
- **Thin parts need room.** A creature with thin legs, ears or a tail is safer generated at 1.5 to 2 times the game budget and reduced afterwards in a 3D program, where the reduction can be steered. A chunky prop can be generated at the budget itself.
- A model that lost pieces is often short of polygons, or holds too many parts for one budget: raise the count, or split it into components and generate each alone.

## Texture

| Setting | Choice |
|---|---|
| Texture | On, unless the model is painted elsewhere |
| PBR | Colour, metal, roughness and normal maps. Turn it on only if the engine's material uses those maps. A toon or flat-shaded game that sets its own roughness and ignores normal maps needs colour only |
| Resolution | The Texture step on 27.11: **2K 10, 4K 20, 8K 30 credits**. 8K is for assets seen close in a render. A game that caps textures at 1024 or 2048 px gains nothing from 4K or 8K: pick 2K |
| Style reference | "Create Your Own Texture Style": upload an approved picture (its look is applied to the texture), or a preset (Mecha Pop, classic, Wood) |
| Input | One picture, multi-views, or a text prompt (up to 1,000 characters) |
| Remove lighting | On whenever the reference is shaded and the model should look like a lit object (the normal case: shading helps the shape, and this keeps it off the texture). **Off when the drawn look is the point** (inked art with drawn highlights): on, it strips the ink and the highlights, and the skin comes out flat and blotchy, unlike the picture (seen 06.12.2026 on six skins; off, each read like its picture). The engine's own light then falls on drawn highlights too. It did not change the price |
| Alignment | Per the docs: "original image" keeps the design's colours; "geometry" when picture and model disagree. Not on the Texture panel on 27.11 |
| Fix a patch of paint | Edit, Magic brush: Gen Mode describes the new paint for the current view (Generate Preview, 5 credits; Creativity Strength left for a closer match); Paint Mode paints by hand with brush, bucket, eraser and colour picker, free |

## Other generation settings

| Setting | Choice |
|---|---|
| Topology | Triangles for static assets going straight to the engine. Quads (P2.0) for models edited or rigged in a 3D program |
| Part completion (once "AI Complete") | A switch in HD Model's Geometry & Texture. Its tooltip (27.11) says it improves the input picture during generation, with minor adjustments; it did not change the price. Off for an approved design, so nothing in it is altered |
| Generate in parts | Separate parts (Balanced: 6 to 15) for a model whose pieces move or swap (a windmill's sails, armour plates). HD Model, members only, +5 credits on H3.1. Texture afterwards |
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
3. **Texture** (or retexture); Edit's Magic brush for a patch of paint.
4. **Segmentation / part completion**, only if parts are needed after all.
5. **Rig**, only if Tripo rigs it. Many projects rig on their own shared skeleton instead.
6. **Export.**

The tools on the left rail, with the prices their buttons showed on 27.11 (a paid plan):

| Tool | What it does | Credits |
|---|---|---|
| Segment | Splits the model into parts: Auto (Simple 3-6, Balanced 6-15, Detailed 15+ parts) or Custom (by description, by colour). Not for a rigged model | 40 |
| Part completion | Completes the hidden faces of segmented parts | read the button |
| Retopology | New topology for an existing model. With its Smart Mesh P1.0 switch ("easier-to-edit low-poly mesh"): quads 40 (up to 10,000), triangles 35 (up to 20,000). Without it: quads 10 (up to 50,000), triangles 5 (up to 150,000) | 5 to 40 |
| Smart UV | Unwraps UVs | 20 |
| Texture | See "Texture" above | 10 / 20 / 30 |
| Edit | Magic brush: a preview 5; painting by hand free | 5 |
| Upscale | The texture to 4K or 8K | 20 |
| PBR | PBR maps from the model | 5 |
| Rig | Humanoid (presets ActorCore, Mixamo, UE5 Mannequin, VRM 1.0, Unity Humanoid; T- or A-pose) or Other. The developer docs list more body types (quadruped, hexapod, octopod, avian, serpentine, aquatic): the screen shows only Humanoid and Other | 20 |
| Animate | A motion from text (1 to 10 s), multi-stage motion, or 97 presets; the model must be rigged first | 20 |

An HD model and Retopology (with Smart Mesh, triangles at the budget) is 55 + 35 = 90 credits: dearer than Smart Mesh at the budget (35), so that route is for when Smart Mesh loses detail that matters.

## Export

| Going to | Format | Notes |
|---|---|---|
| Godot, web | GLB | PBR textures inside; small. May triangulate quads |
| A 3D program for rigging, Unity, Unreal | FBX | Keeps quads, skeleton and texture references |
| Printing | STL or 3MF | Geometry only |
| Apple, USD pipelines | USD | |

- The Export dialog (27.11): file name; format USD, FBX, OBJ, STL, GLB or 3MF; texture resolution; **size** in m, mm, cm or inch (width x depth x height); "Send to" for DCC Bridge. Set the size to the project's real size there when it is known.
- Tripo exports Y-up. Check scale on import; set facing and scale once, in the engine or the 3D program.
- **DCC Bridge** sends a model in one click, with materials and scale set, to Blender 4.1+, Godot 4.6+, Unity, Unreal and others. The bridge add-on is installed in the tool and stays running during the transfer.
- For anything that stands on the ground: pivot at bottom centre, bottom flattened, when the export step offers it.

## Redoing a model, and what it costs

Tripo's pages say:

| Case | Cost |
|---|---|
| A generation fails | Nothing: credits come back within an hour |
| Retry of a generation | "Free retry": none on Free, 3 on Pro, unlimited on Max and Team (pricing page, again on 27.11). What counts as a retry is not defined in the help pages: the button shows the cost before it is pressed |
| Several results from one request | Smart Mesh P2.0: "Number of Generation" 1, 2 or 4 at the same price (seen 27.11), at one polycount or, with "Use Same Polygon Count" off, at four |
| Free trials | Badges on a paid plan's buttons ("Trial x2" on P2.0, "Trial x1" on 8K texture, Generate in Parts and Segment): those first runs show 0 credits |
| One bad region | Edit Mesh, Retry Selection (Smart Mesh) |
| Good shape, bad paint | Texture again: the shape is kept |
| A changed input (new picture, new views, other polycount) | A new generation at the normal price |
| Going back | Edit history: 1 day on Free, 7 days on Pro, permanent on Max |

Credit prices on Tripo's two own pages disagree (read 2026-11-19): the pricing page lists HD Generate 15, Smart Mesh 35 (P2.0 +65), Texture 10 (PBR +5, HD +10, style reference +5), Retopology 5 (Smart Lowpoly +30, quads +5), Segmentation 5, Auto Rig 20; the help page lists Generate 25 and Segmentation 40. The buttons on 27.11 settle most of it (MODEL-NOTES.md, "The paid screen"): Segmentation 40, Retopology 5 to 40, Texture 10 to 30, Auto Rig 20. The number on the button is the truth. The plans page of 27.11 says credits are shared across Studio and Tripo's MCP; earlier the MCP spent separate API credits.

Order the work so cheap steps come first: judge the bare shape before texturing, and the textured model before anything else.
