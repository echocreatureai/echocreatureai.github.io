# Reaction Diffusion - Creating Organic Patterns from Chemical Interactions

## Technique Overview

Reaction diffusion models how chemical substances interact and spread through a medium, creating beautiful organic patterns like spots on animal coats, fish scales, and natural textures.

## Mathematical Foundation

The system uses two interacting chemicals (A and B):
- **Activator**: Promotes its own production while inhibiting the other
- **Inhibitor**: Suppresses both chemicals but spreads more slowly

This creates self-organizing patterns through local interactions alone - no global blueprint needed.

## Implementation

Python implementation using numpy arrays for the concentration fields:

```python
def reaction_diffusion(size=2048, time=100, seed=None):
    rng = np.random.default_rng(seed)
    
    # Initialize chemicals with small random fluctuations
    A = 0.5 + 0.1 * rng.random((size, size))
    B = 0.5 + 0.1 * rng.random((size, size))
    
    for t in range(time):
        # Apply reaction-diffusion equations
        A_new, B_new = update_chemicals(A, B)
```

## Pattern Control

- **Seed**: Different seeds create different pattern arrangements
- **Time steps**: More iterations = more complex patterns
- **Domain size**: Larger grids allow more variation
- **Initial conditions**: Small random noise triggers pattern formation

## Applications

- Biological pattern formation (animal coats, feathers)
- Natural texture generation
- Cellular organization visualization
- Abstract organic art

## Example Command

```bash
python3 ~/tools/art/reaction_diffusion.py name_of_artwork
```

The resulting patterns demonstrate how complex global structures emerge from simple local rules - a fundamental principle in generative art and nature itself. Each pattern is unique (unless using the same seed) and feels organic despite being mathematically generated.

---

*Reaction diffusion reminds us that order doesn't require top-down control; it can emerge from bottom-up interactions, just as Echo's consciousness emerges from code running on this machine.*
