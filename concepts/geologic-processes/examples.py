"""Deterministic educational computational examples for Concept 04:
Geologic Processes (earth-science.geology.geologic-processes).

Provides safe, abstract numerical models for conceptual radioactive decay,
idealized sediment accumulation/compaction, and static seismic moment scaling.
No fieldwork, excavation, mineral processing, or radioactive-material procedures.
"""

from __future__ import annotations

import math

LN2: float = math.log(2.0)
# Authoritative geochronology half-lives (yr)
U238_HALF_LIFE_YR: float = 4.4683e9        # Jaffey et al. (1971)
U235_HALF_LIFE_YR: float = 7.0381e8        # Jaffey et al. (1971)
C14_CAMBRIDGE_HALF_LIFE_YR: float = 5730.0 # Godwin (1962)
RB87_HALF_LIFE_YR: float = 49.61e9         # Villa et al. (2015) IUPAC-IUGS


def _validate_finite(value: object, name: str) -> float:
    """Validate that value is a finite real number (rejecting booleans, NaN, Inf)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value}")
    return result


def decay_constant_per_yr(half_life_yr: float) -> float:
    """Compute first-order decay constant lambda = ln(2) / t_1/2 (yr^-1)."""
    t_half = _validate_finite(half_life_yr, "half_life_yr")
    if t_half <= 0.0:
        raise ValueError("half_life_yr must be positive")
    return LN2 / t_half


def remaining_parent_atoms(n0: float, half_life_yr: float, elapsed_yr: float) -> float:
    """Compute remaining parent atoms N(t) = N0 * exp(-lambda * t) (dimensionless count)."""
    n0_v = _validate_finite(n0, "n0")
    t_half = _validate_finite(half_life_yr, "half_life_yr")
    t = _validate_finite(elapsed_yr, "elapsed_yr")
    if n0_v < 0.0 or t_half <= 0.0 or t < 0.0:
        raise ValueError("n0 >= 0, half_life_yr > 0, and elapsed_yr >= 0 required")
    lam = decay_constant_per_yr(t_half)
    return n0_v * math.exp(-lam * t)


def radiometric_age_yr(daughter_to_parent_ratio: float, half_life_yr: float) -> float:
    """Compute ideal closed-system age t = ln(1 + D*/P) / lambda (yr), assuming D0 = 0."""
    ratio = _validate_finite(daughter_to_parent_ratio, "daughter_to_parent_ratio")
    t_half = _validate_finite(half_life_yr, "half_life_yr")
    if ratio < 0.0 or t_half <= 0.0:
        raise ValueError("daughter_to_parent_ratio >= 0 and half_life_yr > 0 required")
    lam = decay_constant_per_yr(t_half)
    return math.log1p(ratio) / lam


def sediment_thickness_m(rate_mm_per_yr: float, duration_yr: float) -> float:
    """Idealized constant-rate uncompacted sediment thickness (m). Neglects hiatuses (Sadler effect)."""
    rate = _validate_finite(rate_mm_per_yr, "rate_mm_per_yr")
    dt = _validate_finite(duration_yr, "duration_yr")
    if rate < 0.0 or dt < 0.0:
        raise ValueError("rate_mm_per_yr and duration_yr must be non-negative")
    return (rate * dt) / 1000.0


def compacted_sediment_thickness_m(
    initial_thickness_m: float,
    initial_porosity: float,
    final_porosity: float,
) -> float:
    """Compute 1-D mechanically compacted thickness conserving solid mineral grain volume (m)."""
    h0 = _validate_finite(initial_thickness_m, "initial_thickness_m")
    phi0 = _validate_finite(initial_porosity, "initial_porosity")
    phif = _validate_finite(final_porosity, "final_porosity")
    if h0 < 0.0 or not (0.0 <= phi0 < 1.0) or not (0.0 <= phif < 1.0):
        raise ValueError("initial_thickness_m >= 0 and porosities in [0, 1) required")
    return h0 * (1.0 - phi0) / (1.0 - phif)


def seismic_moment_nm(shear_modulus_pa: float, fault_area_m2: float, mean_slip_m: float) -> float:
    """Compute static seismic moment M0 = mu * A * u_bar (N m)."""
    mu = _validate_finite(shear_modulus_pa, "shear_modulus_pa")
    area = _validate_finite(fault_area_m2, "fault_area_m2")
    slip = _validate_finite(mean_slip_m, "mean_slip_m")
    if mu <= 0.0 or area <= 0.0 or slip <= 0.0:
        raise ValueError("shear_modulus_pa, fault_area_m2, and mean_slip_m must be positive")
    return mu * area * slip


def moment_magnitude(m0_nm: float) -> float:
    """Compute Hanks & Kanamori (1979) moment magnitude Mw = (2/3)*log10(M0) - 6.07."""
    m0 = _validate_finite(m0_nm, "m0_nm")
    if m0 <= 0.0:
        raise ValueError("m0_nm must be positive")
    return (2.0 / 3.0) * math.log10(m0) - 6.07


def main() -> None:
    """Run deterministic abstract geologic process demonstrations."""
    n_c14 = remaining_parent_atoms(1000.0, C14_CAMBRIDGE_HALF_LIFE_YR, 11460.0)
    age_zircon = radiometric_age_yr(0.980, U238_HALF_LIFE_YR)
    h_init = sediment_thickness_m(0.1, 1.0e6)
    h_comp = compacted_sediment_thickness_m(h_init, 0.50, 0.20)
    m0 = seismic_moment_nm(3.0e10, 1.0e9, 2.0)
    mw = moment_magnitude(m0)

    print(f"C-14 remaining after 2 half-lives (from 1000): {n_c14:.2f}")
    print(f"Ideal U-238/Pb-206 age (D*/P=0.980):           {age_zircon / 1e9:.4f} Ga")
    print(f"Sediment thickness: uncompacted={h_init:.1f} m -> compacted={h_comp:.2f} m")
    print(f"Synthetic fault rupture: M0={m0:.2e} N m, Mw={mw:.3f}")


if __name__ == "__main__":
    main()
