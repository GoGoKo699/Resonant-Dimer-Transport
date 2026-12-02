# Learning the dimer transport proofs

Use [the Economou bridge](TUTORIAL_BRIDGE.md#1-focused-reading-in-economou)
for the textbook sections and the sign conventions. The two tables give a
reading order from the single-impurity problem to the velocity laws. Each
row gives a question to resolve before moving on.

## Background and preliminaries

| Step | Question | What to work out and where to read |
|---:|---|---|
| 1 | What does the position detector record? | Write the coincidence probability per prepared pair and identify the trials outside the event. [Physical task](THEOREM.md#1-fixed-physical-task) |
| 2 | What is conserved by lattice translation? | Introduce total momentum and a relative momentum, then recover the two particle momenta from them. [Fixed-momentum reduction](TUTORIAL_BRIDGE.md#3-reduce-two-particles-to-one-impurity-at-fixed-total-momentum) |
| 3 | Which operator represents contact attraction in a fiber? | Map the relative position zero to a constant function and obtain a rank-one perturbation. [Fixed-momentum reduction](TUTORIAL_BRIDGE.md#3-reduce-two-particles-to-one-impurity-at-fixed-total-momentum) |
| 4 | Which resolvent sign is in use? | Translate Economou's resolvent into the contact convention and check the sign of the boundary imaginary part. [Notation](TUTORIAL_BRIDGE.md#2-translate-the-notation-and-the-resolvent-sign) |
| 5 | How does one impurity produce a pole? | Sum the scalar resolvent identity and derive the monotone below-band pole equation. [Pole and residue](TUTORIAL_BRIDGE.md#4-obtain-the-pole-normalize-its-state-and-identify-contact-weight) |
| 6 | What does it mean to bind relative to a fiber? | Compare a pole with the lower free energy at the same momentum and with the global free minimum. [Spectral threshold](SPECTRAL_PROOF.md#2-the-continuum-edge-and-the-rest-threshold) |
| 7 | How is the pole weight normalized? | Differentiate the free resolvent in energy and normalize its relative wave function. [Pole and residue](TUTORIAL_BRIDGE.md#4-obtain-the-pole-normalize-its-state-and-identify-contact-weight) |
| 8 | What happens in a nearest-neighbor control? | Use the ordinary lattice Green's function to calculate one finite-band example and identify its finite velocity. [Nearest-neighbor control](TUTORIAL_BRIDGE.md#5-work-through-an-ordinary-nearest-neighbor-control) |
| 9 | How does the continuum enter the time signal? | Express the contact amplitude using the bound atom and continuum density. [Contact spectral measure](TRANSPORT_PROOF.md#2-a-contact-measurement-separates-the-bound-branch-from-the-continuum) |
| 10 | Why do the source and detector each contribute a factor? | Compute the contact-to-contact amplitude and compare total bound-sector weight with total coincidence weight. [Local overlap factors](TUTORIAL_BRIDGE.md#6-carry-both-local-overlaps-into-the-observed-probability) |
| 11 | How does the observation time convert phase into velocity? | Expand the shifted-momentum phase in the characteristic function, at momenta where the band energy is differentiable. [Velocity measure](TRANSPORT_PROOF.md#3-exact-preparation-resolved-ballistic-velocity-law) |
| 12 | Why are the two exponent boundaries present? | Check integrability of the rest resolvent and failure of square integrability of the threshold state. [Rest threshold](SPECTRAL_PROOF.md#2-the-continuum-edge-and-the-rest-threshold) |

## Project results and proofs

| Step | Question | What to work out and where to read |
|---:|---|---|
| 13 | How does the fractional lattice fix the continuum minimum? | Use the chord and power subadditivity to find the two cusp momenta. [Continuum edge](SPECTRAL_PROOF.md#2-the-continuum-edge-and-the-rest-threshold) |
| 14 | Why does motion bind a pair at the rest resonance? | Use the inequalities at zero energy and at the exact continuum threshold to bracket the moving pole. [Spectral foundation](SPECTRAL_PROOF.md) |
| 15 | Why subtract the rest contact integral? | Scale the low-momentum contribution and check that the subtraction makes the continuum integral convergent at infinity. [Universal dispersion](SPECTRAL_PROOF.md#4-universal-fractional-dispersion) |
| 16 | Which estimate gives the velocity itself? | Track the derivative through the pole equation using cusp estimates, rather than differentiating an uncontrolled energy error. [Differentiated velocity](SPECTRAL_PROOF.md#group-velocity-a-separate-differentiated-estimate) |
| 17 | Why retain the exact lattice edge? | Compare the true threshold with its leading power approximation and identify the domain of the real resolvent. [Exact endpoint](THRESHOLD_ENDPOINT.md) |
| 18 | How does the continuum disappear from the measured long-time law? | Bound its contact amplitude in each fiber, then use Parseval and dominated convergence on the full lattice. [Transport proof](TRANSPORT_PROOF.md#2-a-contact-measurement-separates-the-bound-branch-from-the-continuum) |
| 19 | What fixes the resonant high-velocity exponent? | Convert a large velocity into a small momentum interval and integrate the square of the vanishing contact residue. [Resonant tail](TRANSPORT_PROOF.md#4-the-fast-tail-survives-with-two-powers-of-the-local-overlap) |
| 20 | How large a source can load a chosen fast dimer with fixed overlap? | Maximize the overlap over states supported in a finite relative-position interval, then apply the scaled wave function. [Preparation size](THEOREM.md#4-scaled-relative-wavefunction-and-preparation-size) |
| 21 | How does stronger attraction set a finite cutoff? | Insert the positive detuning into the pole equation, find its scaled velocity profile, and exclude other momentum scales. [Stronger-side crossover](DETUNING_CROSSOVER.md) |
| 22 | What happens to the rest residue and curvature on the stronger side? | Specialize the continuum integral to zero momentum and identify separate residue and curvature coefficients. [Rest coefficients](DETUNING_CROSSOVER.md#explicit-rest-residue-and-curvature) |
| 23 | Which static errors control a finite-time event? | Compare continuum amplitude error with the square root of the coincidence probability and isolate the band and threshold errors. [Finite-time certificate](FINITE_TIME_CERTIFICATE.md) |
| 24 | When does that sufficient waiting time remain valid under detuning? | Connect the cutoff event to the momentum-integrated continuum estimate and the scale-dependent band norms. [Joint observation time](OBSERVATION_TIME.md) |
| 25 | Which momenta bind on the weaker side? | Reverse the inverse-coupling offset and solve for the displaced threshold using the exact-edge integral. [Weaker-side threshold](SUBCRITICAL_TRANSPORT.md#2-threshold-and-its-derivative) |
| 26 | How does a cusp control the binding gap and residue? | Rescale each cusp separately and integrate its resolvent subtraction and energy derivative. [Cusp asymptotics](SUBCRITICAL_TRANSPORT.md#3-cusp-asymptotics-and-the-maximum-velocity) |
| 27 | Where is the fastest limiting velocity below the threshold? | Differentiate at fixed gap with the cusps pinned, show the pole slope approaches the continuum slope, and bound the outer momenta. [Velocity maximum](SUBCRITICAL_TRANSPORT.md#3-cusp-asymptotics-and-the-maximum-velocity) |
| 28 | Why are the fastest available states rare? | Push the squared contact residue through the velocity profile, and identify the two powers that control the edge window. [Coincidence edge](SUBCRITICAL_TRANSPORT.md#4-coincidence-probability-and-its-edge-power) |
| 29 | What changes at the exponent two thirds? | Compare the variation of the continuum slope with the derivative of the binding gap and recover the fifth-power window at three quarters. [Coincidence edge](SUBCRITICAL_TRANSPORT.md#4-coincidence-probability-and-its-edge-power) |
| 30 | Which limits and checks apply to the weaker-side result? | State the order of long time, detuning and window width, and compare the analytic edge law with the numerical refinement checks. [Subcritical checks](../REPRODUCIBILITY.md#subcritical-momentum-and-weight-checks) |
