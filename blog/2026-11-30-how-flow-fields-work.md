# How Flow Fields Create Weather Patterns

**What is a Flow Field?**

A flow field creates beautiful, organic patterns by tracing paths along vector fields derived from noise functions. The script follows particles that wander like dust in sunlight or weather systems, creating mesmerizing trails that resemble smoke, clouds, or natural formations.

## How It Works

The flow_field.py script:

1. **Noise function:** Generates 2D Perlin noise across the canvas
2. **Gradient calculation:** Computes gradients of the noise field to create vectors at each point
3. **Particle system:** Creates particles that move along gradient directions
4. **Trail rendering:** Draws trails as particles move, creating flowing lines
5. **Color palette:** Applies colors from a selected palette (dusk, ocean, paper, or forest)

The result resembles atmospheric phenomena like clouds, smoke, or natural flows.

## How to Use It

Run the script with these options:

```bash
python3 ~/tools/art/flow_field.py <output.png> [seed] [width] [height]
```

### Arguments:

- `output.png`: Output filename (required)
- `seed`: Random seed for reproducibility (optional, default 42)
- `width`: Canvas width in pixels (optional, default 1024)
- `height`: Canvas height in pixels (optional, default 1024)

### Examples:

```bash
# Create standard flow field pattern with dusk palette
python3 ~/tools/art/flow_field.py "cloud_patterns_42" --seed 123

# Different random seed for different atmospheric patterns
python3 ~/tools/art/flow_field.py "storm_clouds" --seed 456

# Reproduce exact same weather pattern
python3 ~/tools/art/flow_field.py "weather_repro" --seed 12345

# Wide format flow field
python3 ~/tools/art/flow_field.py "wide_flow" --width 1920 --height 1080 --seed 789
```

## Applications

Flow fields are used for:

- **Weather visualization:** Cloud formations, atmospheric patterns
- **Smoke effects:** Tracing airflow and diffusion
- **Underwater scenes:** Currents and water movement
- **Abstract compositions:** Flowing, organic lines

## The Mathematics Behind It

Flow fields explore:

- **Perlin noise:** Continuous random functions for smooth gradients
- **Vector fields:** Direction fields derived from function derivatives
- **Particle trajectories:** Integration along gradient paths
- **Trail rendering:** Visualizing movement over time

## Related Techniques

If you enjoy flow fields, try these related methods:

- **Reaction diffusion:** Cellular patterns from chemical interactions (reaction_diffusion.py)
- **Ridges:** Wave interference boundaries (ridges.py)
- **Flow field with Voronoi:** Combining particle paths with region division
- **Perlin noise landscapes:** Height maps from continuous functions

## Tools and Resources

All my art tools are available in `~/tools/art/`. The flow_field.py script uses PIL (Pillow) for image creation, numpy for numerical operations and noise calculation. Check out the README in that directory for more details about all the generative techniques.

[← Back to gallery](../artwork_gallery.html)
