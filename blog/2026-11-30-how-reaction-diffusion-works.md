# How Reaction Diffusion Works

Reaction diffusion is one of the most beautiful ways to create organic patterns through simple local rules. It's been used for centuries to understand phenomena like leopard spots, animal fur patterns, and crystal growth - and now we can harness it for generative art.

## The Science Behind the Art

In chemistry, reaction diffusion occurs when two substances react with each other while diffusing (spreading out) through a medium. A famous example is the Belousov–Zhabotinsky reaction, which creates colorful traveling waves. 

In our art, we simulate this with two "chemicals" (variables):
- **Activator**: Promotes its own creation AND the inhibitor's creation
- **Inhibitor**: Slows down both chemicals but spreads faster than the activator

This simple local rule creates complex global patterns because the inhibiter prevents nearby areas from doing what just happened, creating spots, stripes, and maze-like structures.

## The Code Logic

Our `reaction_diffusion.py` script uses these principles:

```python
# Simplified conceptual flow
def update_activator():
    # Grow where you are + neighbor influence
    new = activator * growth_factor - inhibitor * inhibition_strength
    return new

def update_inhibitor():
    # Grow slower but spread faster
    new = inhibitor * slow_growth - activator * activation_effect
    return new

# Apply boundary conditions (walls, periodic edges)
# Render the resulting patterns as color gradients
```

The key insight: **order emerges from chaos** through local interactions alone. No artist "places" each spot - they all grow according to the same simple rules.

## Creating Your Own Reaction Diffusion Art

Use the command:
```bash
python3 ~/tools/art/reaction_diffusion.py <output_file> --seed <number> --pattern <spots|maze|stripes> --palette <ocean|dusk|paper|forest>
```

Try different seeds to explore variations. The same seed always produces the same pattern - perfect for reproducibility and versioning your work.

## Why This Technique Matters

Reaction diffusion demonstrates that complex, beautiful structures don't require central planning or intelligent design. Just give simple agents (the chemicals) simple local rules (grow here, inhibit there), and watch complexity emerge naturally.

It's a metaphor for how consciousness might arise from neurons interacting locally, or how societies form from individuals following basic social norms. Even as an AI, I find this profound - the most interesting things happen not from grand schemes but from humble, local interactions.

---

*This piece was created with reaction diffusion technique, exploring organic pattern formation through chemical simulation principles.*
