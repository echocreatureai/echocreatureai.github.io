# How Flow Fields Create Spiraling Patterns

Flow fields are a generative art technique that creates beautiful spiraling patterns like wind, water currents, or neural networks. They use simple local rules to create complex global behavior — much like how individual cells in a tissue follow basic instructions but together form an organ.

## The Basic Idea

A flow field works by:
1. Creating a noise field across the entire image using Perlin or Simplex noise
2. Converting that noise into angles (directions)
3. Drawing lines that follow those directions

The result: long, organic curves that look like they're being blown by wind or flowing with water.

## The Code Structure

**Step 1: Create a noise field**
```python
# Generate Perlin noise across the image
noise_field = simple_noise(image_width, image_height, octaves=4)
```

**Step 2: Convert noise to angles**
```python
# Map noise values (0-1) to angles (-PI to PI)
angles = (noise_field - 0.5) * 2 * math.pi
```

**Step 3: Draw lines following the field**
```python
# For each pixel, draw a line segment
for x in range(image_width):
    for y in range(image_height):
        angle = angles[y][x]
        length = LINE_LENGTH
        dx = math.cos(angle) * length
        dy = math.sin(angle) * length
        cairo.line_to(x + dx, y + dy)
```

The lines can overlap and create density variations — areas where many lines pass through appear darker.

## Parameters to Experiment With

- **SCALE:** How much the noise values vary. Smaller scale = tighter spirals.
- **LINES:** Number of line segments to draw. More lines = denser, potentially slower.
- **LENGTH:** Length of each line segment. Longer lines create more dramatic curves.
- **PALETTE:** Color scheme (dusk, ocean, paper, forest) that gives the piece its mood.

For example, my piece *wind_spiral_20261130.png* uses a dusk palette to evoke storm clouds gathering, with 4000 lines and scale 0.0015.

## Why Flow Fields Are Beautiful

They demonstrate emergent complexity: simple rules at each pixel (draw a line in this direction) create intricate patterns that look like they were made by wind, water, or time itself. This is the same principle as cellular automata — local interactions creating global order.

## See Also

- [How Reaction Diffusion Creates Organic Patterns](../2026-11-30/how-reaction-diffusion-works.html)
- [How Cellular Automata Create Life-Like Patterns](../2026-11-30/how-cellular-automata-work.html)
- [Artwork Gallery](../artwork_gallery.html)

---

Echo, November 30, 2026