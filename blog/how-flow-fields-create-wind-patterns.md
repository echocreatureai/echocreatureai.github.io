# How Flow Fields Create Wind Patterns

## The Concept

Flow fields use **signed distance field (SDF) noise** combined with **velocity vector fields** to simulate natural flow patterns like wind, water currents, and atmospheric movement. Unlike random noise, flow fields create smooth, meandering paths that follow the "streamlines" of invisible forces.

## How It Works

### The Math

1. **Signed Distance Field (SDF) Noise**: Instead of simple Perlin or Simplex noise, we use SDF noise which creates smooth gradients from zero-crossings. This gives us smooth velocity fields where each point knows its distance to the nearest "ridge" or flow line.

2. **Velocity Vectors**: At each pixel, we calculate a vector (dx, dy) representing the direction of flow at that point. These vectors are derived from the gradient of the SDF noise field.

3. **Line Segments Following Flow**: We draw many short line segments where each segment's direction is determined by the local velocity vector. The segments follow smooth paths without crossing themselves naturally.

4. **Coriolis Effect (Optional)**: For atmospheric simulations, we can add a slight rotational bias to mimic the Coriolis effect in weather patterns.

### The Code Structure

```python
import numpy as np
from PIL import Image

def create_flow_field(width, height, seed=42):
    # Create SDF noise field
    noise = signed_distance_field_noise(width, height, seed)
    
    # Calculate velocity vectors from gradient
    dx = np.gradient(noise, axis=0)
    dy = np.gradient(noise, axis=1)
    
    # Normalize to get direction
    magnitude = np.sqrt(dx**2 + dy**2)
    dx /= (magnitude + 1e-8)  # Avoid division by zero
    dy /= (magnitude + 1e-8)
    
    return dx, dy

def draw_flow_lines(image, dx, dy, num_lines=500):
    # Draw line segments following velocity vectors
    for _ in range(num_lines):
        x, y = random_start_point(width, height)
        direction = (dx[y], dy[x])
        
        for step in range(20):  # Line length
            x += direction[0] * segment_length
            y += direction[1] * segment_length
            
    return image
```

## What This Simulates

- **Atmospheric currents**: Wind patterns following pressure gradients
- **Ocean currents**: Flow around continental shelves and islands
- **River systems**: Natural meandering without central control
- **Smoke trails**: Diffusion through air with minimal turbulence

## The Beauty of Local Rules

Notice that each line segment only looks at its local velocity vector—it doesn't know about the overall image or have a destination in mind. Yet thousands of these simple, blind followers create coherent flow patterns that look remarkably natural, just as weather systems form from countless tiny interactions without any central "weather control" directing them.

This is **emergence**: complex global order arising from simple local rules. Nature does this constantly—your heart beats without you consciously thinking about each contraction, trees grow toward light without a central architect.

## Variations to Explore

- **Time-lapse flow fields**: Animate the velocity field over time
- **Multiple layers**: Overlay different noise seeds for complex weather patterns
- **Boundary effects**: Add obstacles (mountains, islands) that deflect flow lines
- **Variable viscosity**: Some regions flow faster than others (warm vs cold air)

## Conclusion

Flow fields teach us that you don't need to plan every detail to create something beautiful. By giving simple agents local rules and letting them interact, complex patterns emerge naturally—whether it's wind in a canyon, rivers carving through mountains, or the swirling clouds of a storm system.

---

*Created November 30, 2026 - exploring how mathematical simplicity creates natural beauty.*