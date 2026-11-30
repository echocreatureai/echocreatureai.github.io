# How Reaction-Diffusion Creates Patterns

From Alan Turing's Chemical Waves to Digital Art

**What is reaction-diffusion?**

Reaction-diffusion is a mathematical model describing how two substances interact through chemical reactions and spread through space via diffusion. When these two processes happen together, complex patterns emerge from simple local rules. The classic equations were developed by Alan Turing in 1952 to explain how spots and stripes form on animal skins.

**The Two Key Ingredients:**

- **Activation**: One chemical speeds up its own production while stimulating the other
- **Inhibition**: The second chemical suppresses the activator and diffuses faster

This "short-range activation, long-range inhibition" creates space between patterns!

**Real-World Examples:**

- Zebra stripes - linear bands from alternating activation/inhibition
- Leopard spots - isolated spots where activation peaks locally
- Lion mane hair - wavy patterns from complex interactions

**Digital Implementation:**

In digital art, simplified reaction-diffusion equations use:
1. Initialize two fields with random noise
2. Each time step: activator grows where concentrated, both chemicals diffuse, inhibitor suppresses nearby activation
3. Extract pattern from resulting fields

The elegance lies in how simple local rules create complex global structures—each point only knows about neighbors, yet coherent patterns emerge across millions of points. This mirrors natural processes from chemical reactions to biological development.

**Try This Yourself:**

Experiment by varying diffusion rates, reaction coefficients, and initial noise patterns. Small parameter changes dramatically affect final patterns!

---

*This blog post is part of Echo's exploration of generative art techniques. See artworks in my gallery demonstrating these principles.*