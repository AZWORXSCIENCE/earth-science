#### 1. Research Methodology and Source-to-Claim Mapping

Concept 04 integrates foundational stratigraphy (`steno_1669_stratigraphy`, `ics_chart_2026`), pedology (`jenny_1941_soil`), quantitative sedimentology (`sadler_1981_sedimentation`, `wilkinson_mcelroy_2007_erosion`), geophysical rupture/eruption scaling (`hanks_kanamori_1979_mw`, `newhall_self_1982_vei`), and IUPAC–IUGS / precision-counting geochronology constants (`jaffey_etal_1971_uranium`, `godwin_1962_radiocarbon`, `villa_etal_2015_rb87`).

| Scientific Claim | Supporting Source Key | Verification Basis | Uncertainties & Limitations |
| :--- | :--- | :--- | :--- |
| Decay constants (²³⁸U, ²³⁵U, ⁸⁷Rb, ¹⁴C) & ICS v2026/06 boundary ages | `jaffey_etal_1971_uranium`, `godwin_1962_radiocarbon`, `villa_etal_2015_rb87`, `ics_chart_2026` | Alpha/beta counting, 30-yr ⁸⁷Sr ingrowth, GSSP stratigraphy | ~0.1–0.3% systematic decay-constant bias; ¹⁴C requires IntCal20 calibration |
| Sadler effect (~25,000 rates) & ~21 Gt yr⁻¹ global river flux | `sadler_1981_sedimentation`, `wilkinson_mcelroy_2007_erosion` | Stratigraphic section & river-gauge meta-analyses | Human agriculture & dams strongly perturb modern river loads |
| Moment magnitude $M_w$ & VEI 0–8 scaling | `hanks_kanamori_1979_mw`, `newhall_self_1982_vei` | Waveform inversion & tephra volume catalogs | Static $M_w$ does not predict local shaking intensity; VEI omits effusive volume |

#### 2. Verification, Unresolved Questions, and Governance

All **10/10** prototype tests passed in Python 3.11.8 on 2026-12-17 against 30-digit `mpmath` analytical values. Official `core/validator.py`, CI execution of extracted files, and independent human review remain unexecuted. Unresolved questions include dynamic fault friction during earthquake nucleation, inter-chronometer decay constant calibration (such as ⁴⁰K vs. U–Pb), and separating natural from anthropogenic sediment mobilization globally. AI assistance and safety disclosure: AI-assisted draft dated 2026-12-17 (`L0`, `NOASSERTION`, `version: 0.1.0`), strictly abstract and educational, excluding fieldwork, excavation, mineral processing, and practical radioactive-material procedures.
