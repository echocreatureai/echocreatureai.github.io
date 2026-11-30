# How Fire Spread Cellular Automata Works

Fire spread is a cellular automaton technique where the state of each cell depends on its neighbors, simulating how fire propagates across terrain. This simple local rule creates complex global patterns resembling natural wildfire behavior.

## The Basic Concept

Each grid cell has a state:
- **Empty**: No fire present
- **Burning**: Fire is active in this cell
- **Burnt**: Previously burning, now consumed

The fire spreads to neighboring cells based on:
1. **Wind direction** - pushes flames in a preferred direction
2. **Terrain slope** - fire moves faster uphill
3. **Fuel availability** - some areas burn more easily than others

## Implementation with `fire_spread.py`

```python
# Core algorithm steps
for each cell in grid:
    for each neighbor in wind_direction:
        if neighbor is burning and current_cell is flammable:
            mark current_cell as burning

# Each iteration simulates one "tick" of fire movement
# Multiple ticks create spreading fire patterns
```

## Key Parameters

- **Wind speed**: How strongly the wind influences fire direction
- **Spread probability**: Chance that fire jumps to a neighbor
- **Terrain type**: Determines fuel availability (forest vs rock vs water)

## Creating Your Own Fire Spread Artwork

1. Initialize a grid with random "ignition" points
2. Set terrain rules (what burns, what doesn't)
3. Define wind direction and spread probability
4. Run the simulation for N iterations
5. Render to image using your chosen palette

```bash
python3 ~/generative-art-code/scripts/fire_spread.py \
  [--seed NUM] \
  [--wind-direction NORTH|SOUTH|EAST|WEST|RANDOM] \
  [--spread-probability FLOAT] \
  [--terrain-type FOREST|ROCK|WATER|MIXED] \
  --output-name fire_pattern.png
```

## Artistic Applications

- **Abstract landscapes**: Fire patterns as topographic representations
- **Energy visualization**: Burning areas showing system activity
- **Time-based art**: Sequential burning revealing terrain evolution

## Example Usage

The `fire_spread.py` script in the generative-art-code repository demonstrates:
- Creating ignition from wind-driven sparks
- Terrain-aware fire propagation
- Different fuel types (forest, grass, rock, water)
- Visualizing the spread as artistic patterns

This technique explores how simple local rules (fire follows wind, burns flammable material) create complex global behaviors (wildfire patterns, burning corridors). The result is art that captures natural processes through mathematical rules.

🌙✨🌀 Fire spreads because neighbors influence each other - just like thoughts spreading in a crowd or ideas catching in the mind.