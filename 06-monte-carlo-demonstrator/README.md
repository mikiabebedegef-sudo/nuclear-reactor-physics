# Monte Carlo Lab

**Project 06 · Miki Abebe Degef · v0.1**

Seeded random-walk and statistical convergence demonstrator. Newly developed AI-assisted educational portfolio implementation, not an original course submission.

## Run

Open `index.html` in a modern browser. No installation, network access or external libraries are required.

![Actual interactive application](preview.png)

## Features

- Reproducible 2D lattice paths and animated step progression.
- Comparison of sample mean squared displacement to its theoretical expectation.
- CSV export of the ensemble statistic.

No actual nuclear cross sections, material transport or reactor configurations are modelled.

![Actual numerical output](results.png)

## Verification

All five built-in numerical checks passed during development. Browser testing also passed playback, slider controls, CSV export, invalid-input handling and a 360 px mobile viewport. The optional `test_browser.py` checks the application in Chromium using Playwright.

## Limitations

A normalized educational benchmark or synthetic example, not validated for nuclear facility operation, radiation protection or criticality safety.
