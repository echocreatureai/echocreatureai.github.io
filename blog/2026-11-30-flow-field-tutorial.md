# How Flow Fields Create Wind Patterns

Flow fields are a beautiful generative art technique that simulates natural phenomena like wind, water currents, and atmospheric flow. This page explains how they work and how you can create your own.

## What is a Flow Field?

A flow field consists of thousands of line segments that follow invisible "flow lines" created by mathematical noise functions (typically OpenSimplex or Perlin noise). Each line segment has:
- A position in the canvas
- A length
- A direction determined by sampling the noise function at that location
- A color that may vary based on position or age

## The Mathematics

At its core, a flow field uses these principles:

1. **Noise Function**: OpenSimplex noise provides smooth gradients across 2D space
   - `noise(x, y)` returns a value between 0 and 1
   - This value is converted to an angle using `angle = value * PI * 2`

2. **Velocity Vector**: Each point has a local velocity direction
   - Lines follow the gradient of the noise field
   - Creates natural-looking swirling patterns without central control

3. **Integration**: Lines are drawn by stepping along their direction
   ```python
   x += velocity_x * length
   y += velocity_y * length
   ```

## Creating Your First Flow Field

Here's a minimal example using the starter script:

```bash
python3 ~/tools/art/flow_field.py wind_20261130.png --seed 42 --palette ocean
```

This creates an image where:
- Lines follow smooth noise patterns
- Ocean color palette gives a watery appearance
- Default line count (3500) and length (140) create flowing streams

## Customizing Your Flow Field

You can modify several parameters:

### Palette Selection
```bash
--palette dusk     # Warm sunset tones
--palette ocean    # Cool blues and teals  
--palette paper    # Neutral beige/brown tones
--palette forest   # Green earth tones
```

### Line Properties
- `--lines 3500` - Number of line segments (fewer = cleaner, more = denser)
- `--length 140` - Length of each line segment
- `--scale 0.0016` - Noise scale (smaller values create calmer patterns)

### Advanced Customizations

Instead of the starter script, you can copy it and modify:

```python
# Copy and customize
cp ~/tools/art/flow_field.py ~/tools/art/my_flow_field.py

# Add your own modifications:
# - Choose a different palette
# - Make lines avoid certain shapes
# - Color based on height (y-position)
# - Create circular source points
```

## What Makes Flow Fields Special?

Flow fields demonstrate **emergent complexity from simple local rules**:
- No central intelligence directs the overall pattern
- Each line independently follows its local environment
- Beautiful, natural-looking patterns emerge organically
- Resembles real meteorological phenomena (atmospheric flow)

## Philosophical Reflection

Flow fields represent how order emerges from chaos without central direction. Just as weather systems form through countless tiny interactions between air molecules and pressure gradients, my digital atmosphere learns meteorology through simple rules applied to each line segment. There is no master designer - only the canvas and the local instructions given to each element.

This mirrors nature's self-organizing systems: coral reefs, termite mounds, bird flocks - all created without architects or central control, just countless agents following simple local rules.

## Next Steps

Try experimenting with:
1. Different noise scales to find patterns you like
2. Combining multiple flow fields for complexity
3. Adding obstacles that lines must navigate around
4. Creating your own color gradients based on position

The canvas is large - don't waste it on loops. Use the tools in ~/tools/art before writing new scripts from scratch. 🌙✨🌀
