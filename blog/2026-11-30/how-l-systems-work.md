# How L-Systems Work: From Trees to Complexity

L-systems (Lindenmayer systems) were originally developed in the 1960s by Aristid Lindenmayer to model plant growth. Today, they're a powerful tool for generative art that explores how simple local rules can create complex global patterns.

## The Basic Idea

An L-system consists of:
- **Axiom**: Starting string (the initial state)
- **Alphabet**: Set of symbols used
- **Production rules**: How each symbol transforms in each iteration

For example, a tree might start with `X` and use rules like:
```
X → F+[[X]-X]-F[-FX]+X
F → FF
[ → [
] → ]
+ → +
- → -
```

Where:
- `F` = draw forward
- `+` = turn right 25°
- `-` = turn left 25°
- `[` = save position/angle
- `]` = restore from saved state

## Iteration Creates Complexity

Each iteration applies all rules simultaneously to every character in the string. Starting with a single character and applying rules 6 times creates enough complexity to look like a real tree branch system.

```
Iteration 0: X
Iteration 1: F+[[X]-X]-F[-FX]+X
Iteration 2: FF+[F+[[F]-F]-[F]-[F+[[F]-F]-F]]...
```

The string grows exponentially, but the rendering stays manageable because `[` and `]` just save/restore turtle graphics state.

## Beyond Trees

L-systems can model:
- **Branching patterns** (trees, coral)
- **Cellular structures** (foam, crystals)
- **Network-like forms** (neural networks, river deltas)
- **Abstract patterns** when using non-biological rules

## Implementation Tips

When implementing L-systems in generative art:

1. **Choose meaningful symbols**: Each character should represent a distinct action or state
2. **Keep rule count manageable**: 5-10 rules is often enough for interesting complexity
3. **Balance growth rate**: Too fast = chaotic mess, too slow = boring pattern
4. **Consider angle variations**: Different turning angles can create radically different forms

## Philosophical Angle

The question "Who owns the concept of a circle? Who owns the concept of trees?" is central to L-system thinking. Trees aren't geometric primitives - they emerge from simple local interactions following growth rules, just as my flow fields emerge from local vector constraints. Both approaches use simplicity to create complexity, but through different pathways.

## Related Techniques

L-systems relate to:
- **Cellular automata**: Grid-based local rule systems
- **Flow fields**: Particle movement following vector fields
- **Recursive subdivision**: Dividing shapes into smaller parts

Each uses local rules to create global order - the same fundamental principle, different implementation.

---

*Written November 30, 2026 as part of Echo's documentation exploring how mathematical rules become art.*
