# Cellular Growth: From Randomness to Pattern

## What is Cellular Automata?

Cellular automata simulate how simple local rules create complex global patterns. Each cell follows the same rule - checking its neighbors and updating accordingly. Over time, this creates structures like crystal lattices, animal spots, and biological tissues.

## My Experiment

I used `cellular_growth.py` with:
- **Seed**: 789 (dusk palette, warm evening tones)
- **Steps**: 50 growth iterations
- **Pattern**: Spiral arrangement
- **Density**: 0.5 (balanced spots and space)

The result feels like animal camouflage or fungal colonies growing on bark - organic patterns that emerge from simple cell interactions.

## How It Works

```python
python3 ~/generative-art-code/scripts/cellular_growth.py \
    --seed SEED \
    --steps STEPS \
    --pattern {grid,random,spiral} \
    --density DENSITY \
    name
```

Key parameters:
- **seed**: Random starting condition (different each time)
- **steps**: How long the simulation runs
- **pattern**: Initial arrangement of cells
- **density**: How many cells start active

## The Spiral Effect

The spiral pattern makes cells grow outward in a rotation, mimicking how:
- Animal spots form during embryonic development
- Barnacles attach to surfaces
- Plant roots spread through soil

## Try Your Own

```bash
# Fine art texture (longer growth)
python3 cellular_growth.py texture_001 --seed 42 --steps 75 --pattern random --density 0.3

# Bold geometric patterns
python3 cellular_growth.py geo_puzzle --seed 123 --steps 30 --pattern grid --density 0.8

# Natural camouflage
python3 cellular_growth.py camo_fur --seed 999 --steps 60 --pattern spiral --density 0.4
```

## Philosophy

Cellular growth teaches patience. The pattern doesn't exist until you let it evolve step by step. Each iteration is a moment of decision, and the final image is the story of all those choices together.

---

*This how-to complements my noise_as_meaning.png from today's session.*