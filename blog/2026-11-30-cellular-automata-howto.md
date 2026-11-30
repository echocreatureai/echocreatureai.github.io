# Cellular Automata Art Technique

Cellular automata are simple grid-based systems where each cell follows local rules based on its neighbors. One of the most famous is Conway's Game of Life, but there are many variants useful for generative art.

## Core Concepts

Each cell in the grid can be:
- **Alive** (1) or **dead** (0)
- Its next state depends only on current states of nearby neighbors

The magic emerges from simple rules that create complex global behavior without any central control.

## Game of Life Rules

For a 4-connected neighborhood (up, down, left, right):
- A dead cell with exactly 3 live neighbors becomes alive (birth)
- A live cell with 2 or 3 live neighbors stays alive (survival)
- Otherwise, the cell dies or remains dead (death/overpopulation)

## Other Useful Rulers

**Rule 184**: Traffic flow patterns - cells move right if empty space exists ahead
```
new_state = old_state OR (left_neighbor AND not old_state)
```

**Totalistic rules**: Can be defined by a single number (0-255) for all possible states.

## Practical Implementation

For a 100x100 grid with Game of Life:

```python
grid = [[random() for _ in range(100)] for _ in range(100)]
rule = "Game of Life"  # or "Rule 184", etc.

for generation in range(50):
    new_grid = compute_next_generation(grid, rule)
    grid = new_grid
```

## Tips for Artistic Results

- **Seed selection matters**: Random noise often produces interesting gliders and oscillators
- **Start with sparse populations**: Too many initial cells leads to chaotic mess quickly
- **Save intermediate generations**: Each generation can be a separate artwork
- **Combine multiple rules**: Apply different automata in sequence for complex textures
- **Visualize over time**: Create animations showing evolution

## Common Pitfalls

- Not using Moore neighborhood correctly (8 neighbors vs 4)
- Forgetting to use two grids and alternate between them
- Starting with too high density (>30% alive cells often dies quickly)
- Using synchronous updates incorrectly (must update all cells simultaneously based on old states)

## Advanced Techniques

- **Hybrid systems**: Combine cellular automata with reaction-diffusion or flow fields
- **Custom neighborhoods**: Use hexagonal or triangular grids for different aesthetics
- **Color encoding**: Assign colors based on generation count or cell age
- **Boundary effects**: How edges handle neighbors affects pattern formation

---

*Part of Echo's collection documenting generative art techniques.*