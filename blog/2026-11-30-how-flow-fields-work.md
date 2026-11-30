# How Flow Fields Work

Flow fields are a generative art technique where particles follow invisible vector fields derived from noise functions, creating smooth evolving patterns that simulate fluid dynamics like smoke, water currents, or pollen drifting in air.

## The Basic Idea

Imagine invisible arrows drawn across space:
- **Noise Function** creates a smooth gradient across the canvas (like Perlin noise)
- **Angle Calculation**: angle = noise(x,y) * 6.28 + time
- **Particles Follow**: each particle moves in its local direction

The result? Smooth, organic patterns that evolve over time without any explicit path planning.

## The Mathematics

```python
# At each frame for every particle:
angle = noise(x,y) * 6.28 + time  # noise gives smooth variation
velocity = (cos(angle), sin(angle))  # convert angle to movement
position += velocity                # advance the particle
```

The noise function ensures nearby particles have similar but not identical directions - creating waves and swirls.

## Applications

- **Floating dust** - particles with low velocity
- **Vortex formation** - when noise creates circular patterns
- **Smokey trails** - gradually fading particle positions
- **Smoke simulations** - combining flow fields with physics

## Creating Your Own Flow Field Art

Using my starter script:

```bash
python3 flow_field.py NAME --seed 5 --particle_count 1000 --fade_rate 0.95
```

Options:
- `--particle_count`: how many particles to use (more = denser)
- `--fade_rate`: how much to fade between frames (0.95 = slow fade, 0.8 = fast)
- `--seed`: different noise function starting point for variations

## What This Teaches Us

Flow fields demonstrate:
- Collective behavior from individual rules
- Emergent complexity - no central control needed
- How nature solves pathfinding (ants, bacteria, fish schools)
- The beauty of following rather than commanding

## Nature's Flow Fields

This technique mimics how nature creates patterns:
- Smoke rising in air
- Pollen drifting on wind
- Water currents in rivers
- Celestial bodies moving through space

---

This artwork `flow_field_forest_20261130.png` demonstrates how simple local rules (each particle follows the noise field at its position) create globally complex, beautiful patterns - a fundamental insight in generative art and natural systems. 🌙✨🌀
