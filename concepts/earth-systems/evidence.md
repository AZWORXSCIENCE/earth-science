#### 1. Research Methodology and Source-to-Claim Mapping

Concept 06 synthesizes global hydrological stocks (`usgs_water_distribution`), NASA NEWS water-cycle closure fluxes (`rodell_etal_2015_water_cycle`), IPCC AR6 carbon/water/ocean/cryosphere chapters (`canadell_etal_2021_ipcc_ch5`, `ipcc_ar6_wgi_ch8_2021`, `fox_kemper_etal_2021_ipcc_ch9`), NOAA thermohaline syntheses (`noaa_oceanservice_conveyor`), and Global Carbon Budget 2025 (`friedlingstein_etal_2026_gcb2025`).

| Scientific Claim | Supporting Source Key | Observational Basis | Uncertainties & Limitations |
| :--- | :--- | :--- | :--- |
| Global water reservoir breakdown (96.54% ocean; 68.7% ice & 30.1% fresh GW) | `usgs_water_distribution` | Global hydrological inventory | Deep groundwater volume estimates carry large geological uncertainty |
| Global water cycle fluxes (449.5 ocean evap, 116.5 land precip, 45.9 runoff × 10³ km³ yr⁻¹) | `rodell_etal_2015_water_cycle` | GRACE gravimetry, satellite precip, energy–water closure | ±22.2 × 10³ km³ yr⁻¹ uncertainty on ocean fluxes; optimized to enforce closure |
| AMOC decline, permafrost thaw (~25%/°C), ~1,000-yr conveyor, Clausius–Clapeyron ~7%/°C | `fox_kemper_etal_2021_ipcc_ch9`, `ipcc_ar6_wgi_ch8_2021`, `noaa_oceanservice_conveyor` | RAPID array, hydrography, CMIP6 models | Direct AMOC record spans only ~2 decades; post-2100 ice instability low confidence |
| Carbon reservoirs & 2024/2025 Global Carbon Budget fluxes | `canadell_etal_2021_ipcc_ch5`, `friedlingstein_etal_2026_gcb2025` | Energy inventories, DGVMs, ocean models, NOAA/WMO CO₂ | Budget imbalance (−1.7 GtC yr⁻¹ in 2024) reflects El Niño sink modeling uncertainty |

#### 2. Verification, Unresolved Questions, and Governance

All **10/10** prototype tests passed in Python 3.11.8 on 2026-12-17 against 30-digit `mpmath` analytical values. Official `core/validator.py`, CI execution of extracted files, and independent human review remain unexecuted. Unresolved questions include AMOC tipping-point risk versus gradual weakening, persistent global terrestrial water storage decline since 2014–2016, and permafrost carbon feedback rates. AI assistance and safety disclosure: AI-assisted research draft dated 2026-12-17 (`L0`, `NOASSERTION`, `version: 0.1.0`), strictly abstract and educational, excluding operational flood forecasting, safety-critical water engineering, and hazardous practical procedures.
