"""Deterministic educational computational examples for Concept 02:
Minerals and Rocks (earth-science.geology.minerals-rocks).

Uses benign synthetic mineral/rock data and standard library arithmetic only.
No physical testing procedures or mineral extraction instructions are included.
"""

from __future__ import annotations

import math

WATER_REF_DENSITY_KG_M3: float = 1000.0
MAX_MINERAL_PHASES: int = 100


def _validate_finite(value: object, name: str) -> float:
    """Validate that value is a finite real number (rejecting booleans, NaN, Inf)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value}")
    return result


def mineral_density_kg_m3(mass_kg: float, volume_m3: float) -> float:
    """Compute mineral density rho = m / V (kg m^-3)."""
    m = _validate_finite(mass_kg, "mass_kg")
    v = _validate_finite(volume_m3, "volume_m3")
    if m <= 0.0 or v <= 0.0:
        raise ValueError("mass_kg and volume_m3 must be positive")
    return m / v


def specific_gravity(
    density_kg_m3: float,
    ref_water_density_kg_m3: float = WATER_REF_DENSITY_KG_M3,
) -> float:
    """Compute dimensionless specific gravity G_s = rho / rho_w."""
    rho = _validate_finite(density_kg_m3, "density_kg_m3")
    rw = _validate_finite(ref_water_density_kg_m3, "ref_water_density_kg_m3")
    if rho <= 0.0 or rw <= 0.0:
        raise ValueError("density_kg_m3 and ref_water_density_kg_m3 must be positive")
    return rho / rw


def g_cm3_to_kg_m3(density_g_cm3: float) -> float:
    """Exact SI unit conversion from g cm^-3 to kg m^-3."""
    val = _validate_finite(density_g_cm3, "density_g_cm3")
    if val <= 0.0:
        raise ValueError("density_g_cm3 must be positive")
    return val * 1000.0


def composite_rock_bulk_density_kg_m3(
    volume_fractions: list[float],
    mineral_densities_kg_m3: list[float],
    sum_tol: float = 1e-6,
) -> float:
    """Compute zero-porosity composite rock bulk density via exact volume-fraction weighting."""
    if (
        not isinstance(volume_fractions, list)
        or not isinstance(mineral_densities_kg_m3, list)
        or len(volume_fractions) == 0
        or len(volume_fractions) != len(mineral_densities_kg_m3)
        or len(volume_fractions) > MAX_MINERAL_PHASES
    ):
        raise ValueError(f"Lists must be non-empty, equal length, and <= {MAX_MINERAL_PHASES}")

    fracs = [_validate_finite(f, "volume_fraction") for f in volume_fractions]
    rhos = [_validate_finite(d, "mineral_density_kg_m3") for d in mineral_densities_kg_m3]

    if any(f < 0.0 or f > 1.0 for f in fracs):
        raise ValueError("Every volume fraction must be in [0, 1]")
    if any(d <= 0.0 for d in rhos):
        raise ValueError("Every mineral density must be positive")
    if not math.isclose(sum(fracs), 1.0, rel_tol=0.0, abs_tol=sum_tol):
        raise ValueError(f"Volume fractions must sum to 1.0 within {sum_tol}, got {sum(fracs)}")

    return sum(f * d for f, d in zip(fracs, rhos))


def porous_rock_bulk_density_kg_m3(
    grain_density_kg_m3: float,
    porosity: float,
    pore_fluid_density_kg_m3: float = 0.0,
) -> float:
    """Compute two-phase porous rock bulk density (1 - phi)*rho_g + phi*rho_f (kg m^-3)."""
    rg = _validate_finite(grain_density_kg_m3, "grain_density_kg_m3")
    phi = _validate_finite(porosity, "porosity")
    rf = _validate_finite(pore_fluid_density_kg_m3, "pore_fluid_density_kg_m3")
    if rg <= 0.0 or rf < 0.0 or not (0.0 <= phi <= 1.0):
        raise ValueError("grain_density > 0, pore_fluid_density >= 0, and porosity in [0, 1] required")
    return (1.0 - phi) * rg + phi * rf


def classify_igneous_silica(sio2_wt_pct: float) -> str:
    """Educational 1-D IUGS silica classification for unaltered igneous rocks (wt% SiO2)."""
    s = _validate_finite(sio2_wt_pct, "sio2_wt_pct")
    if not (0.0 <= s <= 100.0):
        raise ValueError("sio2_wt_pct must lie in [0, 100]")
    if s < 45.0:
        return "ultramafic"
    if s < 52.0:
        return "mafic"
    if s <= 63.0:
        return "intermediate"
    return "felsic"


def main() -> None:
    """Run benign synthetic mineralogy and petrology calculations."""
    rho_qtz = mineral_density_kg_m3(0.053, 2.0e-5)
    rho_granite = composite_rock_bulk_density_kg_m3(
        [0.30, 0.40, 0.20, 0.10],
        [2650.0, 2560.0, 2680.0, 3050.0],
    )
    rho_basalt = composite_rock_bulk_density_kg_m3(
        [0.50, 0.35, 0.15],
        [2700.0, 3300.0, 3320.0],
    )
    rho_sst_dry = porous_rock_bulk_density_kg_m3(2650.0, 0.20, 0.0)
    rho_sst_wet = porous_rock_bulk_density_kg_m3(2650.0, 0.20, 1000.0)

    print(f"Synthetic quartz: rho={rho_qtz:.1f} kg m^-3, SG={specific_gravity(rho_qtz):.3f}")
    print(f"Synthetic granite bulk density: {rho_granite:.1f} kg m^-3")
    print(f"Synthetic basalt bulk density:  {rho_basalt:.1f} kg m^-3")
    print(f"Synthetic sandstone (phi=0.20): dry={rho_sst_dry:.1f}, wet={rho_sst_wet:.1f} kg m^-3")


if __name__ == "__main__":
    main()
