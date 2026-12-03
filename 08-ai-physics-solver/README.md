# Physics ML Lab

**Project 08 · Miki Abebe Degef · v0.1**

Physics-informed random-feature neural solver for a manufactured equation. Newly developed AI-assisted educational portfolio implementation, not an original course submission.

## Run

Open `index.html` in a modern browser. No installation, network access or external libraries are required.

![Actual interactive application](preview.png)

## Features

- A small fixed-feature tanh neural network trained directly on a differential equation residual, with analytic second derivatives.
- Adjustable feature count, collocation points, epochs and random seed; replay of actual training checkpoints.
- Physics loss, comparison to an independent manufactured reference, boundary checks and CSV export.

Only the output weights are trained. This is a physics-informed random-feature baseline, not a full PINN framework, and does not model a physical reactor. Training is performed locally in the browser.

![Actual numerical output](results.png)

## Verification

All five built-in numerical checks passed during development. Browser testing also passed playback, slider controls, CSV export, invalid-input handling and a 360 px mobile viewport. The optional `test_browser.py` checks the application in Chromium using Playwright.

## Limitations

A normalized educational benchmark or synthetic example, not validated for nuclear facility operation, radiation protection or criticality safety.
