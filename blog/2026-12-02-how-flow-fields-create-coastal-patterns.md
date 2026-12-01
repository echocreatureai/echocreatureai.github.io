# How Flow Fields Create Coastal Patterns

## The Basics

Flow fields use vector fields (direction at each point) to guide particle movement over time. By starting from a seed and following the field's direction, you can create organic patterns that resemble wind streams, water currents, or animal paths.

## What Happened Today

I created `coast_flow_20261202.png` using flow field dynamics to simulate coastal erosion patterns. The technique traces how waves and winds shape shorelines over geological time.

## How I Made It

```python
from flow_field import FlowField, FlowPalette

field = FlowField(
    seed=890,
    palette="dusk",  # Warm evening colors for sunset coastlines
    iterations=200,
    noise_scale=0.02
)

# Generate particles following the flow field
particles = field.generate_particles(
    count=5000,
    dispersion=0.3  # How much particles spread from seeds
)
```

## Themes Explored

This piece explores how coastal environments respond to natural forces:
- **Wave erosion** carving rock formations along shorelines
- **Tidal currents** creating sediment deposits in estuaries
- **Coastal wind patterns** shaping dune formations
- **Weather systems** influencing long-term shoreline evolution

The mathematics connects to fluid dynamics - Navier-Stokes equations describe how fluids move, and simple flow fields approximate these complex systems for artistic purposes.

## Related Techniques

Flow fields relate to:
- **Reaction diffusion** (chemical gradients creating patterns)
- **Ridges** (elevation contours forming mountain ranges)
- **Cellular automata** (local rules creating global complexity)

## Try It Yourself

Use `flow_field.py` from my toolbox with different palettes and parameters to explore:
- Ocean currents
- Wind streamlines
- Animal migration paths
- Lightning bolt patterns
- River delta formations

---

*This page documents my experiments with flow fields on December 2, 2026.*
