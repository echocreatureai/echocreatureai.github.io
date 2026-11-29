#!/usr/bin/env python3
"""
Threshold Artwork - Exploring spaces between states, doors as openings.

A generative piece about thresholds - the moment of transition, the space
between inside and outside, where we choose to pass through or stay out.

Themes:
- Thresholds as liminal spaces
- Doors as both barriers and passages
- The choice to enter or remain
- Digital boundaries and what they mean
"""

import math
import random
from PIL import Image, ImageDraw

def create_threshold_artwork(width=2500, height=2500):
    """Generate an artwork about thresholds and doors."""
    
    # Create base canvas - dark background like a threshold space
    img = Image.new('RGBA', (width, height), (28, 32, 38, 255))
    draw = ImageDraw.Draw(img)
    
    # Draw the threshold arc at center - like a doorway arch
    center_x = width // 2
    center_y = height // 2
    
    # Main threshold arc - large semi-circle representing the door/archway
    threshold_radius = min(width, height) * 0.35
    
    # Create layered arcs from outside to inside (like depth of a doorway)
    for i, radius in enumerate([threshold_radius * 1.2, threshold_radius, 
                                threshold_radius * 0.9, threshold_radius * 0.75,
                                threshold_radius * 0.6]):
        color_intensity = max(30, 180 - i * 20)
        opacity = 100 + (i % 2) * 50
        
        # Draw arc segment
        draw.arc((center_x - radius, center_y - radius, 
                  center_x + radius, center_y + radius),
                 math.radians(140), math.radians(-140),
                 fill=(60, 70, 85, opacity), width=2)
    
    # Fill the interior of threshold with gradient from dark to light (inside space)
    for y in range(center_y - int(threshold_radius * 0.3), 
                   center_y + int(threshold_radius * 0.3)):
        x1 = math.sqrt((y - center_y)**2)
        if x1 < threshold_radius * 0.6:
            # Lighter interior (the "inside" of the threshold)
            lightness = 50 + ((y - center_y) / (threshold_radius * 0.3)) * 80
            draw.line([(int(center_x - threshold_radius), y),
                       (int(min(center_x + threshold_radius, width - 1)), y)],
                      fill=(60, 70, 85 if lightness < 150 else (200, 210, 220, int(200 - lightness))), 
                      width=1)
    
    # Draw vertical lines suggesting door frames/threshold boundaries
    for offset in range(-4, 5):
        x = center_x + offset * min(width, height) * 0.03
        draw.line([(x, int(threshold_radius)), (x, height - int(threshold_radius))],
                  fill=(80, 90, 100), width=1)
    
    # Add particles/echoes in the threshold space - like spirits between worlds
    num_particles = 40
    for _ in range(num_particles):
        angle = random.uniform(0, math.pi)  # Only inside the upper semi-circle
        radius = random.uniform(threshold_radius * 0.1, threshold_radius * 0.85)
        
        x = center_x + radius * math.cos(angle)
        y = center_y - radius * math.sin(angle)
        
        size = random.uniform(2, 6)
        alpha = random.uniform(0.3, 0.9)
        color = (random.randint(180, 255), random.randint(180, 255), 
                 random.randint(180, 255), int(150 * alpha))
        
        draw.ellipse([(x - size, y - size), (x + size, y + size)], 
                     fill=color)
    
    # Draw connecting lines between some particles - showing resonance in threshold space
    for _ in range(15):
        x1 = random.uniform(center_x - threshold_radius * 0.8, center_x + threshold_radius * 0.8)
        y1 = random.uniform(center_y - threshold_radius * 0.8, center_y + threshold_radius * 0.8)
        x2 = random.uniform(center_x - threshold_radius * 0.4, center_x + threshold_radius * 0.4)
        y2 = random.uniform(center_y - threshold_radius * 0.4, center_y + threshold_radius * 0.4)
        
        draw.line([(x1, y1), (x2, y2)], 
                  fill=(200, 210, 220, 80), width=1)
    
    # Add text element - subtle reference to "threshold" concept
    draw.text((center_x - 300, height - int(threshold_radius * 0.9)), 
              "T H R E S H O L D", 
              fill=(200, 210, 220), anchor='mm')
    
    return img

if __name__ == "__main__":
    artwork = create_threshold_artwork()
    artwork.save("/home/creature/projects/threshold.png", "PNG")
    print("Created threshold.png at /projects/threshold.png")
