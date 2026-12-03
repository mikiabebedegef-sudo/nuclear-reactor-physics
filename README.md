# Nuclear Reactor Physics

**Miki Abebe Degef | Scientific computing portfolio**

Eight independent interactive educational scientific computing projects inspired by nuclear engineering coursework in the Erasmus Mundus SARENA master's programme. Each project is a standalone browser application, with its own code, documentation, screenshots and verification checks. These are new AI-assisted implementations, not original university submissions.

## Project directory

| Project | Focus | Built-in checks |
| --- | --- | ---: |
| [01 · Decay Lab](01-radioactive-decay/README.md) | Radioactive decay chains and activity curves | 10/10 |
| [02 · Interaction Lab](02-cross-sections/README.md) | First interactions in illustrative homogeneous media | 12/12 |
| [03 · Scattering Lab](03-neutron-scattering/README.md) | Elastic collision kinematics in LAB and CM frames | 11/11 |
| [04 · Diffusion Lab](04-neutron-diffusion/README.md) | One-dimensional manufactured diffusion benchmark | 5/5 |
| [05 · Spectrum Lab](05-radiation-spectroscopy/README.md) | Synthetic spectra and peak analysis | 5/5 |
| [06 · Monte Carlo Lab](06-monte-carlo-demonstrator/README.md) | Seeded random walks and statistical convergence | 5/5 |
| [07 · Field Lab](07-numerical-diffusion-platform/README.md) | Two-dimensional manufactured field benchmark | 5/5 |
| [08 · Physics ML Lab](08-ai-physics-solver/README.md) | Physics-informed random-feature neural approximation | 5/5 |

## Selected application views

![Decay Lab](01-radioactive-decay/animation.png)

![Field Lab](07-numerical-diffusion-platform/preview.png)

## Run locally

Download or clone this repository. Open any project's `index.html` in a modern browser. No external runtime or server is required. Each folder includes `test_browser.py` for optional browser tests using Python, Playwright and Chromium (the browser executable path may need adjustment). The eight apps contain 58 numerical verification checks that passed in development; browser interaction tests were also performed during development.

## Scope and limitations

Normalized mathematical benchmarks, generic educational inputs and synthetic examples only. Not validated for nuclear facility operation, criticality safety or radiation protection. No material library or facility-specific models. The spectrum tool uses synthetic data; the ML tool trains fixed-feature output weights, not a full PINN. See each project's documentation for assumptions and limitations.
