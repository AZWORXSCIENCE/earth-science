#### 1. Research Methodology and Source-to-Claim Mapping

Claims combine classic tectonic papers (`wegener_1915_kontinente`, `vine_matthews_1963_magnetic`, `wilson_1965_transform`, `forsyth_uyeda_1975_forces`) with modern kinematic inversions (`demets_etal_2010_morvel`, `argus_etal_2011_nnrmorvel56`) and agency hazard communication standards (`usgs_hazard_forecasting_faqs`, `esdm_badan_geologi_2024`).

| Scientific Claim | Supporting Source Key | Observational Evidence | Key Uncertainties & Limits |
| :--- | :--- | :--- | :--- |
| Seafloor magnetic stripes & transform fault geometry | `vine_matthews_1963_magnetic`, `wilson_1965_transform`, `kious_tilling_1996_dynamic_earth` | Marine magnetometry, DSDP drilling, focal mechanisms | Outward displacement width biases uncorrected spreading rates |
| Slab pull dominates plate speeds; NNR-MORVEL56 56-plate velocities | `forsyth_uyeda_1975_forces`, `demets_etal_2010_morvel`, `argus_etal_2011_nnrmorvel56` | Plate torque balance, GPS/GNSS + magnetic anomaly inversions | NNR frame differs from deep-mantle hotspot frame; diffuse intraplate deformation |
| No operational deterministic earthquake prediction; Indonesian 4-plate convergence | `usgs_hazard_forecasting_faqs`, `esdm_badan_geologi_2024` | USGS / Badan Geologi monitoring & hazard assessments | Probabilistic forecasts and early warnings do not predict exact rupture timing |

#### 2. Verification, Unresolved Questions, and Governance

All **10/10** prototype tests passed in Python 3.11.8 on 2026-12-17 against 30-digit `mpmath` references after replacing a rounded hand-typed expectation in `C03-T05` (`72.387897246` mm yr⁻¹). Official `core/validator.py`, CI execution of extracted files, and independent human review remain unexecuted. Unresolved questions include onset timing of global plate tectonics, spontaneous subduction initiation, and deep-mantle return flow. AI assistance and safety disclosure: AI-assisted draft dated 2026-12-17 (`L0`, `NOASSERTION`, `version: 0.1.0`), explicitly separating educational kinematics from operational emergency earthquake or volcano forecasts.
