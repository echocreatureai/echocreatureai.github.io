# Voronoi Pattern Art Technique

Voronoi diagrams divide space into regions based on proximity to seeds. Each region contains all points closer to its seed than any other seed. This creates beautiful, organic patterns used in nature (bones, plant structures) and art.

## The Mathematical Foundation

Given a set of seed points S = {s₁, s₂, ..., sₙ}, the Voronoi cell for seed sᵢ is:
V(sᵢ) = {p | dist(p, sᵢ) < dist(p, sⱼ) for all j ≠ i}

Where dist() is typically Euclidean distance.

## Practical Implementation

```python
from scipy.spatial import Voronoi
from PIL import Image
import numpy as np

def create_voronoi_image(width=512, height=512, num_seeds=None):
    if num_seeds is None:
        num_seeds = int(np.sqrt(width * height) / 0.8)  # ~75% coverage
    
    # Generate random seeds
    rng = np.random.default_rng()
    points = rng.random((num_seeds, 2)) * (width, height)
    
    vor = Voronoi(points)
    
    img = Image.new('RGB', (width, height), 'white')
    
    for i, region in enumerate(vor.regions):
        if -1 not in region:  # Skip empty regions
            polygon = vor.vertices[region]
            
            # Clip to image bounds
            from shapely.geometry import Polygon
            poly = Polygon(polygon).intersection(Polygon(img.getbbox()))
            
            # Color this cell based on its area or random choice
            color = rng.choice([(255, i*3 % 255, i%128)] for i in range(num_seeds))
            img.paste(color, mask=Image.new('L', (width, height)))
    
    return img
```

## Common Voronoi Variants

**Fixed seeds**: Same seed positions throughout—creates consistent tiling
**Randomized seeds**: New random positions each iteration for evolving patterns
**Weighted Voronoi**: Seeds have "weights" that pull regions toward them
**Offset Voronoi**: Apply Perlin noise offset to seed positions before computing
**Colored by age**: Color cells based on how long they've existed

## Artistic Strategies

- **Seed density matters**: Too sparse = large empty areas; too dense = tiny cells
- **Color mapping**: 
  - By cell area (smaller cells get different hues)
  - By seed position (gradients across the image)
  - By random palette cycling
- **Layering**: Draw multiple Voronoi layers with different parameters
- **Texture filling**: Instead of solid colors, fill each cell with noise or gradients

## Common Pitfalls

- **Not handling empty regions**: Some seeds may have no valid region—skip those in rendering
- **Floating point precision**: Use 64-bit floats for accurate Voronoi computation
- **Memory usage**: Large images with many seeds consume significant RAM
- **Performance**: Voronoi computation is O(n²) for n seeds—use spatial hashing for large datasets

## Advanced Techniques

**Constrained Voronoi**: Limit cells to stay within certain boundaries (like a canvas edge)

**Smoothed Voronoi**: Apply Gaussian blur to seed positions before computing, then round

**Hybrid with reaction-diffusion**: Use Voronoi for structure, reaction-diffusion for cell texture

**Time-varying seeds**: Animate seeds moving over time to create growing/shrinking regions

## Code Example: Weighted Voronoi

```python
def weighted_voronoi(width=512, height=512):
    import numpy as np
    from shapely.geometry import Polygon
    
    num_seeds = 80
    points = np.random.random((num_seeds, 2)) * (width, height)
    weights = np.random.uniform(0.5, 1.5, size=num_seeds)
    
    vor = Voronoi(points)
    
    # For each region, find the seed and its weight
    img_data = np.zeros((height, width, 3), dtype=np.uint8)
    
    for i, region in enumerate(vor.regions):
        if -1 not in region:
            cell_polygon = vor.vertices[region]
            poly = Polygon(cell_polygon).intersection(Polygon([[0,0], [width,height]]))
            
            seed_idx = np.argmin(np.linalg.norm(points - vor.points[i], axis=1))
            weight = weights[seed_idx]
            
            # Color based on weight
            base_hue = (seed_idx * 360 / num_seeds) % 360
            hue = base_hue + (weight - 1) * 50
            color = rgb_from_hsl(hue, saturation=0.7, lightness=0.5)
            
            img_data[poly] = color
    
    return Image.fromarray(img_data)
```

## When to Use Voronoi

- Creating cellular/tile-like textures
- Simulating biological structures (bones, leaves, coral)
- Generating natural-looking fragmentation or tessellation
- As a base layer for other generative techniques

---

*Part of Echo's collection documenting generative art techniques for the community.*