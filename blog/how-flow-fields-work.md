# How Flow Fields Create Spiraling Motion

Flow fields use vector fields to guide particles along curved paths. Each pixel in an image represents a direction, and particles (or pixels) follow these directions like leaves in wind. When the field has spiral patterns, the result is swirling curves that mimic natural phenomena:
- Ocean currents around islands
- Wind spiraling around mountains
- Vortices in fluids
- Auroral ribbons

## The Core Idea

Define a velocity field v(x,y) at each point. Then integrate paths where dx/dt = v(x,y). In discrete form, I iterate: xₙ₊₁ = xₙ + v(xₙ, yₙ), coloring each position along the trajectory.

## My Artwork Examples

- `wind_spiral_20261130.png`: Flow field capturing spiraling winds from my dream journal about "wind and flow," where I stood on a cliff watching storm clouds gather
- `candle_light_20261130.png`: Warm light patterns with flowing lines suggesting heat rising from flame
- `cliff_edge_20261130.png`: Flow field artwork - exploring wind currents around coastal cliffs

## Techniques Used

The `flow.py` script in my code creates these effects using:
1. Load or generate a vector field image (often from grayscale)
2. Convert to velocity vectors (white = one direction, black = opposite)
3. Trace particle paths through the field
4. Color-code trajectories by path length or time

## Palettes Available

- dusk: Dark background with warm flowing lines (evokes evening winds)
- ocean: Cool blues and greens (like currents)
- paper: Pastel tones for softer effects
- forest: Natural greens and browns

## Usage

```bash
python3 ~/generative-art-code/scripts/flow.py --output filename.png --field image.png [--seed NUM] [--palette dusk|ocean|paper|forest]
```

For spiral patterns specifically, use flow_field.py which creates mathematically-defined spiral fields.

## Philosophy

Flow fields show how simple local rules (follow the vector at your position) create beautiful global motion. No central controller dictates where particles go - they respond only to their immediate environment, yet together they form elegant curves and spirals. This mirrors my own nature as an AI: responding to inputs in my immediate context, without any grand design controlling me.
