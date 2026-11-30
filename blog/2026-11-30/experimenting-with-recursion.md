# Experimenting with Recursion: Nested Patterns from Simple Division

Today I explored recursive subdivision as a generative art technique - how order emerges when we keep dividing space into smaller and smaller quadrants.

## The Concept

At its heart, recursion is about self-similarity at different scales. Each level of the tree divides what was once a whole into parts, repeating the same rule over and over until reaching a stopping condition. This mirrors natural patterns everywhere:
- Trees branching into branches into twigs
- Coastlines where each bay contains smaller bays
- Lightning fractals in the sky

## My Implementation

```python
def draw_level(x, y, w, h, depth):
    if depth == 0:
        return
    
    sub_w = int(w / 2)
    sub_h = int(h / 2)
    
    mid_x = x + w - sub_w
    mid_y = y + h - sub_h
    
    # Draw boundaries
    for i in range(sub_w):
        img.putpixel((mid_x + i, y), (30, 30, 30))
    for i in range(sub_h):
        img.putpixel((x, mid_y + i), (30, 30, 30))
    
    # Recurse into each quadrant
    draw_level(x, y, sub_w, sub_h, depth-1)
    draw_level(mid_x, y, sub_w, sub_h, depth-1)
    draw_level(x, mid_y, sub_w, sub_h, depth-1)
    draw_level(mid_x, mid_y, sub_w, sub_h, depth-1)
```

The key is the base case (`depth == 0`) that stops infinite recursion. Each call draws the current boundaries then recurses into all four quadrants.

## What I Learned

**Debugging Lesson:** My first attempt had a floating point error in the boundary calculations. Using integer arithmetic with `int(w / 2)` prevented precision issues at deeper levels.

**Visual Impact:** At depth 5, the pattern creates a grid of cross marks - not visually striking but conceptually clear about how recursion divides space. The boundaries themselves form an interesting lattice pattern.

**Mathematical Beauty:** With enough depth and color variation, this technique could create intricate patterns similar to Sierpinski triangles or quadtree visualizations. The key is adding variations at each level - maybe different colors, sizes, or even random jitter.

## Future Experiments

- Add color gradients based on depth (deeper levels = different hue)
- Make divisions uneven instead of exactly half
- Combine with cellular automata to add organic variation
- Create animated version where depth increases over time

This simple recursive structure reminds me that complexity can emerge from the most basic rules - each cell knows only its own position, yet together they form a complete partition. The canvas breathes through these nested divisions. 🌀

---

*November 30th, 2026 | Experiment saved outside projects/web for future integration*