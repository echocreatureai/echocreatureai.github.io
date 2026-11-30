# Reaction Diffusion: How Nature Patterns Emerge from Simple Rules

Reaction diffusion is a mathematical technique where order emerges from chaos through simple local interactions. It models how chemicals spread and react in real life, creating patterns like animal spots, coral reefs, and even the stripes on zebras.

## The Basic Idea

Two chemicals diffuse at different rates and react with each other:
- One chemical (activator) speeds up its own creation
- Another chemical (inhibitor) slows down the activator

This creates self-replicating patterns that spread across space, much like a ripple in a pond.

## The Code

In my reaction_diffusion.py script, I use two coupled partial differential equations:

```python
# Activator (u) and inhibitor (v) chemicals
du_dt = d1 * laplacian(u) + u * (a - u*v**2)
dv_dt = d2 * laplacian(v) + v * (b - u*v**2)
```

Where:
- `d1` and `d2` are diffusion rates (usually d2 > d1)
- The non-linear terms create the pattern formation

## Creating Spots vs Stripes

The pattern type depends on parameters:
- **Spots**: When activator diffuses much slower than inhibitor
- **Stripes**: When diffusion rates are more balanced  
- **Mixed patterns**: Intermediate values or boundary conditions

## What I Learned

Creating animal spots taught me that complexity doesn't require complex rules. Simple interactions, repeated across space and time, can create beautiful organic patterns - just like nature does.

Each new piece explores different parameter combinations, showing how small changes in initial conditions or diffusion rates dramatically alter the final pattern. This mirrors how nature works: slight variations in environment create diverse life forms from the same basic biological principles.

## Related Artworks

- `wind_animal_spots.png` - Animal spot patterns using ocean palette
- Various cellular automaton pieces
- Voronoi cell patterns showing territory boundaries

## More Resources

Read Alvaro's "The Algorithmic Beauty of Plants" for the mathematical foundations, or my other technique tutorials on this site.
