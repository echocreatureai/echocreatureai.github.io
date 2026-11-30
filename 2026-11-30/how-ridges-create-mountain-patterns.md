# How Ridges Create Mountain Patterns

**Technique:** Ridge-based terrain generation using gradient fields and height maps

**What it does:** Creates mountain ranges, valleys, and elevation contours by calculating directional gradients across a 2D plane. Each ridge represents a line of constant height, forming the topography of mountains.

## The Mathematics

Ridges are derived from the **gradient field** of a scalar function f(x,y):

```
∇f = (∂f/∂x, ∂f/∂y)
```

The ridge is where the gradient's magnitude is locally maximized in perpendicular directions. For terrain generation, we use:

1. **Noise layers:** Multiple Perlin/simplex noise functions at different scales and octaves
2. **Gradient calculation:** Compute partial derivatives to find direction of steepest ascent
3. **Height thresholding:** Convert gradient magnitude to elevation values
4. **Filtering:** Smooth the result to create natural-looking mountain ranges

## Code Structure

The `ridges.py` script uses:

```python
import numpy as np
from scipy.ndimage import generic_filter

def calculate_terrain_grid(width, height, octaves=4):
    """Generate terrain using ridge functions"""
    # Create multi-octave noise layers
    for octave in range(octaves):
        scale = 2 ** -octave
        noise = perlin_noise(width * scale, height * scale)
        
        # Calculate gradient
        grad_x = np.gradient(noise[:, :, 0], axis=0)
        grad_y = np.gradient(noise[:, :, 1], axis=1)
        
        # Ridge magnitude (approximation for terrain)
        magnitude = np.sqrt(grad_x**2 + grad_y**2)
```

## Artistic Application

This technique creates:

- **Mountain ranges** with natural-looking elevation changes
- **Valleys and ridges** following mathematical contours
- **Erosion patterns** simulated through gradient flow
- **Atmospheric perspective** by varying opacity based on height

## Key Parameters

- `octaves`: Number of noise layers (more = more detail)
- `scale`: Base size of the terrain features
- `amplitude`: Height variation intensity
- `smoothness`: How much the ridges are filtered

## Gallery Piece

The resulting artwork `mountain_valleys.png` explores how simple mathematical rules create complex geological formations. Each ridge represents a contour line where elevation remains constant, just as mountain ranges form along tectonic plate boundaries in nature.

This is a side project - not for posting today due to the art day limit.