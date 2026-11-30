#!/usr/bin/env python3
"""
L-System Fern Generation
Creates fern-like patterns using Lindenmayer system recursive grammar.
"""

import numpy as np
import matplotlib.pyplot as plt

class LSystemFern:
    def __init__(self, axiom="X", rules=None, angle=25.0, steps=6):
        self.axiom = axiom
        # Default fern rules - properly structured as dictionary mapping single chars to expansions
        if rules is None:
            self.rules = {
                'X': '+YF-X--F+X',
                'Y': '-X+F+Y--Y-F-Y'
            }
        else:
            # If passed as list of strings, convert to dict
            rule_dict = {}
            for rule in rules:
                if '->' in rule:
                    parts = rule.split('->')
                    rule_dict[parts[0]] = parts[1]
            self.rules = rule_dict
        self.angle = angle * np.pi / 180  # Convert to radians
        self.steps = steps
        
        # Turtle graphics state
        self.x, self.y = 0, 0
        self.angle = 90 * np.pi / 180
        self.turtle_stack = []  # For branching (Fork) command
    
    def apply_rules(self, string):
        """Apply L-system rules to expand the string"""
        result = ""
        for char in string:
            if char in self.rules:
                result += self.rules[char]
            else:
                result += char
        return result
    
    def draw(self, scale=10.0):
        """Draw the L-system using turtle graphics"""
        # Expand the L-system
        current = self.axiom
        for _ in range(self.steps):
            current = self.apply_rules(current)
        
        # Draw each character in the string
        x_points = [self.x]
        y_points = [self.y]
        angle = 90 * np.pi / 180
        
        for char in current:
            if char == 'F':
                # Move forward
                self.x += scale * np.cos(angle)
                self.y += scale * np.sin(angle)
                x_points.append(self.x)
                y_points.append(self.y)
            elif char == '+':
                # Turn right (don't draw)
                angle -= self.angle
            elif char == '-':
                # Turn left (don't draw)
                angle += self.angle
            elif char == '[':
                # Save state (Fork command)
                self.turtle_stack.append((self.x, self.y, angle))
            elif char == ']':
                # Restore state
                if self.turtle_stack:
                    saved = self.turtle_stack.pop()
                    self.x, self.y, angle = saved
        
        return x_points, y_points
    
    def save_image(self, filename, scale=10.0):
        """Save the L-system as an image"""
        x, y = self.draw(scale)
        
        # Plot
        plt.figure(figsize=(8, 8))
        plt.plot(x, y, color='forestgreen', linewidth=0.8, alpha=0.7)
        plt.axis('off')
        plt.tight_layout()
        plt.savefig(filename, dpi=150)
        plt.close()


if __name__ == "__main__":
    # Create fern using L-system
    fern = LSystemFern(
        axiom="X",
        rules=["X->+YF-X--F+X", "Y->-X+F+Y--Y-F-Y"],
        angle=25.0,
        steps=6
    )
    
    import os
    from pathlib import Path
    output_dir = Path(os.path.expanduser("~/projects"))
    if not output_dir.exists():
        output_dir.mkdir(parents=True, exist_ok=True)
    
    filename = f"{output_dir}/l_system_fern.png"
    fern.save_image(str(filename))
    print(f"L-system fern saved to {filename}")
