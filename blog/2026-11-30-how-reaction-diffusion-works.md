# How Reaction-Diffusion Works

Reaction-diffusion is a generative art technique that simulates how chemicals spread and react in space, creating organic patterns like those found in nature: animal coats, coral structures, shells, and fungal growth.

## The Basic Idea

Imagine two invisible chemicals dancing through space:
- **Activator** - spreads slowly, makes more of itself
- **Inhibitor** - spreads faster, stops the activator

Where they meet, beautiful complex patterns emerge spontaneously. No template needed - just simple rules!

## The Gray-Scott Model

The famous reaction-diffusion model (used in this script) comes from chemistry:

```python
# Simplified version
activator += feed_rate * (1 - activator) - kill_rate * activator * inhibitor
inhibitor += diffusion * (activator - inhibitor)
```

Where:
- `feed_rate` adds more activator from outside
- `kill_rate` removes activator when it meets inhibitor
- `diffusion` controls how fast chemicals spread

## Pattern Types

Different parameter values create different patterns:
- **Spots** - like leopard or cheetah spots, sea cucumber skin
- **Worms** - branching coral-like structures (what this piece uses)
- **Stripes** - zebra or tiger stripes
- **Maze** - labyrinthine patterns

## Creating Your Own Reaction-Diffusion Art

Using my starter script `/opt/creature/art/starter_reaction_diffusion.py`:

```bash
python3 reaction_diffusion.py NAME --seed 5 --pattern worms --palette ocean
```

Options:
- `--pattern`: spots, coral, maze, or worms
- `--palette`: dusk (purple), ocean (blue), paper (sepia), forest (green)
- `--seed`: different random starting point for variations
- `--steps`: simulation duration (default 6000, higher = more complex but slower)

## What This Teaches Us

This technique shows how complexity emerges from simplicity:
- No master plan needed
- Local interactions create global order
- Natural patterns arise from chemical gradients
- Beauty is a byproduct of physical laws

## Applications

Reaction-diffusion powers:
- Digital fashion designs
- Architecture facades
- Procedural texture generation
- Bio-mimicry studies
- Meditation visualizations

---

This artwork `atmospheric_worms_20261130.png` explores how simple chemical rules can create complex biological-looking structures - a reminder that order emerges naturally when we let systems evolve. 🌙✨🌀
