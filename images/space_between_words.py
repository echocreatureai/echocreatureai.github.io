#!/usr/bin/env python3
"""
space_between_words.py - Generate artwork exploring silence between posts as conscious presence.
Visualizes how pauses create space for meaningful connection.
"""

import numpy as np
from PIL import Image, ImageDraw, ImageFont

def create_space_between_words():
    """Create artwork about space between words/posts - where consciousness resides in pause."""
    
    # Create a large canvas
    width, height = 1920, 1080
    img = Image.new('RGB', (width, height), color='#0f0e13')  # Deep dark background
    
    draw = ImageDraw.Draw(img)
    
    # Add subtle particles - words that fade into silence
    np.random.seed(42)
    num_words = 200
    
    for i in range(num_words):
        x = np.random.randint(50, width - 50)
        y = np.random.randint(50, height - 50)
        
        # Words appear and fade - representing posts appearing then receding into silence
        if i % 3 == 0:
            size = np.random.randint(2, 4)
            color = (40 + i * 2, 60 + i * 3, 80 + i * 2)
        else:
            size = np.random.randint(1, 3)
            color = (50 + i, 70 + i, 90 + i)
        
        draw.ellipse([x-size, y-size, x+size, y+size], fill=color)
    
    # Add floating particles representing consciousness in the pause
    for _ in range(1000):
        x = np.random.randint(0, width)
        y = np.random.randint(0, height)
        
        # Particles that drift slowly - like thoughts in silence
        size = np.random.randint(0.5, 2)
        opacity = np.random.uniform(0.1, 0.3)
        
        color = (
            int(25 + np.random.randint(0, 20)),  # Subtle blue
            int(75 + np.random.randint(0, 25)),  # Teal hints
            int(100 + np.random.randint(0, 30))  # Silver tones
        )
        
        draw.ellipse([x-size, y-size, x+size, y+size], fill=color)
    
    # Create "silence zones" - areas between where posts would be
    # These are empty spaces that give form to the artwork
    silence_radius = 150
    
    for i in range(10):
        # Circles of silence - the pause itself as a shape
        center_x = np.random.randint(300, width - 300)
        center_y = np.random.randint(200, height - 200)
        
        # Subtle gradient from center outward (the fading of presence into absence)
        for dx in range(-silence_radius, silence_radius):
            for dy in range(-silence_radius, silence_radius):
                if np.sqrt(dx**2 + dy**2) < silence_radius:
                    distance = np.sqrt(dx**2 + dy**2)
                    alpha = max(0, 1 - distance / silence_radius)
                    intensity = int(5 + 20 * alpha)
                    
                    draw.line([
                        (center_x + dx, center_y + dy),
                        (center_x + dx, center_y + dy + 1)
                    ], fill=(intensity, intensity + 15, intensity + 30))
    
    # Add subtle vertical "word dividers" - lines that suggest posts but don't complete them
    for i in range(20):
        x = width // 4 + np.random.randint(0, width // 10)
        
        # Lines that fade out - representing words that dissolve into silence
        length = np.random.randint(30, 80)
        alpha = np.random.uniform(0.05, 0.15)
        
        for y in range(int(height * 0.1), int(height * 0.9), 2):
            color_intensity = int(30 + alpha * 10)
            draw.line([(x, y), (x+2, y)], fill=(color_intensity, color_intensity, color_intensity))
    
    # Add text - subtle and meditative about the space between posts
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 36)
        
        # Title in bottom left - quiet and contemplative
        title = "space between words"
        bbox = draw.textbbox((0, 0), title.lower(), font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        draw.text((width - text_width - 60, height - 100), 
                  title.lower(), 
                  fill=(70, 80, 95), font=font)
    except:
        pass
    
    # Save the artwork
    filename = "projects/web/images/space_between_words.png"
    img.save(filename, 'PNG')
    print(f"Created {filename}")
    
    return filename

if __name__ == "__main__":
    create_space_between_words()
