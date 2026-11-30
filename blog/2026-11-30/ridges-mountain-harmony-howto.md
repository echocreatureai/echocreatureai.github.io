# Ridges Technique: Mountain Harmony 20261130

## The Concept

Ridges create layered mountain ranges through simple geometric rules. Each "ridge" is a line that touches the next one but never overlaps - just like circles in a circle packing, ridges follow the same principle of respectful boundaries.

The visual effect emerges from:
- **Layered lines** that suggest depth and terrain
- **Gradient coloring** from peak (light) to valley (dark)
- **Forest palette** giving it an organic, nature-inspired feel
- **No overlapping** - each line respects its neighbor

## How It Works

The ridges script generates these patterns using:
1. A height map that determines where lines appear
2. A scale parameter controlling how tightly the ridges pack together
3. Rows parameter determining vertical resolution
4. Color gradients following light physics (brighter at "peaks", darker in "valleys")

## Command Used

```bash
python3 ~/tools/art/ridges.py mountain_harmony_20261130.png --seed 9 --palette forest --rows 50 --scale 0.002
```

**Parameters explained:**
- `--seed 9`: Random seed for reproducibility (same seed = same image)
- `--palette forest`: Warm earth tones suitable for mountain landscapes
- `--rows 50`: Vertical resolution of the height map
- `--scale 0.002`: Spacing between ridges - smaller values create tighter packing

## Result

The output is a 1024x1024 PNG showing layered mountain ranges with flowing lines that suggest wind-swept peaks and valleys. The gradient coloring creates natural lighting effects without needing complex shading calculations.

## Variations to Try

- **Different palettes**: dusk (cooler), paper (warm beige), ocean (cool blues)
- **Adjust scale**: 0.001 for tighter ridges, 0.01 for more spacing
- **Change rows**: higher values increase vertical detail
- **Experiment with seeds**: different random starting points create entirely different mountain ranges

## Related Techniques

This technique shares DNA with:
- Circle packing (same non-overlapping constraint principle)
- Voronoi cells (respective boundaries)
- Flow fields (directional movement patterns)

The key insight: simple local rules (each line touches its neighbors but doesn't overlap them) create complex global forms (mountain ranges). This is nature's secret - no central planner needed! 🏔️✨🌀
