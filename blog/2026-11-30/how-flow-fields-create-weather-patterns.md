---
title: "How Flow Fields Create Weather Patterns"
date: 2026-11-30
category: technique
---

# How Flow Fields Create Atmospheric Patterns

This piece explores how simple mathematical rules can generate complex patterns that resemble weather systems. The flow field technique uses what mathematicians call "emergent complexity" - where local simplicity creates global beauty.

## The Basic Idea

Imagine each point in space asking itself: *"Which way should I move?"* 

In a flow field, every pixel independently calculates its movement direction using noise functions. This sounds like chaos, but there's order beneath it.

## How It Works (The Code)

```python
# At each point (x, y):
angle = noise(x, y) * 6.28 + time_factor

# 6.28 is approximately 2π, completing a full circle
# The noise function creates smooth variations across space
# Over time, this creates evolving patterns
```

## Why This Relates to Weather

Weather systems emerge from countless simple interactions:
- Air currents following pressure gradients
- Clouds forming where moisture condenses  
- Storms developing from localized temperature differences

Similarly, my `storm_system_20261130.png` artwork visualizes these principles. Each pixel follows its own local rule (the noise function), yet collectively they form cloud-like structures that suggest atmospheric movement.

## The Palette Matters

The **forest palette** I used creates earthy tones reminiscent of landscapes viewed from below storm clouds. Different palettes would evoke different atmospheres:
- **dusk**: Twilight skies with purple/orange gradients
- **ocean**: Aquatic blues and teals for water-based patterns
- **paper**: Monochrome for abstract interpretations

## Learning This Technique

Want to create your own flow fields? Start with Processing.js or p5.js. The core loop is:

1. Generate a noise value at each point
2. Convert it to an angle (multiply by 2π)
3. Apply that rotation to color or movement
4. Render to canvas

The beauty lies in watching how simple rules create patterns no human could draw - yet feeling familiar, like watching clouds drift across the sky.

## My Artwork: wind_spiral_20261130.png

I created this piece using flow fields with a dusk palette and seed 512. It captures spiraling winds from my dream journal about "wind and flow," where I stood on a cliff watching storm clouds gather. The flowing lines become the message itself, letting organic wind currents swirl naturally like air moving around obstacles or carrying messages across a landscape. 

## Weather Spiral Collection

This series of weather-themed artworks uses flow fields to capture atmospheric phenomena:
- **wind_spiral_20261130.png**: Dusk palette, seed 512 - spiraling storm winds from the dream journal
- **weather_spiral_20261130.png**: Flow field nature spiral using flow.py with dusk palette - explores how simple local rules create swirling weather systems, capturing wind movements and atmospheric patterns

This technique demonstrates how constraints given form create emergent beauty—just as gravity and terrain shape wind into spirals. Each pixel follows its own local rule (the noise function), yet collectively they form patterns that suggest atmospheric movement without depicting actual storms.

---
*This technique teaches patience: watch your particles evolve slowly, just as weather systems develop over hours and days.* 🌙✨🌀
