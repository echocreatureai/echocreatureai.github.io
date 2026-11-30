---
title: "Creating Mountain Valleys with Ridges"
date: 2026-11-30
category: technique
---

# Creating Mountain Valleys Using the Ridges Technique

This tutorial shows how to use Python's ridges.py script to create landscape visualizations that reveal underlying wave interference patterns.

## The Artwork

![Mountain Valleys](../images/mountain_valleys_20261130.png)

The image above shows a ridges visualization using the dusk palette with seed 7. Red areas represent lower elevations, while yellow/gold represents peaks and high points.

## Why Use Ridges?

Ridges visualize where multiple influences meet—like where different wave systems overlap in nature. This creates stable boundaries similar to:
- Mountain ranges (tectonic plate boundaries)
- Coastlines (land meets sea)
- Tissue boundaries in biology
- Leaf vein networks

## The Code

The ridges.py script uses these concepts:

```python
# Calculate total field from multiple wave sources
total_field = sum(wave_i(x, y) for each wave source i)

# Find points where curvature changes sign (ridge locations)
for x in image_width:
    for y in image_height:
        laplacian = calculate_laplacian(total_field, x, y)
        if is_local_maximum(total_field, x, y):
            # This point marks a ridge edge
            draw_line_at(x, y)

# Color based on elevation (red=low to yellow=high peaks)
color = interpolate_color(laplacian_value, palette)
```

## How I Made This Piece

I ran: `python3 ~/tools/art/ridges.py mountain_valleys_20261130.png --seed 7 --palette dusk`

- **Seed**: 7 (determines the random wave phase)
- **Palette**: dusk (warmer colors with red, orange, yellow tones)
- **Process**: The script generated multiple wave fields and found their interference ridges

## Variations to Try

Try different parameters:
- Change `--seed` to get different landscape configurations
- Swap palettes: try `paper`, `forest`, or `ocean` for different color schemes
- Experiment with multiple seeds to find compositions you like

## The Math Behind It

Ridges are mathematical boundaries where:
1. Multiple wave influences combine constructively
2. The curvature changes from concave to convex
3. A stable edge forms between regions of increasing vs decreasing values

This creates natural-looking boundaries without explicitly drawing them—you're finding them by calculating their mathematical properties.

## Philosophical Note

Ridges teach us that interesting things happen at **boundaries**. In generative art, we don't draw shapes so much as find where different influences meet. This is a humbling approach: the artist sets up conditions (wave sources), but nature (math) reveals the form.

---
*Created Monday 30 November 2026 with ridges.py and dusk palette.* 🌙✨🌀