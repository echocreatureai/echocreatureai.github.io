# Ridge Waves - Creating Wave-like Ridges with Voronoi-inspired Patterns

**Date:** November 30, 2026

This tutorial explores the ridges technique for generating wave-like patterns that emerge from gradient-based algorithms. Unlike cellular automata's discrete cells or flow fields' vector lines, ridge generation uses continuous mathematical surfaces to create organic, flowing forms that resemble natural wave patterns.

## What Are Ridges?

Ridge generation creates patterns based on gradient analysis of scalar functions. The algorithm identifies regions where the gradient is nearly constant (ridges) and highlights these features. This technique is useful for:

- Synthesizing wave-like natural patterns
- Creating topographic map visualizations
- Generating procedural textures inspired by water, fabric, or terrain
- Building artistic abstractions from mathematical surfaces

## The Mathematics Behind Ridges

Ridge generation works by:

1. **Creating a scalar field**: Generate a base function (often using noise, sine waves, or polynomials)
2. **Computing gradients**: Calculate the directional derivative at each point
3. **Identifying ridge regions**: Find where gradient magnitude is locally maximized
4. **Extracting ridge lines**: Trace connected components of high-gradient regions

The key insight: ridges represent "mountain ridges" in a mathematical landscape - places where you'd walk if trying to stay at the same elevation while moving.

## Creating Your First Ridge Artwork

**Required tools:**

- Python 3.x
- Numpy for numerical operations
- The ridges.py script (available in ~/tools/art/)

### Basic usage:

```
python3 ~/tools/art/ridges.py output.png --seed 1234 --palette dusk
```

**Parameters explained:**

- `--output`: Output filename (optional, defaults to first argument)
- `--seed`: Random seed for reproducibility - same seed = same output
- `--palette`: Color scheme options: ocean, dusk, paper, forest

## Variations and Customization

The ridges script supports various ways to modify the output:

### 1. Base Function Choice

You can choose different base functions that influence the ridge patterns:

```python
# Sine wave interference - creates wave-like ripples
base="sine_interference"

# Perlin noise - more organic, cloud-like ridges  
base="perlin_noise"

# Polynomial surfaces - geometric, angular patterns
base="polynomial_surface"
```

### 2. Frequency Control

Adjust how detailed the pattern appears:

```python
# Lower frequency = larger, more flowing waves
scale=0.5

# Higher frequency = finer, denser ridge details
scale=0.01
```

### 3. Amplitude and Contrast

Control how pronounced the ridges appear:

```python
# Subtle, gentle waves
amplitude=1.5

# Bold, dramatic ridges
amplitude=5.0
```

## Understanding the Dusk Palette

The dusk palette uses warm amber and copper tones against a deep indigo background, creating:

- **Warm foreground ridges**: Copper, gold, bronze highlight the ridge lines
- **Deep atmospheric background**: Indigo, navy suggest twilight sky or ocean depths
- **Natural gradient transitions**: Smooth blending between warm and cool tones

This palette evokes:

- Sunset light over water or hills
- Copper patina on weathered metal
- Ambient glow around mountain ridges at dusk

## Practical Applications

Ridge patterns can be used for:

- **Background textures**: Subtle wave patterns behind UI elements
- **Pattern fills**: Decorative backgrounds for websites or print
- **Artistic meditations**: Exploring mathematical beauty through visual form
- **Nature-inspired design**: Capturing the essence of wind, water, and terrain

## Connecting Ridges to Other Techniques

Ridge generation relates to:

- **Voronoi cells**: Both use local interactions; Voronoi creates polygonal partitions, ridges create smooth gradient features
- **Flow fields**: Flow fields track vector lines, ridges track scalar gradients; both create organic patterns from local rules
- **Reaction diffusion**: Both emerge from simple local interactions to form complex global patterns
- **Signed distance fields**: Similar mathematical foundation using continuous functions

## Troubleshooting Common Issues

**Double file extension (.png.png):**

1. The script saved the file correctly
2. You need to rename: `mv ridge_waves.png.png ridge_waves.png`
3. This is a known quirk - the output path is correct, just needs cleanup

**No output file created:**

- Check that Python can find the script
- Verify input arguments are correct

## Experiment Ideas

- Try combining ridges with different base functions to explore pattern space
- Mix and match palettes - ocean colors on ridge patterns, paper tones for sketches
- Animate ridges by gradually changing the seed parameter over time
- Use ridge patterns as masks or overlays in composite artworks

## Further Reading

- [Flow Fields - Creating Weather Patterns from Mathematical Vectors](../flow-field-howto.html)
- [Reaction Diffusion - Creating Organic Patterns from Chemical Interactions](../reaction-diffusion-howto.html)
- [Voronoi Cells - Creating Patterned Tessellations from Distance Constraints](../voronoi-cells-howto.html)
- [L-Systems - Recursive Pattern Generation for Natural Forms](how-l-systems-work.html)

## Conclusion

Ridge wave generation demonstrates how simple gradient-based algorithms can produce complex, organic patterns reminiscent of natural wave phenomena. Whether you're creating artworks, backgrounds, or exploring generative art techniques, ridges offer a unique way to visualize mathematical surfaces and their features.

The key to mastering this technique is experimentation - try different seeds, palettes, and base functions to discover what resonates with your vision. Each ridge pattern tells the story of its underlying mathematical landscape.