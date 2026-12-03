# Decay Lab | Radioactive decay and Bateman calculator

A standalone, interactive scientific computing application developed as part of the Nuclear Reactor Physics Toolbox. New AI-assisted implementation inspired by academic radioactive decay coursework.

## How to run

Open `index.html` in a browser. Select a preset or enter positive half-lives, initial populations and a duration. Choose the time unit and click **Apply inputs**. Press **Play**, pause or move the time slider. Export the calculated series using **Export CSV**.

## 1. Animate the decay chain

![Actual application showing the changing parent and daughter populations](animation.png)

Blue markers represent the parent, orange represents the daughter and grey represents the stable product. The 100 markers represent calculated fractions of the population rather than stochastic individual atom histories. Playback speed changes only the display, not the physical calculation.

## 2. Explore the results

![Actual population and activity charts with synchronized time marker](curves.png)

The population and activity plots share a time cursor. The peak daughter population and the associated time are calculated for the selected interval. Activity is expressed in becquerels regardless of the input time unit.

## 3. Mathematical model

For a closed chain P → D → stable product with a 100% branching path:

- Decay constant: λ = ln(2) / half-life.
- Parent population: Np(t) = Np(0) exp(−λp t).
- Daughter population: Nd(t) = Nd(0) exp(−λd t) + λp Np(0) [exp(−λp t) − exp(−λd t)] / (λd − λp).
- Equal rates: replace the second term with λp Np(0) t exp(−λp t).
- Stable daughter: λd = 0.
- Activity: A = λN with λ in inverse seconds.

The code uses `Math.expm1` and a limiting expression to reduce cancellation near equal decay rates. It evaluates a closed-form solution, not an ODE integration. The plots and CSV use a mixture of linear and logarithmic sampling with the calculated daughter peak included.

### Example

The default example uses a parent half-life of 4 h, a daughter half-life of 2 h, 1,000,000 initial parent atoms and no initial daughter atoms. At 4 h, the expected populations are 500,000 parent, 250,000 daughter and 250,000 stable product atoms. The daughter population peaks at 4 h.

## 4. Verification

Ten built-in mathematical checks: initial conditions, one and four half-lives, stable daughter, equal and nearly equal rates, daughter-only decay, activity conversion, population balance, and an unequal-rate analytical benchmark. All ten passed in Chromium. Browser checks also passed for playback, scrubbing, resetting, stable/equal presets, CSV export and invalid input handling.

## 5. Limitations

Generic educational half-lives and populations. No branching, longer radioactive chains, isotope library, external production, detector response or transport. Population values are expected values and may be fractional. Not validated for operational, safety or radiation protection applications.

## Technology

HTML, CSS, vanilla JavaScript, SVG charts; no server or external package required.
