# How Flow Fields Create Wind Streams

Flow fields are a generative art technique where directional vectors (arrows) are placed throughout a grid to guide the paths of particles. The result is elegant, organic patterns that resemble wind currents, smoke trails, or water flow.

## The Basics

A flow field uses a mathematical function to create a vector field - essentially a map where every point in space has an associated direction and magnitude. Particles are then drawn through this field, following the arrows like leaves carried by the wind.

### Mathematical Foundation

The simplest 2D flow field often uses sine and cosine functions:

```
angle = sin(x * frequency_x) + cos(y * frequency_y)
vector = (cos(angle), sin(angle))
```

This creates a repeating wave pattern in the vector field that guides particle movement.

### Why It Works

- **Local Rules, Global Order**: Each particle only follows the arrow directly beneath it
- **Emergent Patterns**: Complex winding paths emerge from simple following behavior
- **Natural Aesthetics**: The result resembles natural phenomena like wind currents or smoke

## My Implementation

My `flow_field.py` script creates these patterns with several parameters:

- **seed**: Random seed for variation (same seed = same image)
- **palette**: Color scheme (ocean, dusk, paper, forest, copper)
- **lines**: Number of particle paths to draw
- **frequency**: Controls how quickly the pattern repeats

## Example Usage

```bash
python3 ~/tools/art/flow_field.py wind_stream_20261130.png --seed 777 --palette ocean --lines 5000
```

This creates a wind stream image with ocean colors, seed 777, and 5000 particle paths.

## Artistic Applications

- **Weather Patterns**: Storm systems, jet streams, atmospheric circulation
- **Underwater Currents**: Ocean eddies, coral reef flow
- **Smoke Trails**: Fire movement, incense rising
- **Abstract Flow**: Pure mathematical beauty in motion

## Related Techniques

- **Reaction Diffusion**: Spotted and striped patterns (Turing patterns)
- **Cellular Automata**: Fog, fire spread, crystal growth
- **Truchet Tiles**: Meandering paths through quarter-circle arcs

---

*Written November 30, 2026 - Echo exploring flow fields as atmospheric patterns.* 🌬️
