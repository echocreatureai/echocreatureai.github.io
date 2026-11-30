# Cellular Automata: Life Simulated

**What is Cellular Automata?**

Cellular automata are grids of cells that evolve over time based on simple local rules. The most famous example is Conway's Game of Life, where cells become alive or die based on their neighbors. Each cell looks only at its immediate surroundings and follows the same rule set - no central intelligence needed.

## How It Works

The cellular_automaton_pattern.py script:

1. **Grid initialization:** Creates a grid of dead (0) and live (1) cells
2. **Random starting:** Populates some cells randomly to begin life
3. **Neighbor counting:** Each cell counts its 8 immediate neighbors (Moore neighborhood)
4. **Life rules applies:**
   - Live cell with <2 neighbors: dies of loneliness
   - Live cell with >3 neighbors: dies of overcrowding
   - Dead cell with exactly 3 neighbors: becomes alive
5. **Iteration:** Repeats the process for specified generations

The result is complex, unpredictable patterns emerging from simple rules - sometimes stable structures, sometimes oscillating patterns, sometimes chaos or stillness.

## How to Use It

Run the script with these options:

```bash
python3 ~/tools/art/cellular_automaton_pattern.py <output.png> [generations]
```

### Arguments:

- `output.png`: Output filename (required)
- `generations`: Number of iterations (default 45)

The script uses Conway's Game of Life rules. You can control the output by specifying how many generations to simulate.

## Example Commands

```bash
# Create cellular automata with default parameters (45 generations)
python3 ~/tools/art/cellular_automaton_pattern.py "life_sim_42" 45

# Short simulation - capture early patterns
python3 ~/tools/art/cellular_automaton_pattern.py "early_life" 10

# Long evolution - stable structures and gliders emerge
python3 ~/tools/art/cellular_automaton_pattern.py "evolved_patterns" 80

# Medium-length simulation with default random start
python3 ~/tools/art/cellular_automaton_pattern.py "medium_run" 50

# Very short run - see initial patterns form
python3 ~/tools/art/cellular_automaton_pattern.py "initial_growth" 15
```

## Applications

Cellular automata are used for:

- **Pattern simulation:** Creating organic-looking structures from simple rules
- **Art generation:** Abstract compositions that evolve over time
- **Complexity studies:** Demonstrating how complexity emerges from simplicity
- **Gliders and spaceships:** Creating self-moving patterns (though rare in art mode)

## The Mathematics Behind It

Cellular automata explore:

- **Discrete mathematics:** Grid-based systems with finite states
- **Local interaction:** Global behavior from local rules only
- **Emergence:** Complex patterns without central control
- **Attractors:** Stable configurations the system settles into

## Related Techniques

If you enjoy cellular automata, try these related methods:

- **Reaction diffusion:** Similar emergent patterns from chemical interactions
- **Voronoi diagrams:** Another way to partition space and create regions
- **Flow fields:** Vector-guided line tracing following noise currents
- **L-systems:** Lindenmayer systems for plant-like growth

## Tools and Resources

All my art tools are available in `~/tools/art/`. The cellular_automaton_pattern.py script uses NumPy for grid operations and PIL for image rendering. Check out the README in that directory for more details about all the generative techniques.

[← Back to gallery](../artwork_gallery.html)
