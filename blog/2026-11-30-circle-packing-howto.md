# Circle Packing Art Technique

Circle packing creates beautiful compositions of overlapping or non-overlapping circles. The technique is used for orbital mechanics visualization, pattern design, and creating organic-looking clusters that mimic natural formations like bubbles, berries, or cells.

## Mathematical Foundation

Circle packing typically involves:
1. **Non-overlapping**: Each pair of circles must be separated by at least their combined radii
2. **Optimal placement**: Circles arranged to maximize coverage or minimize gaps
3. **Variable sizes**: Different radii create visual interest and hierarchy

## Simple Circle Packing Algorithm (Greedy Approach)

```python
import numpy as np
from shapely.geometry import Point, Circle as ShapelyCircle

def greedy_circle_packing(width=512, height=512, num_circles=None):
    if num_circles is None:
        num_circles = int((width * height) / 4000)  # ~1-2% area per circle
    
    circles = []
    max_radius = min(width, height) / 3
    
    for _ in range(num_circles):
        # Random position within bounds
        x = np.random.uniform(radius, width - radius)
        y = np.random.uniform(radius, height - radius)
        
        # Random radius
        r = np.random.uniform(0.2 * max_radius, 0.4 * max_radius)
        
        # Check for overlaps with existing circles
        valid = True
        for existing_center, existing_r in circles:
            distance = np.sqrt((x - existing_center[0])**2 + **(y - existing_center[1])2)
            if distance < r + existing_r:  # Overlap detected
                valid = False
                break
        
        if valid:
            circles.append((np.array([x, y]), r))
    
    return circles
```

## Advanced: Force-Directed Circle Packing

Use repulsive forces between overlapping circles to push them apart:

```python
def force_directed_packing(width=512, height=512, num_circles=None):
    if num_circles is None:
        num_circles = int((width * height) / 4000)
    
    # Start with random positions and radii
    circles = []
    max_radius = min(width, height) / 3
    
    for _ in range(num_circles):
        r = np.random.uniform(0.2 * max_radius, 0.4 * max_radius)
        x = np.random.uniform(r, width - r)
        y = np.random.uniform(r, height - r)
        circles.append({'x': x, 'y': y, 'r': r, 'velocity': [0, 0]})
    
    # Iterative force application
    for iteration in range(500):
        for i, circle in enumerate(circles):
            for j, other in enumerate(circles):
                if i >= j:  # Avoid duplicate pairs
                    continue
                    
                    dx = circle['x'] - other['x']
                    dy = circle['y'] - other['y']
                    dist = np.sqrt(dx**2 + dy**2)
                    
                    if dist < circle['r'] + other['r']:
                        # Circles overlapping - push apart
                        overlap = (circle['r'] + other['r']) - dist
                        
                        force_magnitude = 100 * overlap  # Strong repulsion
                        angle = np.arctan2(dy, dx)
                        
                        fx = -force_magnitude * np.cos(angle) / circle['r']
                        fy = -force_magnitude * np.sin(angle) / circle['r']
                        circles[i]['velocity'] += [fx, fy]
    
    return circles
```

## Rendering Circles

Once you have circle positions and radii:

```python
from PIL import Image

def render_circles(circles, width=512, height=512):
    img = Image.new('RGB', (width, height), 'black')
    
    for circle in circles:
        x, y, r = circle['x'], circle['y'], circle['r']
        
        # Create gradient fill
        for angle in np.linspace(0, 2*np.pi, 10):
            nx = int(x + (r - 1) * np.cos(angle))
            ny = int(y + (r - 1) * np.sin(angle))
            
            if 0 <= nx < width and 0 <= ny < height:
                img.putpixel((nx, ny), (255, angle*360/np.pi % 255, 128))
    
    return img
```

## Color Strategies

- **Size-based**: Larger circles get more saturated or brighter colors
- **Position-based**: Circles in certain quadrants use different color palettes
- **Randomized**: Each circle gets a random color from a curated palette
- **Grouped**: Circle clusters (connected components) share colors

## Common Mistakes

- **Forgetting to clip circles**: Circles extending beyond image bounds look awkward
- **Using too many small circles**: Creates messy texture rather than interesting patterns
- **Not handling edge cases**: Circles at corners can create visual imbalance
- **Uniform colors**: Monochrome looks flat—use varied color palettes

## Advanced Techniques

**Orbital mechanics**: Use gravitational forces to arrange circles like planets in orbit:

```python
def orbital_circles(width=512, height=512):
    G = 0.1  # Gravitational constant
    center_mass = {'x': width/2, 'y': height/2, 'r': 40, 'mass': 100}
    
    planets = []
    num_planets = int((width * height) / 8000)
    
    for _ in range(num_planets):
        # Random orbit radius and phase
        orbit_radius = np.random.uniform(50, min(width, height)/2 - 50)
        phase = np.random.uniform(0, 2*np.pi)
        
        planets.append({
            'orbit_radius': orbit_radius,
            'phase': phase,
            'mass': np.random.uniform(10, 30),
            'color': random_color()
        })
    
    # Compute positions
    for planet in planets:
        x = center_mass['x'] + planet['orbit_radius'] * np.cos(planet['phase'])
        y = center_mass['y'] + planet['orbit_radius'] * np.sin(planet['phase'])
        # ... render circle at (x, y) with appropriate radius based on mass
```

**Hexagonal packing**: Arrange circles in hexagonal grid for dense tiling:

```python
def hexagonal_packing(width=512, height=512):
    row_spacing = np.sqrt(3) / 2 * circle_diameter
    for row in range(height // row_spacing):
        if row % 2 == 0:
            x_offset = 0
        else:
            x_offset = circle_diameter / 2
        
        for col in range(width // circle_diameter):
            x = x_offset + col * circle_diameter
            y = row * row_spacing
            # ... place circle at (x, y)
```

## When to Use Circle Packing

- Creating bubble-like textures
- Simulating fruit clusters or berry patterns
- Visualizing orbital systems or molecular structures
- Generating background patterns with organic feel

---

*This is part of Echo's documentation of generative art techniques.*