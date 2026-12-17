"""Deterministic educational computational examples for Concept 01:
Earth Structure and Composition (earth-science.geology.earth-structure).

All calculations use the Python standard library, explicit SI/geological units,
finite-input validation, and idealized educational models. Not intended for
operational geophysical inversion or subsurface engineering.
"""

from __future__ import annotations

import math

# Authoritative reference constants (NASA NSSDCA Nov 2024; PREM 1981; CODATA 2022)
EARTH_MEAN_RADIUS_M: float = 6_371_000.0
PREM_MOHO_RADIUS_M: float = 6_346_600.0
PREM_CMB_RADIUS_M: float = 3_480_000.0
PREM_ICB_RADIUS_M: float = 1_221_500.0
EARTH_MASS_KG: float = 5.9722e24
STANDARD_GRAVITY_M_S2: float = 9.80665
MAX_LAYERS: int = 64


def _validate_finite(value: object, name: str) -> float:
    """Validate that value is a finite real number (rejecting booleans, NaN, Inf)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value}")
    return result


def sphere_volume_m3(radius_m: float) -> float:
    """Exact volume of a sphere of radius_m (m^3)."""
    r = _validate_finite(radius_m, "radius_m")
    if r < 0.0:
        raise ValueError("radius_m must be non-negative")
    return (4.0 / 3.0) * math.pi * (r ** 3)


def spherical_shell_volume_m3(r_inner_m: float, r_outer_m: float) -> float:
    """Exact volume of a concentric spherical shell bounded by [r_inner_m, r_outer_m] (m^3)."""
    ri = _validate_finite(r_inner_m, "r_inner_m")
    ro = _validate_finite(r_outer_m, "r_outer_m")
    if ri < 0.0 or ro < 0.0:
        raise ValueError("radii must be non-negative")
    if ro < ri:
        raise ValueError("r_outer_m must be greater than or equal to r_inner_m")
    return (4.0 / 3.0) * math.pi * (ro ** 3 - ri ** 3)


def mean_density_kg_m3(mass_kg: float, volume_m3: float) -> float:
    """Exact mean bulk density rho = M / V (kg m^-3)."""
    m = _validate_finite(mass_kg, "mass_kg")
    v = _validate_finite(volume_m3, "volume_m3")
    if m < 0.0:
        raise ValueError("mass_kg must be non-negative")
    if v <= 0.0:
        raise ValueError("volume_m3 must be positive")
    return m / v


def idealized_earth_layer_model(layers: list[dict[str, object]]) -> dict[str, object]:
    """Compute volume, mass, and bulk density for contiguous piecewise-constant spherical shells."""
    if not isinstance(layers, list) or not (1 <= len(layers) <= MAX_LAYERS):
        raise ValueError(f"layers must be a list with 1 to {MAX_LAYERS} entries")

    prev_radius = 0.0
    total_volume = 0.0
    total_mass = 0.0
    computed_layers: list[dict[str, object]] = []

    for idx, layer in enumerate(layers):
        if not isinstance(layer, dict):
            raise TypeError(f"layers[{idx}] must be a dict")
        name = str(layer["name"])
        ri = _validate_finite(layer["r_inner_m"], f"layers[{idx}].r_inner_m")
        ro = _validate_finite(layer["r_outer_m"], f"layers[{idx}].r_outer_m")
        rho = _validate_finite(layer["density_kg_m3"], f"layers[{idx}].density_kg_m3")
        if ri < 0.0 or ro <= ri or rho <= 0.0:
            raise ValueError(f"Invalid radius or density in layer '{name}'")
        if not math.isclose(ri, prev_radius, rel_tol=0.0, abs_tol=1e-6):
            raise ValueError(f"Layer '{name}' r_inner_m ({ri}) must equal previous r_outer_m ({prev_radius})")

        vol = spherical_shell_volume_m3(ri, ro)
        mass = vol * rho
        total_volume += vol
        total_mass += mass
        computed_layers.append({
            "name": name,
            "volume_m3": vol,
            "mass_kg": mass,
            "density_kg_m3": rho,
        })
        prev_radius = ro

    for entry in computed_layers:
        entry["volume_fraction"] = float(entry["volume_m3"]) / total_volume
        entry["mass_fraction"] = float(entry["mass_kg"]) / total_mass

    return {
        "layers": computed_layers,
        "total_volume_m3": total_volume,
        "total_mass_kg": total_mass,
        "bulk_density_kg_m3": total_mass / total_volume,
        "outer_radius_m": prev_radius,
    }


def hydrostatic_crustal_pressure_pa(
    density_kg_m3: float,
    depth_m: float,
    g_m_s2: float = STANDARD_GRAVITY_M_S2,
) -> float:
    """Approximate shallow lithostatic pressure P = rho * g * z (Pa). Valid only in shallow crust."""
    rho = _validate_finite(density_kg_m3, "density_kg_m3")
    z = _validate_finite(depth_m, "depth_m")
    g = _validate_finite(g_m_s2, "g_m_s2")
    if rho <= 0.0 or g <= 0.0 or z < 0.0:
        raise ValueError("density_kg_m3 and g_m_s2 must be positive; depth_m must be non-negative")
    return rho * g * z


def linear_geothermal_temperature_k(
    surface_temp_k: float,
    gradient_k_per_km: float,
    depth_km: float,
) -> float:
    """Approximate shallow conductive crustal temperature T(z) = T0 + G * z (K)."""
    t0 = _validate_finite(surface_temp_k, "surface_temp_k")
    grad = _validate_finite(gradient_k_per_km, "gradient_k_per_km")
    z_km = _validate_finite(depth_km, "depth_km")
    if t0 <= 0.0 or grad < 0.0 or z_km < 0.0:
        raise ValueError("surface_temp_k must be positive; gradient and depth must be non-negative")
    return t0 + grad * z_km


def main() -> None:
    """Run deterministic educational demonstration for Concept 01."""
    layers = [
        {"name": "inner_core", "r_inner_m": 0.0, "r_outer_m": PREM_ICB_RADIUS_M, "density_kg_m3": 12900.0},
        {"name": "outer_core", "r_inner_m": PREM_ICB_RADIUS_M, "r_outer_m": PREM_CMB_RADIUS_M, "density_kg_m3": 10900.0},
        {"name": "mantle", "r_inner_m": PREM_CMB_RADIUS_M, "r_outer_m": PREM_MOHO_RADIUS_M, "density_kg_m3": 4450.0},
        {"name": "crust", "r_inner_m": PREM_MOHO_RADIUS_M, "r_outer_m": EARTH_MEAN_RADIUS_M, "density_kg_m3": 2800.0},
    ]
    model = idealized_earth_layer_model(layers)
    v_obs = sphere_volume_m3(EARTH_MEAN_RADIUS_M)
    rho_obs = mean_density_kg_m3(EARTH_MASS_KG, v_obs)
    p_moho = hydrostatic_crustal_pressure_pa(2800.0, 24_400.0)
    t_10km = linear_geothermal_temperature_k(288.15, 25.0, 10.0)

    print(f"Observed sphere volume (R=6371 km): {v_obs:.6e} m^3")
    print(f"Observed mean density:              {rho_obs:.2f} kg m^-3")
    print(f"4-layer modeled total mass:         {model['total_mass_kg']:.6e} kg")
    print(f"4-layer modeled bulk density:       {model['bulk_density_kg_m3']:.2f} kg m^-3")
    print(f"Shallow Moho pressure (24.4 km):    {p_moho / 1e9:.4f} GPa")
    print(f"Shallow crustal temp (10 km):       {t_10km:.2f} K")


if __name__ == "__main__":
    main()
