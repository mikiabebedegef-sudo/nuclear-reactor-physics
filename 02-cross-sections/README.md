# Interaction Lab | Cross-section calculator

A standalone educational scientific computing application developed for the Nuclear Reactor Physics Toolbox. New AI-assisted implementation inspired by reactor physics coursework.

## Run the tool

Open `index.html` in a browser. Choose an illustrative preset or enter generic number density, scattering and absorption cross sections, path length and incident flux. Select **Apply inputs**. Press **Play**, pause, scrub, or select **New sample** for another reproducible random sample. Export analytical probability curves with **Export CSV**.

## 1. Observe first interactions

![Actual application showing sampled first-interaction histories](animation.png)

Blue marks travelling particles, green first scattering events, orange first absorption events, and grey exits without an interaction. The 60 seeded histories stop at their first interaction. A scattered particle is not tracked after its first collision. The animation uses illustrative progress, not physical flight time.

## 2. Compare analytical results

![Actual cross-section results and analytical probability curves](curves.png)

The plot displays the uncollided fraction against distance. The analytical probabilities are distinguished from the finite random sample. Microscopic inputs are in barns, number density in units of 10²² atoms/cm³, and macroscopic quantities in cm⁻¹.

## Model

For an idealized homogeneous, nonmultiplying, monoenergetic medium:

- Macroscopic cross section = number density × microscopic cross section, with the barn conversion applied.
- Total macroscopic cross section is the sum of scattering and absorption.
- Mean free path is the reciprocal of the total macroscopic cross section (infinite in a transparent medium).
- Uncollided fraction is exp(−Σₜx); the first-interaction probability is its complement.
- The first interaction is classified according to the scattering and absorption fractions of the total.
- The local entrance interaction rate is ΣₜΦ.

The random sample uses inverse exponential sampling with a deterministic seed. Analytical results do not depend on the sampled histories. The model uses `expm1` for the small optical-depth limit.

## Verification

Twelve built-in checks cover unit conversion, total cross sections, mean free path, entrance rate, the one-mean-free-path benchmark, probability normalization, branching ratio, transparent and pure-scattering limits, and reproducible valid sampled paths.

## Limits

Presets contain invented generic values, not material or isotope data. This is not a transport solver, shielding design tool, criticality calculator, or validated operational or radiation protection tool. No multiplication, secondary transport, material library or geometry optimization is included.
