# Scattering Lab — Elastic collision kinematics

**Project 03 · Nuclear Reactor Physics Toolbox · v0.1**

An interactive educational implementation of isolated, nonrelativistic elastic two-body collisions, inspired by neutron scattering coursework. The implementation is new and AI-assisted, not an original course submission. All examples use generic normalized parameters rather than measured isotope or facility data.

## Run the application

Open `index.html` in a browser. No external dependencies or web server are needed. Select a mass ratio and centre-of-mass deflection, press Play or scrub the timeline, and compare the two frames. Three presets illustrate equal masses, oblique collision and the stopped-projectile limit.

![Actual application screenshot: synchronized LAB and CM collision views](animation.png)

The blue projectile and orange target approach the collision point and separate along their calculated trajectories. Identical spatial scales are used in both panels. The animation uses normalized time and displays deterministic point-particle kinematics; it is not a stochastic transport simulation.

![Actual application screenshot: angular dependence of normalized energies and laboratory angle](curves.png)

## Results and export

The interface displays the final projectile laboratory angle, normalized kinetic energy fractions, and the energy balance residual. The plots sweep the prescribed CM angle from 0 to 180 degrees; a dashed line indicates the selected value. Export the sweep to CSV for independent plotting or checking.

## Model

The target is initially stationary in LAB, the incoming projectile velocity is normalized to one, and the collision is perfectly elastic. The CM frame is obtained by subtracting the centre-of-mass velocity from the LAB velocities. The normalized energy fractions follow from kinetic energy, and their sum should equal one. When equal masses collide with a 180-degree CM deflection, the projectile stops; its LAB direction is undefined and is shown as such rather than arbitrarily assigned an angle.

## Verification

The application performs 11 built-in numerical checks, including energy and momentum conservation across a sweep of angles and generic mass ratios, the forward collision limit, equal-mass energy exchange, and the zero-speed angle case. All passed during development. The optional `test_browser.py` checks presets, input validation, playback, scrubbing, reset, CSV export and a 360 px mobile viewport. It uses Python, Playwright and Chromium (adjust the executable path for your system).

## Limitations

This is a teaching and visualization tool, not a validated reactor, material-selection, or radiation safety calculator. It assumes isolated elastic point particles with a stationary target, uses a prescribed angle, and omits relativistic effects, binding effects, interaction probabilities and multiple collisions.
