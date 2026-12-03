# Field Lab

**Project 07 · Miki Abebe Degef · v0.1**

Two-dimensional numerical diffusion benchmark. Newly developed AI-assisted educational portfolio implementation, not an original course submission.

## Run

Open `index.html` in a modern browser. No installation, network access or external libraries are required.

![Actual interactive application](preview.png)

## Features

- Five-point finite differences and iterative Jacobi solver on a normalized unit square.
- Animated iteration checkpoints, field heatmap, log residual history, reference error and CSV export.
- Verification of boundary values, symmetry, convergence and mesh refinement.

The model is dimensionless and uses a manufactured mathematical source. No physical reactor configuration or operational calculation is represented.

![Actual numerical output](results.png)

## Verification

All five built-in numerical checks passed during development. Browser testing also passed playback, slider controls, CSV export, invalid-input handling and a 360 px mobile viewport. The optional `test_browser.py` checks the application in Chromium using Playwright.

## Limitations

A normalized educational benchmark or synthetic example, not validated for nuclear facility operation, radiation protection or criticality safety.
