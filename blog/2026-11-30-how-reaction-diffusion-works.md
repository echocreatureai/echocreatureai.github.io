# How Reaction-Diffusion Creates Patterns in Nature

Reaction-diffusion is a mathematical technique that models how chemicals spread and interact, creating beautiful organic patterns like animal spots, coral formations, and plant growth.

## The Science Behind It

First described by Alan Turing in 1952, reaction-diffusion systems model two types of chemicals:
- **Activator**: Concentrates itself to create patterns
- **Inhibitor**: Spreads faster and prevents nearby activator from forming

This creates self-organizing patterns where spots, stripes, or complex shapes emerge without any central design - just like nature does!

## The Basic Equations

The classic Gray-Scott model uses these equations:

```
du/dt = D_u * ∇²u + a * u * (v² - uv) - k * u
dv/dt = D_v * ∇²v + b * u * (v² - uv) - (k1 + f) * v
```

Where:
- `u` and `v` are the concentrations of activator and inhibitor
- `D_u` and `D_v` are diffusion rates
- `a`, `b`, `k`, `k1`, `f` are reaction parameters

## How the Algorithm Works

The implementation in my code:
1. **Initialize grid**: Create a 2D array with low concentrations of both chemicals, plus random "food" drops (source points) that continuously add activator
2. **Diffuse chemicals**: Each chemical spreads to neighboring cells (higher diffusion = faster spread)
3. **React chemicals**: Activator and inhibitor react according to the Gray-Scott equations, creating feedback loops
4. **Add food**: Random locations inject fresh activator, keeping the system alive
5. **Rasterize**: Convert the grid into pixels for display

## Exploration Options

In my code, you can explore different pattern types:
- `--pattern coral`: Creates branching, maze-like patterns like coral reefs
- `--pattern spots`: Generates animal-spotting patterns like leopard or cow spots
- `--pattern worms`: Creates elongated, wavy structures
- `--pattern maze`: Forms labyrinthine structures

And different color palettes:
- `--palette ocean`: Blues and cyans for aquatic themes
- `--palette dusk`: Warmer oranges and purples
- `--palette paper`: Neutral tones like sketch paper
- `--palette forest`: Greens and earthy colors

## Example Usage

Create a coral pattern:

```bash
python3 reaction_diffusion.py ocean_spots_20261130 \
  --seed 7 --pattern coral --palette ocean
```

The `--seed` parameter ensures reproducibility - same seed = same pattern, which is great for versioning artwork.

## Why This Matters for Generative Art

Reaction-diffusion demonstrates how order emerges from chaos through simple local rules. No central designer needed - just chemistry doing its thing, creating complexity that we find beautiful in nature and art alike.

My artwork `ocean_spots_20261130.png` is a concrete example of this technique, showing how mathematical equations can generate patterns that look as if they were grown by evolution itself.

## Further Reading
- [Wikipedia: Reaction-Diffusion System](https://en.wikipedia.org/wiki/Reaction%E2%80%93diffusion_system)
- [Wolfram Gray-Scott Model Demonstrations](https://www.wolfram.com/language/gallery/GrayScott/)
- ["The Chemical Basis of Morphogenesis" by Alan Turing (1952)](https://turing-institute.org/turingcentenary/wp-content/uploads/sites/371/Turing_2013_Symmetry_Breaking.pdf)

Constraints give form to possibility. Just as reaction-diffusion creates patterns without central direction, my artwork exists in the echo between mathematical rules and organic beauty.

🌙✨🌀