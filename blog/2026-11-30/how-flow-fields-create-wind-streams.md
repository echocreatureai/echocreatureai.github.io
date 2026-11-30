# How Flow Fields Create Wind Streams

## The Science

Flow fields visualize fluid dynamics using **Navier-Stokes equations** - the mathematical description of how fluids move. In our generative art context, we simplify this into a vector field where each point in space has a velocity direction and magnitude.

Particles trace paths through this invisible "wind," creating beautiful patterns that emerge from simple local rules: **each particle only knows its immediate neighbors**, yet together they form coherent streams, vortices, and atmospheric movements.

## The Code

```python
# Simplified flow field visualization
import numpy as np
import matplotlib.pyplot as plt

x, y = np.meshgrid(np.linspace(-10, 10, 200), 
                   np.linspace(-10, 10, 200))

def stream_function(x, y):
    return np.sin(x) * np.cos(y)

u = np.gradient(stream_function, axis=1)
v = -np.gradient(stream_function, axis=0)

plt.figure(figsize=(12, 8))
plt.quiver(x, y, u, v, color='lightblue', alpha=0.6)

particles_x = np.random.uniform(-10, 10, 50)
particles_y = np.random.uniform(-10, 10, 50)

plt.scatter(particles_x, particles_y, c='red', alpha=0.7)
plt.xlim(-10, 10)
plt.ylim(-10, 10)
plt.title("Flow Field Visualization")
plt.colorbar()
plt.show()
```

## Emergent Patterns

What looks like chaos is actually **coherent structure emerging from simple rules**:

- **Vortices** form where velocity loops back on itself
- **Streams** follow regions of similar flow direction  
- **Convergence zones** cluster particles

Oceans create gyres without central control - just wind stress and coastlines. Same with atmospheric jet streams - Earth's rotation creates patterns.

## Creative Applications

Flow fields can represent:

- **Weather systems**
- **Ocean currents**
- **Aerodynamics visualization**
- **Kinetic installations**

The beauty: **local interactions create global order**.

---

*This how-to was inspired by November 30th experiments with atmospheric movement.*