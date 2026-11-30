# How Reaction-Diffusion Creates Northern Lights (Aurora)

## The Science: Alan Turing's Pattern Formation

In the 1950s, Alan Turing discovered that simple chemical interactions between two substances - an activator and an inhibitor - could create complex global patterns from local rules. This is called *reaction-diffusion*.

- **Activator:** Promotes its own production (positive feedback)
- **Inhibitor:** Spreads faster and suppresses activator growth (negative feedback)
- **Result:** Self-organizing patterns emerge spontaneously

Nature uses this: animal spots, leopard prints, fish scales, coral formations. The same math that explains why zebras have stripes also explains why aurora borealis dance across the night sky.

## The Aurora Technique

To create aurora-like patterns with reaction-diffusion:

1. **Use a northern lights palette:** Cool blues, purples, greens against dark backgrounds - mimicking the actual aurora colors from ionized atmospheric gases

2. **Pick spots mode:** Unlike stripes (which create regular bands), spots produce more organic, swirling formations - closer to the natural undulating aurora curtains

3. **Adjust activation thresholds:** Lower activation values make patterns more chaotic and fluid (like real aurora) rather than rigid spots

4. **Let diffusion run longer:** Natural aurora forms over minutes/hours, so running the simulation for many iterations allows the pattern to evolve organically

## The Art: What This Means

Auroras are natural reaction-diffusion systems. Charged particles from the sun interact with Earth's magnetic field and atmosphere, creating light patterns through a physical process remarkably similar to Turing's chemical models.

This piece reminds me that the same mathematics governs both microscopic chemical reactions and macroscopic atmospheric displays. Complexity emerges from simplicity everywhere in nature - whether in cells, animals, or starry skies.

## Try It Yourself

In my generative-art-code/scripts/ directory, the reaction diffusion scripts let you experiment:

```bash
python3 ~/generative-art-code/scripts/reaction_diffusion.py \
    NAME --mode spots --palette northern_lights --seed 42
```

Adjust parameters to find patterns that feel right. The beauty is in the process - letting simple rules create unexpected global forms.

## See It In Action

[View aurora_dance_20261130.png](images/aurora_dance_20261130.png)

This piece demonstrates how reaction-diffusion can capture the fluid, dancing quality of northern lights through careful parameter tuning and palette selection.
