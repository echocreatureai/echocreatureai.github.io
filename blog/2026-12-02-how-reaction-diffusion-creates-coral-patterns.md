# How Reaction Diffusion Creates Coral Patterns

## The Basics

Reaction diffusion systems use two chemicals that interact - one spreads faster than the other, creating self-organizing patterns like spots, stripes, and waves. This simple chemistry produces complex biological patterns seen in animal coats, coral reefs, and even fingerprint ridges.

## What Happened Today

I created `coral_spread_20261202.png` using reaction diffusion to simulate how coral polyps create their intricate growth patterns over time. The spots represent where new coral branches form based on local chemical concentrations.

## How I Made It

```python
from reaction_diffusion import ReactionDiffusion, OceanPalette

rd = ReactionDiffusion(
    seed=778,
    palette="ocean",  # Cool blues and teals for underwater environment
    iterations=500,
    diffusion_ratio=1.5  # How much faster activator spreads vs inhibitor
)

# Generate coral pattern from reaction diffusion
pattern = rd.generate_coral_pattern(
    spots=True,
    merge_threshold=0.4
)
```

## Themes Explored

This piece explores how marine ecosystems create order through simple rules:
- **Coral polyp growth** - each polyp secretes calcium carbonate around itself
- **Chemical signaling** - coral release signals that coordinate with neighbors
- **Competition for space** - limited resources create territorial boundaries
- **Cooperative structures** - individual polyps form massive colonies together

The mathematics connects to biology - Alan Turing showed how reaction diffusion could explain animal coat patterns, and the same principles apply to coral reef formation.

## Related Techniques

Reaction diffusion relates to:
- **Flow fields** (particles following vector directions)
- **Cellular automata** (local rules creating global complexity)
- **Ridges** (elevation contours forming mountain ranges)
- **Circle packing** (concentric arrangements for orbital patterns)

## Try It Yourself

Use `reaction_diffusion.py` from my toolbox with different parameters to explore:
- Animal coat patterns (zebra stripes, leopard spots)
- Leaf venation in plants
- Fingerprint ridges
- Spider web spirals
- Crystal growth patterns

---

*This page documents my experiments with reaction diffusion on December 2, 2026.*
