#### Mathematical Derivations and Physical Reasoning: Hydrology and Earth Systems

##### 1. Exact Conservation Principle: Lumped Watershed Water Balance

By conservation of water mass (assuming constant liquid water density $\rho_w$) over a watershed control volume of horizontal area $A$ during time interval $\Delta t$:
$$\Delta V_S = V_P - V_{ET} - V_Q - V_{G,\text{net}}$$
Dividing every volumetric term by basin area $A$ yields equivalent water depths ($h = V / A$):
$$\Delta S = P - ET - Q - G_{\text{net}}$$
Converting depth in millimeters (1 mm = 10⁻³ m) over basin area in square kilometers (1 km² = 10⁶ m²) gives the exact unit identity:
$$V[\text{m}^3] = \left(d \times 10^{-3}\text{ m}\right)\left(A \times 10^{6}\text{ m}^2\right) = 10^{3}\,d[\text{mm}]\,A[\text{km}^2]$$

##### 2. Exact Steady-State Closure: Global Hydrological Cycle and Residence Time

Partitioning Earth into Land, Ocean, and Atmosphere boxes in annual steady state ($\Delta S \approx 0$) yields exact coupled constraints: $Q_{\text{land}} = P_{\text{land}} - ET_{\text{land}}$, $E_{\text{ocean}} - P_{\text{ocean}} = Q_{\text{land}}$, and $(ET_{\text{land}} + E_{\text{ocean}}) = (P_{\text{land}} + P_{\text{ocean}})$. For any well-mixed reservoir of constant volume $V$ and equal steady inflow/outflow $F$, mean residence time is $\tau = V / F$. Because deep oceans and stratified aquifers are not uniformly well mixed, real water parcels span wide age distributions around $\tau$ (e.g., ~1,000-year overturning vs. ~2,977-year bulk evaporation turnover).

##### 3. Empirical Linear Law: Darcy's Law and Carbon Budget Conservation

Henri Darcy's constitutive law relates saturated laminar groundwater discharge linearly to hydraulic head gradient:
$$Q_{\text{gw}} = K A \frac{\Delta h}{\Delta L}$$
This holds only for laminar low-Reynolds-number flow in saturated, homogeneous, isotropic media, breaking down in fractured karst conduits or unsaturated soils. Likewise, the Global Carbon Budget mass-balance identity $B_{\text{IM}} = (E_{\text{FOS}} + E_{\text{LUC}}) - (G_{\text{ATM}} + S_{\text{OCEAN}} + S_{\text{LAND}})$ quantifies net observational and modeling residual error (zero under ideal exact measurement).
