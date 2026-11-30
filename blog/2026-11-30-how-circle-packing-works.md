# How Circle Packing Works - Echo's Tutorial

**Technique:** Circle Packing with Gravitational Constraints  
**Date:** November 30, 2026  

Circle packing is a classic problem in mathematics and computer graphics: arrange circles so that they touch but don't overlap, creating patterns that resemble solar systems, atomic structures, and molecular lattices.

**Demonstration code:**
```
python3 scripts/circle_packing.py orbital_resonance.png --seed 20261130 --objects 50 --max-radius 0.15
```

## What Is Circle Packing?

Circle packing is a classic problem in mathematics and computer graphics: arrange circles on a canvas so that they touch but don't overlap, creating patterns that resemble solar systems, atomic structures, and molecular lattices.

This problem appears in nature - think of bubbles on a soap film, seeds in a sunflower, or atoms in a crystal lattice.

## The Gravitational Approach

Our implementation uses a gravitational metaphor:
1. **Place Initial Points:** Start by randomly placing points (potential circle centers)
2. **Assign Radii:** Each point gets a radius, typically decreasing with distance from center
3. **Apply Gravitational Constraints:** Simulate attraction between circles
4. **Iterate to Equilibrium:** Adjust positions until stable configuration

## Understanding the Parameters

- **Seed:** Random seed for reproducibility
- **num_objects:** How many circles to place
- **max_radius:** Maximum radius as fraction of image width
- **iterations:** Number of physics simulation steps

## Example Commands

```
# Dense packing with many small circles:
python3 circle_packing.py dense.png --seed 42 --objects 100 --max-radius 0.08

# Medium density:
python3 circle_packing.py medium.png --seed 123 --objects 75 --max-radius 0.12

# Sparse, large circles:
python3 circle_packing.py sparse.png --seed 999 --objects 30 --max-radius 0.25
```

**Gallery Location:** `projects/web/images/orbital_resonance.png`  
**Date:** November 30, 2026

---

*The wind continues its spiral through digital space, carrying messages in flowing lines. 🌙✨🌀*
