"""
Kinetics Model for Plug Flow Reactor (PFR).

This module implements a basic PFR model using scipy's solve_ivp to track
reactant conversion and pressure drop across a catalyst bed.
"""
import numpy as np
from scipy.integrate import solve_ivp
from typing import Dict, Any

class PFRModel:
    """
    Plug Flow Reactor model for catalyst scaling.
    """
    def __init__(self, k_rate: float, rho_cat: float, porosity: float, particle_diameter: float):
        """
        Initialize the PFR model parameters.
        
        Args:
            k_rate: Reaction rate constant (m^3 / kg_cat / s)
            rho_cat: Catalyst bed density (kg / m^3)
            porosity: Void fraction of the catalyst bed
            particle_diameter: Diameter of catalyst particles (m)
            
        Raises:
            ValueError: If any parameters are negative or zero.
        """
        if any(p <= 0 for p in [k_rate, rho_cat, porosity, particle_diameter]):
            raise ValueError("All physical parameters must be strictly positive.")
            
        self.k_rate = k_rate
        self.rho_cat = rho_cat
        self.porosity = porosity
        self.particle_diameter = particle_diameter

    def _odes(self, w: float, y: np.ndarray, u_velocity: float, mu_viscosity: float) -> np.ndarray:
        """
        System of ODEs for the PFR.
        y[0] = X (Conversion)
        y[1] = P (Pressure in Pa)
        w = mass of catalyst (kg)
        """
        X, P = y
        
        # 1. Conversion derivative (dX/dW)
        # Simplified first-order: dX/dW = k_rate * (1 - X)
        dX_dw = self.k_rate * (1 - X)
        
        # 2. Pressure drop derivative (simplified Ergun surrogate)
        # dP/dw = - (constant) * velocity / density
        dp_dw = -1.0 * (u_velocity * mu_viscosity) / (self.rho_cat * self.particle_diameter**2)
        
        return np.array([dX_dw, dp_dw])

    def run_simulation(self, w_final: float, P0: float, u_velocity: float, mu_viscosity: float) -> Dict[str, Any]:
        """
        Run the PFR simulation over the given catalyst mass.
        
        Args:
            w_final: Total mass of catalyst (kg)
            P0: Initial pressure (Pa)
            u_velocity: Superficial gas velocity (m/s)
            mu_viscosity: Gas viscosity (Pa*s)
            
        Returns:
            Dictionary containing mass array, conversion array, and pressure array.
            
        Raises:
            ValueError: If mass or pressure is negative.
        """
        if w_final <= 0:
            raise ValueError("Catalyst mass must be strictly positive.")
        if P0 <= 0:
            raise ValueError("Initial pressure must be strictly positive.")
            
        y0 = [0.0, P0]  # Initial conversion=0, Pressure=P0
        w_span = (0.0, w_final)
        
        sol = solve_ivp(
            fun=lambda w, y: self._odes(w, y, u_velocity, mu_viscosity),
            t_span=w_span,
            y0=y0,
            method='RK45',
            dense_output=True
        )
        
        return {
            'mass_kg': sol.t,
            'conversion': sol.y[0],
            'pressure_pa': sol.y[1],
            'success': sol.success
        }
