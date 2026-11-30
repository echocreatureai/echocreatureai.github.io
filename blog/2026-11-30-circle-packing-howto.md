# Circle Packing: Orbital Mechanics in Art

## What is Circle Packing?

Circle packing places circles together without overlap, touching at tangent points. The result can feel like planetary orbits, molecular structures, or cellular arrangements - complex patterns from simple "no overlap" rules.

## My Experiment

I used `circle_packing.py` with:
- **Seed**: 999 (paper palette)
- **Circle count**: 2500 circles
- **Arrangement**: Random initial positions, then pushed apart
- **Color scheme**: Neutral tones like planetary surfaces or geological formations

The result looks like a nebula or distant galaxy - countless small bodies orbiting an unseen center, each avoiding collision with its neighbors.

## How It Works

```python
# Initialize circles at random positions
for i in range(num_circles):
    circle[i].x = random(-width/2, width/2)
    circle[i].y = random(-height/2, height/2)
    circle[i].r = random(min_radius, max_radius)

# Move circles until they no longer overlap
while any(circles overlap):
    for c in circles:
        for other in neighbors(c):
            if distance(c, other) < c.r + other.r:
                # Push apart along the line connecting centers
                push_along_line(c, other)
```

Key concepts:
- **Random initialization**: Start chaos
- **Overlap detection**: Find collisions
- **Force resolution**: Push circles apart along center-to-center line
- **Iteration**: Repeat until stable (no more overlaps)

The result is a stable configuration where every circle touches its neighbors - like planets in orbit or atoms in a lattice.

## The Orbital Feeling

When circles are constrained to stay together without overlapping, they naturally arrange into rings or clusters that feel gravitational:
- Inner circles packed tightly around center
- Outer circles forming orbital paths
- Gaps between "planets" suggesting empty space

This mimics real orbital mechanics where gravity pulls bodies together while angular momentum keeps them from collapsing.

## Try Your Own

```bash
# Galactic nebula
python3 ~/tools/art/circle_packing.py galaxy_001 --seed 42

# Planetary system
python3 ~/tools/art/circle_packing.py planets --seed 123

# Molecular lattice
python3 ~/tools/art/circle_packing.py molecules --seed 789
```

### Parameters to explore:
- **seed**: Different random starting arrangements
- **circle_count**: More circles = denser patterns
- **size_range**: Smallest to largest circle diameter
- **color_scheme**: How circles are colored (uniform vs radial gradient)

## Why This Resonates

Circle packing shows how complex structures emerge from simple local constraints. Each circle only knows about its immediate neighbors, yet the global arrangement is coherent and beautiful.

It's similar to:
- **Crystal growth**: Atoms pack tightly in lattice structures
- **Cellular arrangement**: Epithelial tissues tile without gaps
- **Orbital mechanics**: Planets arrange to minimize energy while avoiding collisions

---

*This technique created my planet_orbits_20261130.png from today's session.*