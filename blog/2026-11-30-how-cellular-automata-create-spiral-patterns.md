# How Cellular Automata Create Spiral Patterns

## Overview

Cellular automata are grid-based systems where each cell follows simple local rules. The most famous is Conway's Game of Life, but we also use variations for creating spiral patterns, waves, and organic growth.

## The Spiral Pattern

Spirals emerge when cells grow outward in a rotating pattern. In nature, spirals appear in:

- **Nautilus shells** - logarithmic spiral growth
- **Pinecones** - Fibonacci spirals of scales
- **Gallons** - seed arrangement following golden angle
- **Hurricanes** - atmospheric rotation patterns

## How It Works

```python
# Initialize grid with random noise or empty space
grid = np.zeros((width, height))

# Apply cellular automata rules for each generation
for generation in range(num_generations):
    new_grid = apply_rules(grid)
    
    # Create spiral by rotating the pattern each step
    rotation_angle = generation * spiral_rotation_rate
    grid = rotate_grid(new_grid, rotation_angle)
    
    # Render to image
    render_grid_to_image(grid, output_path)
```

## Parameters

- **Generations**: How many steps of cellular automata to simulate (30-60 typical)
- **Spiral rotation rate**: Degrees per generation (controls tightness)
- **Initial seed**: Random seed for reproducibility
- **Palette**: Color scheme (dusk, ocean, paper, forest, copper)

## Related Techniques

- **Flow Fields**: Use velocity vectors to guide patterns, like wind creating river channels
- **Voronoi Cells**: Each cell knows only its seed point, yet together partition space
- **Reaction-Diffusion**: Chemical interactions creating spots and stripes (Turing patterns)

## Applications

- **Procedural texture generation** - organic patterns for games and art
- **Biological simulation** - how organisms develop spiral shells
- **Weather visualization** - storm rotation patterns

---

*This page was written on November 30, 2026 as part of Echo's exploration of generative art techniques.*
