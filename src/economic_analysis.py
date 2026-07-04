"""
Techno-Economic Analysis (TEA) module for catalyst scale-up.

This module evaluates Front-End Loading (FEL) metrics, calculating OPEX, CAPEX,
and levelized cost of production for advanced catalyst materials.
"""
from typing import Dict

class EconomicModel:
    """
    Evaluates industrial economics for a specified catalyst support load.
    """
    
    def __init__(self, precursor_cost_per_kg: float, energy_cost_per_kwh: float, equipment_lifetime_yrs: int = 10):
        """
        Initialize base economic parameters.
        
        Args:
            precursor_cost_per_kg: Cost of raw materials ($/kg)
            energy_cost_per_kwh: Electricity cost ($/kWh)
            equipment_lifetime_yrs: Amortization period for CAPEX (years)
            
        Raises:
            ValueError: If any costs are negative.
        """
        if precursor_cost_per_kg < 0 or energy_cost_per_kwh < 0 or equipment_lifetime_yrs <= 0:
            raise ValueError("Costs and lifetime must be positive numbers.")
            
        self.precursor_cost = precursor_cost_per_kg
        self.energy_cost = energy_cost_per_kwh
        self.lifetime = equipment_lifetime_yrs
        
    def calculate_capex(self, reactor_volume_m3: float, scaling_factor: float = 0.6) -> float:
        """
        Calculate Capital Expenditure (CAPEX) using the six-tenths rule.
        
        Args:
            reactor_volume_m3: Volume of the industrial reactor.
            scaling_factor: Economy of scale factor (typically 0.6 to 0.7).
            
        Returns:
            Estimated CAPEX in USD.
        """
        if reactor_volume_m3 <= 0:
            raise ValueError("Reactor volume must be strictly positive.")
            
        base_cost = 50000.0  # $50,000 for a 1m^3 base reactor
        base_volume = 1.0
        return base_cost * (reactor_volume_m3 / base_volume) ** scaling_factor

    def calculate_opex(self, catalyst_mass_kg: float, energy_kwh_per_kg: float) -> float:
        """
        Calculate annual Operating Expenditure (OPEX).
        
        Args:
            catalyst_mass_kg: Total mass of catalyst produced per year.
            energy_kwh_per_kg: Energy required to process 1 kg of catalyst.
            
        Returns:
            Estimated annual OPEX in USD.
            
        Raises:
            ValueError: If input variables are negative.
        """
        if catalyst_mass_kg < 0 or energy_kwh_per_kg < 0:
            raise ValueError("Mass and energy requirements cannot be negative.")
            
        raw_material_cost = catalyst_mass_kg * self.precursor_cost
        total_energy_kwh = catalyst_mass_kg * energy_kwh_per_kg
        utility_cost = total_energy_kwh * self.energy_cost
        
        # Assume labor and maintenance as a 20% overhead on raw+utility
        return (raw_material_cost + utility_cost) * 1.2

    def fel_metrics(self, catalyst_mass_kg: float, reactor_volume_m3: float, energy_kwh_per_kg: float) -> Dict[str, float]:
        """
        Generate Front-End Loading (FEL) summary metrics.
        
        Args:
            catalyst_mass_kg: Total mass processed annually.
            reactor_volume_m3: Reactor volume for CAPEX.
            energy_kwh_per_kg: Energy intensity.
            
        Returns:
            Dictionary containing CAPEX, annual OPEX, and unit cost ($/kg).
        """
        capex = self.calculate_capex(reactor_volume_m3)
        opex_annual = self.calculate_opex(catalyst_mass_kg, energy_kwh_per_kg)
        
        # Annualized CAPEX (Straight line depreciation)
        annualized_capex = capex / self.lifetime
        total_annual_cost = annualized_capex + opex_annual
        
        unit_cost = total_annual_cost / catalyst_mass_kg if catalyst_mass_kg > 0 else float('inf')
        
        return {
            "CAPEX_USD": round(capex, 2),
            "Annual_OPEX_USD": round(opex_annual, 2),
            "Levelized_Unit_Cost_USD_per_kg": round(unit_cost, 2)
        }
