# Process simulation

DWSIM is a candidate process simulator for flowsheet-level work. Official tutorials: https://dwsim.org/tutorials/en/index.html

A stream table containing temperatures, duties, and heat-capacity flow rates is enough for some pinch/HEN calculations, but not enough to reconstruct a rigorous refinery flowsheet.

A rigorous model may require:
- stream composition and component assay;
- pressure and phase information;
- thermodynamic property package and interaction parameters;
- mass flow and enthalpy data;
- exchanger geometry and configuration;
- pressure drop, fouling resistance, and operating constraints;
- heater, furnace, column, pump, and utility-system specifications.

Use DWSIM for flowsheet and equipment-level calculations when the required inputs exist. Use Python/Pyomo or another optimization framework for explicit HEN superstructure optimization where appropriate. Record software versions, property methods, solver settings, and convergence criteria.
