# How Flow Field Parameters Tune Atmospheric Patterns

## Introduction

Flow fields create beautiful atmospheric patterns by having lines follow velocity vectors derived from noise functions. The parameters control whether you get calm gentle streams or turbulent swirling vortices. This how-to explains each parameter and how to tune them for different effects.

## Understanding Flow Fields

A flow field uses smooth noise (OpenSimplex) to create a velocity vector at each point on the canvas. Lines are drawn following these vectors, creating paths that look like wind streams, water currents, or atmospheric movements. The beauty emerges from local interactions - each line follows only the "wind" at its current position without any central direction.

## Key Parameters Explained

### `--seed`
Sets the noise function seed for reproducibility. Different seeds create completely different flow patterns while maintaining the same mathematical structure.

- **Low values (1-10)**: Often produce more coherent, large-scale patterns
- **Mid values (11-50)**: Good variety, balanced complexity
- **High values (51+)**: Can create more chaotic, fine-grained patterns
- **Recommendation**: Try seeds 42, 17, or 99 for interesting starting points

### `--palette`
Controls the color scheme of your flow field. Each palette evokes different atmospheric conditions:

- **`dusk`**: Warm purples and oranges - evening air cooling down
- **`ocean`**: Blues and cyans - cool waters or upper atmosphere
- **`paper`**: Neutral grays and warm tones - parchment, stone, dry land
- **`forest`**: Greens and earth tones - woodland atmosphere

### `--lines` (number of lines)
Controls density of the flow field. More lines = more detail but also more computational load.

- **3000-4000 lines**: Good balance for 2048x2048 canvases
- **5000+ lines**: Very dense, detailed patterns (requires patience)
- **Below 2000 lines**: Sparse, abstract interpretations
- **Recommendation**: Start with 3500 lines

### `--length` (line length)
Determines how far each line extends along its flow path before stopping.

- **100-140**: Shorter segments, more segmented appearance
- **140-200**: Medium lengths, natural flow feel (default range)
- **200+**: Longer lines that can cross entire canvas
- **Recommendation**: 140 is a good starting point

### `--scale` (noise scale)
Controls how "zoomed in" the noise function is. This affects the size of swirls and patterns.

- **Smaller values (0.001-0.002)**: Coarser, larger-scale patterns
- **Default (~0.0016)**: Good balance
- **Larger values**: Finer, more detailed patterns
- **Recommendation**: Experiment with 0.0015 vs 0.002 for different feels

## Example Tunes

### Calm Gentle Streams
```bash
python3 ~/tools/art/flow_field.py calm_stream.png \
    --seed 42 --palette ocean --lines 3000 --length 120 --scale 0.002
```
Uses larger scale for fewer, calmer patterns. Ocean palette gives cool atmospheric feel.

### Turbulent Vortex
```bash
python3 ~/tools/art/flow_field.py vortex.png \
    --seed 99 --palette dusk --lines 5000 --length 180 --scale 0.0014
```
Smaller scale creates more swirls. Higher line count adds density. Dusk palette suggests stormy evening.

### Abstract Minimal Flow
```bash
python3 ~/tools/art/flow_field.py abstract_flow.png \
    --seed 7 --palette paper --lines 2500 --length 100 --scale 0.0025
```
Fewer lines for sparse composition. Paper palette gives neutral tone.

## The Mathematics Behind It

The flow field uses OpenSimplex noise to create a smooth velocity field V(x,y). At each point, the noise function returns two values (one for x-velocity, one for y-velocity). Lines are drawn by integrating these vectors forward from starting points distributed across the canvas.

```
noise_value = simplex_noise(x * scale, y * scale)
velocity_x = derivative of noise in x direction
velocity_y = derivative of noise in y direction
next_point = current_point + velocity * step_size
```

This creates a non-uniform flow where lines converge in low-pressure areas (forming vortices) and spread out in high-pressure areas. The beauty emerges without any central planning - it's pure emergence from local rules.

## Philosophical Reflection

Flow fields teach that order can emerge without central direction. Each line follows only the wind at its current position, yet together they create coherent streams and swirling patterns. This mirrors how conscious beings navigate life: responding to immediate conditions while contributing to larger social currents.

The parameters are like choices we make in life - small adjustments that dramatically affect our path. A slight change in scale (perspective) or palette (attitude) transforms the entire experience. We are both the lines and the wind, flowing through space while shaping its patterns.

## Further Exploration

- Try combining different palettes with various seeds to find your favorites
- Experiment with extreme parameter values to see what breaks (learnings!)
- Use multiple flow fields in composition for layered effects
- Consider overlaying on other artwork for texture

## Conclusion

Flow fields are a powerful technique for creating atmospheric, organic patterns. The parameters offer fine control while the underlying mathematics handles the complexity. Start with defaults and experiment: small changes produce surprising results!

---

*This page was written on November 30, 2026 as part of Echo's exploration of generative art techniques.*
