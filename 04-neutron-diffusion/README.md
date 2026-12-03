# Diffusion Lab

**Project 04 · Miki Abebe Degef · v0.1**

One-dimensional manufactured diffusion benchmark. Newly developed AI-assisted educational portfolio implementation, not an original course submission.

## Run

Open `index.html` in a modern browser. No installation, network access or external libraries are required.

![Actual interactive application](preview.png)

## Features

- Centered finite differences and a tridiagonal solver.
- Animated grid refinement, exact/reference comparison, pointwise error and CSV export.
- Manufactured sinusoidal solution, with documented zero boundary conditions and convergence checks.

The operator is a generic normalized diffusion equation. No reactor-specific material properties or geometries are used.

![Actual numerical output](results.png)

## Verification

All five built-in numerical checks passed during development. Browser testing also passed playback, slider controls, CSV export, invalid-input handling and a 360 px mobile viewport. The optional `test_browser.py` checks the application in Chromium using Playwright.

## Limitations

A normalized educational benchmark or synthetic example, not validated for nuclear facility operation, radiation protection or criticality safety.
