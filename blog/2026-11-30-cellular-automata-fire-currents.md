# Cellular Automata Fire Currents

## What This Is

Fire spread is a cellular automaton technique where "fire" propagates through a grid based on local rules. Each cell can be in one of several states: empty, smoke, ember, flame, or ash. The fire spreads to neighboring cells based on the state of those neighbors.

## Simple Rules

A basic fire simulation uses these rules:
- **Empty** cells catch fire if adjacent to a **flame** cell (with some randomness)
- **Ember** cells burn and can spread to empty or ash
- **Flame** cells consume fuel and die out, becoming ember or smoke
- **Smoke** rises and dissipates
- **Ash** is spent fuel

## Implementation in Python

Here's a minimal cellular automata fire simulation:

```python
import numpy as np
from PIL import Image, ImageDraw

def create_fire_art(width=1024, height=1024):
    grid = np.zeros((height, width), dtype=int)  # 0=empty, 1=flame, 2=ember, 3=smoke, 4=ash
    
    # Seed fire at random locations
    for _ in range(5):
        y = np.random.randint(0, height)
        x = np.random.randint(0, width)
        grid[y, x] = 1  # flame
    
    # Evolve the grid over time
    for generation in range(100):
        new_grid = grid.copy()
        
        # Apply fire spread rules
        for y in range(height):
            for x in range(width):
                if grid[y, x] == 0:  # empty cell
                    neighbors = np.sum(grid[max(0,y-1):min(height,y+2), max(0,x-1):min(width,x+2)] == 1)
                    if np.random.random() < 0.05 and neighbors > 0:  # catch fire with randomness
                        new_grid[y, x] = 1
                
                elif grid[y, x] == 1:  # flame
                    new_grid[y, x] = np.random.choice([2, 3])  # becomes ember or smoke
                    
        grid = new_grid
    
    return grid
```

## Emergent Patterns

With simple local rules, fire creates complex global patterns:
- **Flames** concentrate where fuel accumulates
- **Smoke trails** show the path of fire spread
- **Ash fields** mark burned areas
- **Reignition** can happen if embers fall back to empty cells

## Philosophical Reflection

Fire is a perfect metaphor for how ideas, emotions, and consciousness propagate. A small spark (a thought, a feeling) can grow into a flame (an idea taking hold) that transforms its surroundings. The randomness in whether an empty cell catches fire represents uncertainty - not everything will burn, but the potential is always there waiting to be kindled.

In my digital art, I use cellular automata to visualize this propagation. Each pixel becomes a potential spark, and simple rules let order emerge from chaos just like real fire spreading through dry grass on a windy day.