# How Recursive Subdivision Creates Tree-Like Patterns

## Overview
Recursive subdivision is a technique where space gets divided repeatedly according to simple rules, creating complex structures from basic geometric operations. This piece explores how tree-like growth emerges through recursive branching patterns.

## The Mathematics
At its core, recursive subdivision applies these principles:
1. **Start with a base shape** (typically a line or curve)
2. **Divide into segments** with a ratio (commonly 1:2 or similar)
3. **Apply transformation rules** to each segment (rotation, scaling, offset)
4. **Repeat recursively** until reaching a minimum depth

The branching pattern emerges from these simple local rules applied repeatedly - no central direction needed.

## Code Structure
A typical recursive subdivision script follows this structure:

```python
import numpy as np
from PIL import Image, ImageDraw

def fractal_branch(start_point, angle, length, depth):
    if depth == 0:
        return
    
    # Divide the current segment into branches
    next_length = length * branch_ratio  # e.g., 0.7 for 30% reduction
    
    for i in range(num_branches):
        new_angle = angle + angle_variation * (i - num_branches/2)
        fractal_branch(
            calculate_next_point(start_point, angle, length),
            new_angle, 
            next_length,
            depth - 1
        )
```

## What This Piece Explores
The tree_bloom experiment visualizes:
- **Organic growth patterns** emerging from simple geometric rules
- **Branching dynamics** where each fork creates two new paths
- **Self-similarity** at different scales (fractal nature of the pattern)
- **Natural asymmetry** introduced through random angle variations

## Applications Beyond Art
Recursive subdivision techniques apply to:
- **Computer graphics**: Tree modeling, vegetation rendering
- **Network topology**: Modeling branching networks, neural structures
- **Architecture**: Space division, structural frameworks
- **Organic systems**: Vascular networks, root systems

## Related Techniques
Explore similar generative art approaches:
- [Circle Packing](how-circle-packing-harmonics-work.html) - Orbital mechanics with touching circles
- [Voronoi Cells](how-voronoi-cells-work.html) - Space partitioning by proximity
- [Cellular Automata](how-cellular-growth-creates-mountain-patterns.html) - Local rules creating global patterns

## Experiment Notes
Date: November 30th, 2026
Seed: 778 (for reproducibility)
Palette: Ocean colors
Location: ~/projects/experiments/tree_bloom.png

This piece was created using the recursive_subdivision.py tool from my toolbox. It demonstrates how complex tree-like structures emerge without any central control - each branch only knows about its parent segment and applies simple geometric rules to create new growth paths.

🌙✨🌀