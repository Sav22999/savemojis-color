# SavEmojis Color 3D — style guide (proposal, sample of 39 emojis)

The next look of SavEmojis Color: **volumetric 3D with a glass finish**. Each emoji is a real-looking object with
volume, real materials and one light, coated with the polished glass of SavComponents Glass. The drawings are made
for COLRv1 and OpenType-SVG, so gradients are allowed. Everything is drawn from scratch with `tools/kit3d.py`; no
other emoji set is copied, traced or read.

Files: `tools/kit3d.py` (palette, materials, light, glass), `tools/sets3d/sample.py` (+ `_faces3d.py`,
`_symbols3d.py`, `_hands3d.py`, `_animals3d.py`, `_things3d.py`), `tools/draw3d.py` (writes `svg3d/`, checks the
features, `--compare` writes `preview/sample3d.html/.png`, `--sheet` writes `preview/sample3d-big.png`).

## Grid and silhouette

- 128 × 128. The main shape fills about 112–116 units (a face is a circle of radius 58 at the centre).
- Strong, simple silhouettes that read at 20–24 px. Details (lenticels on the apple, seeds, tile rows) are small and
  low contrast: they add realism at 96 px and disappear at 24 px without making noise.
- Realistic proportions: an apple has its stem cavity, stem, a veined leaf and a red-to-yellow skin; a dog has a muzzle,
  a wet nose and floppy ears; a soccer ball is a real truncated icosahedron projected on a sphere.

## Organic drawing (applies to the whole set)

Real things that are organic (hands, bodies, faces of animals, hair, leaves, stems, fruit, fur, flames, fabric) are
**never assembled from primitives**. No capsules, circles, ellipses or rectangles glued together for them; perfect
circles and rectangles only for things that really are round or square (wheels, balls, coins, buttons, screens).

- **One continuous silhouette.** A hand is ONE path: palm, fingers and thumb flow into each other, with smooth concave
  webs between the fingers. A head of hair is one or two flowing masses, a body (neck → trapezius → shoulders → arms)
  is one curve. The outline goes through hand-placed anchors joined by cubic Béziers (Catmull-Rom in `smooth_d()`),
  with asymmetric curves.
- **Fingers** (`finger()` in kit3d) taper toward the tip, are slightly wider at the knuckles, have rounded but not
  semicircular tips (the apex is off the axis) and natural, different lengths. The **thumb** grows out of the palm with
  a fleshy thenar pad.
- **One volume, one gradient.** The whole silhouette is shaded with one radial light + the glass coat. Inner forms are
  drawn on top with **soft tapered creases** (`crease()`: a wide faint layer and a narrow darker one, tapering to zero
  at both ends): between fingers pressed together, at finger joints, palm lines, hair locks, fabric folds, leaf veins.
- **Soft highlights** (radial white fading to transparent, low opacity) on knuckles, finger pads, lips, the tip of a
  nose; **small organic nails** (`nail_organic()`) with a soft cuticle shade and a subtle shine.
- **Hands are built with `hand()`** in `tools/sets3d/_hands3d.py` (outline + creases + knuckles + pads + nails) and a
  material ramp: every hand emoji and every skin tone (`skin_ramp(tone)`) uses it.
- **Hair**: back mass behind the head, front mass with a parting, lock tips that end in soft points, flow creases
  following the locks and light strands along the crown. **Fur**: ruffs and cheek fur are outlines with soft jagged
  tufts; dark ear tips fade into the coat with a gradient along the ear, never a cut.
- **Plants**: `leaf()` (asymmetric outline, widest below the middle, curved midrib, side veins) and `stem()` (tapered
  and gently curving).
- **Cloth** (flags, sleeves): shaded by its folds (light where it faces the top left, shade where it turns away); the
  glass coat on cloth is very weak (highlight ≤ 0.15, no dots).
- Check every drawing at 128 px for anything that reads as "shapes": if a part looks like a tube, a ball or a box
  and the real thing is not one, redraw it as one organic outline.

## Light

- **One key light from the top left**, for every emoji. In a rotated drawing (the rocket) the light is given in the
  local frame so it still comes from the top left on the page.
- **Round volumes** (faces, fruit, heads, buns, balls) use a radial gradient whose centre is at about 38–42 % / 30–38 %
  of the shape: highlight → light → base → shade → deep, the deep tone reached only at the bottom-right edge.
- **Cylinders** (fingers, candles, the rocket body, cups, tubes) use a linear gradient across the axis: lit side,
  highlight at ~20 %, base, shade, deep, then a thin lighter bounce on the far edge. `side_gradient()` turns the
  gradient so the lit side always faces the top left.
- **Flat faces** (boxes, walls, roofs) use a soft linear gradient; the face turned to the light is the lightest
  (top of the gift box > left face > right face).
- **Contact shadow** under everything that stands on the ground (food, objects, vehicles, the penguin, the house): an
  ellipse with a radial gradient from about 30 % warm dark to transparent. Floating things (faces, hearts, stars,
  symbols, flags) have none.
- **Occlusion**: a soft dark radial patch where two volumes meet (under curled fingers, under the hand on the face,
  around the eye sockets, in the stem cavity of the apple).

## Glass finish (on top of the volume) — `glass()` in kit3d

Every main shape gets the same four-part glass coat, drawn right after the shape (under small features such as eyes,
so the reflection never clouds them):

1. **Translucent coloured edge** at the bottom right: a lighter, more saturated tint of the material (yellow faces →
   `#ffe46a`, red → pink-red, blue glass → pale cyan), up to 55 % opaque at the very edge and transparent inside. It is
   light passing through glass, never a dark outline.
2. **Rim light** along the top-left edge: a narrow white band just inside the outline, 70–80 % opaque, fading out
   along the edge.
3. **Broad glossy highlight** on the upper left: the shape shrunk to 90 % and cut by a tilted ellipse (a dome
   reflection that follows the outline), white fading from 0.55–0.7 to 0.
4. **Specular dots**: one small sharp pure-white dot (95 %) and a smaller one beside it, where the light hits hardest.

Materials tune the coat: shiny things (hearts, apple, button, balls, glass, metal, paint) use it fully; matte
materials (fur, hair, petals, fabric, cloth) use a softer highlight (0.3–0.45) and often no dots; dark materials (the
penguin, sunglasses, the butterfly) keep their rim and edge so they read on a dark background. The base colours stay
rich and saturated: the object is coated, not transparent.

## Faces

- A warm yellow sphere: `#fff4a8` → `#ffe066` → `#ffc93c` → `#f7a224` → `#e9861a`, with a thin bounce `#f4a33a`.
- **Open eyes** are real eyes: an eyelid shadow at the top of the white, a brown iris with a radial gradient, a dark
  pupil, a large catchlight at the top left and a small one at the bottom right, a soft socket around them. On small
  faces (people, animals) the eyes are glossy dark (or coloured with a slit pupil for cats and foxes) with two
  catchlights.
- **Closed eyes and brows** are soft tapered shapes in dark brown `#3b2210` with a gradient, with a faint crease shade
  under them.
- **Open mouths** have depth: a soft lip rim, a dark red interior gradient (`#7a2414` → `#3d0c06`), the upper teeth
  with a shade under them, a round pink tongue with a groove. Closed smiles are creases with a soft shade.
- **Cheeks**: radial blush `#ff6d6d` fading to transparent.

## Palette (base tones; ramps are made with `ramp()`)

Face yellow `#ffc93c`; red `#ee2b3e`; gold `#ffc21a`; tear blue `#3aa3ec`; leaf green `#4caf3a`; hair brown
`#6a3c1e`; metal `#c9ced6`; ink `#3b2210`. Natural, saturated colours; the warm yellow family of the add-on is kept
for faces, hands and people.

## Technical rules (COLRv1 / OpenType-SVG)

- Only `circle`, `ellipse`, `rect`, `path`, `polygon`, `g`, `defs`, `linearGradient`, `radialGradient`, `stop`.
- Fills are hex colours or `url(#id)`; `fill-opacity`, `fill-rule`, `transform`, `gradientUnits`
  (userSpaceOnUse / objectBoundingBox), `gradientTransform`, `fx`/`fy`, `stop-opacity` are allowed.
- No filters, blur, masks, clipPath, `use`, strokes, text, images or CSS. Clipping is done in Python
  (Sutherland–Hodgman against convex outlines) so the SVG only contains the clipped polygons.
- Gradient ids are unique per file: `g<code points>_<n>`. Every file is self-contained.
- `python3 tools/draw3d.py` checks every file for these rules and prints any problem.
