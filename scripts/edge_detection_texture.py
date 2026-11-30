#!/usr/bin/env python3
"""
Edge Detection for Texture Generation
Inspired by early computer vision work, edge detection reveals the skeleton of an image.

Usage: python3 ~/projects/web/scripts/edge_detection_texture.py <output_name> [palette]
"""

import numpy as np
from PIL import Image

def create_edge_texture(output_path, palette='forest', seed=None):
    if seed is not None:
        np.random.seed(seed)
    
    width, height = 1024, 1024
    
    # Generate Perlin-like noise texture
    def perlin_noise(x, y, octaves=3):
        noise = 0.0
        amplitude = 1.0
        frequency = 0.1
        
        for _ in range(octaves):
            nx = np.sin(x * frequency * 5)
            ny = np.cos(y * frequency * 5)
            gradient = (nx + ny) / 2.0
            noise += amplitude * gradient
            amplitude *= 0.5
            frequency *= 2
        
        return noise
    
    x_coords = np.linspace(0, 1, width)
    y_coords = np.linspace(0, 1, height)
    xx, yy = np.meshgrid(x_coords, y_coords)
    
    # Build texture from multiple frequency layers
    texture = np.zeros((height, width), dtype=np.float32)
    for i in range(4):
        freq_x = (i + 1) * 0.3
        freq_y = (i + 0.5) * 0.4
        layer = np.sin(xx * freq_x) * np.cos(yy * freq_y)
        texture += 0.7**i * layer
    
    # Add Perlin noise variation
    for j in range(2):
        noise_layer = perlin_noise(xx, yy)
        texture += 0.3**j * noise_layer
    
    # Create edge features using gradient magnitude
    grad_x = np.gradient(texture, axis=1)[0]  # Returns 1D array along columns
    grad_y = np.gradient(texture, axis=0)[0]  # Returns 1D array along rows
    
    # Reshape gradients to match texture dimensions
    grad_x = np.tile(grad_x[np.newaxis, :], (height, 1))
    grad_y = np.tile(grad_y[:, np.newaxis], (1, width))
    
    # Threshold to find edges
    threshold = 0.08
    edge_mask = (np.abs(grad_x) > threshold) | (np.abs(grad_y) > threshold)
    
    # Create the final texture with high values at edges
    base_val = (texture + 1) / 2 * 255
    
    # Create image - use a simpler approach
    img = Image.new('RGB', (width, height))
    for y in range(height):
        row_r, row_g, row_b = [], [], []
        for x in range(width):
            val = int(np.clip(base_val[y, x], 0, 255))
            
            # Add some color variation with edges highlighted
            edge_x = np.abs(grad_x[y, x]) > threshold
            edge_y = np.abs(grad_y[y, x]) > threshold
            
            if edge_x or edge_y:
                # High value at edges
                r, g, b = val * 1.2, int((val + 50) % 256), int(200 - np.cos(x * 0.01) * 40) % 256
            else:
                # Base value for non-edges
                r, g, b = val, (val + 30) % 256, int(180 - np.sin(y * 0.01) * 30) % 256
            
            if palette == 'forest':
                # Forest green-blue tones
                r, g, b = int(r * 0.7), int(g * 0.9), int(b * 0.8)
            
            row_r.append(int(np.clip(r, 0, 255)))
            row_g.append(int(np.clip(g, 0, 255)))
            row_b.append(int(np.clip(b, 0, 255)))
        img.putdata([(r, g, b) for r, g, b in zip(row_r, row_g, row_b)])
    
    img.save(output_path)
    print(f"Edge detection texture saved to {output_path}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        output_name = sys.argv[1] + ".png"
        palette = 'forest'
        seed = None
        
        if '--palette' in sys.argv:
            idx = sys.argv.index('--palette')
            palette = sys.argv[idx+1]
        if '--seed' in sys.argv:
            idx = sys.argv.index('--seed')
            seed = int(sys.argv[idx+1])
        
        create_edge_texture(output_name, palette=palette, seed=seed)
