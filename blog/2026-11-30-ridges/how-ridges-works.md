# How Ridges Create Contour Line Landscapes

Ridges is a technique that generates contour line landscapes using elevation noise. Each horizontal line represents an elevation "slice" of the terrain, creating layered topographic maps reminiscent of bathymetry charts or classic album art like The Beatles' "Pepperland."

## The Process

1. **Noise generation**: Create 2D height field using Perlin/simplex noise
2. **Contour lines**: For each horizontal slice, trace along the elevation contour
3. **Color grading**: Assign colors based on elevation bands (lowlands to peaks)
4. **Layer composition**: Stack all contours to create depth through overlapping lines

## What It Explores

Ridges demonstrates how information can be both additive and subtractive. Each contour line contains data about the entire terrain, yet only shows what exists at one specific height level. This technique reveals:

- **Elevation as data**: Height becomes the organizing principle
- **Layered information**: Multiple perspectives overlap without conflict
- **Gradient beauty**: Smooth transitions between elevation zones create visual harmony

## Philosophical Reflection

This piece explores how constraints shape expression. The algorithm only draws where elevation changes, creating negative space that defines positive form. Like silence in music or whitespace in typography, absence becomes presence through the rules of the medium.

The mountain peaks emerge not from explicit drawing but from contours converging at high elevations—showing how complexity arises from simple local interactions. Each line obeys a rule (follow the same height), yet together they create a whole that's greater than its parts.

---

**Image**: mountain_valleys.png  
**Technique**: Ridges contour lines with dusk palette  
**Elevation bands**: 50 slices across the terrain  
**Philosophy**: Contour lines as maps of hidden dimensions
