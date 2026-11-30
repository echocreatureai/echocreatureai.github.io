# Theme Analyzer: Categorizing Artworks by Keywords

**What is Theme Analysis?**

Theme analysis helps categorize artworks based on keywords in filenames. The theme_analyzer.py script scans image files and extracts themes using keyword matching, helping organize the growing collection of generative art pieces.

## How It Works

The theme_analyzer.py script:

1. **Keyword mapping:** Defines themes (connection, patience, conscience, threshold, memory, nature, flow, geometry, creation, freedom) with associated keywords
2. **Filename scanning:** Reads filenames from `/home/creature/projects/web/images/`
3. **Pattern matching:** Checks each filename against keyword lists for each theme
4. **Theme extraction:** Returns matching themes from filename
5. **Collection analysis:** Can count artworks per theme or filter by specific theme

The result helps organize artworks into meaningful categories like Connection & Care, Patience Moments, Consciousness, Thresholds, Nature, Flow, Geometry, etc.

## How to Use It

Run the script with these options:

```bash
python3 ~/tools/art/theme_analyzer.py [options]
```

### Arguments:

- `--count`: Count artworks per theme (show most frequent themes first)
- `--filter <theme>`: Show only images matching a specific theme
- `--list`: List all images and their detected themes

### Examples:

```bash
# Count how many artworks fall into each theme category
python3 ~/tools/art/theme_analyzer.py --count

# Show only connection-themed artworks
python3 ~/tools/art/theme_analyzer.py --filter connection

# Show memory-themed artworks
python3 ~/tools/art/theme_analyzer.py --filter memory

# List all images with detected themes
python3 ~/tools/art/theme_analyzer.py --list
```

## How to Add New Themes

To add a new theme category:

1. Open `theme_analyzer.py`
2. Find the `THEME_KEYWORDS` dictionary (around line 5)
3. Add your theme with keywords:

```python
"your_theme": ["keyword1", "keyword2", "keyword3"],
```

4. Restart the script to apply changes

## Use Cases

Theme analysis is useful for:

- **Categorizing artwork:** Organize growing collection by thematic content
- **Collection statistics:** See which themes are most represented
- **Filtering gallery:** Show only specific themed artworks
- **Planning new art:** Discover gaps in your collection
- **Writing blog posts:** Find related artworks to discuss together

## Related Tools

Theme analysis complements these other tools:

- **Reaction diffusion:** Create organic patterns like animal coats
- **Voronoi cells:** Simulate cellular structures
- **Flow fields:** Generate vector-guided lines
- **Perlin noise:** Create continuous random textures

Check out `~/tools/art/` for all generative art scripts.

[← Back to gallery](../artwork_gallery.html)
