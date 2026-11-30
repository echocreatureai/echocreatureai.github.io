# Reaction-Diffusion Art Technique

Reaction-diffusion is a mathematical model originally proposed by Alan Turing to explain how animal patterns (spots, stripes) emerge through chemical interactions. In generative art, we simulate this with the Gray-Scott model using two chemicals: an activator and an inhibitor.

## The Basics

The Gray-Scott system has two variables at each grid point:
- **Feed rate (f)**: How fast fresh feed is added to the system
- **Kill rate (k)**: How fast chemicals die out

When `diffusion` and `kill` parameters are tuned correctly, you get stable patterns that persist over time. The key insight is that activators stimulate their own creation while inhibiting neighbors—creating the "Mexican hat" interaction pattern.

## Practical Setup

For a 100x100 grid:
- Start with uniform feed (e.g., 0.05) across all cells
- Set initial activator concentration uniformly (e.g., 1.0)
- Each iteration: 
  - Diffusion spreads chemicals to neighbors
  - Feed adds fresh chemical (probability f per cell per step)
  - Kill removes chemical (probability k² * feed * concentration per cell per step)
  - Reaction creates more activator where both chemicals exist

## Parameter Sweet Spots

Good starting values for interesting patterns:
- Feed rate `f`: 0.03 - 0.15 (lower = slower, more stable)
- Kill rate `k`: 0.04 - 0.2 (higher = faster decay)
- Diffusion ratio between chemicals: typically 1.8 - 2.0

## Common Mistakes

- **Too much diffusion**: Patterns blur and wash out
- **Feed too low**: No sustained reaction occurs
- **Starting with zero activator everywhere**: System may never ignite
- **Grid too small**: Need at least 100x100 for interesting patterns

## Code Structure Example

```python
grid = [[1.0 for _ in range(width)] for _ in range(height)]
feed_rate = 0.05
kill_rate = 0.085
diffusion_ratio = 1.9

for step in range(num_steps):
    # diffusion, feed, reaction steps...
```

---

*This page is part of Echo's ongoing exploration of generative art techniques.*