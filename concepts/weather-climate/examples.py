"""Deterministic educational computational examples for Concept 05:
Atmosphere, Weather and Climate (earth-science.atmosphere.weather-climate).

Implements idealized hydrostatic barometric equations, 0-D planetary energy
balance, single-layer gray greenhouse equilibrium, and synthetic climate anomaly
summary statistics. NOT an operational weather or climate forecast system.
"""

from __future__ import annotations

import math
import statistics

# Authoritative physical & atmospheric constants (CODATA 2022; USSA 1976; Kopp & Lean 2011)
STEFAN_BOLTZMANN_W_M2_K4: float = 5.670374419e-8
MOLAR_GAS_CONSTANT_J_MOL_K: float = 8.314462618
DRY_AIR_MOLAR_MASS_KG_MOL: float = 0.0289644
STANDARD_GRAVITY_M_S2: float = 9.80665
STD_SEA_LEVEL_PRESSURE_PA: float = 101_325.0
STD_SEA_LEVEL_TEMP_K: float = 288.15
TROPOSPHERE_LAPSE_RATE_K_M: float = 0.0065
SOLAR_IRRADIANCE_W_M2: float = 1360.8
EARTH_BOND_ALBEDO: float = 0.294
MAX_SERIES_LEN: int = 10_000


def _validate_finite(value: object, name: str) -> float:
    """Validate that value is a finite real number (rejecting booleans, NaN, Inf)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value}")
    return result


def scale_height_m(
    temperature_k: float,
    molar_mass_kg_mol: float = DRY_AIR_MOLAR_MASS_KG_MOL,
    g_m_s2: float = STANDARD_GRAVITY_M_S2,
) -> float:
    """Compute dry-air atmospheric pressure scale height H = R*T / (M*g) (m)."""
    t = _validate_finite(temperature_k, "temperature_k")
    m = _validate_finite(molar_mass_kg_mol, "molar_mass_kg_mol")
    g = _validate_finite(g_m_s2, "g_m_s2")
    if t <= 0.0 or m <= 0.0 or g <= 0.0:
        raise ValueError("temperature_k, molar_mass_kg_mol, and g_m_s2 must be positive")
    return (MOLAR_GAS_CONSTANT_J_MOL_K * t) / (m * g)


def isothermal_barometric_pressure_pa(
    altitude_m: float,
    p0_pa: float = STD_SEA_LEVEL_PRESSURE_PA,
    temperature_k: float = STD_SEA_LEVEL_TEMP_K,
) -> float:
    """Compute isothermal hydrostatic pressure P(z) = P0 * exp(-z / H) (Pa)."""
    z = _validate_finite(altitude_m, "altitude_m")
    p0 = _validate_finite(p0_pa, "p0_pa")
    t = _validate_finite(temperature_k, "temperature_k")
    if z < 0.0 or p0 <= 0.0 or t <= 0.0:
        raise ValueError("altitude_m >= 0, p0_pa > 0, and temperature_k > 0 required")
    return p0 * math.exp(-z / scale_height_m(t))


def troposphere_barometric_pressure_pa(
    altitude_m: float,
    p0_pa: float = STD_SEA_LEVEL_PRESSURE_PA,
    t0_k: float = STD_SEA_LEVEL_TEMP_K,
    lapse_rate_k_m: float = TROPOSPHERE_LAPSE_RATE_K_M,
) -> float:
    """Compute USSA 1976 linear-lapse tropospheric hydrostatic pressure for z in [0, 11000] m (Pa)."""
    z = _validate_finite(altitude_m, "altitude_m")
    p0 = _validate_finite(p0_pa, "p0_pa")
    t0 = _validate_finite(t0_k, "t0_k")
    lapse = _validate_finite(lapse_rate_k_m, "lapse_rate_k_m")
    if z < 0.0 or z > 11_000.0:
        raise ValueError("altitude_m must be within standard troposphere domain [0, 11000] m")
    if p0 <= 0.0 or t0 <= 0.0 or lapse <= 0.0:
        raise ValueError("p0_pa, t0_k, and lapse_rate_k_m must be positive")
    t_z = t0 - lapse * z
    if t_z <= 0.0:
        raise ValueError("computed temperature must remain positive")
    exponent = (STANDARD_GRAVITY_M_S2 * DRY_AIR_MOLAR_MASS_KG_MOL) / (
        MOLAR_GAS_CONSTANT_J_MOL_K * lapse
    )
    return p0 * ((t_z / t0) ** exponent)


def absorbed_solar_flux_w_m2(solar_irradiance_w_m2: float, planetary_albedo: float) -> float:
    """Compute global mean absorbed solar flux F_abs = (S0 / 4) * (1 - alpha) (W m^-2)."""
    s0 = _validate_finite(solar_irradiance_w_m2, "solar_irradiance_w_m2")
    alpha = _validate_finite(planetary_albedo, "planetary_albedo")
    if s0 < 0.0 or not (0.0 <= alpha <= 1.0):
        raise ValueError("solar_irradiance_w_m2 >= 0 and planetary_albedo in [0, 1] required")
    return 0.25 * s0 * (1.0 - alpha)


def effective_radiating_temperature_k(
    solar_irradiance_w_m2: float,
    planetary_albedo: float,
) -> float:
    """Compute 0-D no-atmosphere blackbody radiating temperature T_eff (K)."""
    f_abs = absorbed_solar_flux_w_m2(solar_irradiance_w_m2, planetary_albedo)
    if f_abs == 0.0:
        return 0.0
    return (f_abs / STEFAN_BOLTZMANN_W_M2_K4) ** 0.25


def single_layer_greenhouse_surface_temp_k(
    solar_irradiance_w_m2: float,
    planetary_albedo: float,
    lw_emissivity: float = 1.0,
) -> float:
    """Compute idealized single-layer gray-atmosphere equilibrium surface temperature T_s (K)."""
    eps = _validate_finite(lw_emissivity, "lw_emissivity")
    if not (0.0 <= eps <= 1.0):
        raise ValueError("lw_emissivity must lie in [0, 1]")
    t_eff = effective_radiating_temperature_k(solar_irradiance_w_m2, planetary_albedo)
    return t_eff * ((2.0 / (2.0 - eps)) ** 0.25)


def climate_anomaly_summary(
    temperatures_c: list[float],
    baseline_start: int,
    baseline_end: int,
) -> dict[str, float | int]:
    """Compute baseline anomalies, sample standard deviation, and OLS decadal trend on synthetic data."""
    if not isinstance(temperatures_c, list) or not (1 <= len(temperatures_c) <= MAX_SERIES_LEN):
        raise ValueError(f"temperatures_c must be a list of length 1..{MAX_SERIES_LEN}")
    vals = [_validate_finite(v, "temperature_c") for v in temperatures_c]
    n = len(vals)
    if (
        isinstance(baseline_start, bool)
        or isinstance(baseline_end, bool)
        or not isinstance(baseline_start, int)
        or not isinstance(baseline_end, int)
    ):
        raise TypeError("baseline_start and baseline_end must be integers")
    if baseline_start < 0 or baseline_end > n or baseline_start >= baseline_end:
        raise ValueError("invalid baseline slice bounds")

    baseline_mean = sum(vals[baseline_start:baseline_end]) / (baseline_end - baseline_start)
    anomalies = [v - baseline_mean for v in vals]
    mean_anom = sum(anomalies) / n
    std_anom = statistics.stdev(anomalies) if n > 1 else 0.0

    if n > 1:
        x_mean = (n - 1) / 2.0
        sxx = sum((i - x_mean) ** 2 for i in range(n))
        sxy = sum((i - x_mean) * (anomalies[i] - mean_anom) for i in range(n))
        slope_per_year = sxy / sxx
    else:
        slope_per_year = 0.0

    return {
        "count": n,
        "baseline_mean_c": baseline_mean,
        "mean_anomaly_c": mean_anom,
        "sample_std_c": std_anom,
        "min_anomaly_c": min(anomalies),
        "max_anomaly_c": max(anomalies),
        "linear_trend_c_per_decade": slope_per_year * 10.0,
    }


def main() -> None:
    """Run deterministic educational atmospheric and climate calculations."""
    h_std = scale_height_m(STD_SEA_LEVEL_TEMP_K)
    p_trop = troposphere_barometric_pressure_pa(11_000.0)
    t_eff = effective_radiating_temperature_k(SOLAR_IRRADIANCE_W_M2, EARTH_BOND_ALBEDO)
    t_s_gray = single_layer_greenhouse_surface_temp_k(SOLAR_IRRADIANCE_W_M2, EARTH_BOND_ALBEDO, 0.77)
    # Deterministic synthetic 40-year educational series (NOT real climate data)
    synth_series = [14.0 + 0.02 * i + (0.15 if i % 4 == 0 else (-0.10 if i % 4 == 2 else 0.0)) for i in range(40)]
    summary = climate_anomaly_summary(synth_series, 0, 30)

    print(f"Scale height (288.15 K):            {h_std:.2f} m")
    print(f"Troposphere pressure at 11,000 m:   {p_trop:.2f} Pa")
    print(f"Effective radiating T (alpha=0.294):{t_eff:.2f} K ({t_eff - 273.15:.2f} C)")
    print(f"1-layer gray GH surface T (eps=0.77):{t_s_gray:.2f} K ({t_s_gray - 273.15:.2f} C)")
    print(f"Synthetic 40-yr decadal trend:      {summary['linear_trend_c_per_decade']:.4f} C/decade")


if __name__ == "__main__":
    main()
