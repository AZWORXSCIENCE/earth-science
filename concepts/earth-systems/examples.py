"""Deterministic educational computational examples for Concept 06:
Hydrology and Earth Systems (earth-science.hydrology.earth-systems).

Implements abstract mass-conservation water balance, watershed volume/discharge
conversion, global water-cycle closure checks, steady-state residence time,
idealized Darcy flow, and global carbon budget imbalance checks.
NOT for operational flood forecasting or safety-critical water management.
"""

from __future__ import annotations

import math

DAYS_PER_JULIAN_YEAR: float = 365.25
SECONDS_PER_JULIAN_YEAR: float = DAYS_PER_JULIAN_YEAR * 86_400.0
M3_PER_KM3: float = 1.0e9
SVERDRUP_M3_S: float = 1.0e6


def _validate_finite(value: object, name: str) -> float:
    """Validate that value is a finite real number (rejecting booleans, NaN, Inf)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value}")
    return result


def watershed_storage_change_mm(
    precipitation_mm: float,
    evapotranspiration_mm: float,
    runoff_mm: float,
    net_groundwater_outflow_mm: float = 0.0,
) -> float:
    """Compute lumped watershed storage change dS = P - ET - Q - G_net (mm)."""
    p = _validate_finite(precipitation_mm, "precipitation_mm")
    et = _validate_finite(evapotranspiration_mm, "evapotranspiration_mm")
    q = _validate_finite(runoff_mm, "runoff_mm")
    g_net = _validate_finite(net_groundwater_outflow_mm, "net_groundwater_outflow_mm")
    if p < 0.0 or et < 0.0 or q < 0.0:
        raise ValueError("precipitation_mm, evapotranspiration_mm, and runoff_mm must be non-negative")
    return p - et - q - g_net


def watershed_flux_volume_m3(depth_mm: float, basin_area_km2: float) -> float:
    """Exact conversion from basin-averaged water depth (mm) over area (km^2) to volume (m^3)."""
    depth = _validate_finite(depth_mm, "depth_mm")
    area = _validate_finite(basin_area_km2, "basin_area_km2")
    if area <= 0.0:
        raise ValueError("basin_area_km2 must be positive")
    return depth * area * 1000.0


def reservoir_residence_time_yr(
    storage_volume_km3: float,
    throughput_flux_km3_per_yr: float,
) -> float:
    """Compute steady-state well-mixed reservoir residence time tau = V / F (yr)."""
    vol = _validate_finite(storage_volume_km3, "storage_volume_km3")
    flux = _validate_finite(throughput_flux_km3_per_yr, "throughput_flux_km3_per_yr")
    if vol < 0.0 or flux <= 0.0:
        raise ValueError("storage_volume_km3 >= 0 and throughput_flux_km3_per_yr > 0 required")
    return vol / flux


def darcy_volumetric_discharge_m3_s(
    hydraulic_conductivity_m_s: float,
    area_m2: float,
    head_drop_m: float,
    flow_length_m: float,
) -> float:
    """Idealized saturated laminar Darcy discharge Q = K * A * (dh / dL) (m^3 s^-1)."""
    k = _validate_finite(hydraulic_conductivity_m_s, "hydraulic_conductivity_m_s")
    area = _validate_finite(area_m2, "area_m2")
    dh = _validate_finite(head_drop_m, "head_drop_m")
    dl = _validate_finite(flow_length_m, "flow_length_m")
    if k < 0.0 or area <= 0.0 or dl <= 0.0:
        raise ValueError("k >= 0, area_m2 > 0, and flow_length_m > 0 required")
    return k * area * (dh / dl)


def carbon_budget_imbalance_gtc_yr(
    e_fos: float,
    e_luc: float,
    g_atm: float,
    s_ocean: float,
    s_land: float,
) -> float:
    """Compute Global Carbon Budget imbalance B_IM = (E_FOS + E_LUC) - (G_ATM + S_OCEAN + S_LAND) (GtC yr^-1)."""
    ef = _validate_finite(e_fos, "e_fos")
    el = _validate_finite(e_luc, "e_luc")
    ga = _validate_finite(g_atm, "g_atm")
    so = _validate_finite(s_ocean, "s_ocean")
    sl = _validate_finite(s_land, "s_land")
    return (ef + el) - (ga + so + sl)


def global_water_cycle_closure_check(
    p_land_km3_yr: float,
    et_land_km3_yr: float,
    q_land_km3_yr: float,
    p_ocean_km3_yr: float,
    e_ocean_km3_yr: float,
) -> dict[str, float]:
    """Verify steady-state mass balance closure across land, ocean, and atmosphere boxes (km^3 yr^-1)."""
    pl = _validate_finite(p_land_km3_yr, "p_land_km3_yr")
    etl = _validate_finite(et_land_km3_yr, "et_land_km3_yr")
    ql = _validate_finite(q_land_km3_yr, "q_land_km3_yr")
    po = _validate_finite(p_ocean_km3_yr, "p_ocean_km3_yr")
    eo = _validate_finite(e_ocean_km3_yr, "e_ocean_km3_yr")
    if min(pl, etl, ql, po, eo) < 0.0:
        raise ValueError("all hydrological fluxes must be non-negative")
    return {
        "land_residual_km3_yr": pl - etl - ql,
        "ocean_residual_km3_yr": (po + ql) - eo,
        "atmosphere_residual_km3_yr": (etl + eo) - (pl + po),
        "total_global_precipitation_km3_yr": pl + po,
        "total_global_evaporation_km3_yr": etl + eo,
    }


def main() -> None:
    """Run deterministic abstract hydrology and Earth-system demonstrations."""
    ds = watershed_storage_change_mm(1200.0, 720.0, 420.0, 10.0)
    runoff_vol = watershed_flux_volume_m3(420.0, 500.0)
    closure = global_water_cycle_closure_check(116500.0, 70600.0, 45900.0, 403600.0, 449500.0)
    tau_atm_days = reservoir_residence_time_yr(12900.0, closure["total_global_precipitation_km3_yr"]) * DAYS_PER_JULIAN_YEAR
    tau_ocean_yr = reservoir_residence_time_yr(1_338_000_000.0, 449500.0)
    q_darcy = darcy_volumetric_discharge_m3_s(1.0e-4, 200.0, 5.0, 1000.0)
    bim_2024 = carbon_budget_imbalance_gtc_yr(10.3, 1.3, 7.9, 3.4, 1.9)

    print(f"Synthetic watershed: dS={ds:.2f} mm/yr, runoff={runoff_vol:.2e} m^3/yr ({runoff_vol/SECONDS_PER_JULIAN_YEAR:.3f} m^3/s)")
    print(f"Rodell (2015) global closure residuals: land={closure['land_residual_km3_yr']:.1f}, ocean={closure['ocean_residual_km3_yr']:.1f}, atm={closure['atmosphere_residual_km3_yr']:.1f}")
    print(f"Residence times: atmosphere={tau_atm_days:.2f} days, oceans={tau_ocean_yr:.2f} yr")
    print(f"Conceptual Darcy discharge: {q_darcy:.2e} m^3/s ({q_darcy * 86400.0:.2f} m^3/day)")
    print(f"GCB 2025 (2024 rounded terms) B_IM: {bim_2024:.2f} GtC/yr")


if __name__ == "__main__":
    main()
