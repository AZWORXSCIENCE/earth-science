#### Mathematical Derivations and Physical Reasoning: Plate Tectonics

##### 1. Exact Mathematical Unit Identity for Geological Rates

Because 1 mm = 10⁻⁶ km and 1 Myr = 10⁶ yr:
$$1\text{ mm yr}^{-1} = \frac{10^{-6}\text{ km}}{10^{-6}\text{ Myr}} = 1\text{ km Myr}^{-1}$$
This identity is mathematically exact and yields $d[\text{km}] = v[\text{mm yr}^{-1}] \cdot \Delta t[\text{Myr}]$ for constant velocity.

##### 2. Exact Rigid-Body Rotation on a Sphere (Euler's Fixed-Point Theorem)

By Euler's rotation theorem, any displacement of a rigid spherical cap on a sphere of radius $R$ is an instantaneous rotation about an axis passing through Earth's center, intersecting the surface at the **Euler pole** with angular velocity vector $\vec{\omega}$ ($\|\vec{\omega}\| = \omega$ in rad Myr⁻¹). For a point at position $\vec{r}$ ($\|\vec{r}\| = R$) separated by great-circle angular distance $\theta \in [0, \pi]$ from the Euler pole:
$$\vec{v} = \vec{\omega} \times \vec{r} \implies v(\theta) = \|\vec{v}\| = \omega R \sin\theta$$
Converting $\omega_{\deg}$ (in ° Myr⁻¹) via $\omega = \omega_{\deg}\frac{\pi}{180}$ with $R$ in km yields $v(\theta)$ directly in km Myr⁻¹ ≡ mm yr⁻¹. At the pole and its antipode ($\theta = 0, \pi$), $v = 0$; along the Euler equator ($\theta = 90^\circ$), speed reaches its maximum $v_{\max} = \omega R$.

##### 3. Approximate Physical Models: Constant-Rate Displacement and Symmetric Spreading

Integrating time-varying plate speed $d = \int_{t_0}^{t_1} v(t)\,dt$ simplifies to $d = v\Delta t$ **only under the approximation** that both Euler pole position and angular rate remain constant over $\Delta t$. Likewise, $v_{\text{half}} = \frac{1}{2}v_{\text{full}}$ and $t_{\text{crust}} = x / v_{\text{half}}$ assume symmetric accretion without ridge jumps or oblique spreading. Real ocean basins (such as the Southwest Indian Ridge and Nazca–Pacific boundary) exhibit measurable spreading-rate shifts of 15–50% over 5–25 Myr intervals.
