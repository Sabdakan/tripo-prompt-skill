# Model notes: what Tripo's pages say, and what the user's Tripo shows

Tripo changes its models, names and prices often, and its own pages disagree with each other. The middle column is a claim; the right column is the truth for this skill. Fill it the first time each fact comes up.

## As seen in the user's Tripo

| Fact | Per Tripo's pages (read 2026-11-19) | Confirmed by the user |
|---|---|---|
| Generators in Tripo Studio | HD Model (H3.1, up to 2M polygons, minutes) and Smart Mesh (game assets, about 5,000 by default, seconds); Smart Mesh P2.0 as an add-on (quads) | Seen 20.11 (a free-plan account): tabs **HD Model** and **Smart Mesh**. HD Model's AI Model list shows H3.1 "Best Quality". Smart Mesh's list: **P2.0** and **P1.0 · Fast** |
| Smart Mesh range | 500 to 50,000 triangles; P2.0 quads 500 to 25,000 | Seen 20.11: **P1.0 Fast: triangles only, 500 to 20,000, default 5,000. P2.0: quads, 500 to 25,000, default 5,000.** The Smart Mesh panel has no texture settings: texture is the later Texture step |
| HD Model settings (Geometry & Texture) | - | Seen 20.11, defaults: Ultra Mesh Quality on, AI Complete off, Texture on, Texture Quality 2K / **4K** / 8K (8K members, "Trial x1"), Remove Lighting on, PBR on, Topology Quad / Triangle, Polycount 500 to 2,000,000 (set to 2,000,000). Members only: Generate in Parts, 8K Texture |
| Credits on the Generate button | - | Seen 20.11: **HD Model 55** (with the defaults above, texture included); **Smart Mesh P1.0 Fast 35**; **Smart Mesh P2.0 100** (shown as 0 there: "Trial x2"). Matches the pricing page (Smart Mesh 35, P2.0 +65) |
| Where polycount and topology are set | Model section, General Settings, Topology (P2.0, Quad, Polycount) | |
| Modes | Text, one picture, multi-view; an Image workspace for making and editing reference pictures | |
| Multi-view | 2 to 4 pictures: front, left, right, back; no top or bottom view | |
| Generate Multi-Views | In the Generate Model panel after a picture is uploaded or made; both generators | |
| Input pictures | 1024 x 1024 or larger advised; below about 512 too little; PNG safer than compressed JPEG; subject at 70 to 90% of the frame | |
| AI Complete | A toggle at generation for inputs that are not a clean cut-out | |
| Edit Mesh | Bottom menu: box over a region, Retry Selection, Save (Smart Mesh) | |
| 4 generations at once | Subscribers, for the same credit cost | Seen 20.11: Smart Mesh has **"Number of Generation: 1 / 2 / 4"** (members only) beside **one** Topology and Polycount setting, so the four are four tries at the **same** polycount, not a spread of counts. A spread over counts is one paid run per count. Its price for 4 was not shown (the free account opened the upgrade offer, whose headline is "Create Multiple Smart Mesh Variations at Once") |
| Plans (upgrade offer, 20.11) | - | Max: 25,000 credits a month, $45 a month billed yearly ($540), "50% off"; Pro: 3,000 credits, $10 a month billed yearly. Max lists: Agentic Canvas 50% off AI 3D Lab credits, 100 concurrent tasks, batch-generate up to 30 models, permanent edit history, unlimited free retries and storage, unlimited batch exports and DCC Bridge |
| The account read on 20.11 | - | A **free-plan** account (160 credits; banner "Upgrade to unlock Smart Mesh & Multi-Views"). A paid plan has not been read yet (the pass below) |
| Free retries | None on Free, 3 on Pro, unlimited on Max and Team. What counts as a retry is not defined | |
| Failed generation | Credits returned within an hour | |
| Edit history | 1 day Free, 7 days Pro, permanent Max and Team | |
| Credit prices (pricing page) | HD Generate 15 (Ultra +15, parts +30, texture +10, HD texture +10, quad +5); Smart Mesh 35 (P2.0 +65); Segmentation 5 (+5 a completed part); Retopology 5 (quad +5, Smart Lowpoly +30); Texture 10 (style reference +5, PBR +5, HD +10); Auto Rig 20 | |
| Credit prices (help page) | Generate 25, Segmentation 40, Retopology 5, Texture 10, Auto Rig 20, with similar add-ons | |
| Plans | Free 200 credits; Pro 3,000; Max 25,000; Team 90,000. Web-app credits are not API credits | |
| 8K textures | Max and Team: unlimited access | |
| Image generation inside Tripo | Models: Nano Banana, Nano Banana Pro, Nano Banana 2, GPT Image 2, Midjourney (Free: Nano Banana only). Cost: standard credits on Pro; **20 free a day, then 80% off** on Max; free on Team. "Unlimited access" on the plan cards means access to the models, not free generations | |
| A custom or trained style | None found: Tripo does not train a model on the user's art; "enhanced custom style creation tools" are listed as planned. What exists: a style reference picture on the texture step, image-to-image with a picture attached, a consistency image model (Flux Kontext) in the image tool's model list on some accounts, and preset stylization of a finished model (Lego, Voxel, Voronoi) | |
| The image tool's results | Seen on the user's screen, 19.11.2026: Nano Banana returns three variations of one prompt; it rendered a shaded 3D look with a soft ground shadow although the prompt asked for flat colour and no shadow; a view made without the first picture attached came out as a different creature | yes |
| Agentic Canvas | A node workflow in Tripo Studio with an Agent that plans it: reuse with new inputs, batch runs, AI 3D Lab (inspect, repair, assemble parts, add detail); planning free, nodes at normal prices (help pages, read 19.11) | |
| Reference shading | Tripo's input guide asks for "material cues: PBR-like, or matching the look you want out", even diffused light and no baked-in shadows; its 3D Enhance template pushes a flat reference toward a PBR-like finish | |
| Multi-view images | Tripo's own multi-view generation is "specially trained for 3D assets"; in Image Gen after an image, HD Model and Smart Mesh | |
| Pose for characters | A-pose for placement, T-pose for rigging | |
| Text to motion | Seen on the user's screen, 19.11.2026: a banner "New: Humanoid Rigging & Text2Motion". So a described movement can be asked of Tripo for humanoid skeletons; nothing seen for animals or other bodies | yes (the banner only) |
| The cheapest image route on the user's plans | To be filled: which model is free or unlimited, on which tool, until when | |
| Rig types (developer docs) | Biped, quadruped, hexapod, octopod, avian, serpentine, aquatic, others | |
| Export | GLB, FBX, OBJ, USDZ, STL, 3MF; Y-up; GLB may triangulate quads | |
| DCC Bridge | Blender 4.1+, Godot 4.6+, Unity 2021.3+, Unreal 5.4+, Maya, 3ds Max, others; needs Chrome, Edge or Opera | |
| Text prompt limits (developer docs) | 1,024 characters; negative prompt 255 | |

## The paid-plan screen pass (the next read of the user's Tripo)

On 20.11 only a free-plan account was read, and most info icons were not opened. When the paid plan is bought, read the whole screen again, read-only (nothing that spends credits without the user's word):

**How to read:** hover every "?" and "i" icon and copy its tooltip; read every badge (New, Trial x2, Members only, Beta, a struck-through price); for every greyed option, read why it is greyed; read placeholders and empty-state lines; open every menu and scroll it to its end; after each setting change, read the price on the Generate button; read the small print of banners and pop-ups. Write each fact into the table above with the date.

**What to read:**
1. The plan: its name, credits left, renewal date, what the account page says about free retries, edit history, 8K, image generations a day.
2. Generate Model, both tabs: the four input icons above the upload box (one picture, multi-view, text, and the fourth), and what each changes on the panel.
3. HD Model, Geometry & Texture: the tooltip of each switch (Ultra Mesh Quality, AI Complete, Texture, Texture Quality, Remove Lighting, PBR, Topology, Polycount), Generate in Parts, 8K Texture, Privacy; the price with texture off, PBR off, 2K, triangles, a low polycount.
4. Smart Mesh: P2.0 and P1.0 Fast tooltips; the price with Number of Generation 1, 2 and 4; Topology's tooltip; whether a Texture choice appears on the paid plan.
5. "Generate Image for 3D" (the Image workspace): its models and their prices, the free-a-day count, the templates (3D Enhance among them), Generate Multi-Views and its price.
6. The left rail: Segment, Retopo, Smart UV, Texture, Rig: each panel's options, tooltips and prices. Texture's style reference, alignment and remove lighting settings.
7. After a model exists (the user's first real run): the Retry button and its price, Edit Mesh, the export dialog (formats, pivot, scale), DCC Bridge.
8. Agentic Canvas: the node list, each node's price, AI 3D Lab's tasks and prices, batch.
9. The header's banners and the "New" items (Smart UV, Humanoid Rigging & Text2Motion, Smart Mesh P2.0): what each says.

## Points to settle by testing

- **Smart Mesh at the budget, or above it and reduced afterwards**, for creatures with thin legs.
- **Base Smart Mesh or P2.0** for models that will be rigged.
- **What a free retry covers** on the user's plan: read the cost on the button before pressing.
- **Whether a text box sits beside a picture** on the user's screen, and what it changes.
- **Outlines in the design picture:** kept or removed before modelling.

## Sources

- Tripo Studio help: "What is Smart Mesh?", "How to Handle Common Issues - Smart Mesh", "How to Use Multi-View Input Effectively", "Tripo Image Prompt Guide", "How to Export and Import to DCC Tools", "How do credits work?", "If one generation fails, will my credits still be deducted?".
- Tripo's pricing page and its feature pages for Smart Mesh and the HD Model.
- Tripo's developer docs (developers.tripo3d.ai): model pages for H3.1 and P2, text-to-model, texture, auto rig, animation retarget, convert format, image-to-multiview.
- Tripo Studio help, read 19.11: "How to Check the Image-to-3D Input Quality" and the Agentic Canvas section (what it is, the Agent, AI 3D Lab, reuse with new inputs, cost).
- Tripo's YouTube channel (@TripoAI, 370 videos, read 19.11): mostly short feature clips. The ones that show a workflow: "How to Use Tripo Agentic Canvas | Game-Ready Characters & 3D Printing", "From a single image to an animated 3D character", "Production-Ready 3D Assets with Native Quad Topology", "Turn One Concept Image into a Reusable 3D Blockout Kit", "Tripo Texture Update! Higher Quality, Better Alignment & Controllable Lighting", "Rigging & Animation: Game-Ready Motion". Their transcripts could not be read.
- Tripo's blog: "25 Image to 3D Prompt Tips for Cleaner AI 3D Models".
- Tripo-Developer/tripo-mcp (GitHub): the official MCP server; it drives Tripo's Blender add-on and spends API credits, a separate pool from the web app's.
- The middle column was not seen on the user's own screen: a button name or price there is unconfirmed until the right-hand column is filled. The right-hand column's 20.11 readings were made on Tripo Studio's screen itself.
