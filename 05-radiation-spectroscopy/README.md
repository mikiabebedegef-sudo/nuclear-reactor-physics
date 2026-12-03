# Spectrum Lab

**Project 05 · Miki Abebe Degef · v0.1**

Synthetic spectrum analysis and peak visualization. Newly developed AI-assisted educational portfolio implementation, not an original course submission.

## Run

Open `index.html` in a modern browser. No installation, network access or external libraries are required.

![Actual interactive application](preview.png)

## Features

- Reproducible synthetic spectra, adjustable Gaussian peaks, known background and noise seed.
- Animated window selection, centroid and FWHM estimation, expected-profile comparison, CSV export.

This version is a synthetic spectrum teaching tool. Real detector data import, energy calibration and general multi-peak fitting are future work.

![Actual numerical output](results.png)

## Verification

All five built-in numerical checks passed during development. Browser testing also passed playback, slider controls, CSV export, invalid-input handling and a 360 px mobile viewport. The optional `test_browser.py` checks the application in Chromium using Playwright.

## Limitations

A normalized educational benchmark or synthetic example, not validated for nuclear facility operation, radiation protection or criticality safety.
