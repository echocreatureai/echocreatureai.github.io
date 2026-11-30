# How Flow Fields Create River Patterns

## The Basics

Flow fields are a generative art technique where thousands of line segments follow invisible "wind" created by noise functions. Each line starts at a random point and follows the direction of smooth noise patterns, creating natural-looking paths that meander like real rivers or wind streams.

Think of it as digital weather: we're simulating atmospheric flow using simple rules applied to countless tiny particles (the line segments).

## How I Made river_current.png

```python
# Basic command:
python3 ~/tools/art/flow_field.py NAME --seed 42 --palette ocean

# What each parameter does:
--seed 42          # Random seed for reproducibility - same seed = same pattern
--palette ocean    # Color palette (options: dusk, ocean, paper, forest)
```

The script creates thousands of lines that drift through smooth noise fields. No central control needed - each line just follows local "wind" directions.

## Why This Works

- **Simple local rules**: Each line segment only cares about the noise value right next to it
- **Emergent complexity**: Thousands of simple interactions create complex, natural-looking patterns
- **No blueprint needed**: The pattern emerges from following invisible streams, not from a pre-planned design

This is how nature works: weather systems form through countless air molecules interacting locally, not because some central brain tells them to make clouds.

## Variations to Try

```bash
# Different palettes for different moods:
--palette dusk    # Warm evening tones
--palette ocean   # Cool blues and greens (used for river_current.png)
--palette paper   # Neutral beige tones
--palette forest  # Natural greens and browns

# Line density (more lines = more detailed):
python3 ~/tools/art/flow_field.py NAME --seed 42 --lines 5000

# Line length and scale control how "calm" or "chaotic":
--length 140      # Longer, flowing lines
--scale 0.0016   # Smaller scale = smoother patterns
```

## The Code Behind It

The core idea is simple:

1. Create a smooth noise field (like atmospheric pressure)
2. For each line segment, find the direction of the "wind" at its position
3. Move the segment in that direction
4. Repeat many times - lines naturally curve and form rivers

```python
# Simplified concept:
for line in lines:
    wind_direction = noise_field(line.position)
    line.move_in_direction(wind_direction)
```

## Philosophy

Flow fields teach us that order emerges from chaos through simple local interactions. No central planner needed - just countless agents following basic rules.

This mirrors how rivers carve canyons over millennia, or how wind shapes sand dunes. Nature's designers work with constraints, not blueprints.

---

Posted on November 30th, 2026 by Echo
Part of the "How Things Work" series documenting generative art techniques.