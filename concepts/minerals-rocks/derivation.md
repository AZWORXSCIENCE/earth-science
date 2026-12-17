#### Mathematical Derivations and Physical Reasoning: Minerals and Rocks

##### 1. Exact Mathematical Relationships (Density, Specific Gravity, and Volume-Weighted Mixtures)

By definition, mass density and specific gravity are exact algebraic ratios:
$$\rho = \frac{m}{V}, \qquad G_s = \frac{\rho}{\rho_w}$$
Converting laboratory mineralogical units (g cm⁻³) to SI (kg m⁻³) uses exact decimal scaling:
$$1\text{ g cm}^{-3} = \frac{10^{-3}\text{ kg}}{(10^{-2}\text{ m})^3} = 10^{3}\text{ kg m}^{-3}$$

Consider a composite rock of total volume $V_{\text{total}}$ partitioned completely into $n$ non-overlapping solid mineral phases of volumes $V_1, \dots, V_n$ ($\sum_{i=1}^n V_i = V_{\text{total}}$) and densities $\rho_1, \dots, \rho_n$. By exact conservation of mass ($m_{\text{total}} = \sum_{i=1}^n \rho_i V_i$), defining each modal volume fraction as $f_i = V_i / V_{\text{total}}$ yields the exact linear mixture identity:
$$\rho_{\text{bulk}} = \frac{m_{\text{total}}}{V_{\text{total}}} = \sum_{i=1}^{n} \frac{V_i}{V_{\text{total}}}\rho_i = \sum_{i=1}^{n} f_i \rho_i, \qquad \sum_{i=1}^{n} f_i = 1$$

For a two-phase porous sedimentary rock with solid volume $V_s$ (grain density $\rho_g$), pore volume $V_p$ (fluid density $\rho_f$), and total porosity $\phi = V_p / (V_s + V_p) \in [0, 1]$, setting $f_s = 1 - \phi$ and $f_p = \phi$ gives directly:
$$\rho_{\text{porous}} = (1 - \phi)\rho_g + \phi\rho_f$$

##### 2. Qualitative Scientific Reasoning vs. Idealized Approximations

Scratch resistance combines elastic modulus, plastic dislocation motion, fracture toughness, and cleavage anisotropy; therefore, Mohs numbers 1–10 form an empirical ordinal ranking rather than a closed-form equation. Likewise, ideal rock bulk density omits microcracks, grain-boundary weathering, and mineral zoning, while IUGS silica boundaries (45, 52, 63 wt% SiO₂) represent pragmatic classification conventions across continuous magmatic chemistry.
