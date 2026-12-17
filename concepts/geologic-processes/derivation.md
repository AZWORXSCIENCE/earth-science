#### Mathematical Derivations and Physical Reasoning: Geologic Processes

##### 1. Exact Mathematical Derivation: First-Order Radioactive Decay and Ideal Closed-System Age

In spontaneous radioactive decay, the decay rate is proportional to the instantaneous number of parent nuclei $N(t)$ with constant decay probability per unit time $\lambda > 0$:
$$\frac{dN}{dt} = -\lambda N(t) \implies \int_{N_0}^{N(t)} \frac{dN'}{N'} = -\lambda \int_{0}^{t} dt' \implies N(t) = N_0 e^{-\lambda t}$$
Setting $N(t_{1/2}) = \frac{1}{2}N_0$ gives the exact half-life relation:
$$\frac{1}{2} = e^{-\lambda t_{1/2}} \implies \lambda = \frac{\ln 2}{t_{1/2}}$$
Under the **closed-system physical assumption** with zero initial daughter ($D_0 = 0$) and conservation of total parent + daughter atoms ($P + D^* = N_0$, with $P \equiv N(t)$):
$$D^* = N_0 - P = P\left(e^{\lambda t} - 1\right) \implies \frac{D^*}{P} = e^{\lambda t} - 1 \implies t = \frac{1}{\lambda}\ln\left(1 + \frac{D^*}{P}\right)$$
While exact for an idealized closed single-step decay chain, real mineral dating requires validating closure (via U–Pb concordia or isochron regressions when $D_0 \ne 0$) and secular equilibrium across intermediate daughters.

##### 2. Exact Conservation Derivation: 1-D Mechanical Compaction

For a vertical sediment column of unit area compacted solely by pore-fluid expulsion from initial thickness $h_0$ and porosity $\phi_0$ to final thickness $h_f$ and porosity $\phi_f < 1$, conserving incompressible solid grain volume gives:
$$h_{\text{solid}} = h_0 (1 - \phi_0) = h_f (1 - \phi_f) \implies h_f = h_0 \frac{1 - \phi_0}{1 - \phi_f}$$
Physical caveat: diagenetic mineral cementation or pressure dissolution alters solid volume and departs from pure mechanical compaction.

##### 3. Physical Scaling Relation: Seismic Moment and Moment Magnitude

Static seismic moment $M_0 = \mu A \bar{u}$ has SI units Pa·m²·m = N m. Hanks & Kanamori (1979) defined moment magnitude as:
$$M_w = \frac{2}{3}\log_{10}(M_0) - 6.07 \quad (M_0\text{ in N m})$$
Taking the difference between two earthquakes gives exact logarithmic scaling:
$$\Delta M_w = M_{w,2} - M_{w,1} = \frac{2}{3}\log_{10}\left(\frac{M_{0,2}}{M_{0,1}}\right) \implies \frac{M_{0,2}}{M_{0,1}} = 10^{1.5\,\Delta M_w}$$
Hence $\Delta M_w = +1.0$ corresponds exactly to $10^{1.5} \approx 31.623$ times larger seismic moment.
