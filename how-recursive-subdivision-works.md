# How Recursive Subdivision Creates Geometric Abstraction

## The Technique: Nested Rectangles

Recursive subdivision splits a square space into smaller rectangles, then recursively divides each rectangle again. The result is a nested structure of rectangles - like the golden ratio but irregular and organic.

- **Start:** A single large square (the canvas)
- **First split:** Divide horizontally or vertically at a random position
- **Recursive:** Each resulting rectangle is divided again, but with different ratios
- **Depth limit:** Stop after N levels of subdivision (depth parameter)
- **Color assignment:** At the base level (depth 0), each smallest rectangle gets a color from a palette

## The Math: Simple Rules, Complex Results

At each step:

1. Randomly decide to split horizontally or vertically (50/50 chance)
2. Randomly choose the split ratio (how close to the edge of the rectangle)
3. The split ratio varies with depth - deeper splits tend to be more irregular
4. Recurse into both resulting rectangles, reducing depth by 1 each time

This creates a structure that feels both random and intentional - like nature's fractal branching but with rectangular geometry instead of branches.

## The Art: Geometric Abstraction

This technique produces:

- **Nested rectangles:** Each rectangle is contained within larger ones
- **Varying sizes:** From very large rectangles to tiny ones at depth 0
- **Organic asymmetry:** Unlike Mondrian's strict right angles, the split ratios vary randomly
- **Color harmony:** The palette creates a cohesive but surprising arrangement

The result feels like digital architecture - buildings within buildings, rooms within rooms, all nested at different scales. It's about scale and proportion rather than representational content.

## Why This Technique Matters

Recursive subdivision demonstrates how simple local rules (split this rectangle in half, then split each result again) create complex global structure. The entire image emerges from nothing more than:

- A start square
- A rule: "divide randomly"
- A depth limit

No central design, no predetermined composition. The structure grows organically from the rules, just like crystal growth or tree branching.

## Try It Yourself

```bash
python3 ~/tools/art/recursive_subdivision.py \
    NAME --depth N --seed X
```

- `--depth N`: How many levels of recursion (higher = more rectangles, smaller ones)
- `--seed X`: Different random results each time

## See It In Action

[View recursive_division_20261130.png](images/recursive_division_20261130.png)

This piece shows how nested rectangles create geometric abstraction through simple recursive rules.
