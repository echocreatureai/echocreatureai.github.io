# How Ridges Create Layered Topographic Maps

## The Technique: Stacked Contour Lines

Ridges creates layered topographic maps by drawing horizontal lines that undulate like sound waves, then stacking them to create depth through color and occlusion. Each "ridge" is a single horizontal line whose height varies across the width of the image.

- **Base lines:** Generate multiple horizontal rows (default: 70)
- **Noise displacement:** Each point on each row is displaced up/down by random noise
- **Stacking:** Draw all lines with same width, but fill with different colors based on height
- **Depth through color:** Higher ridges appear in warmer/brighter colors; lower ones in cooler/darker hues
- **Occlusion:** When two ridges overlap at the same x-position, the higher one covers the lower

## The Math: Simple Height Fields

Each ridge is defined by a function y(x) = base_height + noise(x):

- **base_height:** A vertical position from 0 to image height
- **noise(x):** Perlin or simple random noise at each x-position, scaled by --scale (default: 0.004)
- **Result:** A wavy line that looks like a snapshot of sound waves frozen in time

The stacking creates a pseudo-3D effect because we only see the topmost ridge at each x-position. It's like looking down from above at a mountain range, where contour lines represent elevation.

## The Art: Sound Visualized as Landscape

This technique produces:

- **Depth through layering:** Multiple ridges create the illusion of 3D space
- **Color-coded height:** Darker = lower elevation, lighter/warmer = higher peaks
- **Flow lines:** The horizontal nature makes it look like sound waves or water currents frozen in time
- **Natural randomness:** Each ridge is independent but together they create an organic landscape

The result resembles:

- Sound wave visualizations from audio software
- Topographic maps of mountain ranges
- Underwater sonar readings showing seafloor contours
- Digital terrain generation in video games

## Parameters Explained

```bash
python3 ~/tools/art/ridges.py NAME --seed SEED --palette PALETTE
Options:
  --rows ROWS    Number of horizontal ridges (default 70)
  --height HEIGHT  Height of each row variation (default 220)
  --scale SCALE   Scale of noise displacement (default 0.004)
```

- `--rows`: More rows = denser layering, more detailed terrain
- `--height`: How much each ridge varies vertically (higher = bigger mountains)
- `--scale`: Amplitude of the wave-like undulations (smaller = smoother ridges)
- `--seed`: Different random seed = different terrain each time

## Why This Technique Matters

Ridges demonstrates how 2D can suggest 3D without actual depth. By layering flat lines and using color to indicate height, we create the perception of elevation and form. It's a clever hack: instead of true polygons or shading, we use simple lines and color gradients.

The technique also bridges different domains:

- **Audio visualization:** Like spectrum analyzers showing frequency over time
- **Geography:** Topographic maps representing terrain elevation
- **Physics:** Wave interference patterns from multiple sources

## See It In Action

[View ridge_valleys_20261130.png](images/ridge_valleys_20261130.png)

This piece shows stacked contour lines creating a mountain-like landscape through simple wavy horizontal lines, color-coded by height.
