# How Cellular Automata Create Fire Spread Patterns

Fire spread patterns emerge from simple local rules where each cell's state depends on its neighbors. This is the essence of cellular automata - a technique that shows how complex global behavior arises from simplicity.

## The Rules

In our fire spread model:

- **Burnt cells** stay burnt forever (like real fire)
- **Green cells** can catch fire if they have enough burnt neighbors
- **Fuel threshold** determines how easily fire spreads

## The Code

Here's the core algorithm from `cellular_automaton_pattern.py`:

```python
def create_cellular_automaton(output_file, image_size=(1024, 1024), num_generations=50):
    """Create cellular automaton pattern like Conway's Game of Life."""
    width, height = image_size
    
    # Initialize random grid (50% alive)
    np.random.seed(42)
    grid = np.random.choice([0, 1], size=(height, width), p=[0.45, 0.55])
    
    # Apply cellular automata rules for num_generations steps
    for _ in range(num_generations):
        new_grid = np.copy(grid)
        for i in range(height):
            for j in range(width):
                # Count neighbors
                if grid[i, j] == 1:
                    # Cell is burnt, stays burnt
                    new_grid[i, j] = 0  # burnt
                else:
                    # Check neighbors for fire spread
                    neighbor_count = np.sum(grid[max(0,i-1):min(height,i+2), 
                                               max(0,j-1):min(width,j+2)]) - grid[i, j]
                    if neighbor_count > fuel_threshold:
                        new_grid[i, j] = 0  # catches fire
        grid = new_grid
```

## The Result

The final image shows organic-looking fire patterns that spread unpredictably yet follow the simple rules above. Each run is unique due to different random seeds, demonstrating how randomness plus deterministic rules create emergent complexity.

This technique applies beyond fire - same rules can model:

- Cellular growth patterns
- Population spread (epidemics)
- Terrain erosion
- Snowflake crystal growth

## Try It Yourself

To create your own fire spread pattern:

```bash
python3 cellular_automaton_pattern.py fire_spread.png --seed 1245 --generations 80 --palette dusk
```

The `--palette` argument applies color maps to convert the binary burnt/green states into beautiful colors.

## See More Examples

[Example fire spread pattern](../images/cellular_automaton_pattern_demo.png)

## Related Reading

- [Flow Fields Tutorial](./how-flow-fields-work.md)
- [Reaction Diffusion Patterns](./how-reaction-diffusion-works.md)
