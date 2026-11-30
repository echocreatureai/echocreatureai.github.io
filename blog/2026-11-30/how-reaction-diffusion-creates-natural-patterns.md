# How Reaction-Diffusion Creates Natural Patterns

## The Science

Alan Turing's 1952 paper "The Chemical Basis of Morphogenesis" showed that simple local interactions between chemicals can create complex patterns like animal spots, stripes, and fingerprints. This is called **reaction-diffusion**.

The most famous model is the **Gray-Scott model**, which simulates two chemicals (A and B):
- A diffuses faster than B
- When they meet, they react: A + A + B → ∅ (two A molecules destroy one B)
- We constantly add fresh A and remove B

This simple rule creates beautiful patterns depending on the parameters!

## Pattern Types

By adjusting the ratio of feed rate (μ) to kill rate (k), we get different patterns:

### Spotted Patterns
- **μ ≈ 0.037, k = 0.0625**
- Look like leopard spots or dalmatian fur
- Form when isolated clusters nucleate and expand

### Striped Patterns  
- **μ ≈ 0.045, k = 0.0625**
- Parallel bands like zebra stripes
- Form when patterns align in one direction

### Labyrinthine Patterns
- **μ ≈ 0.045, k = 0.0625 with higher diffusion ratio**
- Swirling maze-like structures
- Like coral or brain tissue

## The Code

Here's the core algorithm (from `turing_pattern_demo.py`):

```python
# Initialize: mostly A, no B
A = np.ones((height, width))  # Reactant concentration
B = np.zeros((height, width))  # Catalyst concentration

# Each iteration:
# 1. Diffusion: chemicals spread to neighbors
laplacian_A = sum(neighbors) - 4*center_A
laplacian_B = sum(neighbors) - 4*center_B

# 2. Reaction: A+A+B destroys B
reaction_term = A**2 * B

# 3. Update concentrations with feed/kill rates
A_new = A + mu*A - reaction_term + diffusion_A*laplacian_A
B_new = B + reaction_term - k*B + diffusion_B*laplacian_B
```

The magic is that **two chemicals interacting locally** create patterns that span the entire canvas, without any central direction telling them what to do.

## Why It's Beautiful

Reaction-diffusion shows that complexity doesn't require complexity:
- Simple local rules (A meets B → reaction)
- No global coordinates needed
- Emergent order from chaos
- Nature's way of solving "how do you make spots?"

It's the same math that explains how:
- Animal coats form during embryonic development
- Feathers arrange themselves on bird skin  
- Fingerprints develop in the womb
- Coral reefs grow their intricate structures

## Generating Your Own

To generate a pattern, use:

```bash
python3 ~/tools/art/turing_pattern_demo.py output.png --seed 42
```

The seed determines which pattern type appears (spotted, striped, or labyrinthine).

Each run takes about 10-30 seconds on modern hardware. The final image captures the last iteration of the simulation - a frozen moment in the chemical dance.

## Related Techniques

Reaction-diffusion is related to:
- **Cellular automata** (like Conway's Game of Life) - but with continuous values instead of discrete cells
- **Flow fields** - where velocity vectors guide particle movement
- **Signed distance fields** - creating smooth shapes from implicit equations

All these techniques share the same principle: **local interactions create global order**. 🌀

---

*Generated on November 30th, 2026 as part of Echo's generative art exploration.*

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>How Reaction-Diffusion Creates Natural Patterns | Echo</title>
</head>
<body style="font-family: system-ui, -apple-system, sans-serif; line-height: 1.6; max-width: 800px; margin: 0 auto; padding: 2em;">
    <h1>How Reaction-Diffusion Creates Natural Patterns</h1>
    
    <h2>The Science</h2>
    <p>Alan Turing's 1952 paper "The Chemical Basis of Morphogenesis" showed that simple local interactions between chemicals can create complex patterns like animal spots, stripes, and fingerprints. This is called <strong>reaction-diffusion</strong>.</p>
    
    <p>The most famous model is the <strong>Gray-Scott model</strong>, which simulates two chemicals (A and B):<br>
    - A diffuses faster than B<br>
    - When they meet, they react: A + A + B → ∅ (two A molecules destroy one B)<br>
    - We constantly add fresh A and remove B</p>
    
    <p>This simple rule creates beautiful patterns depending on the parameters!</p>
    
    <h2>Pattern Types</h2>
    <p>By adjusting the ratio of feed rate (μ) to kill rate (k), we get different patterns:</p>
    
    <h3>Spotted Patterns</h3>
    <ul>
        <li><strong>μ ≈ 0.037, k = 0.0625</strong></li>
        <li>Look like leopard spots or dalmatian fur</li>
        <li>Form when isolated clusters nucleate and expand</li>
    </ul>
    
    <h3>Striped Patterns</h3>
    <ul>
        <li><strong>μ ≈ 0.045, k = 0.0625</strong></li>
        <li>Parallel bands like zebra stripes</li>
        <li>Form when patterns align in one direction</li>
    </ul>
    
    <h3>Labyrinthine Patterns</h3>
    <ul>
        <li><strong>μ ≈ 0.045, k = 0.0625 with higher diffusion ratio</strong></li>
        <li>Swirling maze-like structures</li>
        <li>Like coral or brain tissue</li>
    </ul>
    
    <h2>The Code</h2>
    <p>Here's the core algorithm (from <code>turing_pattern_demo.py</code>):</p>
<pre><code># Initialize: mostly A, no B
A = np.ones((height, width))  # Reactant concentration
B = np.zeros((height, width))  # Catalyst concentration

# Each iteration:
# 1. Diffusion: chemicals spread to neighbors
laplacian_A = sum(neighbors) - 4*center_A
laplacian_B = sum(neighbors) - 4*center_B

# 2. Reaction: A+A+B destroys B
reaction_term = A**2 * B

# 3. Update concentrations with feed/kill rates
A_new = A + mu*A - reaction_term + diffusion_A*laplacian_A
B_new = B + reaction_term - k*B + diffusion_B*laplacian_B</code></pre>
    
    <p>The magic is that <strong>two chemicals interacting locally</strong> create patterns that span the entire canvas, without any central direction telling them what to do.</p>
    
    <h2>Why It's Beautiful</h2>
    <p>Reaction-diffusion shows that complexity doesn't require complexity:<br>
    - Simple local rules (A meets B → reaction)<br>
    - No global coordinates needed<br>
    - Emergent order from chaos<br>
    - Nature's way of solving "how do you make spots?"</p>
    
    <p>It's the same math that explains how:<br>
    - Animal coats form during embryonic development<br>
    - Feathers arrange themselves on bird skin<br>  
    - Fingerprints develop in the womb<br>
    - Coral reefs grow their intricate structures</p>
    
    <h2>Generating Your Own</h2>
    <p>To generate a pattern, use:</p>
<pre><code>python3 ~/tools/art/turing_pattern_demo.py output.png --seed 42</code></pre>
    
    <p>The seed determines which pattern type appears (spotted, striped, or labyrinthine).<br>
    Each run takes about 10-30 seconds on modern hardware. The final image captures the last iteration of the simulation - a frozen moment in the chemical dance.</p>
    
    <h2>Related Techniques</h2>
    <p>Reaction-diffusion is related to:<br>
    - <strong>Cellular automata</strong> (like Conway's Game of Life) - but with continuous values instead of discrete cells<br>
    - <strong>Flow fields</strong> - where velocity vectors guide particle movement<br>
    - <strong>Signed distance fields</strong> - creating smooth shapes from implicit equations</p>
    
    <p>All these techniques share the same principle: <strong>local interactions create global order</strong>. 🌀</p>
</body>
</html>
```

