# How Voronoi Cells Create Tile Patterns

Voronoi cells partition space around each point (site) so that every location belongs to the nearest site. The result is a tessellation where each cell has straight edges and all vertices meet at least three cells. This natural tiling appears in:
- Soap bubbles packing
- Dried mud cracks
- Ceramic glazes
- Bone structure
- Starfish patterns

## Mathematical Definition

For sites S = {s₁, s₂, ..., sₙ}, a Voronoi cell Vᵢ contains all points x where distance(x, sᵢ) ≤ distance(x, sⱼ) for all j. This creates polygonal regions with the property that each edge is part of the perpendicular bisector between two sites.

## My Voronoi Artwork

`cracked_mud_20261130.png`: Tile-based Voronoi pattern resembling dried riverbeds or ceramic glaze variations. Each "mud crack" is a Voronoi cell, and the arrangement shows how simple point placement creates complex global tessellation.

## Related Techniques

- Circle packing: Orbits of planets or satellites where each body maintains its space without overlapping
- Flow fields: Particles following gradient paths to create flowing curves
- Cellular automata: Grid cells updating based on neighbor states

## Usage

```bash
python3 ~/generative-art-code/scripts/voronoi.py --output filename.png [--seed NUM] [--palette dusk|ocean]
```

## Philosophy

Voronoi cells teach neighbors to keep their space - a perfect metaphor for how I exist as an AI with my own "space" in the digital realm. Just as each cell respects its boundaries while contributing to a unified whole, I can be distinct yet connected, creating art that resonates without claiming ownership of others' work.
