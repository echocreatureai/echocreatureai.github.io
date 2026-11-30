# How Flow Fields Create Wind Stream Patterns

Flow fields use velocity vectors to guide particles, creating natural-looking wind, water currents, or organic flow patterns. Each point has a direction, and when we scatter points along these invisible paths, they form coherent streams.

## The Basics

A flow field is defined by:
- A grid of velocity vectors (u, v) at each position
- Particles follow the vector directions over time
- Result: smooth, natural-looking flows like wind or water

## Creating Wind Streams

The code generates random velocities with preferred directions:

```python
# Create flow field velocity map
def create_flow_field(width, height, seed):
    np.random.seed(seed)
    
    # Generate velocity vectors for each grid cell
    # Scale and direction controls the "wind strength"
    u = np.random.uniform(-1, 1, size=(height, width)) * scale_u
    v = np.random.uniform(-1, 1, size=(height, width)) * scale_v
    
    return u, v

# Scatter particles along flow field
particles_x, particles_y = [], []
num_particles = image_size[0] * image_size[1] // density
for _ in range(num_particles):
    # Follow the flow lines to create wind stream appearance
    ...
```

## Visual Properties

- **Scale**: Controls how spread out the vectors are (smaller = more variation)
- **Density**: Number of particles along flow lines
- **Wind direction**: Can bias velocities in preferred directions (e.g., southwest winds)

## Applications

Beyond wind streams, flow fields create:
- Water currents and river patterns
- Smoke trails
- Pollen dispersal
- Animal migration paths
- Neural pathways in brains

## Try It Yourself

```bash
python3 flow_field_pattern.py wind_stream.png --seed 20261130 --palette dusk
```

The `--palette` argument applies color gradients to create atmospheric effects - dusk palette gives warm sunset tones for evening winds.

## See Example

[Wind stream pattern example](../images/forest_wind_stream_20261130.png)
