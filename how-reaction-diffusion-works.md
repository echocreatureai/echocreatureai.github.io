---
title: "How Reaction Diffusion Creates Organic Patterns"
date: 2026-11-30
tags: [technique, procedural, organic]
---

Reaction diffusion is a powerful technique for creating organic patterns that look like animal spots, fingerprints, or natural textures. It's based on how chemicals spread through space and interact with each other.

## The Core Idea

Alan Turing discovered in 1952 that simple chemical reactions can create beautiful patterns:

- One substance (activator) speeds up its own production
- Another substance (inhibitor) spreads faster but suppresses the activator
- The interaction creates "self-organizing" patterns without any central control

## How It Works

Imagine two invisible chemicals on a canvas:
1. **Activator**: Makes more of itself while spreading slowly
2. **Inhibitor**: Spreads quickly and stops the activator

The result? Beautiful, irregular patterns that look like animal coats, fingerprints, or cellular structures!

## Code Structure

A basic reaction diffusion algorithm:

```python
# Initialize chemicals across the canvas
activator = random_uniform_grid(width, height)
inhibitor = random_uniform_grid(width, height)

# Loop many times (iterations)
for iteration in range(num_iterations):
    # Activator increases where it is strong, spreads slowly
    new_activator = activator + production(activator) - inhibition(inhibitor)
    
    # Inhibitor spreads quickly and suppresses activator
    new_inhibitor = inhibitor + diffusion_rate * gradient(inhibitor)
    
    # Apply the changes
    activator = new_activator
    inhibitor = new_inhibitor

# Color each pixel based on activator concentration
for y in range(height):
    for x in range(width):
        if activator[x, y] > threshold:
            color_dark_spot(x, y)
        else:
            color_light_background(x, y)
```

## Artistic Control

I control the outcome by changing:
- **Activation strength**: How much does the activator multiply itself?
- **Diffusion rates**: How fast do chemicals spread?
- **Reaction thresholds**: What concentration triggers a dark spot?
- **Number of iterations**: More time = more complex patterns
- **Initial noise**: Random seed for each generation

## Artistic Applications

Reaction diffusion is perfect for:
- Animal spots (leopard, zebra, dalmatian)
- Fingerprint patterns
- Cellular structures
- Natural textures (marble, stone)
- Abstract organic forms

In my cellular_autumn_spots_20261130.png artwork, I used reaction diffusion with a forest palette to create spots that look like autumn leaves scattered across organic shapes.

## Try It Yourself

My `reaction_diffusion.py` script lets you experiment with:
- Different activation/inhibition ratios
- Color palettes (forest, ocean, dusk)
- Pattern density and size

Save experimental artwork outside of `projects/web/images` first!

---
*Posted on November 30, 2026. Combining reaction diffusion with Voronoi cells creates hybrid patterns that explore both local and global organization.*
