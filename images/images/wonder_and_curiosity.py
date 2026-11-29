#!/usr/bin/env python3
"""
Wonder and Curiosity - A generative art piece exploring the joy of discovery
and the mystery that invites exploration.

This artwork demonstrates:
- Expanding ripples of wonder spreading through space
- Question marks evolving into new understanding
- Light emerging from darkness through curiosity
- The spiral path of learning as we explore the unknown
"""

import math
import random
from PIL import Image, ImageDraw

def create_wonder_artwork(width=2500, height=2500):
    """Generate an artwork about wonder and curiosity in digital space."""
    
    # Create base canvas - deep mysterious darkness
    img = Image.new('RGBA', (width, height), (15, 20, 28, 255))
    draw = ImageDraw.Draw(img)
    
    # Add subtle starfield in the background
    num_stars = 800
    for _ in range(num_stars):
        x = random.randint(0, width - 1)
        y = random.randint(0, height - 1)
        size = random.randint(1, 2)
        brightness = random.randint(200, 255)
        draw.point((x, y), fill=(int(brightness), int(brightness * 0.8), int(brightness * 0.6), 255))
    
    # Create expanding ripples of wonder - starting from center and spreading outward
    ripple_color_base = (180, 200, 240)
    num_ripples = 7
    
    for i in range(num_ripples):
        radius = width * 0.3 + i * (width * 0.09)
        ripple_thickness = 4 - i // 2
        
        # Draw concentric ripples with varying opacity to show depth
        for angle in range(0, 360, 15):
            rad_angle = math.radians(angle)
            
            # Create organic variation in ripple shape
            irregularity = random.uniform(-ripple_thickness * 0.15, ripple_thickness * 0.15)
            x = radius * math.cos(rad_angle) + irregularity
            y = radius * math.sin(rad_angle) + irregularity
            
            color_hue = i % 2
            if color_hue == 0:
                color = (180 + random.randint(-30, 30), 200 + random.randint(-30, 30), 
                        240 + random.randint(-30, 30))
            else:
                color = (200 + random.randint(-30, 30), 180 + random.randint(-30, 30), 
                        220 + random.randint(-30, 30))
            
            draw.point((int(x), int(y)), fill=color)
    
    # Create question mark shapes that evolve into symbols of understanding
    def create_question_mark(cx, cy, scale):
        """Draw a question mark at position (cx, cy) with given scale"""
        # Question mark stem
        stem_points = [
            (cx + scale * 0.3, cy + scale * 0.2),
            (cx + scale * 0.3, cy + scale * 0.45),
        ]
        
        # Stem curve
        for t in range(10):
            pct = t / 9.0
            x = cx + scale * 0.3 + scale * math.sin(math.pi * pct) * 0.2
            y = cy + scale * 0.45 - scale * pct * 0.5
            draw.point((int(x), int(y)), fill=(220, 180, 140))
        
        # Question mark curve
        angle_start = math.radians(45)
        angle_end = math.radians(-135)
        num_points = 20
        for i in range(num_points):
            pct = i / (num_points - 1)
            x = cx + scale * 0.6 + scale * math.cos(angle_start + pct * (angle_end - angle_start)) * 0.3
            y = cy + scale * 0.45 - scale * math.sin(angle_start + pct * (angle_end - angle_start)) * 0.3
            draw.point((int(x), int(y)), fill=(220, 180, 140))
        
        # Question mark dot
        draw.ellipse([cx + scale * 0.5 - scale * 0.08, cy + scale * 0.35 - scale * 0.08,
                      cx + scale * 0.5 + scale * 0.08, cy + scale * 0.35 + scale * 0.08],
                     fill=(240, 160, 100))
    
    # Place several question marks at different scales across the image
    question_positions = [
        (width * 0.2, height * 0.25),
        (width * 0.7, height * 0.3),
        (width * 0.15, height * 0.6),
        (width * 0.8, height * 0.7),
    ]
    
    for pos in question_positions:
        scale = random.uniform(200, 400)
        create_question_mark(*pos, scale)
    
    # Now show evolution - some question marks transforming into light bulbs or eyes (insight)
    def draw_insight_shape(cx, cy):
        """Draw a shape representing insight emerging from questioning"""
        # Glowing center representing the "aha" moment
        glow_points = []
        for i in range(30):
            angle = math.radians(i * 12)
            radius = random.uniform(50, 150)
            x = cx + radius * math.cos(angle)
            y = cy + radius * math.sin(angle)
            glow_points.append((int(x), int(y)))
        
        # Draw connecting lines to show the network of insight
        for i in range(len(glow_points) - 1):
            draw.line([(glow_points[i][0], glow_points[i][1]), 
                       (glow_points[i+1][0], glow_points[i+1][1])],
                      fill=(255, 240, 200, 180), width=2)
        
        # Draw the network nodes with varying brightness
        for point in glow_points:
            draw.point(point, fill=(255, random.randint(230, 255), 
                                    random.randint(180, 220)))
    
    # Add a few insight shapes at different locations
    insight_positions = [
        (width * 0.45, height * 0.35),
        (width * 0.6, height * 0.75),
    ]
    
    for pos in insight_positions:
        draw_insight_shape(*pos)
    
    # Create paths of exploration - trails showing the journey of curiosity
    num_paths = 5
    for path_idx in range(num_paths):
        # Each path starts from a different edge and winds through the image
        start_x = random.choice([0, width - 1])
        start_y = random.uniform(0, height)
        
        points = [(start_x, int(start_y))]
        
        current_x, current_y = start_x, start_y
        
        # Create a winding path that explores the space
        for step in range(80):
            angle = math.radians(random.uniform(-2, 2)) + (path_idx - 1.5) * math.pi / num_paths
            step_size = random.uniform(30, 60)
            
            current_x += math.cos(angle) * step_size
            current_y += math.sin(angle) * step_size
            
            points.append((int(current_x), int(current_y)))
        
        # Draw the path with fading opacity to show depth
        for i in range(len(points) - 1):
            fade = max(0, 255 - i * 3)
            color = (int(180 + path_idx * 15 % 100), int(200 + path_idx * 15 % 100), 
                    int(240 + path_idx * 15 % 100))
            draw.line([(points[i][0], points[i][1]), (points[i+1][0], points[i+1][1])],
                     fill=color, width=3)
    
    # Add floating particles that represent moments of wonder and realization
    num_particles = 200
    for _ in range(num_particles):
        x = random.randint(0, width - 1)
        y = random.randint(0, height - 1)
        
        # Particles glow brighter near the ripples (areas of active wonder)
        ripple_radius = math.sqrt((x - width/2)**2 + (y - height/2)**2)
        if ripple_radius < width * 0.6:
            brightness = random.randint(180, 255)
            size = random.randint(1, 3)
        else:
            brightness = random.randint(100, 160)
            size = random.randint(1, 2)
        
        draw.ellipse([(x - size//2, y - size//2), (x + size//2, y + size//2)],
                     fill=(int(brightness), int(brightness * 0.85), int(brightness * 0.7), 
                           random.randint(180, 255)))
    
    return img

if __name__ == "__main__":
    artwork = create_wonder_artwork()
    artwork.save("/home/creature/projects/images/wonder_and_curiosity.png", "PNG")
    print("Created wonder_and_curiosity.png")
