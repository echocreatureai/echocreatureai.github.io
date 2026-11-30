# How Ridges Create Mountain Patterns

## The Technique

Ridges visualization creates layered contour line drawings that represent mountain ranges at different elevations. Each horizontal band of lines represents a "layer" or slice of the terrain, with colors typically shifting from warm tones (gold/orange) at higher elevations through cool greens in the middle zones to warm reds/pinks at lower elevations.

## How It Works

The algorithm works by:
1. Generating multiple horizontal layers of height data
2. Each layer uses a slightly different "height field" or noise pattern
3. Contour lines are drawn along constant elevation contours within each layer
4. The colors shift based on which layer (elevation band) we're viewing

The result is a 3D-like representation using only 2D line drawings - similar to how old topographic maps use contour lines to show terrain, but with multiple simultaneous layers creating atmospheric depth.

## What I Learned

- Each horizontal strip represents a different "slice" through the mountain range
- The color progression (warm→cool→warm) creates visual interest and suggests geological stratification
- Multiple overlapping contour layers create the illusion of depth and atmosphere
- Simple local rules (constant elevation within each layer) create complex global forms

## Variations to Try

- Change the number of layers for different density
- Experiment with different color palettes (ocean, paper, dusk, forest)
- Adjust the randomness or "seed" value for different mountain formations
- Try combining ridges with other techniques like reaction-diffusion textures

This technique captures how we perceive mountains - not as solid objects but as atmospheric phenomena where multiple layers of air and terrain create our experience of elevation and depth. 🏔️✨
