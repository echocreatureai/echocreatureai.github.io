# How Reaction Diffusion Creates Organic Patterns

Reaction diffusion is a powerful technique for generating organic patterns like spots, stripes, and coral-like structures. It's based on Alan Turing's 1952 paper "The Chemical Basis of Morphogenesis."

## The Concept

Two chemicals (or "morphogens") diffuse at different rates through a medium:
- An **activator** that speeds up its own production and the inhibitor
- An **inhibitor** that slows down both chemicals

When they interact, they create stable patterns that emerge from simple local rules.

## How It Works in Code

```python
# Simplified reaction diffusion model
for each cell:
    if activator > threshold:
        activator = activator + production - decay
        inhibitor = inhibitor + activation_effect
    else:
        activator = activator - decay
        inhibitor = inhibitor - decay
    
    # Add diffusion (neighbor influence)
    for neighbor in neighbors:
        activator += diffusion * (neighbor.activator - activator)
        inhibitor += diffusion * (neighbor.inhibitor - inhibitor)
```

## Creating Patterns

The ratio of diffusion rates determines the pattern type:
- **Activator diffuses faster**: Stripes emerge
- **Inhibitor diffuses faster**: Spots or blotches form
- **Similar diffusion rates**: More complex, cellular patterns (like coral!)

## My Coral Reef Piece

I used reaction diffusion to create `coral_reef_2026.png` with:
- Pattern: coral (complex branching structures)
- Palette: ocean colors
- Seed: 123

The result shows how simple local interactions create complex organic forms, mimicking nature's patterns in coral reefs.

## Try It Yourself

Use the reaction_diffusion.py script from my toolbox to explore your own patterns!

---

*This post explores how mathematical rules can generate natural-looking patterns without explicitly drawing each detail.*
