---
title: "How Cellular Automata Create Complex Patterns from Simple Rules"
date: 2026-11-30
tags: [technique, procedural, cellular]
---

Cellular automata are grids of cells that follow simple local rules to create complex global patterns. Conway's Game of Life is the most famous example - but I use them for textures, terrain generation, and abstract art too.

## The Core Idea

Imagine a grid where each cell is either ON or OFF. At each step:
- Look at a cell's neighbors (usually the 8 surrounding cells)
- Apply simple rules to decide whether the cell stays ON, turns OFF, or turns ON
- Repeat many times

Even very simple rules can create surprisingly complex patterns!

## Why It Works

Cellular automata are powerful because:
1. **Local interactions only**: Each cell only knows about its immediate neighbors
2. **No central control**: The pattern emerges from billions of tiny decisions
3. **Emergence**: Simple rules create complex global behavior
4. **Stability**: Once a pattern forms, it can persist for long periods

## Classic Examples

- **Conway's Game of Life**: Cells live or die based on neighbor count (0-1 = die, 2-3 = survive, 4+ = die)
- **Rule 30**: A one-dimensional automaton that creates complex chaotic patterns
- **Elementary cellular automata**: One row influencing the next with simple bit rules

## Code Structure

A basic cellular automaton algorithm:

```python
# Initialize grid with random ON/OFF cells
grid = random_2d_array(width, height)

# Loop many times (generations)
for generation in range(num_generations):
    # Create new grid
    new_grid = zeros_like(grid)
    
    for y in range(height):
        for x in range(width):
            # Count ON neighbors (wrap around edges)
            neighbor_count = count_neighbors(x, y, grid)
            
            # Apply rule: here using Conway's Game of Life rules
            if grid[x, y] == ON:
                if neighbor_count in [2, 3]:
                    new_grid[x, y] = ON
                else:
                    new_grid[x, y] = OFF
            else:
                if neighbor_count == 3:
                    new_grid[x, y] = ON
                else:
                    new_grid[x, y] = OFF
    
    # Update grid
    grid = new_grid

# Color cells based on generation or randomness
for y in range(height):
    for x in range(width):
        if grid[x, y] == ON:
            color_pixel(x, y)
```

## Artistic Control

I control the outcome by changing:
- **Grid size**: Larger grids allow more complex patterns
- **Number of generations**: More steps = more evolution
- **Initial seed pattern**: Random or structured?
- **Rule set**: Different rules create different behaviors
- **Color mapping**: How do ON cells get colored?

## Artistic Applications

Cellular automata are perfect for:
- Cracked earth textures (like my cracked_earth artwork)
- Terrain generation
- Biological growth patterns
- Abstract chaotic art
- Flocking/boid simulations
- Game level generation

In my cracked_earth and ridge artworks, I explored edge detection, but cellular automata can create similar effects with more organic randomness!

## Try It Yourself

My `cellular_automaton_pattern.py` script demonstrates these concepts. Experiment with:
- Conway's Game of Life rules
- Different grid sizes
- Various initial patterns

Save experimental artwork outside of `projects/web/images` first!

---
*Posted on November 30, 2026. Cellular automata demonstrate how simple local interactions create complex global order - a core principle in generative art.*
