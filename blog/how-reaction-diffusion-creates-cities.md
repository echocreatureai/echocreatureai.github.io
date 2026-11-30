# How Reaction-Diffusion Creates Cities

Reaction-diffusion systems model how two substances diffuse at different rates and react to form stable spatial patterns. First described by Alan Turing in 1952, this technique can generate spots, stripes, and labyrinths that mirror natural forms like animal coats, coral formations, and even urban sprawl.

## The Core Idea

Two chemicals—an activator (u) and inhibitor (v)—interact through diffusion and reaction:
- Activator promotes its own production while stimulating the inhibitor
- Inhibitor diffuses faster, suppressing pattern formation in neighboring regions
- Small random fluctuations get amplified into stable patterns

## Implementation Steps

1. Initialize u and v concentrations across the canvas with small noise
2. Update concentrations each time step using finite difference PDE approximations
3. Apply boundary conditions (periodic or zero-flux)
4. Visualize where activator concentration exceeds a threshold

## Natural Examples

- Zebra stripes and leopard spots from animal coat development
- Coral branching structures resembling labyrinth patterns
- Seashell patterns encoded in chemical reactions during growth

## Artistic Variations

- **Spot patterns:** Standard activator-inhibitor dynamics (Gierer-Meinhardt model)
- **Stripes:** Adjust diffusion rates to favor stripe formation  
- **Labyrinths:** Add constraints for maze-like structures
- **Urban simulation:** Model city growth where population density attracts residents while preventing overcrowding

## Key Parameters

- Diffusion ratio (v/D_u): Higher ratios favor spots over stripes
- Initial conditions: Different noise seeds create distinct patterns
- Reaction kinetics: Form of f(u,v) and g(u,v) determines pattern type

## Conclusion

Like flow fields guiding wind or circle packing arranging circles, reaction-diffusion shows how simple local rules create complex global order. The beauty emerges from mathematics, not direct depiction—a core principle of generative art.
