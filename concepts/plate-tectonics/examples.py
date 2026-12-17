"""Deterministic educational computational examples for Concept 03:
Plate Tectonics (earth-science.geology.plate-tectonics).

Models idealized long-term plate kinematics (displacement, half-spreading age,
and rigid spherical Euler-pole speeds). Does NOT perform operational earthquake
or volcanic eruption forecasting.
"""

from __future__ import annotations

import math

EARTH_MEAN_RADIUS_KM: float = 6371.0
PACIFIC_NNR_OMEGA_DEG_MYR: float = 0.651  # Argus et al. (2011) NNR-MORVEL56 Table 1


def _validate_finite(value: object, name: str) -> float:
    """Validate that value is a finite real number (rejecting booleans, NaN, Inf)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value}")
    return result


def plate_displacement_km(rate_mm_per_yr: float, duration_myr: float) -> float:
    """Idealized displacement d = v * dt (km), using exact identity 1 mm/yr = 1 km/Myr."""
    v = _validate_finite(rate_mm_per_yr, "rate_mm_per_yr")
    dt = _validate_finite(duration_myr, "duration_myr")
    if v < 0.0 or dt < 0.0:
        raise ValueError("rate_mm_per_yr and duration_myr must be non-negative")
    return v * dt


def plate_duration_myr(distance_km: float, rate_mm_per_yr: float) -> float:
    """Idealized geological duration dt = d / v (Myr)."""
    d = _validate_finite(distance_km, "distance_km")
    v = _validate_finite(rate_mm_per_yr, "rate_mm_per_yr")
    if d < 0.0 or v <= 0.0:
        raise ValueError("distance_km must be non-negative and rate_mm_per_yr must be positive")
    return d / v


def half_spreading_rate_mm_per_yr(full_rate_mm_per_yr: float) -> float:
    """Symmetric half-spreading rate on one ridge flank (mm yr^-1)."""
    v_full = _validate_finite(full_rate_mm_per_yr, "full_rate_mm_per_yr")
    if v_full < 0.0:
        raise ValueError("full_rate_mm_per_yr must be non-negative")
    return 0.5 * v_full


def seafloor_age_myr(distance_from_ridge_km: float, half_rate_mm_per_yr: float) -> float:
    """Idealized oceanic crust age assuming constant symmetric half-spreading (Myr)."""
    x = _validate_finite(distance_from_ridge_km, "distance_from_ridge_km")
    vh = _validate_finite(half_rate_mm_per_yr, "half_rate_mm_per_yr")
    if x < 0.0 or vh <= 0.0:
        raise ValueError("distance_from_ridge_km >= 0 and half_rate_mm_per_yr > 0 required")
    return x / vh


def euler_pole_linear_speed_mm_per_yr(
    angular_rate_deg_per_myr: float,
    colatitude_deg: float,
    radius_km: float = EARTH_MEAN_RADIUS_KM,
) -> float:
    """Tangential linear speed v = omega * R * sin(theta) on a rigid spherical Earth (mm yr^-1)."""
    w_deg = _validate_finite(angular_rate_deg_per_myr, "angular_rate_deg_per_myr")
    theta_deg = _validate_finite(colatitude_deg, "colatitude_deg")
    r_km = _validate_finite(radius_km, "radius_km")
    if w_deg < 0.0 or r_km <= 0.0 or not (0.0 <= theta_deg <= 180.0):
        raise ValueError("angular_rate >= 0, radius_km > 0, and colatitude_deg in [0, 180] required")
    w_rad_per_myr = math.radians(w_deg)
    return w_rad_per_myr * r_km * math.sin(math.radians(theta_deg))


def main() -> None:
    """Run deterministic plate kinematic illustrations."""
    mar_dist = plate_displacement_km(25.0, 200.0)
    mar_age = seafloor_age_myr(1000.0, half_spreading_rate_mm_per_yr(25.0))
    sunda_dist = plate_displacement_km(65.0, 10.0)
    pac_max = euler_pole_linear_speed_mm_per_yr(PACIFIC_NNR_OMEGA_DEG_MYR, 90.0)

    print(f"Mid-Atlantic idealized 200 Myr opening (25 mm/yr):  {mar_dist:.1f} km")
    print(f"Idealized seafloor age 1,000 km off MAR:            {mar_age:.1f} Myr")
    print(f"Sunda-Java idealized 10 Myr convergence (65 mm/yr): {sunda_dist:.1f} km")
    print(f"Pacific NNR-MORVEL56 max speed (theta=90 deg):      {pac_max:.2f} mm yr^-1")


if __name__ == "__main__":
    main()
