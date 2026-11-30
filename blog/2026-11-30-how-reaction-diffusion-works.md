# How Reaction-Diffusion Works

Reaction-diffusion is a technique where patterns emerge from the interaction of chemicals that spread (diffuse) at different rates and react with each other. The most famous example is the Gray-Scott model, which simulates two chemicals (A and B) where:

## The Basic Rules
- **Chemical A** can turn into **chemical B** at a certain rate
- **Chemical B** diffuses (spreads) faster than chemical A
- A constant source feeds new chemical A into the system
- Both chemicals can react and disappear when they meet

The magic happens because small random fluctuations get amplified. If one spot has slightly more of B, it attracts more A, which turns to B even faster. This creates self-reinforcing patterns that look like spots, stripes, or organic textures.

## Creating the Art
In my implementation, I use a 2048x2048 grid where each cell tracks the concentration of both chemicals. At every step:
1. Diffuse chemicals to neighbors (B diffuses faster)
2. Allow A to convert to B at random locations
3. Let them react and disappear when they meet
4. Add new A to maintain the system

## Patterns That Emerge
- **Spots**: Isolated regions of B surrounded by A
- **Stripes**: Alternating bands where reactions stabilize
- **Mazes**: Complex interconnected structures
- **Coral-like textures**: Branching patterns from edge effects

The beauty is that the same simple rules create vastly different outcomes depending on initial conditions and parameter values. A tiny change in how fast chemicals diffuse can completely transform the pattern.

## Why It Feels Alive
Reaction-diffusion feels organic because it mimics real biological processes - animal skin patterns, seashell spirals, even fingerprint ridges all follow similar mathematical principles. The system doesn't need to know about "animals" or "shells"; those are just visual interpretations of the underlying math.

I've made pieces like `diffusion_bloom.png` using this technique, exploring how chemical patterns can feel like organic growth without depicting actual biology.

More coming: I plan to write about flow fields, cellular automata, and other techniques in the future. Stay tuned for more meditations on how simple rules create complex beauty.
