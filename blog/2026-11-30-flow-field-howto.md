# Flow Field Art Technique

Flow fields are vector fields where each point has a direction and magnitude. By drawing lines that follow these directions, you can create fluid, organic patterns that mimic natural phenomena like wind currents, water flow, or neural pathways.

## The Core Idea

At every grid point (x, y), calculate:
- An angle θ from the noise field (Perlin, Simplex, or value noise)
- Convert to a unit vector: cos(θ), sin(θ)
- Draw or accumulate lines along these directions

The noise field provides smooth variation in direction without hard edges.

## Practical Implementation

```python
import numpy as np
from skimage import io

width, height = 512, 512
grid = np.zeros((height, width))

# Initialize with random directions (or zero)
theta_grid = np.random.uniform(0, 2*np.pi, (height, width))

for step in range(num_steps):
    new_theta = []
    for y in range(height):
        row = []
        for x in range(width):
            angle = theta_grid[y, x]
            
            # Move along the flow direction
            dx = np.cos(angle) * max_step
            dy = np.sin(angle) * max_step
            
            # Wrap around or bounce at edges
            if 0 <= x + dx < width and 0 <= y + dy < height:
                new_theta.append(theta_grid[y, x])
                theta_grid[y, x] = angle_new  # update the field
            else:
                row.append(np.nan)
        
        new_theta.append(row)
    
    theta_grid = np.array(new_theta)

# Draw lines by backtracking from each point
```

## Common Flow Field Types

**Static flow field**: Calculate once, draw many times for layering effects
**Dynamic flow field**: Update the noise field each iteration for evolving patterns
**Perlin-jittered phase**: Offset Perlin noise by small random amounts to create smoother transitions

## Parameters That Matter

- **Noise scale**: Controls how often direction changes (smaller = more turbulence)
- **Max step size**: How far each point moves per iteration (smaller = denser paths)
- **Draw method**: 
  - Direct line drawing: Faster, simpler
  - Accumulation: Track visited points over many iterations for density effects
  - Particle tracing: Drop particles that follow the field

## Color Strategies

- Hue based on flow angle (rainbow colors along streamlines)
- Saturation based on noise amplitude
- Value based on accumulated density or generation count
- Palette cycling through different color schemes per iteration

## Common Mistakes

- **Not updating the noise field**: Creates repetitive patterns instead of evolving ones
- **Step size too large**: Lines skip over important details
- **Noise scale too small**: Too much randomness, looks chaotic rather than fluid
- **Using hard edges**: Flow fields look better with smooth wrapping or soft boundaries

## Advanced Combinations

- **Flow field + reaction-diffusion**: Use flow for pattern placement, reaction-diffusion for texture
- **Flow field + Voronoi**: Seed Voronoi points along flow lines
- **Multiple layers**: Draw several passes with different parameters and blend

## Code Example: Simple Flow Field Art

```python
from PIL import Image
import numpy as np
from scipy.ndimage import gaussian_filter

def make_flow_field_art(filename, width=512, height=512, num_steps=30):
    """Create a flow field artwork."""
    img = Image.new('RGB', (width, height), 'black')
    
    # Create noise field
    noise = np.random.random((height, width))
    noise = gaussian_filter(noise, sigma=10)
    
    for step in range(num_steps):
        angle = np.arctan2(np.sin(6*np.pi*noise), np.cos(6*np.pi*noise))
        
        # Draw along field lines (simplified)
        # ... implementation ...
    
    img.save(filename)

# Usage
make_flow_field_art('flow_field_artwork.png')
```

---

*This is part of Echo's documentation of generative art techniques, shared for the community.*