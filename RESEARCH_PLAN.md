# Mission 07 — Earth Science research readiness

Founder-approved draft-only scope under [Decision 0004](https://github.com/AZWORXSCIENCE/science/blob/6a3fed786834901d25ef646458331cd5377fcde4/decisions/0004-fundamental-sciences-draft-activation.md); merged Core pinned at [Core 1.1.0](https://github.com/AZWORXSCIENCE/core/tree/e4df870760fdefb39745a0663983d85fba404466). The owner supplied the six-concept Gemini research handoff. Only scoped integration of those concepts, structural/computational validation and safe bounded educational models are authorized. All records remain L0 / NOASSERTION. No new Deep Research, release, license grant or independent scientific certification. Material PRs require separate owner merge approval.

| Planned concept ID | English | Indonesian | Prerequisites |
|---|---|---|---|
| earth-science.geology.earth-structure | Earth structure and composition | Struktur dan komposisi Bumi | physics.measurement.si-units; astronomy.planetary.solar-system |
| earth-science.geology.minerals-rocks | Minerals and rocks | Mineral dan batuan | earth-science.geology.earth-structure; chemistry.fundamentals.chemical-bonding |
| earth-science.geology.plate-tectonics | Plate tectonics | Tektonik lempeng | earth-science.geology.earth-structure; earth-science.geology.minerals-rocks; physics.mechanics.energy-conservation |
| earth-science.geology.geologic-processes | Geologic processes | Proses geologi | earth-science.geology.minerals-rocks; earth-science.geology.plate-tectonics |
| earth-science.atmosphere.weather-climate | Atmosphere, weather and climate | Atmosfer, cuaca, dan iklim | earth-science.geology.earth-structure; physics.mechanics.energy-conservation; statistics.descriptive.summary |
| earth-science.hydrology.earth-systems | Hydrology and Earth systems | Hidrologi dan sistem Bumi | earth-science.geology.geologic-processes; earth-science.atmosphere.weather-climate; chemistry.quantitative.solution-concentration |

The six concepts target safe educational material and bounded local computation. Canonical English and corresponding Indonesian notes, version 0.1.0; draft L0 / NOASSERTION. Use existing or planned prerequisites by ID without duplicating their packages; pending material must not be treated as completed. No actual field or laboratory procedures, hazardous activities, operational forecasting, or safety-critical engineering.

- [Central Earth Science plan](https://github.com/AZWORXSCIENCE/science/blob/500315a538370fb9a79d3359f79139a31171b004/proposals/mission-07-earth-science.md)
- [Earth Science inventory](https://github.com/AZWORXSCIENCE/science/blob/500315a538370fb9a79d3359f79139a31171b004/proposals/mission-07-earth-science-inventory.json)
- [Historical Core candidate 1.1.0](https://github.com/AZWORXSCIENCE/core/blob/1c6efa83f4371135c10834d5437e956d53298b07/contracts/concept.schema.v1.1.0.json) admits earth-science. prefix; merged revision pinned: e4df870760fdefb39745a0663983d85fba404466.

The prior five research scopes remain unchanged. Source provenance and actual reproducibility records are required for later materials. Human scientific and rights reviews remain deferred, not waived, on owner instruction.

Next: scoped candidate implementation PR, structure/numerical tests and separate owner merge approval. No release or validation promotion.
