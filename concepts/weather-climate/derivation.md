#### Mathematical Derivations and Physical Reasoning: Atmosphere, Weather and Climate

##### 1. Hydrostatic Barometric Equations (Isothermal vs. Linear-Lapse Troposphere)

Combining vertical **hydrostatic equilibrium** with the **ideal gas law** for dry air ($\rho = P M / (R T)$):
$$\frac{dP}{dz} = -\rho g_0 = -\frac{P M g_0}{R T(z)} \implies \frac{dP}{P} = -\frac{M g_0}{R T(z)}\,dz$$
For an **isothermal approximation** ($T(z) = T_0 = \text{const}$), integration from $z = 0$ ($P = P_0$) yields:
$$P(z) = P_0 \exp\left(-\frac{z}{H}\right), \qquad H = \frac{R T_0}{M g_0}$$
For a **constant tropospheric lapse rate** ($T(z) = T_0 - L z$, $L > 0$, $0 \le z \le 11$ km), substituting $dT = -L\,dz$ gives:
$$\int_{P_0}^{P(z)} \frac{dP'}{P'} = \frac{M g_0}{R L} \int_{T_0}^{T_0 - Lz} \frac{dT'}{T'} \implies P(z) = P_0 \left(1 - \frac{L z}{T_0}\right)^{\frac{g_0 M}{R L}}$$
Both equations neglect moisture buoyancy, vertical accelerations in storms, and the ~0.3% drop in $g(z)$ across 11 km.

##### 2. Zero-Dimensional Planetary Energy Balance and Single-Layer Gray Greenhouse Model

Solar power intercepted by Earth's disk ($\pi R^2 S_0(1-\alpha)$) distributed across Earth's spherical area ($4\pi R^2$) gives $F_{\text{abs}} = \frac{S_0}{4}(1 - \alpha)$. Equating absorbed solar flux to blackbody Stefan–Boltzmann emission $\sigma T_{\text{eff}}^4$ yields:
$$T_{\text{eff}} = \left[\frac{S_0 (1 - \alpha)}{4\sigma}\right]^{1/4}$$

Adding an idealized isothermal atmospheric slab transparent to shortwave radiation with uniform longwave absorptivity/emissivity $\varepsilon \in [0, 1]$ gives two radiative balance conditions:
- **Top-of-Atmosphere Balance:** $F_{\text{abs}} = (1 - \varepsilon)\sigma T_s^4 + \varepsilon\sigma T_a^4$
- **Atmospheric Layer Balance:** $\varepsilon \sigma T_s^4 = 2\varepsilon \sigma T_a^4 \implies \sigma T_a^4 = \frac{1}{2}\sigma T_s^4$ (for $\varepsilon > 0$)

Substituting into the TOA balance yields:
$$\sigma T_{\text{eff}}^4 = \left(1 - \frac{\varepsilon}{2}\right)\sigma T_s^4 \implies T_s = T_{\text{eff}}\left(\frac{2}{2 - \varepsilon}\right)^{1/4}$$
At $\varepsilon = 0$ (no greenhouse gases), $T_s = T_{\text{eff}}$ exactly; at $\varepsilon = 1$ (opaque single layer), $T_s = 2^{1/4} T_{\text{eff}} \approx 1.1892\,T_{\text{eff}}$. Real atmospheres depart from this gray-slab model due to spectral absorption bands, convective latent/sensible heat fluxes, clouds, and meridional energy transport.
