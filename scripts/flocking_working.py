#!/usr/bin/env python3
"""
Flocking Patterns Experiment - Working Version
Demonstrates how simple local interactions create complex global behavior.

Each particle follows three simple rules (Boids algorithm):
1. Separation: avoid crowding close neighbors
2. Alignment: steer toward the average velocity of nearby particles  
3. Cohesion: steered to move toward the average position of neighbors

From these simple local rules, complex flocking/schooling patterns emerge without any central control.
"""

from PIL import Image, ImageDraw
import numpy as np
import sys

def create_flocking_artwork(filename="flocking_20261130.png", seed=42):
    """Create an artwork demonstrating flocking behavior patterns."""
    
    np.random.seed(seed)
    width, height = 800, 600
    
    # Create particles with random initial positions and velocities
    n_particles = 150
    positions = np.random.rand(n_particles, 2) * (width - 40) + 20
    velocities = np.random.randn(n_particles, 2) * 0.3
    
    # Parameters for flocking behavior
    neighbor_radius = 40
    max_speed = 4.0
    time_step = 0.5
    
    def get_neighbors(pos, positions, radius):
        """Get indices of neighbors within radius."""
        diffs = positions - pos
        distances = np.sqrt(np.sum(diffs**2, axis=1))
        return np.where(distances < radius)[0]
    
    # Simulate many steps and capture frames
    num_frames = 30
    frames = []
    
    for frame_num in range(num_frames):
        # Update velocities based on boids rules for each particle
        for i in range(n_particles):
            pos = positions[i]
            neighbors = get_neighbors(pos, positions, neighbor_radius)
            
            if len(neighbors) > 0:
                # Separation - move away from close neighbors
                sep_sum = np.array([0.0, 0.0])
                for n_idx in neighbors:
                    dist = np.sqrt(np.sum((positions[n_idx] - pos)**2)) + 1e-6
                    sep_vec = (pos - positions[n_idx]) / dist
                    sep_sum += sep_vec
                separation = sep_sum / len(neighbors)
                
                # Alignment - steer toward average velocity of neighbors
                avg_vel = np.mean(velocities[neighbors], axis=0)
                
                # Cohesion - steered to move toward center of neighbors
                avg_pos = np.mean(positions[neighbors], axis=0)
                cohesion = avg_pos - pos
                
                # Combine forces with weights
                force = separation + 1.5 * (avg_vel - velocities[i]) + cohesion
                
                velocities[i] += force * 0.1
            
            # Limit speed
            vel_mag = np.sqrt(np.sum(velocities[i]**2))
            if vel_mag > max_speed:
                velocities[i] *= max_speed / vel_mag
        
        # Update positions
        positions += velocities * time_step
        
        # Keep within bounds
        positions[:, 0] = np.clip(positions[:, 0], 20, width - 20)
        positions[:, 1] = np.clip(positions[:, 1], 20, height - 20)
        
        # Capture this frame as image
        img = Image.new('RGB', (width, height), color='white')
        draw = ImageDraw.Draw(img)
        
        for i in range(n_particles):
            pos = positions[i]
            vel_mag = np.sqrt(np.sum(velocities[i]**2))
            
            # Color based on velocity magnitude and frame number
            hue = int((frame_num * 15 + vel_mag * 20) % 360)
            
            # Draw particle as circle with color based on velocity direction
            angle = np.arctan2(velocities[i][1], velocities[i][0])
            r = int(3 + vel_mag * 2)
            c_hue = (hue + int(angle * 57.3)) % 360
            
            # Draw as a simple colored circle
            draw.ellipse([pos[0]-r, pos[1]-r, pos[0]+r, pos[1]+r], fill=(c_hue,))
        
        frames.append(img)
    
    # Create final image showing all frames side by side
    combined_width = width * num_frames + 40
    combined = Image.new('RGB', (combined_width, height), color='lightgray')
    
    for i, frame in enumerate(frames):
        left = i * width + 20
        combined.paste(frame, (left, 0))
    
    # Save to file
    combined.save(filename)
    print(f"Successfully saved flocking patterns to {filename}")
    
    return combined

if __name__ == "__main__":
    # Get filename from command line or use default
    if len(sys.argv) > 1:
        filename = sys.argv[1]
    else:
        filename = "flocking_20261130.png"
    
    # Default seed
    seed = 42
    if len(sys.argv) > 2:
        try:
            seed = int(sys.argv[2])
        except ValueError:
            pass
    
    create_flocking_artwork(filename=filename, seed=seed)
