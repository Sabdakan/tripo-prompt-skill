# After the generator: fixing, building, rigging and checking 3D models in Blender

This part works with or without Tripo: it applies to any 3D model that has to become a finished, moving game asset.
Blender runs headless (`blender -b --factory-startup --python script.py -- args`); every step is a script, so it can be
run again from the start and reviewed. The user checks every change by eye; nothing enters the game before they
approve it.

## The rules

1. **Everything works like the real world.** Ropes pull and wind onto drums, bearings roll, hinges turn on pins,
   wheels turn by the distance they cover, loads are carried, pushed or thrown along true arcs. Nothing passes
   through anything, floats, slides without stepping, or lags behind what carries it.
2. **Nothing that moves gaps or scratches.** A bending part is one skinned mesh; a rigid part is weighted wholly to
   its own bone; parts that turn together are cut free together; hinges sit at the real pivots. Run the clean-motion
   checks (below) before every video.
3. **Every asset is detailed.** Detail goes into the pictures and views first (stone cracks, wood grain, rope
   strands), then into the model's texture from those views. A text-only retexture does not add detail.
4. **Edit the model; never rebuild it from new pictures** to fix a fault. A fault is cut, filled, moved or replaced
   on the model itself.
5. **Measure before patching.** Before changing a surface, measure it: ray-cast height maps, cross-section profiles,
   nearest-point distances. A patch laid by guessed numbers sits beside the real shape. Follow the measured surface.
6. **Complicated buildings are made part by part, then joined.** Each part is its own model (its own pictures, views
   and generation): it comes out cleaner and can move on its own. Parts that meet share their sizes at the joint, so
   they join without seams; parts that move are separate meshes with their own bones.
7. **One generation, one picture at a time;** four separate view pictures for anything seen from every side.

## Building from parts

- **Plan the parts** before any picture: which parts move (each its own model or its own cut piece), which are fixed,
  and where each joint is. Write the joint sizes down: an opening's width and height, a peg's diameter.
- **Make each part** through the usual chain (picture, four views, 3D). Keep the scale of all parts the same from
  the start: one unit of measure across the set.
- **Join in Blender:** stand each part level, measure its joint faces, scale the parts so the joints match, place
  them so the joint faces touch, then weld or overlap them by a hair (never a gap you can see between).
- **Kits that repeat** (tunnels, walls, fences, roads): every piece's ends have the same cross-section, centred on
  the piece's own axis, at lengths on a fixed grid, so any piece snaps to any other. Check by placing pairs end to end
  and looking for steps or holes.

## Fixing a generated model

- **Stand it level first** (generators often tilt a model): find its base or its main axis and turn it upright.
- **Split merged parts:** cut by planes or by the parts' own groups; a part generated in one with its neighbour is cut
  free before rigging.
- **Every cut ends clean and closed.** Never delete faces by a box or by hand along the triangles: the edge comes out
  saw-toothed and open, and a torn stump is left on the other side. Cut with a plane or along a clean loop, saw a beam off
  square, close **both** ends in the part's own material, and delete what is left over the same minute.
- **Remove scraps** (stray strips, flakes, a stone stuck to a strap): find them by position, size or texture colour,
  delete, and close the holes.
- **Close holes:** fill the opening, then give the new faces the texture of **one** spot of the surrounding surface
  (reading across texture-atlas charts smears streaks).
- **Weld before you judge connectivity:** exported meshes keep one corner copy per face; weld by distance before
  counting islands or decimating.
- **Replace broken repeats with copies of the best one** (balls of a bearing, teeth, bolts).
- **Mirror a good half** over a broken one when the object is symmetric (a leg, an abdomen).

## Rebuilding a mesh and keeping its look

When a generated mesh is too messy to edit (inner faces, holes, a triangle soup that will not bend), make a new
mesh over it and carry its look across by baking. Every step is one script, run with a time limit.

1. **Copy, weld, close.** Work on a copy; weld by distance; voxel-remesh it (about 250 steps along the longest side).
   That closes holes and drops inner faces, at a few hundred thousand faces.
2. **New quads from a remesher:**
   - **Instant Meshes** (free, its own program, called from the script with a timeout): seconds. Good on solid shapes
     (mounds, rocks, trunks, bodies); thin parts melt at low counts. Its face count is the count before it splits
     every face into quads, so ask for a quarter, then once more by the ratio.
   - **QRemeshify** (free Blender extension, QuadWild): follows edges and flat parts and keeps thin pieces; under a
     minute from a light input, minutes from a heavy one. It has no face count: its density follows the triangles it
     is given (decimate first to about a quarter of the quads wanted), then its quad size.
   - **Not Blender's QuadriFlow** on generated models: it refuses any edge shorter than 0.0001 units, and with that
     worked round it ran for hours without an end.
3. **New UVs:** Smart UV Project, then pack.
4. **Bake from the old mesh onto the new**, selected to active in Cycles (the GPU takes seconds): the base colour as
   diffuse, colour only, with the old material's metal and glass set to 0 first (or the colour comes out dark), and a
   tangent normal map for the surface detail. Cage about 1% of the size, ray distance about 3%.
5. **Measure both ways**, as % of the size: new to old (its corners and its face centres) and old to new. In our tests
   a mean under about 0.2% with 99% under about 1% kept the look.
6. **Look:** old and new side by side, lit, then with the wires drawn.

**Use it for** a messy or broken part, a mesh that must be rigged and bend, or a lighter copy of a solid shape.
**Not for** a detailed model that already looks right: a whole rebuild only loses detail, so rebuild only what needs
it. Other free helpers: UVgami (automatic UVs), Ucupaint (painting in layers), 3D Print Toolbox (mesh checks),
LoopTools, and for hand retopology Bsurfaces, PolyQuilt, grimtopo and polytailor.

## Rigging a mechanism

- **One skinned mesh, a bone per moving piece,** each piece weighted 1 to its bone; numbered chains for ropes.
- **Real pivots:** a turning part's bone sits on its axle; a lever turns about its pin, not its middle; a turret turns
  about the centre of its bearing.
- **Bearings:** the balls ride a cage that turns at half the turntable's angle and spin by the distance rolled.
- **Ropes:** one chain of bones along the rope's true path, straight in the open and wound on the drum as it winds;
  the drum turns by the rope taken up over its radius; joints between rope pieces lie on the drum, never in the open.
- **Clips** (24 fps): idle, and one clip per action (fire, reload, turn, walk ...), each starting and ending on the
  same rest pose so they loop and chain. The game's numbers go in the GLB's extras: bones, axes, pivots, timings,
  sockets, ranges (an aim range, a release time).

## Creatures

- Auto-rig, then check every leg: a short or curled leg is replaced by its mirrored partner; stray weights are moved
  to the right bone.
- **Read an auto-rig before its clips.**
  - Count the limb chains: drop a duplicate chain, and put each leg's bones in one chain, in order.
  - Name the jaw bones by hand: an eye's chain on the head can pass for a jaw.
  - Give each loose piece of the mesh one part. A piece's stray points take the weights of its main part's nearest point. On the trunk, only the points of the neck, head or jaws are moved; the hips keep theirs, so they still bend.
  - Then give corners at one place one set of weights, their average. Match the corners within 0.02 mm with a KD-tree, not by rounding, which splits 0.22730 from 0.22729.

  Without this, a foot weighted half to the other leg tears as the walk plays.
- **Aim, do not add, when two sides rest differently.** If a pair of antennae or legs rests in different poses, pose each bone to a world angle (its rest angle, the parents' turns and the head's pitch taken away). The same added turn sends one side through a nearby object and leaves the other short.
- Clips: idle, walk, bite, carry and any work clips; antennae always moving; a walk's speed is set by its stride, so
  feet never slide.
- A lighter crowd copy (a few thousand triangles) for crews and swarms: same bones, clips and extras.

## Crews: creatures working a machine

- **Size them to the machine's spaces:** measure where each one must stand and what it must reach; one size for all.
- **Place each on the measured surface**, facing its work; a crew member on a turning part is a child of that part's
  bone; one on the ground is not, and walks to follow.
- **Sync each to the machine's own clip:** a cranker's legs follow the crank's angle; a pusher walks as the turntable
  turns, its legs stepping by the distance covered (backward when it pulls).
- **Carry, push, toss:** a pushed object rolls by distance over radius; a carried one is held at the jaws; a tossed
  one flies a true arc; where an object comes to rest is computed (the lowest free place, clear of every part).
- **Timing:** everyone back at their place at each clip's end; a longer clip if the work needs it, the machine
  holding its last pose.
- **One GLB:** every armature's clip of the same name exported as one clip (NLA tracks named by clip).

## Destruction by physics (a wreck from the model's own pieces)

- **The model in parts stays the model:** the wreck moves, snaps and tears its own pieces. The simulation is baked to
  keys, and the physics is removed before export.
- **Release with speed:** hold every piece kinematic until the hit, key two frames of straight motion at its speed,
  then let go; Bullet carries the speed on. Scale the scene up (about 4x) for the solver; 30 substeps, 30 iterations,
  split impulse.
- **Collision shapes:** each piece is a compound of convex chunks of its own faces (about one per 4 to 5 cm of the
  model). A whole-piece hull of a curved shell overlaps its neighbours deeply and the solver throws them apart; mesh
  shapes are unstable.
- **Pieces that already cut into each other at rest** get a free link with their collision off. Once they are apart
  by more than their two collision skins, the link's `disable_collisions` is cleared mid-run. In Blender 5.2 switching
  the link off (`enabled`) does not bring the collision back, and removing the link object mid-run crashes Blender.
- **Nothing kinematic moves through loose pieces:** a keyed piece pushes with unlimited force and throws whatever it
  sweeps. Pieces in its way are held too, and their contacts with it come back only after it stops.
- **Thin pieces** (cloth, silk, leaves) get a thicker collision skin, so fast pieces don't tunnel through them.
- **The fall is chaotic:** run a few seeds of the same set-up. Keep a take that passes the piece-against-piece check
  (no new cuts at the end) and throws nothing far.

## The checks (before every video)

- **Broken parts, first of all, on the exported file:** weld by place, then look for open edges that are saw-toothed,
  stumps and loose scraps, faces seen from behind (a hole), and parts that leave the body in a clip (a part weighted to the
  wrong bone looks right at rest and tears off in a bite, a jump or a shot). Photograph the model close from all sides and
  at several moments of **every** clip, and look at the sheet by eye: numbers alone call bark broken and miss a part that
  ends in nothing. Do it for every copy made from the model (full, reduced, dead or damaged): each can break on its own.
  Nothing is shown for approval or put into a game before it passes.
- **Piece against piece:** play every clip and count, for each pair of pieces, the triangles that cut into each
  other; only the contacts present at rest are allowed.
- **A part added to a moving model touches nothing at rest** (a membrane, a band, a cover): the count allows
  what touches at rest, so a new part that already cuts a neighbour there hides its cuts in motion. Fold it away
  while it is not needed (its bones scaled to a speck in the air), hang it a hair off what it joins, and test its
  own faces against its neighbours through the whole motion before building it.
- **A see-through gap is measured by rays:** cast the picture's own camera rays through its pixels against the
  posed mesh; a lit picture misleads (a clear wing behind a gap reads as a hole, a hole as shading).
- **Skin cracks:** corners at one place (generators keep each face's corners apart) stay together through every
  clip: none apart by more than 2 mm.
- **Held objects and props:** a carried object touches only what holds it, never sinks into the ground, and never
  passes into the props it works on (count the creature's points inside each prop on every frame).
- **Crew against machine:** every crew mesh and every carried object against every piece of the machine; feet on
  the floor are listed apart.
- **Read back what you exported:** triangles, bones, clips and extras the same as intended.
- **Look:** a contact sheet of key frames first, then the video: the game's camera plus close views of each moving
  part, captioned.

## Game copies

- **Game size:** reduce piece by piece (never weld or collapse across pieces that move apart) to the budget; the
  parts seen close or checked most (ropes, straps, small moving parts) keep a bigger share. Same bones, clips and
  extras. Compare stills of the full and reduced models from the game's camera.
- **Flat copy** where the game wants faceted shading: same triangles, every face its own normal.
- **Finals** go in a `final` folder with their video; older versions are moved aside, not deleted.
- **One material, one picture per model** where the game's drawing allows only one: bake a model of many parts and
  materials into one atlas before it goes to the game.
- **Picture size by screen size, not by habit:** a model seen small on screen needs 1K-2K, not 4K; the game stores it
  compressed (BC1 for opaque colour, BC7 for alpha or fine paint) with mipmaps. Keep the 4K masters.
- **Clips start at time 0:** Blender keys from frame 1, and the glTF exporter writes that as 1/24 s unless the
  clips are slid to zero (the exporter's "slide to zero" setting), so a loop runs one frame long and feet slide.
- **A gate before the game:** one read-only check of every final file (materials and pictures, picture sizes, first
  key at 0, weights per vertex, triangle budget, the extras present, no mesh compression the game cannot read).

## Traps

- A generated tunnel, pipe or doorway may be hollow only a little way in from each end and solid behind: test with
  rays down its axis before calling it open, then cut the passage through (its arch measured inside the opening).
- Generated views drift when the front picture is ambiguous (a junction seen end-on came back with an arm standing up
  like a chimney): check every generated view against the design before spending on the model. A piece that can be
  built from an approved piece (a junction from a straight, a long piece from short ones) is built in Blender instead:
  free, and its joints match by construction.
- A boolean cutter run past a piece's end can leave its own end cap standing there: end cuts inside a hollow part.
- Generators scale each model to a fixed size (about 1 m on its longest side): parts that must join are matched in
  Blender by their joint sizes, never by trusting the scale they came in.
- The glTF importer adds a hidden bone-shape sphere: work only on the skinned meshes.
- In Blender 4.4 and later an action has slots: when playing an imported clip, set each object's slot.
- An action's frame range must cover its keys, or the export stops the clip early.
- Python's `-c` and piped input may be blocked by the user's hooks: write scripts to files.
- A long run (a remesh, a bake, a render) gets a hard time limit and its whole log in a file. Output piped through
  `grep` or `head` shows nothing until the end, so a run that hangs looks like a run that works.
- Blender's Wireframe modifier with even thickness (its default) shoots long spikes out of needle-thin faces. For a wire
  overlay turn even thickness off, and before blaming a mesh for a fault in a picture, draw the original the same way.
