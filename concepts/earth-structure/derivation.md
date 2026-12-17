#### Mathematical Derivations and Physical Reasoning: Earth Structure

##### 1. Exact Mathematical Relationships (Spherical Geometry and Shell Conservation)

For a mathematically exact concentric sphere of radius $R$, integrating infinitesimal spherical shells of surface area $4\pi r^2$ and thickness $dr$ from $r = 0$ to $r = R$ gives the exact volume:
$$V(R) = \int_{0}^{R} 4\pi r^{2}\,dr = \frac{4}{3}\pi R^{3}$$
Consequently, the exact volume of any concentric spherical shell bounded by inner radius $r_{\text{inner}}$ and outer radius $r_{\text{outer}}$ ($0 \le r_{\text{inner}} \le r_{\text{outer}}$) is:
$$V_{\text{shell}} = \int_{r_{\text{inner}}}^{r_{\text{outer}}} 4\pi r^{2}\,dr = \frac{4}{3}\pi \left(r_{\text{outer}}^{3} - r_{\text{inner}}^{3}\right)$$
When $N$ contiguous shells span $0 = r_0 < r_1 < \dots < r_N = R$, the telescoping sum preserves total volume identically (exact mathematical conservation):
$$\sum_{i=1}^{N} V_{\text{shell},i} = \frac{4}{3}\pi \sum_{i=1}^{N} \left(r_i^3 - r_{i-1}^3\right) = \frac{4}{3}\pi R^3 = V(R)$$
Similarly, for an exact radial density profile $\rho(r)$, total mass and bulk mean density are defined exactly by:
$$M = \int_{0}^{R} 4\pi r^{2}\rho(r)\,dr, \qquad \bar{\rho} = \frac{M}{V(R)}$$

##### 2. Approximate Physical Model: Piecewise-Constant 4-Layer Interior

Replacing continuous radial compression $\rho(r)$ with constant representative densities $\rho_i$ across $N = 4$ major shells yields the approximate planetary mass:
$$M_{\text{approx}} = \sum_{i=1}^{4} \rho_i V_{\text{shell},i}, \qquad \bar{\rho}_{\text{approx}} = \frac{\sum_{i=1}^{4} \rho_i V_{\text{shell},i}}{V(R)}$$
Because Earth is an oblate spheroid (flattening $f = (R_{\text{eq}} - R_{\text{pol}})/R_{\text{eq}} = 0.003353$) with continuous self-compression (mantle density increases from 3.38 to 5.57 g cm⁻³ in PREM), this 4-layer model is an educational approximation rather than a deep equation of state. With PREM boundary radii and representative layer densities (12,900, 10,900, 4,450, and 2,800 kg m⁻³), $M_{\text{approx}} = 5.9537 \times 10^{24}$ kg agrees with NASA's observed mass ($5.9722 \times 10^{24}$ kg) within −0.31%.

##### 3. Approximate Physical Model: Shallow Hydrostatic Pressure vs. Deep Self-Gravitating Equilibrium

In hydrostatic equilibrium inside a spherically symmetric self-gravitating body, radial pressure satisfies the exact differential balance:
$$\frac{dP}{dr} = -\rho(r)g(r), \qquad g(r) = \frac{G}{r^2}\int_{0}^{r} 4\pi s^{2}\rho(s)\,ds$$
Substituting depth $z = R - r$ ($dz = -dr$) gives $dP/dz = \rho(z)g(z)$. Only at shallow depths ($z \ll R$, upper crust) where both $\rho(z) \approx \rho_0$ and $g(z) \approx g_0$ remain nearly constant does integration from $P(0) \approx 0$ yield the linear lithostatic approximation:
$$P(z) \approx \rho_0 g_0 z$$
Applying $P = \rho g_0 z$ all the way to Earth's center with bulk density 5,513 kg m⁻³ gives ~344 GPa—close to PREM's 364 GPa only by fortuitous partial cancellation of two large errors (underestimating deep core density while ignoring that $g(r) \to 0$ at $r = 0$).

##### 4. Approximate Physical Model: 1-D Steady Conductive Geothermal Gradient

From Fourier's law of 1-D vertical heat conduction with constant thermal conductivity $k$ and zero internal heat generation:
$$q = k\frac{dT}{dz} \implies G = \frac{dT}{dz} = \frac{q}{k} = \text{constant} \implies T(z) = T_0 + G z$$
This linear profile approximates the top few kilometers of stable continental crust ($G \approx 25\text{–}30$ K km⁻¹). Deeper in the crust, radiogenic heat production curves $T(z)$ concave downward, and in the convecting mantle adiabatic compression sets $(dT/dz)_{\text{ad}} = \alpha g T / c_p \approx 0.3$ K km⁻¹.
