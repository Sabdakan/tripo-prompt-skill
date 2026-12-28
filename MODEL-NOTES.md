# Model notes: what Tripo's pages say, and what the user's Tripo shows

Tripo changes its models, names and prices often, and its own pages disagree with each other. The middle column is a claim; the right column is the truth for this skill. Fill it the first time each fact comes up.

## As seen in the user's Tripo

| Fact | Per Tripo's pages (read 2026-11-19) | Confirmed by the user |
|---|---|---|
| Generators in Tripo Studio | HD Model (H3.1, up to 2M polygons, minutes) and Smart Mesh (game assets, about 5,000 by default, seconds); Smart Mesh P2.0 as an add-on (quads) | Seen 20.11 (a free-plan account): tabs **HD Model** and **Smart Mesh**. HD Model's AI Model list shows H3.1 "Best Quality". Smart Mesh's list: **P2.0** and **P1.0 · Fast**. **Seen 27.11 (a Max plan):** HD Model's list is **H3.5 Preview** (New, "True 3D Fidelity"), **H3.1** "Refined & Reliable", **H3.0** "Fast & Balanced", **H2.5** "Legacy"; Smart Mesh's is still P2.0 and P1.0 - Fast. Prices and settings per model: "The paid screen" below |
| Smart Mesh range | 500 to 50,000 triangles; P2.0 quads 500 to 25,000, and since 05.12 triangles 500 to 50,000 | Seen 20.11 and again 27.11: **P1.0 Fast: triangles only (Quad greyed), 500 to 20,000, default 5,000. P2.0: quads only (Triangle greyed), 500 to 25,000, default 5,000.** **Seen 05.12.2026 (Max): P2.0's Topology panel offers Quad and Triangle; with Triangle the slider runs 500 to 50,000** (the Quad limit not re-read). The Smart Mesh panel has no texture settings: texture is the later Texture step |
| HD Model settings (Geometry & Texture) | - | Seen 20.11, defaults: Ultra Mesh Quality on, AI Complete off, Texture on, Texture Quality 2K / **4K** / 8K (8K members, "Trial x1"), Remove Lighting on, PBR on, Topology Quad / Triangle, Polycount 500 to 2,000,000 (set to 2,000,000). Members only: Generate in Parts, 8K Texture. **27.11:** the "AI Complete" switch now reads **"Part completion"** (its tooltip, headed "Upscale", says it improves the input picture during generation); the panel says "We'll automatically save your settings for next time"; every price is in "The paid screen" below |
| Credits on the Generate button | - | Seen 20.11: **HD Model 55** (with the defaults above, texture included); **Smart Mesh P1.0 Fast 35**; **Smart Mesh P2.0 100** (shown as 0 there: "Trial x2"). Matches the pricing page (Smart Mesh 35, P2.0 +65). **Same on 27.11** for H3.1, P1.0 Fast and P2.0 |
| Where polycount and topology are set | Model section, General Settings, Topology (P2.0, Quad, Polycount) | |
| Modes | Text, one picture, multi-view; an Image workspace for making and editing reference pictures | |
| Multi-view | 2 to 4 pictures: front, left, right, back; no top or bottom view | |
| Generate Multi-Views | In the Generate Model panel after a picture is uploaded or made; both generators | |
| Input pictures | 1024 x 1024 or larger advised; below about 512 too little; PNG safer than compressed JPEG; subject at 70 to 90% of the frame | |
| AI Complete | A toggle at generation for inputs that are not a clean cut-out | 27.11: the HD Model switch is now named "Part completion"; its tooltip describes improving the input picture |
| Edit Mesh | Bottom menu: box over a region, Retry Selection, Save (Smart Mesh) | |
| 4 generations at once | Subscribers, for the same credit cost | Seen 20.11 (free account): "Number of Generation: 1 / 2 / 4" beside one Polycount setting. **Seen 27.11 (Max): P2.0 only** (P1.0 Fast has no such choice). The button shows the **same price for 1, 2 and 4** (100 for P2.0). Under it, **"Customize Poly Counts"** opens the Topology panel, whose switch **"Use Same Polygon Count"** (on by default) turned off gives **Model 01 to Model 04 a polycount each** (500 to 25,000 apiece), still 100 credits. So one run of 4 can be four tries at one count **or a spread of four counts**. The 20.11 reading ("a spread is one paid run per count") was the free account's view and is replaced |
| Plans (upgrade offer, 20.11) | - | Max: 25,000 credits a month, $45 a month billed yearly ($540), "50% off"; Pro: 3,000 credits, $10 a month billed yearly. Max lists: Agentic Canvas 50% off AI 3D Lab credits, 100 concurrent tasks, batch-generate up to 30 models, permanent edit history, unlimited free retries and storage, unlimited batch exports and DCC Bridge. **27.11 plans page:** "Plans" below |
| The account read on 20.11 | - | A **free-plan** account (160 credits; banner "Upgrade to unlock Smart Mesh & Multi-Views"). **27.11: a Max plan** was read, every panel (the paid screen below) |
| Free retries | None on Free, 3 on Pro, unlimited on Max and Team. What counts as a retry is not defined | 27.11 plans table: Free retry "3" (Pro), "Unlimited" (Max, Team). The Retry button itself shows only on a model the user generated. **Read 28.12 (Max):** under a model made on the website stands **"Free Retry"**, its tip "Retry generation for free if you're not satisfied. The current version can be found in model history." (pressed once: it runs the same pictures and settings again without a window, 0 credits, about 3 minutes, nearly the same model; no way to change the input). A model made through the MCP has no such button: every redo there is a full paid run |
| Failed generation | Credits returned within an hour | |
| Edit history | 1 day Free, 7 days Pro, permanent Max and Team | |
| Credit prices (pricing page) | HD Generate 15 (Ultra +15, parts +30, texture +10, HD texture +10, quad +5); Smart Mesh 35 (P2.0 +65); Segmentation 5 (+5 a completed part); Retopology 5 (quad +5, Smart Lowpoly +30); Texture 10 (style reference +5, PBR +5, HD +10); Auto Rig 20 | |
| Credit prices (help page) | Generate 25, Segmentation 40, Retopology 5, Texture 10, Auto Rig 20, with similar add-ons | |
| Plans | Free 200 credits; Pro 3,000; Max 25,000; Team 90,000. Web-app credits are not API credits | |
| 8K textures | Max and Team: unlimited access | |
| Image generation inside Tripo | Models: Nano Banana, Nano Banana Pro, Nano Banana 2, GPT Image 2, Midjourney (Free: Nano Banana only). Cost: standard credits on Pro; **20 free a day, then 80% off** on Max; free on Team. "Unlimited access" on the plan cards means access to the models, not free generations | **27.11 (Max):** GPT Image 2, GPT Image 2.5, Nano Banana Pro, Nano Banana 2 (default), Nano Banana, Midjourney v8.2. A run of 4: GPT Image 2, 2.5 and Nano Banana Pro **80**, Nano Banana, Nano Banana 2 and Midjourney **40**, each shown struck through to **0** with a **"Free 0/1000"** badge; the plans table says Max has "Free monthly generations + 80% off thereafter", so about 1,000 free images a month. Prompt up to 10,000 characters; ratios 1:1, 16:9, 9:16, 4:3, 3:4; 1 to 4 images; a 4K Resolution switch. The count buttons did not change with an empty prompt, so the price per picture was not read |
| A custom or trained style | None found: Tripo does not train a model on the user's art; "enhanced custom style creation tools" are listed as planned. What exists: a style reference picture on the texture step, image-to-image with a picture attached, a consistency image model (Flux Kontext) in the image tool's model list on some accounts, and preset stylization of a finished model (Lego, Voxel, Voronoi) | |
| The image tool's results | Seen on the user's screen, 19.11.2026: Nano Banana returns three variations of one prompt; it rendered a shaded 3D look with a soft ground shadow although the prompt asked for flat colour and no shadow; a view made without the first picture attached came out as a different creature | yes |
| Agentic Canvas | A node workflow in Tripo Studio with an Agent that plans it: reuse with new inputs, batch runs, AI 3D Lab (inspect, repair, assemble parts, add detail); planning free, nodes at normal prices (help pages, read 19.11) | |
| Reference shading | Tripo's input guide asks for "material cues: PBR-like, or matching the look you want out", even diffused light and no baked-in shadows; its 3D Enhance template pushes a flat reference toward a PBR-like finish | |
| Multi-view images | Tripo's own multi-view generation is "specially trained for 3D assets"; in Image Gen after an image, HD Model and Smart Mesh | |
| Pose for characters | A-pose for placement, T-pose for rigging | |
| Text to motion | Seen on the user's screen, 19.11.2026: a banner "New: Humanoid Rigging & Text2Motion". So a described movement can be asked of Tripo for humanoid skeletons; nothing seen for animals or other bodies | yes (the banner only) |
| The cheapest image route on the user's plans | To be filled: which model is free or unlimited, on which tool, until when | 27.11 (Max): every image model is free inside Tripo up to the "Free 0/1000" count. A project that makes its pictures elsewhere for style reasons keeps doing so; Tripo's tool stays useful for the 3D templates (T Pose, 3D Enhance, Character Completion) |
| Rig types (developer docs) | Biped, quadruped, hexapod, octopod, avian, serpentine, aquatic, others | |
| Export | GLB, FBX, OBJ, USDZ, STL, 3MF; Y-up; GLB may triangulate quads | 27.11, the Export dialog: File Name; Format **USD, FBX, OBJ, STL, GLB, 3MF**; Texture Resolution (the model's own, e.g. "8k Current"); **Size** in m, mm, cm or inch as W x D x H; "Send to" (DCC Bridge); Export. No pivot setting was shown |
| DCC Bridge | Blender 4.1+, Godot 4.6+, Unity 2021.3+, Unreal 5.4+, Maya, 3ds Max, others; needs Chrome, Edge or Opera | |
| Text prompt limits (developer docs) | 1,024 characters; negative prompt 255 | |

## The paid screen (a Max plan), read 27.11.2026

Read-only, every panel, every "?" tooltip, every badge; nothing was generated. A struck-through price with 0 beside it is a free trial or allowance, so the struck number is the normal price.

**How to read it again:** hover every "?" and "i" icon and copy its tooltip; read every badge (New, Trial x2, Members only, Beta, a struck-through price); for every greyed option, read why; open every menu to its end; after each setting change, read the price on the button; put every setting back afterwards (Tripo saves the panel's settings for next time).

### Generate, HD Model

| AI Model | Its line | Button, default settings | What differs |
|---|---|---|---|
| H3.5 Preview (New) | "True 3D Fidelity": "faithful forms, defined geometric details, and clean surfaces for 3D printing and game asset workflows" | **60** (struck: 130) | No Topology choice; Polycount 500 to **5,000,000**; Ultra Mesh Quality on |
| H3.1 | "Refined & Reliable"; "High-fidelity reconstruction of geometry and textures" | **55** | Topology Quad or Triangle; Polycount 500 to 2,000,000 (Quad: 500 to 50,000) |
| H3.0 | "Fast & Balanced" | **40** | No Ultra Mesh Quality switch; Topology; up to 2,000,000 |
| H2.5 | "Legacy" | **40** | As H3.0 |

H3.1's price, setting by setting (default 55 = Ultra on, texture 4K, Remove Lighting on, PBR on, triangles): Ultra Mesh Quality off **40** (Ultra is +15); Texture off **30**; 2K texture **45**; PBR off **50**; Remove Lighting off **50**; Quad **60**; 8K texture **65**; Generate in Parts **60**; Part completion on: no change. With **8K Texture (Trial x1)** on by default, the button showed "70 -> 0" for H3.5: the first 8K run is free.

Tooltips: **Ultra Mesh Quality** "Ultra: Maximum detail, realistic models. Standard: Fast & balanced quality." **Part completion** (headed "Upscale") "Automatically improves your input image during generation to get better model results. Minor adjustments may be applied while preserving overall consistency." **Texture Quality** "2K standard quality, 4K high-detail textures, 8K exceptional resolving power." **Remove Lighting** "Reduce the impact of environmental lighting to create more consistent textures across different scenes." **PBR** "Create PBR materials with physically accurate reflectance properties." **Topology** "Quad: Better for edits & animation. Triangle: More detail preservation." **Generate in Parts** (Members Only, Trial x1) "Generate separate parts for easier editing. Balanced: 6-15 parts." **Privacy** Public / Private / Sharing Only (only you, others through a link; the default).

### Generate, Smart Mesh

| AI Model | Button | Topology and count | Number of Generation |
|---|---|---|---|
| P2.0 (Trial x2) | **100** (two free tries) | Quad, 500 to 25,000; since 05.12 also Triangle, 500 to 50,000 | **1 / 2 / 4, same price** (New). "Customize Poly Counts": "Use Same Polygon Count" on = one count for all; off = Model 01 to 04, one count each |
| P1.0 - Fast | **35** | Triangle only, 500 to 20,000 | not offered |

Tab tooltip: "Smart Mesh P2.0: Clean, editable quad topology, ready for games and web apps." Empty-state line: "Generate Topo-Ready Mesh in Seconds! Now Editable - refine any area."

### Inputs (both tabs)

Four icons: **Image to Model**; **Multi-view Images to 3D** (slots Front, Left, Right, Back); **Batch Images to 3D** ("Upload - up to 30"); **Text to Model** (up to 1,000 characters, a T-Pose switch, an Inspiration button). Pictures JPG, PNG or WEBP up to 20 MB. The upload box's "Image Tips" tooltip names the three bad inputs: **"Too Flat (2D)", "Messy Background", "Subject Incomplete"**. The price is the same for every input mode.

### Generate Image for 3D (the Image tool)

**Several reference pictures (seen 28.12, GPT Image 2.5):** the upload box takes nine at once (several uploads add up; they scroll sideways; the button stays grey until all are up; the form keeps them for the next run). A 4K picture then takes 2 to 7 minutes instead of 1. The model's safety check can refuse a run ("The input image doesn't meet the model's safety guidelines") and accept the very same pictures and prompt in the next one: run it again once, unchanged, before leaving a picture out. Aspect ratio and model are shared by all open tabs of the account: another tab's choice changes yours, and a second click on a chosen ratio takes it off, so look at the ratio and the price right before Generate.

Models and prices: the table row "Image generation inside Tripo" above. Templates, each with Tripo's own "Best with": **Character Extraction** (each part in 3D; Nano Banana 2, image input); **Head Extraction** (facial detail; Nano Banana, 1:1, image reference); **T Pose** ("standard T-pose for rigging and animation"; Nano Banana, 1:1, Smart Mesh); **3D Enhance** ("3D style to enhance depth and achieve better 3D results"; Nano Banana, image reference); **Character Completion** (complete missing parts); **Photo to Figure**; **Asset Extraction** (scene elements, 16:9, Smart Mesh); **Variants** ("variations in the same style"; Nano Banana 2); **3D Print-Ready** (white model style). Filters: All, Game, 3D Printing, Style. Generate Multi-Views appears after a picture is uploaded or made: not read.

### The tools on a finished model (left rail)

| Tool | Options | Button |
|---|---|---|
| Segment | Custom (segment by description, by colour, Detect) or Auto (Simple 3-6 parts, Balanced 6-15, Detailed 15+). Not for rigged models | **40** (New Function Trial x1) |
| Part completion | "Automatically complete your segmented model" | after segmenting |
| Retopology | Quad or Triangle; a Smart Mesh P1.0 switch ("Easier-to-edit low-poly mesh with clean topology") | Quad + Smart Mesh **40** (500 to 10,000); Triangle + Smart Mesh **35** (500 to 20,000); Quad alone **10** (500 to 50,000); Triangle alone **5** (500 to 150,000) |
| Smart UV | Unwrap UV | **20** (Trial x2) |
| Texture | Input: one image, multi-views, or text (1,000 characters); "Create Your Own Texture Style": upload a reference picture or a preset (Mecha Pop, classic, Wood); Remove Lighting; Texture Resolution | **2K 10, 4K 20, 8K 30** (8K Trial x1); Remove Lighting free. No alignment setting was shown |
| Edit (Magic brush) | Gen Mode: describe the new texture for the current view, Creativity Strength (left closer, right more creative); Paint Mode: Brush, Bucket, Eraser, Color Picker | Generate Preview **5**; painting free |
| Upscale (texture) | 4K (4096) or 8K (8192); "8K Texture (Max Exclusive) - Free Trial" | **20** |
| PBR | "Generate realistic materials from your model" | **5** |
| Rig | Humanoid (presets ActorCore, Mixamo, UE5 Mannequin, VRM 1.0 Humanoid, Unity Humanoid Compatible; "Use a T- or A-pose for best results") or Other | **20** |
| Texture from text, on a stylized many-coloured model (01.12.2026) | A 4K text retexture (847 characters naming each part's colour and its detail: wood grain, rope fibres, stone scratches) on a Smart Mesh model first textured from four clean views | **20**; the colours drifted far from the named ones and parts swapped colours, and no extra surface detail appeared. The texture's detail follows its input pictures: put the detail into the pictures (and their views) first, then retexture from the views |
| Generate Multi-Views (the image tool) | Four views (front, left, right, back) from one picture | **1,024 x 1,024 each, whatever the source's size** (seen 01.12.2026: a source upscaled to 4K first still gave 1,024 px views), so a 4K upscale before it adds nothing to the 3D |
| Texture button under a fresh Smart Mesh model | The bottom bar's "Texture N" button starts the texture run at once, with the account's saved texture settings and no panel (seen: it showed 30 and charged 30). To see or change the resolution first, open the left rail's Texture panel | the number on the button |
| Animate | Text to motion, 1 to 10 s (default 5), 1,000 characters, from video "Coming Soon"; Multi-stage Motion (New); 97 presets (rig first); AI Animation tab. **Text to motion is for Humanoid rigs only**: on an "Other" rig (a six-legged insect) it charged 20, made a human motion and then refused it ("This motion can only be applied to a humanoid rig"). An "Other" rig gets one preset, Walk (hexapod, about 2.6 s, free). Auto Rig "Other" found every part of the insect (two bones per antenna, one per jaw) but gave the chains wrong names, the head chain as a hind leg. The preset then moved the head like a leg, so check a preset's frames before using it. Clips made in Blender on the same bones worked | **20** (the Walk preset free) |

Under the viewer: Undo, Redo, Refine, 3D Print, Check Printability, Share, Export; views Solid, Textured, Normal, Unlit, Cartoon, Sketch, Hologram; History.

### Plans (the plans page, 27.11; a Black Friday sale ran until 04.12)

| | Free | Pro | Max | Team |
|---|---|---|---|---|
| Price | $0 | $10 a month yearly ($120), $20 monthly | **$36 a month yearly ($432), $90 monthly** | $44 a seat a month yearly, $110 monthly |
| Credits a month | 200 | 3,000 | **25,000** | 90,000 |
| Concurrent tasks; batch | 1; - | 10; 10 | 100; 30 | 200; 30 |
| Edit history; free retries | 1 day; - | 7 days; 3 | permanent; unlimited | permanent; unlimited |
| Image models | Nano Banana only | all six, standard credits | all six, **free monthly generations, then 80% off** | all six, free |
| 8K texture | limited | limited | unlimited | unlimited |

Every plan card also says **"Shared credits across Studio and MCP"** and **"Create 3D in your AI Agent with MCP"**, and the Resources menu lists **Tripo CLI** and **Tripo MCP**. This is newer than the 19.11 reading (the GitHub MCP spent API credits, a separate pool): tested 27.11 ("Tripo MCP" below): one MCP run took exactly its screen price from the Studio balance, so the MCP uses the web credits. Credit packs: $10 for 1,000; $100 for 10,000 + 2,000; $500 for 50,000 + 12,000; $1,000 for 100,000 + 30,000.

### Agentic Canvas

Starter templates: Image-to-Parts 3D Printing, White Model Wireframe Diagram, Modular Game Character Assembly, Game Asset Iteration, Draft to Assets, Multi-color 3D Printing Asset, Image to Relief, Clay to HD Models, Variations of Building, Multi-View Game Character and Weapon Set, Custom Relief Refrigerator Magnets, Modular Asset Generation.

**Variations of Building, read 30.11 in its preview** (a template opens as a read-only preview with a Clone button): one uploaded photo of a building, then one Generate Image node that cleans it to a white building on white, then 17 Generate Image nodes, one a variation, each joined to that picture, each going on to HD Model and then Retopology. The variations are totally different versions, not repaints: the same building as a rock ruin, a moss mound, a holed yellow block, mosaic tiles, green ceramic, brick, a twisted tower. The preview shows the nodes' pictures but not their prompts. To use it for your own asset: one prompt to the canvas Agent that asks for one Generate Image node a variation, each with its own full-size prompt, pictures first and 3D later.

**Read 27.11 in a canvas project (a Max plan):**
- **Add Node:** Resources: Upload. Image: Generate Image, Element Extraction, Cutout, Multi-view. Model: HD Model, Smart Mesh, Segmentation, Retopology, Smart UV, Texture Generation, PBR, Rigging, Animation. A node's "add and connect next node" menu offers what fits its output (after an image: HD Model, Smart Mesh, Texture Generation, AI 3D Lab).
- **Generate Image node:** a prompt, an image reference, Number of Images 1 to 4 (default 1), aspect ratio, templates, a model (default GPT Image 2); its button showed 20 struck to 0, the same free image allowance as the Image workspace.
- **AI 3D Lab** is a node joined after an asset, not in the Add Node list: "Inspect, edit, and repair assets, or build interactive game scenes and web pages", badge "GPT-Astra". It opens a chat panel ("repair geometry or textures, or create something new"); its "Task instructions" can be saved and reused. No price shows before a request; the plans say Max pays 50% of its credits.
- **The Agent panel** has two modes: Control ("Review key steps before Agent continues") and Auto ("Let Agent proceed with fewer confirmations").
- **The MCP does not reach the canvas**: no MCP tool opens a canvas or runs its nodes, and the canvas shows only Studio's own assets.
- **The canvas cannot take a finished model** (27.11): its Upload node accepts pictures only (a .glb upload made no node), and AI 3D Lab follows only a model generated on the canvas. To change a model made elsewhere, use Studio's own tools or a 3D editor; the Agent itself did not know a way.
- **AI 3D Lab rigs, animates and joins models** (27.11, three runs on a Max plan, each priced only after it finished: **66, 83 and 74 credits**). From an HD Model creature it made a Generic rig (for a six-legged insect, 20 bones: root, thorax, head, two antennae of two bones, abdomen, six legs of two bones; no jaw bones unless asked) with Idle, Walk and Run, all vertices weighted. It then set that creature onto a building model at a chosen scale, added a fire move and an emitter empty, and resized it on request. Each run's downloads: a preview PNG, a Unity ZIP (FBX, textures converted for Unity, a C# demo script, an editor setup script, a README, and for the rig run the source `.blend`) and an animated GLB. It keeps the input's full polycount and 4K maps unless told to reduce. Its own first fire move turned one bone about 7 degrees, so write the timings and the size of each move into the request.
- **Export of a Lab-animated model as GLB, from the viewer, broke the clips** (27.11): rotation keys up to 3.4e38 and NaN, and a stray 2-unit sphere added. The same model in the Lab's ZIP (FBX, `.blend`) was clean. Take animated models from the Lab's ZIP.

### Changing a model that already exists (27.11, one project's tests)

- **Studio's "Upload 3D Model"** (OBJ, FBX, STL, GLB up to 150 MB) is free; a "Find the best angle" step with "Use Original UV" (on) comes first. The model then takes Texture, Edit, Segment, Retopology, Rig.
- **Magic brush, Gen Mode, adds nothing local:** it redraws the whole current view. At Creativity 0.6 it changed a hand-inked look to flat plastic and scattered new round holes; at 0.3 it kept the look and ignored the asked-for damage (a bite hole, cracks). The button said 5 a preview, but the balance did not move after four previews over the day.
- **Segmentation** showed 40 struck to 0 on the button (a Max account, 27.11).
- **For exact changes** (holes moved, a part broken off, damage states) a 3D editor on the same mesh and maps does what these tools do not. Tripo's meshes are split along UV seams and carry baked split normals, and detail such as holes lives in the paint, the normal map and the mesh together: weld, edit all three, clear the normals, and judge in a lit render.

### Image workspace (read 27.11, a Max plan)

- Models with Tripo's own lines: GPT Image 2 ("Deep Understanding & Accuracy", about 1 min), GPT Image 2.5 ("Next-Level Precision", about 1 min), Nano Banana Pro ("Smart & High Quality", about 40 s), Nano Banana 2 (about 20 s), Nano Banana (about 20 s), Midjourney v8.2 ("Artistic & Text-Driven", about 45 s). With Midjourney selected the prompt box has **no picture button**: it takes text only.
- Settings: aspect 1:1, 16:9, 9:16, 4:3, 3:4; Number of Images 1 to 4 (the page remembers the last choice); 4K Resolution (members). Each image has Edit, 4K upscale, Multiview, Cutout, download and Generate 3D on hover.
- Seen once: an edit that only asked to move and reduce surface holes on an attached picture was done by GPT Image 2.5 and returned almost unchanged by Nano Banana Pro.

### Still to read

- On the user's first own model: the Retry button and its price, Edit Mesh, Generate Multi-Views and its price.
- Agentic Canvas's nodes and AI 3D Lab's prices (needs a canvas project).
- The image tool's price per picture (with a prompt typed).

## Tripo MCP (the Studio server), read 27.11.2026

Read-only: the 39 tools' own descriptions and the free list calls; no task was submitted. Server `https://msapi.tripo3d.ai/mcp`, signed in to one personal Studio account; its instructions say API-key (OpenAPI) tasks, public gallery links and other accounts' assets are separate and return not_found.

| Group | Tools |
|---|---|
| Free reads (16) | list: model tasks, active tasks, model assets, image assets, model exports, motion assets, motion presets; get: model task, task progress, task by idempotency key (model and image), model asset (GLB link, part names), model export, image asset, image task, motion asset |
| Free, not a read (4) | image and model upload grants (signed PUT; PNG/JPEG/WebP to 20 MiB; GLB/FBX/OBJ/STL to 100 MiB), copy model ("free shallow copy"), cancel task |
| Submit work (19) | text, image and multi-view to model (HD or Smart Mesh); generate multi-view images, split image, upscale image; texture, PBR, texture upscale, UV unwrap; remesh, smart low-poly; segment, complete; rig, text to motion, retarget; export, import |

- **No tool reads the account, plan, credit balance or any price.** Every submitting tool's text says it "does not verify account balance, remaining allowances or account-specific charges, and cannot guarantee a spending cap"; credit figures are reference estimates. The six list calls made returned empty lists, which say nothing of the plan. So the plan, the balance and every price cannot be read through the tools; they are read on the Studio page (the Membership popup under the credits count shows the plan, the balance and a Usage History). **Pool test, 27.11 (a Max plan):** one Smart Mesh P1.0 Fast text-to-model run through the MCP (texture off, 500 faces, prompt "a small smooth grey pebble") finished in 8 seconds, the Studio balance fell by exactly **35**, and Usage History lists it as "Text to Model -35". So **the MCP spends the Studio web credits, at the price the screen shows** (not a separate API pool), and the model appears in the MCP's own model list (the same account). Not yet tested: whether other operations (texture, rig, export) also match their screen prices.
- **Models offered:** HD v2.5, v3.0, v3.1; Smart Mesh Nexus v1.0 (P1.0) and v2.0 (P2.0). Until 30.11 **H3.5 Preview was not available** ("unlisted versions such as v3.5 are not available on this endpoint"). **Re-read 04.12.2026: the model tools now take HD v3.5 (`v3.5-20261108`)**: triangles only; `geometry_quality` standard (20,000 to 2,000,000 faces, default 2,000,000) or detailed (20,000 to 5,000,000, default 5,000,000). Tripo's own skill for the MCP (`tripo-studio-mcp`, github.com/Tripo-Developer/Tripo-Studio-MCP) gives its reference base price as 30 credits, before texture.
- **Settings that exist:** quad (P2 default true; P1 triangles only); face_limit 500 to 20,000 (P1), 25,000 quad / 50,000 triangles (P2), 50,000 quad / 1,000,000 triangles / 2,000,000 on v3.1 "detailed" (HD); symmetry (P2); texture on/off; texture_quality standard 2K, detailed 4K, extreme 8K ("higher tiers require plan entitlement and cost additional credits"); pbr; delight (Remove Lighting); geometry_quality standard/detailed (v3.1 only); generate_parts with granularity (HD, texture off); negative prompt (HD only); multi-view with front plus left, right, back.
- **Texture step:** takes one prompt (4,000 characters), one picture, or front/left/right/back; texture_quality, delight, **texture_alignment original_image or geometry**, a seed, a style picture, part names. **No PBR switch there: PBR is its own tool**, so "PBR off" means not calling it (model creation has a pbr flag). **06.12.2026:** from 22:47 every texture task with a style picture (`style_image_key`) failed after about 15 s (status `fail`, no reason given; a failed task's credits come back), on two different models, while the same task without the style picture worked; one with it had worked at 22:45. With delight off the skin kept the picture's drawn look without the style picture, so leave it out when a task fails this way.
- **Export:** GLB is free from the model asset's link (no export quota); the export tool gives glb, fbx, obj, stl, usdz, 3mf, with fbx presets blender / 3dsmax / mixamo, texture packaging, texture size 512 to 8192, UV repack, orientation.
- **On the screen but not in the tools:** Number of Generation 1/2/4 at one price and per-model polycounts (one call is one task); Ultra Mesh Quality; Part completion (picture upgrade); the Export dialog's Size in m/mm/cm/inch; DCC Bridge; the privacy setting; a Retry button (a repeated idempotency key returns the first task, "never a free retry"); H3.5 Preview. In the tools but not on the screen: P2 with triangles (to 50,000).
- **The delivered GLB:** the model asset's link is a file whose name says "meshopt" (compressed); check that the target engine imports it, or use the export tool for a plain GLB. A wireframe picture (webp) comes with it. Both links expire after 24 hours.
- **Pictures:** every model, texture or view call needs an uploaded picture (signed PUT, then the object key); a picture Tripo generated must be downloaded and re-uploaded first.
- **No prompt edits (checked 27.11):** no tool makes or edits a picture from a prompt (the three image tools take a picture and no prompt: four views, split, upscale), and no tool changes a model's shape by prompt. The only prompt on an existing model is the texture tool's, and it takes a prompt *or* pictures, not both, and repaints the whole model. A design change (fewer holes, another part) is made in the picture with an image tool elsewhere, then the model is made again.
- **The MCP sees only what the MCP made (27.11):** models made on the Studio website, on the same account and credits, are in none of its task or model lists, and their ids return not_found. To work on one through the MCP, upload its GLB and import it (`tripo_import_model`; its price is not shown anywhere readable). Plan the runs so a model that will be retextured or reworked through the MCP is made through the MCP.
- **Re-read 30.11.2026: still the same 39 tools.**
  - The rig tool takes a skeleton `topology`: biped, quadruped, hexapod, octopod, avian, serpentine, aquatic or others. It also takes a rig convention `spec`: tripo, mixamo, actorcore, unity, unreal or vrm.
  - Smart low-poly: up to 20,000 triangles or 10,000 quads, with an optional bake of the details.
  - Remesh: up to 50,000 faces, on an untextured, unrigged whole model only.
  - Text to motion: 1 to 5 segments.
  - Texture upscale: 4K or 8K.
  - Tripo's help page "Getting Started with Tripo Studio MCP" adds what is not in this release:
    - canvas workflows and embedded plugin pages, so no Agentic Canvas and no AI 3D Lab
    - free trial attempts and free retries
    - standard remesh, "the low-poly option is" (a remesh tool is listed all the same; untested)
    - parts named by description: splitting works by granularity only
  - Models made through the MCP do not show in Studio's web asset library. The authorization lasts 30 days and renews while used.
- **Re-read 04.12.2026:** still the same 39 tools, with H3.5 now among the model versions (above). There is still no tool for the Agentic Canvas, AI 3D Lab, a picture made from a prompt, or a change of shape by prompt, and Tripo's own skill never mentions the canvas. Its setup page now signs in by OAuth with no fixed client ID (Dynamic Client Registration); a connection made earlier with a fixed client ID still works.
- **The same server from a script (30.11.2026):** an MCP command-line client (mcporter) signed in with its own OAuth grant ("Authorize mcporter (tripo)", personal space) and reached the same account: its model list showed the model the assistant's own connection had made. So a whole chain can run as one command ([CHAIN.md](CHAIN.md)). Found on the way: the upload grant's reply sits under `upload_grant`; Tripo's file server answers 403 to Python's default User-Agent and 200 to a named one; an error comes back as `{code, message, retryable, category, action}`.

## Magic brush (Edit, on the website), read and tried 27.11.2026

- Left rail **Edit** -> **Magic brush**: Gen Mode and Paint Mode. Gen Mode's box: "Describe the new texture from the current view" (1,000 characters; it starts filled with the model's own prompt); **Creativity Strength** 0 to 1, default 0.6 ("Drag left for a closer match; drag right for more creative textures"); **Generate Preview, 5 credits**.
- In Gen Mode the brush button under the view is disabled: there is no mask. The preview redraws the whole current view (a picture in the Texture Preview panel, its input kept as a "control" image); after a preview, a brush, an eraser and a size (default 30) appear under the view, to paint the preview onto the model; **Save** keeps it.
- The view is set with the axis gizmo (top right): clicking an axis snaps the camera to it, and on one model the front faced the gizmo's X. The wheel zooms only when the brush is off.
- **Tried twice on a model (0.6 and 0.9) to remove painted holes and spread new ones: both previews kept every hole they saw and lost a drawn, inked look; 0.9 came out like a photograph.** So Gen Mode restyles what is there; it does not remove features. It suits a new surface (another material, a colour change), not a change of design.
- Holes and gaps at game polycounts (about 10,000 triangles) come out as paint or shallow dents, not tunnels; check the bare shape in a clay render before planning a texture fix.

## Points to settle by testing

- **Smart Mesh at the budget, or above it and reduced afterwards**, for creatures with thin legs.
- **Base Smart Mesh or P2.0** for models that will be rigged.
- **H3.5 Preview against Smart Mesh** for a game asset: H3.5 says "game asset workflows" but has no topology or low-count setting, so it is a source to reduce, not a finished game mesh.
- **Four counts in one run** (P2.0, "Use Same Polygon Count" off) against four tries at one count: which holds thin legs better for the same 100 credits.
- **Whether a text box sits beside a picture** on the user's screen, and what it changes.
- **Outlines in the design picture:** kept or removed before modelling.

## Sources

- Tripo Studio help: "What is Smart Mesh?", "How to Handle Common Issues - Smart Mesh", "How to Use Multi-View Input Effectively", "Tripo Image Prompt Guide", "How to Export and Import to DCC Tools", "How do credits work?", "If one generation fails, will my credits still be deducted?".
- Tripo's pricing page and its feature pages for Smart Mesh and the HD Model.
- Tripo's developer docs (developers.tripo3d.ai): model pages for H3.1 and P2, text-to-model, texture, auto rig, animation retarget, convert format, image-to-multiview.
- Tripo Studio help, read 19.11: "How to Check the Image-to-3D Input Quality" and the Agentic Canvas section (what it is, the Agent, AI 3D Lab, reuse with new inputs, cost).
- Tripo's YouTube channel (@TripoAI, 370 videos, read 19.11): mostly short feature clips. The ones that show a workflow: "How to Use Tripo Agentic Canvas | Game-Ready Characters & 3D Printing", "From a single image to an animated 3D character", "Production-Ready 3D Assets with Native Quad Topology", "Turn One Concept Image into a Reusable 3D Blockout Kit", "Tripo Texture Update! Higher Quality, Better Alignment & Controllable Lighting", "Rigging & Animation: Game-Ready Motion". Their transcripts could not be read.
- Tripo's blog: "25 Image to 3D Prompt Tips for Cleaner AI 3D Models".
- Tripo-Developer/tripo-mcp (GitHub, read 19.11): the official MCP server; it drives Tripo's Blender add-on and spent API credits, a separate pool from the web app's. The plans page of 27.11 says credits are now shared across Studio and MCP (see "Plans").
- The middle column was not seen on the user's own screen: a button name or price there is unconfirmed until the right-hand column is filled. The right-hand column's 20.11 and 27.11 readings were made on Tripo Studio's screen itself (27.11 on a Max plan).
