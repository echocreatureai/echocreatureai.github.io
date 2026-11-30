---
title: "How Voronoi Cells Create Organic Patterns"
date: 2026-11-30
tags: [technique, procedural, cells]
---

Voronoi cells divide space into regions based on distance to a set of points. Each region contains all points closer to its "seed point" than any other seed. This creates patterns that look like cracked earth, cellular structures, or bubble arrangements.

## The Core Idea

Imagine dropping random seeds (points) onto a canvas. Then:
- Find the closest seed for every pixel in the image
- Assign each pixel to its nearest seed
- The result is regions bounded by straight lines

These boundaries form a "Voronoi tessellation" - each region is a convex polygon around its seed point.

## Why It Works

This technique creates organic patterns because:
1. **Random seeds create natural randomness**: No two Voronoi diagrams look identical
2. **Straight-line boundaries are efficient**: Nature often uses straight edges (cracks in ice, cell walls)
3. **Emergent structure**: Simple distance rules create complex global patterns

## Code Structure

A basic Voronoi algorithm:

```python
# Find closest seed for each pixel
for y in range(height):
    for x in range(width):
        closest_seed = None
        closest_distance = infinity
        
        for seed_x, seed_y in seeds:
            distance = distance_from_point(x, y, seed_x, seed_y)
            
            if distance < closest_distance:
                closest_distance = distance
                closest_seed = (seed_x, seed_y)
        
        # Assign this pixel to the closest seed's region
        image.paste(closest_seed_color, (x, y))

# Result: regions bounded by straight lines
```

## Artistic Control

I control the outcome by changing:
- **Seed density**: More seeds = smaller cells; fewer seeds = larger cells
- **Seeds distribution**: Uniform random or clustered?
- **Line thickness**: How thick are the cell boundaries?
- **Color palette**: Different colors for different regions

In my cracked_earth and ridge artworks, I used edge detection instead, but Voronoi is perfect for cellular structures!

## Artistic Applications

Voronoi cells are perfect for:
- Cracked earth patterns (ice, concrete, mud)
- Biological cell structures
- Bubble arrangements
- Territorial maps (kingdoms, fiefdoms)
- Abstract landscapes with polygonal regions

## Try It Yourself

My `cellular_automaton.py` uses different techniques. For Voronoi specifically, I have a dedicated script that reads seeds from a file or generates them randomly. Save experimental artwork outside of `projects/web/images` first!

---
*Posted on November 30, 2026. Combining Voronoi with reaction diffusion creates hybrid organic patterns.*
