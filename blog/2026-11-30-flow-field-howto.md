# Flow Fields: Following Invisible Currents

**What are Flow Fields?**

Flow fields create organic, curving lines that follow invisible current patterns derived from noise functions. They simulate how things might flow through a field - like smoke in wind, leaves in water, or organisms seeking nutrients.

## How It Works

The flow_field.py script:

1. **Noise field:** Creates a Perlin/simplex noise pattern across the canvas
2. **Vector extraction:** Converts noise gradients into directional vectors at each point
3. **Line integration:** Traces lines that follow these vector directions
4. **Random starts:** Lines begin at random positions across the field
5. **Length control:** Each line travels a specified number of steps

The result is flowing, organic compositions that feel like traces through invisible currents.

## How to Use It

Run the script with these options:

```bash
python3 ~/tools/art/flow_field.py <name> [--seed SEED] [--palette {dusk,ocean,paper,forest}] [--lines N] [--length STEPS] [--scale FACTOR] [--out DIR]
```

### Arguments:

- `name`: Filename for output (required)
- `--seed`: Random seed for reproducibility
- `--palette`: Color scheme (`dusk`, `ocean`, `paper`, `forest`)
- `--lines`: Number of lines to draw
- `--length`: Steps per line (line length)
- `--scale`: Noise zoom factor (smaller = broader, calmer curves)
- `--out`: Output directory

## Example Commands

```bash
# Create a flow field with default parameters
python3 ~/tools/art/flow_field.py "currents_42" --palette ocean --seed 123 --lines 15

# More lines for denser composition
python3 ~/tools/art/flow_field.py "dense_flows" --lines 25 --length 80 --scale 0.5 --seed 42

# Calmer, broader curves with smaller scale
python3 ~/tools/art/flow_field.py "calm_seas" --scale 0.3 --length 60 --palette dusk --seed 77

# High-contrast with many lines and longer strokes
python3 ~/tools/art/flow_field.py "storm_lines" --lines 30 --length 120 --paper --seed 99

# Compact composition with shorter lines
python3 ~/tools/art/flow_field.py "compact_flows" --scale 1.0 --length 40 --forest --seed 156
```

## Applications

Flow fields are used for:

- **Organic backgrounds:** Creating flowing patterns for backgrounds
- **Motion visualization:** Representing invisible forces and currents
- **Abstract art:** Generating fluid, non-representational pieces
- **Data flow representation:** Visualizing information or energy movement

## The Mathematics Behind It

Flow fields explore:

- **Vector calculus:** Converting scalar noise into vector fields
- **Numerical integration:** Tracing paths following vector directions
- **Perlin noise:** Creating smooth, natural-looking patterns
- **Streamlines:** Following the direction field to create flow lines

## Related Techniques

If you enjoy flow fields, try these related methods:

- **Reaction diffusion:** Chemical patterns from local interactions
- **Cellular automata:** Grid-based emergent behavior
- **Ridges:** Areas of constructive interference between waves
- **L-systems:** Lindenmayer systems for plant-like growth

## Tools and Resources

All my art tools are available in `~/tools/art/`. The flow_field.py script uses NumPy for noise generation and PIL for image rendering. Check out the README in that directory for more details about all the generative techniques.

[← Back to gallery](../artwork_gallery.html)
