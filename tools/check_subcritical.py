#!/usr/bin/env python3
"""Numerical checks for the weaker-attraction velocity and coincidence edge.

Uses the preserved scalar resolvents, an independent finite difference of the
lattice pole, and Gauss–Jacobi integration of the scaled coincidence weight.
All values are ordinary floating-point diagnostics in J=1 units.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import sys
import unittest
import warnings

sys.dont_write_bytecode = True

from scipy.integrate import IntegrationWarning
from scipy.optimize import brentq
from scipy.special import roots_jacobi

import dimer
from transport import epsprime, state_pole


warnings.simplefilter("error", IntegrationWarning)
REPORT = {}


def edge_constants(z: float) -> dict[str, float]:
    edge = dimer.universal(1.0, z)
    beta = (1 - z) / z
    g = 1 / beta
    critical_momentum = edge ** (-1 / (1 - z))
    cutoff = z * edge
    cusp = 2 / (z * math.sin(math.pi * beta))
    gap = ((1 - z) * edge / (cusp * critical_momentum)) ** g
    residue = critical_momentum ** (2 * z - 1) * gap ** (1 - beta) / (cusp * beta)
    curvature = z * (1 - z) * critical_momentum ** (z - 2)
    gap_derivative = critical_momentum**z * g * gap
    if z < 2 / 3:
        velocity_coefficient = gap_derivative
    elif z > 2 / 3:
        velocity_coefficient = curvature
    else:
        velocity_coefficient = curvature + gap_derivative
    edge_power = (2 * g - 1) / min(1, g - 1)
    weight_coefficient = (
        residue**2 * (cutoff / velocity_coefficient) ** edge_power
        / (math.pi * (2 * g - 1))
    )
    return {
        "F_edge": edge,
        "beta": beta,
        "critical_momentum": critical_momentum,
        "cutoff": cutoff,
        "cusp": cusp,
        "edge_power": edge_power,
        "weight_coefficient": weight_coefficient,
    }


def continuum_profile(s: float, z: float) -> tuple[float, float, float]:
    """Return scaled momentum, velocity, and inverse normalization."""
    value = dimer.universal(s, z)
    derivative = dimer.universal(s, z, derivative=True)
    momentum = value ** (-1 / (1 - z))
    velocity = value * (z * s - (1 - z) * value / derivative)
    return momentum, velocity, momentum ** (2 * z - 1) / derivative


def weight_for_gap(gap: float, z: float, order: int) -> float:
    """Integrate D(k)^-2 dk/pi for energy ratios s in (1-gap,1)."""
    beta = (1 - z) / z
    nodes, weights = roots_jacobi(order, 0, 1 - beta)
    integral = 0.0
    for node, weight in zip(nodes, weights):
        height = float(gap * (1 + node) / 2)
        s = 1 - height
        value = dimer.universal(s, z)
        derivative = dimer.universal(s, z, derivative=True)
        momentum = value ** (-1 / (1 - z))
        density = momentum ** (4 * z - 1) / (math.pi * (1 - z) * value * derivative)
        integral += weight * density / height ** (1 - beta)
    return float(integral * (gap / 2) ** (2 - beta))


def lattice_edge(rho: float, z: float, continuum_momentum: float) -> tuple[float, float]:
    coupling = 1 / (1 / dimer.rest_threshold(z) + rho ** (1 - z))

    def threshold_condition(momentum: float) -> float:
        energy = float(dimer.epsilon(momentum, z))
        return dimer.lattice_resolvent(energy, momentum, z) - 1 / coupling

    critical_momentum = brentq(
        threshold_condition,
        rho * continuum_momentum * 0.3,
        rho * continuum_momentum * 3.0,
        xtol=1e-14,
    )
    return coupling, critical_momentum


def lattice_profile(momentum: float, z: float, coupling: float) -> tuple[float, float, float]:
    energy, residue, _ = state_pole(momentum, z, coupling)
    step = 2e-4 * momentum
    lower = dimer.contact_energy(momentum - step, z, coupling)
    upper = dimer.contact_energy(momentum + step, z, coupling)
    return energy, residue, (upper - lower) / (2 * step)


class Checks(unittest.TestCase):
    def test_01_cusp_coefficients(self) -> None:
        rows = []
        for z in (0.6, 2 / 3, 0.75):
            constants = edge_constants(z)
            cases = []
            for gap in (1e-4, 1e-6, 1e-8):
                s = 1 - gap
                value = dimer.universal(s, z)
                derivative = dimer.universal(s, z, derivative=True)
                beta = constants["beta"]
                cusp = (constants["F_edge"] - value) / gap**beta
                scaled_derivative = derivative * gap ** (1 - beta)
                cases.append((gap, cusp, scaled_derivative))
            for index, target in ((1, constants["cusp"]), (2, constants["cusp"] * beta)):
                errors = [abs(case[index] / target - 1) for case in cases]
                self.assertTrue(all(later < first for first, later in zip(errors, errors[1:])))
                self.assertLess(errors[-1], 0.012)
            rows.append({"z": z, "constants": constants, "quadratures": cases})
        REPORT["cusp_coefficients"] = rows

    def test_02_continuum_support_and_weight(self) -> None:
        rows = []
        for z in (0.6, 2 / 3, 0.75):
            constants = edge_constants(z)
            cutoff = constants["cutoff"]
            root = dimer.universal_root(z)
            samples = [root + (1 - root) * fraction for fraction in (0.01, 0.3, 0.6, 0.95, 0.999)]
            profiles = [continuum_profile(s, z) for s in samples]
            self.assertTrue(all(0 < velocity < cutoff for _, velocity, _ in profiles))
            self.assertTrue(all(a[1] < b[1] for a, b in zip(profiles, profiles[1:])))
            self.assertTrue(all(a[0] > b[0] for a, b in zip(profiles, profiles[1:])))
            self.assertTrue(all(a[2] > b[2] for a, b in zip(profiles, profiles[1:])))
            rows.append({"z": z, "samples": samples, "profiles": profiles})
        REPORT["continuum_support"] = rows

    def test_03_weighted_edge_law(self) -> None:
        rows = []
        for z in (0.6, 2 / 3, 0.75):
            constants = edge_constants(z)
            cases = []
            for gap in (1e-4, 1e-5, 1e-6):
                _, velocity, _ = continuum_profile(1 - gap, z)
                relative_deficit = 1 - velocity / constants["cutoff"]
                coarse = weight_for_gap(gap, z, 8)
                weight = weight_for_gap(gap, z, 16)
                coefficient = weight / relative_deficit ** constants["edge_power"]
                self.assertLess(abs(coarse / weight - 1), 0.004)
                cases.append((gap, relative_deficit, weight, coefficient))
            errors = [abs(case[-1] / constants["weight_coefficient"] - 1) for case in cases]
            self.assertLess(errors[-1], errors[0])
            self.assertLess(errors[-1], 0.32)
            rows.append({"z": z, "constants": constants, "edge_weights": cases})
        REPORT["weighted_edge_law"] = rows

    def test_04_microscopic_merger_and_profiles(self) -> None:
        z = 0.75
        constants = edge_constants(z)
        continuum_momentum = constants["critical_momentum"]
        target_cutoff = constants["cutoff"]
        interior_ks = (0.2, 0.5, 1.0)
        root = dimer.universal_root(z)
        continuum = []
        for k in interior_ks:
            s = brentq(lambda s: dimer.universal(s, z) - k ** (z - 1), root, 1)
            _, velocity, inverse_norm = continuum_profile(s, z)
            continuum.append((k**z * s, velocity, inverse_norm))

        rows = []
        for rho in (0.02, 0.005, 0.00125):
            coupling, critical = lattice_edge(rho, z, continuum_momentum)
            epsilon = rho ** (1 - z)
            scaled_cutoff = epsilon * float(epsprime(critical, z))
            with self.assertRaises(ValueError):
                dimer.contact_energy(0.9 * critical, z, coupling)
            near = [lattice_profile(multiple * critical, z, coupling)
                    for multiple in (1.2, 1.4, 1.7)]
            self.assertTrue(all(0 < epsilon * item[2] < scaled_cutoff for item in near))
            self.assertTrue(all(a[2] > b[2] for a, b in zip(near, near[1:])))
            self.assertTrue(all(a[1] < b[1] for a, b in zip(near, near[1:])))

            profiles = []
            for k in interior_ks:
                energy, residue, velocity = lattice_profile(rho * k, z, coupling)
                profiles.append(
                    (energy / rho**z, epsilon * velocity, coupling**2 * residue / rho ** (2 * z - 1))
                )
            errors = [
                abs(value / expected - 1)
                for lattice, theory in zip(profiles, continuum)
                for value, expected in zip(lattice, theory)
            ]
            rows.append({"rho": rho, "onsite_coupling": coupling, "critical_momentum": critical,
                         "scaled_threshold": critical / rho, "scaled_cutoff": scaled_cutoff,
                         "velocity_merger_probes": near, "scaled_interior_profiles": profiles,
                         "maximum_relative_interior_error": max(errors)})
        for coordinate, target in (("scaled_threshold", continuum_momentum),
                                   ("scaled_cutoff", target_cutoff)):
            errors = [abs(row[coordinate] / target - 1) for row in rows]
            self.assertTrue(all(later < first for first, later in zip(errors, errors[1:])))
            self.assertLess(errors[-1], 0.002)
        interior_errors = [row["maximum_relative_interior_error"] for row in rows]
        self.assertTrue(all(later < first for first, later in zip(interior_errors, interior_errors[1:])))
        self.assertLess(interior_errors[-1], 0.008)
        REPORT["microscopic_profiles"] = {"continuum": continuum, "lattice": rows}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = unittest.TextTestRunner(verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(Checks)
    )
    report = {
        "status": "PASS" if result.wasSuccessful() else "FAIL",
        "test_groups": result.testsRun,
        "scope": "Floating-point diagnostics, with lattice units J=1.",
        "results": REPORT,
    }
    with args.output.open("x", encoding="utf-8") as output:
        json.dump(report, output, indent=2, allow_nan=False)
        output.write("\n")
    if not result.wasSuccessful():
        raise SystemExit(1)


if __name__ == "__main__":
    main()
