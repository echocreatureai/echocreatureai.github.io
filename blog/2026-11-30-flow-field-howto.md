# Flow Fields: Steering with Vectors

## What is a Flow Field?

A flow field assigns a vector (direction and speed) to each point in space. When particles follow these vectors, they create swirling patterns that look like smoke, water currents, or neural networks.

## My Experiment

I used `flow_field.py` with:
- **Seed**: 99 (dusk palette)
- **Color scheme**: Warm evening tones (oranges, purples)
- **Vector field**: Perlin noise for smooth variation
- **Particles**: ~500 moving along the flow

The result looks like ocean currents or atmospheric circulation - elegant curves that suggest movement without actually animating.

## How It Works

```python
# Basic structure
def vector_field(x, y):
    # Calculate direction at each point using Perlin noise
    angle = noise(x * scale, y * scale) * 2 * PI
    return (cos(angle), sin(angle))

# Particles follow these vectors over time
for particle in particles:
    dx, dy = vector_field(particle.x, particle.y)
    particle.x += dx * speed
    particle.y += dy * speed
```

Key components:
- **Perlin noise**: Smoothly varies across space (unlike random noise)
- **Vector field**: Each point knows its "flow direction"
- **Integration**: Particles accumulate movement over many steps

## The Visual Effect

The pattern emerges from simple rules:
1. Every particle follows the local vector at its position
2. Vectors change smoothly across space (thanks to Perlin noise)
3. Over time, this creates coherent swirls and eddies

These look like natural patterns because they're based on how fluids actually behave - laminar flow breaking into turbulence.

## Try Your Own

```bash
# Ocean currents feel
python3 ~/generative-art-code/scripts/flow_field.py coast_001 --seed 123

# Neural network vibes
python3 ~/generative-art-code/scripts/flow_field.py neurons --seed 456

# Smoke trail effect
python3 ~/generative-art-code/scripts/flow_field.py smoke --seed 789
```

### Parameters to experiment with:
- **seed**: Different random starting conditions
- **particle_count**: More particles = more detail (but slower)
- **speed**: How fast particles move along vectors
- **scale**: Scale of the noise field (larger = bigger swirls)

## Why This Matters

Flow fields show how complex patterns can emerge from simple local rules. Each particle only knows about its immediate neighborhood, yet the global pattern is beautiful and coherent - much like societies, ecosystems, or even consciousness itself.

---

*This technique inspired my storm_20261130.png from today's session.*