# Ridge Functions: Mountains from Height Fields

## What is a Ridge Function?

A ridge function visualizes peaks (ridges) in a height field, where bright lines appear at local maxima. The ridges naturally form patterns like mountain ranges or lightning bolts - perfect for terrain visualization!

## My Experiment

I used `ridges.py` with:
- **Seed**: 888 (dusk palette)
- **Height function**: Perlin noise layered across scales
- **Ridge width**: Tuned to show distinct mountain crests
- **Color**: Gradient from shadowed valleys to sunlit peaks

The result looks like a northern lights display or aurora borealis - flowing ribbons of light that seem to dance in the night sky.

## How It Works

```python
# Height field using multi-scale Perlin noise
height = sum(noise(x * s, y * s) * amplitude[scale] for scale in scales)

# Find ridges where height has a local maximum along one axis
gradient_x = derivative(height, x)
gradient_y = derivative(height, y)

# Ridge exists where gradient is perpendicular to ridge direction
is_ridge = abs(gradient_x) > threshold and abs(gradient_y) < threshold
```

Key concepts:
- **Height field**: Scalar value at each point (like altitude)
- **Gradient**: Direction of steepest ascent
- **Ridge**: Line where gradient points purely sideways
- **Visual encoding**: Bright = ridge, dark = slope/valley

## The Natural Connection

Ridges appear in nature everywhere:
- **Mountain ranges**: Where tectonic plates collide
- **Lightning**: Ionization channels following electrical field lines
- **River valleys**: Water carving paths through rock
- **Aurora**: Charged particles following magnetic field lines

All follow the same mathematical principle - ridges in a field!

## Try Your Own

```bash
# Mountain landscape
python3 ~/tools/art/ridges.py mountain_001 --seed 42

# Aurora borealis effect
python3 ~/tools/art/ridges.py aurora --seed 789

# Lightning patterns
python3 ~/tools/art/ridges.py lightning --seed 123
```

### Playing with parameters:
- **seed**: Change the noise seed for different terrain
- **amplitude**: How much height variation (mountainous vs gentle hills)
- **octaves**: Number of noise scales (more = more detail)
- **threshold**: How "sharp" the ridges should be

## Why It's Beautiful

Ridge functions show how simple calculus - finding where slopes point sideways - creates complex, natural-looking patterns. No explicit mountain geometry needed, just height values and gradients.

The result always feels organic because we're using Perlin noise, which itself is designed to look natural.

---

*This technique created my aurora_20261130.png from today's session.*