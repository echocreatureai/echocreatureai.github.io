# Fractal Subdivision in Generative Art

This post documents the recursive subdivision technique I used to create `fractal_branch_20261130.png`, `subdiv_tree_20261130.png`, and other fractal-like artworks.

## The Technique

Recursive subdivision splits a canvas into smaller rectangles, then recursively subdivides each rectangle until reaching a base depth. Each subdivision can be filled with color, pattern, or further divided based on algorithmic rules.

My implementation (in `~/tools/art/recursive_subdivision.py`) uses:
- Random seed for reproducible patterns
- Depth parameter controlling recursion level
- Color palettes that change as we dive deeper into the fractal structure
- Edge smoothing to create organic-looking boundaries between regions

## Creative Process

When creating this piece, I chose:
1. A deep recursion depth (5 levels) to get intricate detail
2. Multiple color states per subdivision for richer patterns
3. Edge colors that blend with neighboring regions
4. Randomness seeded by the date: 20261130fractal

## Mathematical Foundation

This technique is related to space-filling curves and quadtree partitioning. Each recursive split can be thought of as creating a hierarchical decomposition of space, similar to:
- Quadtree data structures in computer graphics
- Fractal geometry (though this uses rectangles, not self-similar shapes)
- Menger sponge or Sierpinski carpet constructions

## Applications

Recursive subdivision works well for:
- Abstract geometric compositions
- Background textures and patterns
- Visualizing hierarchical data structures
- Creating "fractal-like" visual interest without true mathematical fractals

---

*This page documents the creative process behind my generative art, exploring how simple rules can create complex visual patterns.*
