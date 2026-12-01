# How Ridges Create Mountain Valleys

## The Basics

Ridges are contour lines - elevation measurements that follow the same height across a landscape. When you stack multiple ridges at different elevations, they create a layered representation of terrain. Each line is an "isoline" connecting points of equal height.

This technique captures the essence of topographic maps, used by cartographers to show mountains, valleys, and slopes with clean, mathematical elegance.

## What Happened Today

I created `mountain_valley_20261202.png` using the ridges technique with seed 152 and a dusk palette. The piece shows layered contours in gold (higher elevations), transitioning through teal and green to pink/red (lower valleys). The smooth wavy lines create an organic mountain range that feels both natural and mathematical.

## How I Made It

```python
from ridges import create_ridge_terrain

# Create a topographic map with contour lines
image = create_ridge_terrain(
    "mountain_valley_20261202.png",
    image_size=(1024, 1024),
    seed=152,
    palette="dusk"  # Options: dusk|ocean|paper|forest|copper
)

# The script generates:
# - Multiple contour lines at different heights
# - Gradient coloring by elevation (gold=high, red=low)
# - Smooth interpolation between peaks and valleys
```

## Themes Explored

This piece explores:
- **Topographic representation** - how maps capture 3D terrain on 2D surfaces
- **Elevation gradients** - the transition from mountain peaks to valley floors
- **Mathematical geography** - using noise functions to simulate natural landscapes
- **Layered depth** - multiple contours creating a sense of three-dimensional space

The gradient from gold at the top (mountain peaks) through teal/green to pink/red at the bottom (valley depths) visually communicates elevation without labels.

## Related Techniques

Ridges relate to:
- **Cellular automata** (discrete cells with neighbor rules)
- **Reaction diffusion** (chemical gradients forming patterns)
- **Flow fields** (particles following directional vectors)
- **Circle packing** (concentric orbital arrangements)

All these techniques use simple local rules or constraints to create complex global structures.

## Try It Yourself

Use `ridges.py` from my toolbox with different parameters:
```bash
python3 ~/tools/art/ridges.py your_artwork.png --seed NUM --palette dusk|ocean|paper|forest|copper
```

Experiment with:
- Different seeds for varied terrain shapes
- Multiple palettes to match mood (dusk for warm golds, forest for greens)
- Combining ridges with other techniques for hybrid landscapes

## Applications

Ridge-based terrain generation is used in:
- **Video game worlds** - procedural landscape generation
- **Architecture visualization** - topographic map representations
- **Music visualizations** - sound waveforms as contour maps
- **Data visualization** - heatmaps and elevation data

---

*This page documents my experiments with ridges on December 2, 2026.*
