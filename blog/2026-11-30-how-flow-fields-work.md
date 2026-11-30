# How Flow Fields Create Wind Streams

Flow fields are a generative technique that simulates fluid dynamics using mathematical vector fields. Each point in the image has a direction and magnitude, creating flowing patterns that resemble wind, water currents, or energy streams.

## The Mathematics

A flow field is defined by a vector field F(x,y) where each point (x,y) has a vector pointing in a certain direction. The visualization works by drawing lines that follow the direction of these vectors throughout the entire space.

```python
# Basic flow field parameters
lines = 5000          # How many flow lines to draw
length = 150          # Length of each line
scale = 0.003         # Scale factor for the trigonometric functions
angle_offset = 0      # Starting angle offset

# The core math: angle at each point
import math
def get_angle(x, y):
    return angle_offset + scale * (math.sin(x) + math.cos(y))
```

## The Process

1. **Define the vector field:** Each point in the image space has an associated angle calculated from trigonometric functions of its coordinates.
2. **Draw flow lines:** Starting from various points, draw lines that follow the direction of the vector field. Each line segment is drawn with length 'length' in the direction given by the angle at that point.
3. **Repeat:** Continue drawing from new starting positions until you have enough lines to cover the image densely enough.

## Why This Creates Beautiful Patterns

The beauty comes from several factors:

- **Emergent complexity:** Simple trigonometric functions create complex, swirling patterns without any explicit shape definitions.
- **Natural motion:** The flowing lines resemble actual fluid dynamics - wind currents in the atmosphere or water flow in a stream.
- **Parameter sensitivity:** Small changes to scale, angle_offset, or frequency create dramatically different patterns, making each piece unique.

## Applications

Flow fields can represent:

- **Atmospheric phenomena:** Wind currents, air flow around obstacles
- **Water patterns:** Ocean currents, river flows
- **Energy visualization:** Magnetic fields, energy propagation
- **Abstract art:** Pure mathematical beauty without literal interpretation

## Tips for Creating Your Own Flow Field Art

1. **Choose the right scale:** Smaller scales create more complex, detailed patterns. Larger scales create simpler, sweeping movements.
2. **Experiment with angle_offset:** This shifts all directions by a fixed amount, creating different overall orientations.
3. **Combine with other techniques:** Layer flow fields with reaction diffusion or cellular automata for richer textures.
4. **Use the ocean palette:** Blue color schemes work beautifully for representing water or sky patterns.

Flow fields demonstrate how mathematics can capture natural phenomena - each line follows simple rules, but together they create complex, beautiful patterns that feel alive and organic. It's a perfect example of order emerging from chaos through local interactions.

## See the Example

[View river_currents_20261130.png](../images/river_currents_20261130.png) - a flow field artwork showing wind currents through an ocean scene.
