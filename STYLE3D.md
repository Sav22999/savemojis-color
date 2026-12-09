# SavEmojis Color 3D — the style (light glass, gentle volume, readable when small)

Every SavEmojis Color emoji is drawn again in 3D with gradients and a light glass coat. Emojis must be recognisable at
20–24 px first; the 3D and the glass are a finish, not the subject. The rules: one light from the top left, contact
shadows, organic outlines (never shapes that look glued together), the technical COLRv1 rules below.

Files: `tools/kit3d.py` (the shared kit), `tools/sets3d/<set>.py` (one module per set, plus `_<set>_*.py` helpers),
`svg3d/` (the drawings), `tools/draw3d.py` (writes and checks them; `--sheet` writes review sheets in
`preview/sheets3d/`, `--gallery` one page per set in `preview/gallery3d/`).

"A" below is the first, richer rendering tried in December 2026 (kept in `archive/3d-a/` with its samples and the
rejected variants); the numbers say how much lighter this style is. The HANDS keep A's richer rendering (see "Hands").

## The essential element comes first

The thing that makes an emoji that emoji is bigger, bolder and higher in contrast than in a naturalistic drawing: the
tongue of 😛, the halo of 😇, the heart eyes, the tears, the prop of a profession, the emblem of a flag, the glyph on a
key. Secondary detail is trimmed first when a file grows.

## People and places

- Man, Woman and Person have three different haircuts: Man a short crop, Woman long hair with a low hairline (about a
  third of the face), Person a medium tousled cut that covers the ears and ends at the jaw, with a side-swept fringe.
- Buildings stand on a soft ground halo (grass, or paving in town) that shows a little all around them, fading at the
  edge, with the building's contact shadow on it. No plinths or plots.

## Lighter glass (`glass()` in kit3d)

- ONE soft dome highlight on the main shape, smaller (80 % of A) and weaker: peak opacity 0.3–0.38, fading to 0 by
  70 % of its length.
- At most ONE small specular dot (3 % of the size), only on shiny things (fruit skin, glass, metal, glossy plastic);
  none on skin, fur, hair, fabric, paper, food crumb.
- The rim light is almost gone (18 % of A, dropped when it would be fainter than 0.05).
- The translucent coloured edge at the bottom right stays, at half strength.
- Extra specular patches (`spec()`) are at 55 % of A. Nothing looks wet or wrapped in plastic.

## Gentler volume

- Every material ramp is softened (`soft()`): the highlight and the shade are pulled 30–45 % towards the base
  colour, so from a distance each part reads as one clean, flat-ish colour area with a gentle roundness.
- Faces: the same warm yellow, lower contrast between forehead and chin.

## Fewer, bolder details

- Remove whatever disappears at 24 px: palm lines, knuckle creases, fur strands, seeds, freckles/lenticels, char
  spots, grease dots, tile rows, extra sparkles. Keep only what makes the emoji recognisable (stripes of a tabby, the
  sesame seeds — fewer and bigger —, the pepperoni, the whiskers — two per side).
- Features a little larger (open eyes about 12 % bigger).
- Parts are separated by TONE STEPS and soft cast shadows, not by thin lines.

## Hands: version A's rendering (top priority)

**The rule above all: a hand is ONE continuous solid, never shapes glued together.** The whole silhouette (palm,
back of the hand, fingers and thumb) is ONE closed outline, filled with ONE volume gradient and coated ONCE with the
glass. Fingers, thumb and knuckles are never separate filled shapes with their own gradient or contour (that is what
reads as "glued", "joined cylinders", "sausages"): they are carved INSIDE the solid with soft overlays that fade to
transparent at every edge. No outline, rim or drop shadow around a finger. Background gaps only where fingers really
part in the silhouette. Where two hands touch (🙏) or a hand meets the face (🤔) each hand is still one solid and the
join is a soft shadow. Check: at 300 px nobody can see where one piece ends and another begins, and the
shading-only render (overlays without the silhouette) has no hard-edged islands.

Why A's rendering: in B's lighter rendering the hands became flat cut-outs, while A's full shading and glass read as
real, soft, rounded hands. The owner chose A for the hands and B for everything else:

- `rich=True` in kit3d (`Art.ball`, `glass`, `spec`) gives version A's full-contrast ramp and A's glass coat. Use it
  on skin of hands and on their cuffs only; never elsewhere. Skin: `SKIN` (the colours of 👋), `skin_ramp(tone)` for
  the skin tones; a hand in front of a face is a tone deeper (`tone(m, .4)`) so it separates from the yellow.
- Builders in `tools/sets3d/_hands_new.py`: `Solid(art, contour, m, mode)` is one hand: `body()` (the silhouette
  with its one gradient), `glass()` (A's glass on the whole hand), and the carving, every piece clipped to the
  silhouette so nothing spills out: `blob()` (a soft elliptic patch of shade or light), `light_()`, `groove()` (a soft
  shadow along a curve, a chain of soft ellipses thinning out at both ends), `nail()` (a small pale nail fading into
  the skin at the cuticle, with a small shine). `mode='flat'` draws only the silhouette in one flat colour and
  `mode='shade'` only the overlays: the two self-checks.
- Method: anatomy first (how a real hand looks in that pose), then the silhouette alone in one flat colour at 20 and
  24 px (if it does not say the gesture, fix the shape before shading), then the shading. Smooth asymmetric outlines
  (Catmull-Rom through hand-placed anchors).
- The gradient's light centre sits on the middle of the mass (about 46 % / 40 % of the box): on an elongated hand a
  centre in the top-left corner washes out the thumb or the index; the glass's translucent edge is kept low
  (`edge` .2–.25) for the same reason (the far corners of the box would turn pale).
- Carving: a few strong tone steps, not many lines. Grooves between curled fingers are deepest at the notch of the
  silhouette and fade back into the palm; a soft light along the top of each finger and on the knuckles; a soft shade
  along the shade side of the thumb and of an extended finger. At most 2–3 soft creases per hand besides the grooves.
- Readable at 24 and 20 px next to the flat SavEmojis hands: the silhouette carries the gesture.

### The hand emojis (preview/hands-new.png: the variants tried, the previous version, the flat one)

- 👍 (variant a2): a fist seen from the side, the cuff on the left. The back of the hand is one mass toward the wrist;
  the THICK thumb has the profile of the previous version's thumb (the owner's choice; `V2_THUMB`, the `Thumb`
  geometry of _hands3d): it grows out of the top of that mass with no seam (its edges are part of the hand's one
  outline), the thick lower segment widening into the hand with a soft crease at its base, the tip bent slightly back
  at the top joint and leaning left, a short soft crease across the joint on the front, and the nail seen from the
  side as a pale curved band along the back-left edge of the tip (`thumb_soft()`). The curled fingers are rounded
  steps of DIFFERENT sizes on the silhouette (index biggest and highest, little finger smallest, lowest and tucked
  in), separated by grooves that fade into the palm. Variants: a (the same with a plainer thumb), b three-quarter with
  the arm from below, c the back of the hand without a cuff.
- 👋 open palm (unchanged): four fingers spread with background between them, the thumb out to the side.
- 🙏 (variant a2, the owner's pick): pressed palms are ONE thin slab, about two hand-thicknesses wide: the palms flat together, the
  five fingers of each hand on the matching fingers of the other (index on index...), the thumbs on the side nearest
  the body, the wrists together, never two wide palms side by side with the wrists apart like legs (the rejected
  attempts are in preview/hands-before/v3). The owner chose the side profile (a); a2 is a with real volume and more
  of the far hand, the one used (`praying_a2()`):
  - the near hand is shaded as a rounded mass with more contrast: the back of the hand lit from the top left, turning
    into shade toward the little-finger side and the bottom right; each finger a cylinder seen from the side (a light
    band on its front edge, grooves between the fingers deepening toward the knuckles); the knuckles soft bumps (a
    light above, a soft shade below); the thumb a rounded volume in front (light along it, its own shade on the inner
    side, a deep soft contact shadow on the palm, a light on its rounded end, the side nail with its shine); the wrist
    a cylinder into ONE sleeve band with fabric volume and the soft shadow of the wrist on it; A's glass and a soft
    contact shadow under it;
  - the far hand is two tones deeper (`tone(tone(m, 1), .35)`) and shifted up and toward the front (about 7 and 6
    units), so its fingertips and thumb clearly peek past the near outline at the top and the front edge, with a soft
    occlusion shadow where the hands meet: the silhouette says "two hands" even at 20 px. The slab stays thin.
  The other views tried (`_praying_side()`, `praying_b()`):
  - a, side profile (like Dürer's "Praying Hands"): the near hand whole, its back to the viewer, the four fingers
    side by side (index at the front, middle highest, ring, little at the back), slightly apart at the tips, soft
    knuckle lights on the back of the hand; the thumb lies along the front edge pointing up, its fleshy base at the
    wrist, a small side nail; the far hand only as a tone-deeper thin edge whose fingertips and thumb peek past the
    near outline, with the soft shadow of the near hand on it. One tall blade tilted about 10°, the wrists going
    down and back (toward the body) into ONE sleeve band cut diagonally.
  - b, first-person front: the two thumbs side by side in front, parallel and touching, their rounded ends outlined
    by a soft shade, small pale nails near their tops; above them the index fingers touching, the middle and ring
    fingers peeking behind, each a little higher and narrower, up to the shared rounded tip; the outer edges are the
    index fingers' sides curving out to the thenar mounds; the wrists together in one sleeve; a soft shadow line
    down the join.
  - c, three-quarter between the two: as a, the near hand a little narrower (turned), the far hand showing
    more of its fingertips and its thumb beside the near thumb at the front, so both hands read.
  Small marks around it as in the flat set.
- 🤔 (variant a): B's face unchanged (`thinking_face()` in _faces3d), the hand at the bottom left: a loose fist under
  the chin that leaves the round face (which makes the silhouette), the index finger extended up along the left
  cheek, a short thumb under the chin (short, so it never reads as a finger gun), the curled fingers stepping down
  toward the chin. The hand casts a soft shadow on the face (down right, plus a faint contact shade all round,
  clipped to the face). Variants: b the same pose at the bottom right, c a "number one" seen from the back.
- The previous hand builders (`curled()`, `Thumb`, `thumb_details()` in `_hands3d.py`) are kept only for 👋 and the
  history pages (preview/thumbs-variants.png); do not use them for new hands.

## Hair of women and girls

- The hairline is LOW: the bare forehead is about one third of the face height (hairline → brows ≈ brows → base
  of the nose ≈ base of the nose → chin). Never a big bare dome of forehead.
- Use a soft side-swept fringe (the default, 'a' in `WOMAN_HAIR`), a lower centre parting with the hair coming down
  on both temples ('b'), or soft bangs ('c'); see preview/hair-variants.png.
- The hair has natural volume on top of the skull (its outline rises above the head), never flat like a cap.
- Locks frame the cheeks, but the face stays wide: the inner edges of the side curtains at about x 36 and 92.
- B's level of detail: a few big locks (two or three flow lines, one or two light locks), readable at 20 px.
