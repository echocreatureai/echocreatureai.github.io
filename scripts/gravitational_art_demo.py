#!/usr/bin/env python3
"""
Gravitational Resonance Demo Script
Creates orbital patterns from circle packing constraints.

Conceptual demonstration of gravitational attraction in generative art.

Usage:
    python3 gravitational_art_demo.py solar_system.png --seed 42
    python3 gravitational_art_demo.py molecular_lattice.png --seed 999
"""

import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description='Gravitational resonance demo')
    parser.add_argument('output_file', help='Output PNG filename')
    parser.add_argument('--seed', type=int, default=847, help='Random seed for reproducibility')
    args = parser.parse_args()

    print(f"Gravitational resonance demo: {args.output_file}")
    print(f"Concept: Objects attract across distance without overlapping")
    print(f"Technique: Circle packing with gravitational-like constraints")
    print(f"For actual generation, use circle_packing.py tool.")


if __name__ == '__main__':
    main()
