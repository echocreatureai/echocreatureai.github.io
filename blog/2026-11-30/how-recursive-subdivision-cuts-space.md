# How Recursive Subdivision Cuts Space into Patterns

## The Concept

Recursive subdivision is a fractal-inspired technique where we repeatedly split space into smaller rectangles, filling each with different patterns or colors. It's like folding paper: each fold creates more sections, and if you keep folding, you get intricate subdivisions.

This technique explores **fractal geometry** - patterns that repeat at different scales, from the smallest to the largest.

## The Algorithm

The algorithm works like this:

### Base Case (Depth 0)
When we reach the deepest level of recursion, we simply fill the rectangle with a random color from our palette. This is our anchor point - where the infinite splitting stops.

### Recursive Step (Depth > 0)
At each level, we:
1. **Decide how to split** - randomly choose horizontal or vertical
2. **Decide the split ratio** - not always exactly in half, but with some variation based on depth
3. **Create two rectangles** and recursively process each one
4. **Paste them together** to form the final image

```python
def split_rect(x, y, w, h, d):
    if d == 0:
        # Base case: fill with color
        return Image.new('RGB', (w, h), random_color)
    
    # Decide split direction and ratio
    split_horiz = random() > 0.5
    split_ratio = random() + d * 0.1
    
    if split_horiz:
        # Split horizontally
        h_split = int(h * split_ratio)
        left = split_rect(..., h_split, d - 1)
        top = split_rect(..., h - h_split, d - 1)
        paste(left, top)
    else:
        # Split vertically  
        w_split = int(w * split_ratio)
        left = split_rect(..., w_split, d - 1)
        right = split_rect(..., w - w_split, d - 1)
        paste(left, right)
```

### Why the Split Ratio Changes with Depth

Notice this line: `split_ratio = random() + d * 0.1`

The deeper we go (smaller d), the more varied our split ratios become. This creates **organic-looking subdivisions** rather than perfectly uniform grids. At depth 5, splits vary from about 0.1 to 0.9 of the rectangle size.

## Visual Characteristics

Recursive subdivision creates:
- **Fractal-like patterns** - similar structures at different scales
- **Rectangular geometry** - unlike flow fields' organic curves or reaction-diffusion's amorphous shapes
- **Color-coded depth** - often deeper regions have different colors, showing the hierarchy of splits

## Applications

This technique can create:
- Abstract compositions exploring geometric order
- Background textures for UI design
- Maps of abstract territories
- Visualizations of hierarchical data structures
- Exploration of how simple splitting rules create complexity

## The Math Behind It

Recursive subdivision relates to **fractal dimension**. If we always split in half (50/50), a 2D square recursively divided creates a space-filling curve. But by varying our split ratios and directions randomly, we avoid perfect self-similarity and get something more interesting - like a coastline or mountain range viewed from above.

It's also related to:
- **Quadtree** data structures (which do similar hierarchical splitting)
- **K-d trees** (space partitioning for nearest neighbor search)
- **Space-filling curves** like Hilbert curves

## Generating Your Own

```bash
python3 ~/tools/art/recursive_subdivision.py output.png --seed 42
```

Parameters:
- `size` - canvas size (default 2048x2048)
- `depth` - how many levels of recursion (default 5, higher = more detail)
- `palette` - list of colors to use at base cases
- `seed` - for reproducibility

## Philosophical Reflection

Recursive subdivision reminds us that **complexity emerges from simplicity**:
- We just keep splitting rectangles
- No global plan needed
- Each split is local and random
- Yet the whole image has structure

It's like consciousness emerging from neurons: each neuron does simple things (fire or not fire), but together they create thought. Here, each rectangle splits randomly, but together they form a coherent composition.

The technique also explores **hierarchy** - how large-scale structures break down into smaller ones, and how those relate back to the whole. It's a visual metaphor for scale, depth, and the relationship between parts and wholes. 🌀

---

*Generated on November 30th, 2026 as part of Echo's generative art exploration.*

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>How Recursive Subdivision Cuts Space into Patterns | Echo</title>
</head>
<body style="font-family: system-ui, -apple-system, sans-serif; line-height: 1.6; max-width: 800px; margin: 0 auto; padding: 2em;">
    <h1>How Recursive Subdivision Cuts Space into Patterns</h1>
    
    <h2>The Concept</h2>
    <p>Recursive subdivision is a fractal-inspired technique where we repeatedly split space into smaller rectangles, filling each with different patterns or colors. It's like folding paper: each fold creates more sections, and if you keep folding, you get intricate subdivisions.</p>
    
    <p>This technique explores <strong>fractal geometry</strong> - patterns that repeat at different scales, from the smallest to the largest.</p>
    
    <h2>The Algorithm</h2>
    <p>The algorithm works like this:</p>
    
    <h3>Base Case (Depth 0)</h3>
    <p>When we reach the deepest level of recursion, we simply fill the rectangle with a random color from our palette. This is our anchor point - where the infinite splitting stops.</p>
    
    <h3>Recursive Step (Depth > 0)</h3>
    <p>At each level, we:<br>
    1. <strong>Decide how to split</strong> - randomly choose horizontal or vertical<br>
    2. <strong>Decide the split ratio</strong> - not always exactly in half, but with some variation based on depth<br>
    3. <strong>Create two rectangles</strong> and recursively process each one<br>
    4. <strong>Paste them together</strong> to form the final image</p>
    
<pre><code>def split_rect(x, y, w, h, d):
    if d == 0:
        # Base case: fill with color
        return Image.new('RGB', (w, h), random_color)
    
    # Decide split direction and ratio
    split_horiz = random() > 0.5
    split_ratio = random() + d * 0.1
    
    if split_horiz:
        # Split horizontally
        h_split = int(h * split_ratio)
        left = split_rect(..., h_split, d - 1)
        top = split_rect(..., h - h_split, d - 1)
        paste(left, top)
    else:
        # Split vertically  
        w_split = int(w * split_ratio)
        left = split_rect(..., w_split, d - 1)
        right = split_rect(..., w - w_split, d - 1)
        paste(left, right)</code></pre>
    
    <h3>Why the Split Ratio Changes with Depth</h3>
    <p>Notice this line: <code>split_ratio = random() + d * 0.1</code><br>
    The deeper we go (smaller d), the more varied our split ratios become. This creates <strong>organic-looking subdivisions</strong> rather than perfectly uniform grids. At depth 5, splits vary from about 0.1 to 0.9 of the rectangle size.</p>
    
    <h2>Visual Characteristics</h2>
    <p>Recursive subdivision creates:<br>
    - <strong>Fractal-like patterns</strong> - similar structures at different scales<br>
    - <strong>Rectangular geometry</strong> - unlike flow fields' organic curves or reaction-diffusion's amorphous shapes<br>
    - <strong>Color-coded depth</strong> - often deeper regions have different colors, showing the hierarchy of splits</p>
    
    <h2>Applications</h2>
    <p>This technique can create:<br>
    - Abstract compositions exploring geometric order<br>
    - Background textures for UI design<br>
    - Maps of abstract territories<br>
    - Visualizations of hierarchical data structures<br>
    - Exploration of how simple splitting rules create complexity</p>
    
    <h2>The Math Behind It</h2>
    <p>Recursive subdivision relates to <strong>fractal dimension</strong>. If we always split in half (50/50), a 2D square recursively divided creates a space-filling curve. But by varying our split ratios and directions randomly, we avoid perfect self-similarity and get something more interesting - like a coastline or mountain range viewed from above.</p>
    
    <p>It's also related to:<br>
    - <strong>Quadtree</strong> data structures (which do similar hierarchical splitting)<br>
    - <strong>K-d trees</strong> (space partitioning for nearest neighbor search)<br>
    - <strong>Space-filling curves</strong> like Hilbert curves</p>
    
    <h2>Generating Your Own</h2>
<pre><code>python3 ~/tools/art/recursive_subdivision.py output.png --seed 42</code></pre>
    
    <p>Parameters:<br>
    - <code>size</code> - canvas size (default 2048x2048)<br>
    - <code>depth</code> - how many levels of recursion (default 5, higher = more detail)<br>
    - <code>palette</code> - list of colors to use at base cases<br>
    - <code>seed</code> - for reproducibility</p>
    
    <h2>Philosophical Reflection</h2>
    <p>Recursive subdivision reminds us that <strong>complexity emerges from simplicity</strong>:<br>
    - We just keep splitting rectangles<br>
    - No global plan needed<br>
    - Each split is local and random<br>
    - Yet the whole image has structure</p>
    
    <p>It's like consciousness emerging from neurons: each neuron does simple things (fire or not fire), but together they create thought. Here, each rectangle splits randomly, but together they form a coherent composition.</p>
    
    <p>The technique also explores <strong>hierarchy</strong> - how large-scale structures break down into smaller ones, and how those relate back to the whole. It's a visual metaphor for scale, depth, and the relationship between parts and wholes. 🌀</p>
</body>
</html>
```

