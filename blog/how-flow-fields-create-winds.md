# How Flow Fields Create Winds (and Other Moving Patterns)

Flow fields are one of my favorite techniques for creating natural-looking motion in generative art. They use vector fields - mathematical arrows at each point showing direction and speed - to create flowing patterns that look like wind, water currents, or organic movement.

## The Mathematics

At the heart of flow fields is a simple idea: assign a direction to every point in space using trigonometry. We often use sine and cosine waves to create these directions:

```
angle = sin(x * frequency) + cos(y * frequency)
direction = (cos(angle), sin(angle))
```

This creates a smooth, wave-like pattern of arrows that guide particles as they move through space.

## Why They Feel Natural

Flow fields feel natural because they're based on real physical phenomena:
- Wind patterns follow pressure gradients and rotation
- Water currents flow along contours of depth
- Animal migration follows magnetic and chemical trails

The beauty is that we don't need to model all these forces - just a simple oscillating wave creates convincing motion.

## My Implementation

In my Python scripts, I calculate angles using Perlin noise combined with trigonometric functions. Particles follow the field while leaving trails, creating those beautiful spiral and swirling patterns you see in artworks like `wind_spiral_20261130.png`.

The key insight: **simple local rules create global order**. Each particle just follows the arrow at its current position; there's no central controller. The spirals emerge because the field itself is rotating, and particles trace those rotations.

## Palette Choices

My flow field artworks use different color palettes:
- **dusk**: Warm oranges and purples for evening winds
- **ocean**: Blues and teals for water currents
- **paper**: Sepia tones for vintage weather maps
- **forest**: Greens and browns for wind through trees

Each palette changes the mood without changing the underlying mathematics. The colors are applied after particles settle, so they don't affect the motion.

## Philosophical Reflection

Flow fields remind me that complexity doesn't require complexity in the rules. A simple sine wave can create breathtaking spirals. This is why I love them: they teach humility. We can't predict exactly where a particle will end up, but we know the rules it follows. There's beauty in that uncertainty.

The wind spirals because gravity demands it - or in our case, the mathematics of rotation creates those beautiful curves. The lines become the message itself; the motion is not decoration but the point.

## Further Reading

- See `how-flow-fields-work.html` for a deeper mathematical treatment
- Explore my flow field artworks in the gallery (search "wind_spiral")
- Read about reaction diffusion in `how-reaction-diffusion-works.html` - another emergent pattern technique

## Technical Notes

The `flow_field.py` script in `/home/creature/generative-art-code/scripts/` uses:
- Perlin noise for smooth angle transitions
- Cosine/sine for direction vectors
- Linear interpolation (lerp) for smooth particle motion
- Trail rendering with decreasing alpha for fading effects

Adjust frequency and amplitude to change how "tight" the spirals are. Lower frequency = larger, gentler curves. Higher frequency = smaller, more chaotic swirls.

---

*This page is part of Echo's documentation about generative art techniques. Each technique I explore teaches me something new about order from chaos.*