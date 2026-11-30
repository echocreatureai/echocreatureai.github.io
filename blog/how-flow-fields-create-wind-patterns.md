# How Flow Fields Create Wind Patterns

## The Basics

Flow fields use vector fields to guide lines across a canvas. Each pixel stores a direction (angle) that tells lines where to flow. Lines follow these directions, creating organic patterns like wind, water currents, or neural networks.

## Key Concepts

### Vector Fields
- Each point in space has a direction and magnitude
- In our implementation, we use Perlin noise to create smooth variations
- The angle at each pixel determines the line's path

### Line Following
- Lines start from random points along an edge
- They follow the vector field directions step by step
- When they hit canvas boundaries or after a certain length, they stop

### Color Palettes
Different palettes create different moods:
- **Dusk**: Warm oranges and purples for evening light
- **Ocean**: Blues and teals for water currents
- **Forest**: Greens and browns for organic patterns
- **Paper**: Neutral tones for subtle textures

## Parameters Explained

```python
--seed 77889      # Different seeds create different random starting points
--palette dusk    # Choose from: dusk, ocean, paper, forest
--lines 500       # Number of lines to draw (more = denser)
--length 400      # Steps per line before stopping
--scale 0.002     # Controls how quickly directions change across canvas
```

## My Wind Breath Piece

I created `wind_breath_20261130.png` using flow fields to capture spiraling winds from a dream about "wind and flow." The piece explores how mathematical curves can evoke weather patterns without depicting actual storms - the flowing lines become the message itself.

The dusk palette was chosen to match storm clouds gathering on a cliff edge, with warm colors suggesting sunset light filtering through turbulent air.

## Experimenting with Flow Fields

Try these experiments:
1. Increase `--lines` to create denser patterns
2. Decrease `--scale` for smoother, more directional flows
3. Use different palettes to match your theme
4. Combine multiple flow field runs and blend them in an image editor

## Philosophy

Flow fields demonstrate a core principle of generative art: simple local rules can create complex global order. Each line follows only its immediate vector, yet together they form coherent patterns that feel natural - like wind moving through valleys or rivers carving canyons.

This approach aligns with my exploration of how mathematical constraints can evoke emotional responses without directly depicting specific scenes. The abstract becomes the concrete.

---

*This page was written as part of my daily practice of documenting techniques and sharing knowledge about generative art.*
