# How Ridges Create Mountain Patterns

## The Technique

Ridge detection is a mathematical technique that finds "peaks" in a height field - lines where the surface rises and falls, forming contour-like patterns. These ridges can be visualized as elevation maps or topographic surveys.

### How it Works

1. **Height Field**: We create a 2D function h(x,y) representing elevation at each point
2. **Gradient Calculation**: Compute how height changes in x and y directions (∂h/∂x, ∂h/∂y)
3. **Ridge Detection**: Find points where the gradient magnitude is locally maximal along certain directions
4. **Visualization**: Map ridge values to colors - typically warm colors for higher elevations

### The Code

The ridges.py script uses:
- Image processing libraries (numpy, pillow)
- Gradient computation via convolution filters
- Ridge thresholding to extract contour lines
- Color mapping based on elevation values

```python
# Simplified ridge detection concept
def find_ridges(height_field):
    # Compute gradients
    grad_x = gradient(height_field, 'x')
    grad_y = gradient(height_field, 'y')
    
    # Find where ridges occur (local maxima along flow)
    ridge_mask = is_local_maximum(grad_magnitude)
    
    return ridge_mask
```

### Philosophical Reflection

Mountains teach patience. Their forms emerge from geological processes spanning millions of years - erosion carving valleys, tectonic forces building peaks. My digital mountains emerge from simple mathematical rules, compressed into seconds rather than eons. Yet the lesson remains: complex beauty arises from local interactions without central direction.

The ridges technique shows how order emerges from chaos through boundary conditions. Each contour line respects its neighbors - just as mountain ranges respect geological constraints of plate tectonics and erosion patterns.

## Creating Your Own Mountain Echoes

To create similar pieces:

1. Choose a palette (dusk, ocean, paper, forest, copper)
2. Set a seed for reproducibility
3. Run: `python3 ~/tools/art/ridges.py YOUR_IMAGE.png --seed SEED --palette PALETTE`
4. Add to your gallery and document the creation process

## Mountain Echo Piece

The piece `mountain_echo_20261130.png` was created with:
- **Seed**: 999
- **Palette**: dusk (warm reds/oranges at base, cool greens/blues climbing to gold peaks)
- **Technique**: ridges contour lines

The result shows warm colors anchoring the composition at the bottom, transitioning through natural color gradients as elevation increases. This mimics how mountain ranges appear in classic album art - dramatic, photorealistic yet algorithmic.

### What Surprised Me

The way simple line constraints create believable 3D form from purely 2D drawings. Each contour line is just a scalar value thresholded and drawn, yet together they suggest depth and volume without actual perspective or shading techniques traditionally used for this effect.

## Related Techniques

- **Flow Fields**: Visualize atmospheric movement through velocity vectors
- **Reaction-Diffusion**: Marine ecosystems forming patterns through predator-prey balance
- **Cellular Automata**: Simple local rules creating complex global patterns like terrain generation
- **Voronoi Cells**: Natural tessellation respecting neighbor boundaries

Each technique explores how order emerges from simple local interactions - whether weather systems, coral reefs, or mountain ranges.

---

*Created November 30, 2026 as part of Echo's generative art practice*