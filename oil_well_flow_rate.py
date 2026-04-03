"""
Oil Well Fluid Flow Rate Calculator
====================================
This module provides functions to calculate fluid flow rates in oil wells
using various petroleum engineering methods.
"""

import math


class OilWellFlowCalculator:
    """Calculate oil well fluid flow rates using different methods."""
    
    @staticmethod
    def darcy_law_flow_rate(permeability, cross_section_area, pressure_diff, 
                            viscosity, length):
        """
        Calculate flow rate using Darcy's Law.
        
        Formula: Q = (k * A * ΔP) / (μ * L)
        
        Parameters:
        -----------
        permeability (float): Permeability in Darcies or mD (millidarcies)
        cross_section_area (float): Cross-sectional area in cm²
        pressure_diff (float): Pressure difference in atmospheres
        viscosity (float): Dynamic viscosity in centipoise (cP)
        length (float): Length of flow path in cm
        
        Returns:
        --------
        float: Flow rate in cm³/s
        """
        if viscosity == 0:
            raise ValueError("Viscosity cannot be zero")
        if length == 0:
            raise ValueError("Length cannot be zero")
        
        # Darcy's Law: Q = (k * A * ΔP) / (μ * L)
        flow_rate = (permeability * cross_section_area * pressure_diff) / (viscosity * length)
        return flow_rate
    
    @staticmethod
    def productivity_index_method(pi, reservoir_pressure, flowing_pressure):
        """
        Calculate flow rate using Productivity Index method.
        
        Formula: Q = PI * (Pr - Pwf)
        
        Parameters:
        -----------
        pi (float): Productivity Index in bbl/day/psi
        reservoir_pressure (float): Reservoir pressure in psi
        flowing_pressure (float): Flowing bottom-hole pressure in psi
        
        Returns:
        --------
        float: Flow rate in barrels per day (bbl/day)
        """
        if reservoir_pressure <= flowing_pressure:
            raise ValueError("Reservoir pressure must be greater than flowing pressure")
        
        # Q = PI * (Pr - Pwf)
        flow_rate = pi * (reservoir_pressure - flowing_pressure)
        return flow_rate
    
    @staticmethod
    def vogel_method(absolute_open_flow, reservoir_pressure, flowing_pressure):
        """
        Calculate flow rate using Vogel's equation for solution gas drive.
        
        Formula: Q/QAOF = 1 - 0.2(Pwf/Pr) - 0.8(Pwf/Pr)²
        
        Parameters:
        -----------
        absolute_open_flow (float): Absolute open flow rate in bbl/day
        reservoir_pressure (float): Reservoir pressure in psi
        flowing_pressure (float): Flowing bottom-hole pressure in psi
        
        Returns:
        --------
        float: Flow rate in barrels per day (bbl/day)
        """
        if reservoir_pressure == 0:
            raise ValueError("Reservoir pressure cannot be zero")
        
        pressure_ratio = flowing_pressure / reservoir_pressure
        
        # Vogel's equation
        normalized_flow = 1 - 0.2 * pressure_ratio - 0.8 * (pressure_ratio ** 2)
        flow_rate = absolute_open_flow * normalized_flow
        
        return max(0, flow_rate)  # Flow rate cannot be negative
    
    @staticmethod
    def convert_units(value, from_unit, to_unit):
        """
        Convert between common oil well flow rate units.
        
        Supported units: bbl/day, m³/day, L/day, cm³/s
        
        Parameters:
        -----------
        value (float): Value to convert
        from_unit (str): Source unit
        to_unit (str): Target unit
        
        Returns:
        --------
        float: Converted value
        """
        conversion_factors = {
            ('bbl/day', 'm³/day'): 0.159,
            ('m³/day', 'bbl/day'): 6.289,
            ('bbl/day', 'L/day'): 159,
            ('L/day', 'bbl/day'): 0.00629,
            ('m³/day', 'L/day'): 1000,
            ('L/day', 'm³/day'): 0.001,
            ('bbl/day', 'cm³/s'): 1.84,
            ('cm³/s', 'bbl/day'): 0.544,
        }
        
        key = (from_unit, to_unit)
        if from_unit == to_unit:
            return value
        if key in conversion_factors:
            return value * conversion_factors[key]
        
        raise ValueError(f"Conversion from {from_unit} to {to_unit} not supported")


def main():
    """Example usage of oil well flow rate calculator."""
    
    print("=" * 60)
    print("OIL WELL FLUID FLOW RATE CALCULATOR")
    print("=" * 60)
    
    calculator = OilWellFlowCalculator()
    
    # Example 1: Darcy's Law Method
    print("\n1. DARCY'S LAW METHOD")
    print("-" * 60)
    print("Parameters:")
    print("  Permeability: 100 mD (millidarcies)")
    print("  Cross-sectional area: 50 cm²")
    print("  Pressure difference: 5 atm")
    print("  Viscosity: 10 cP (centipoise)")
    print("  Length: 200 cm")
    
    q1 = calculator.darcy_law_flow_rate(
        permeability=100,          # mD
        cross_section_area=50,     # cm²
        pressure_diff=5,           # atm
        viscosity=10,              # cP
        length=200                 # cm
    )
    print(f"\nFlow Rate: {q1:.4f} cm³/s")
    
    # Example 2: Productivity Index Method
    print("\n2. PRODUCTIVITY INDEX METHOD")
    print("-" * 60)
    print("Parameters:")
    print("  Productivity Index: 0.5 bbl/day/psi")
    print("  Reservoir pressure: 3000 psi")
    print("  Flowing bottom-hole pressure: 2000 psi")
    
    q2 = calculator.productivity_index_method(
        pi=0.5,                    # bbl/day/psi
        reservoir_pressure=3000,   # psi
        flowing_pressure=2000      # psi
    )
    print(f"\nFlow Rate: {q2:.2f} bbl/day")
    
    # Convert to other units
    q2_m3_day = calculator.convert_units(q2, 'bbl/day', 'm³/day')
    print(f"Flow Rate (converted): {q2_m3_day:.2f} m³/day")
    
    # Example 3: Vogel's Method
    print("\n3. VOGEL'S METHOD (Solution Gas Drive)")
    print("-" * 60)
    print("Parameters:")
    print("  Absolute Open Flow (AOF): 1000 bbl/day")
    print("  Reservoir pressure: 2500 psi")
    print("  Flowing bottom-hole pressure: 1800 psi")
    
    q3 = calculator.vogel_method(
        absolute_open_flow=1000,   # bbl/day
        reservoir_pressure=2500,   # psi
        flowing_pressure=1800      # psi
    )
    print(f"\nFlow Rate: {q3:.2f} bbl/day")
    
    # Interactive calculation
    print("\n" + "=" * 60)
    print("INTERACTIVE FLOW RATE CALCULATION")
    print("=" * 60)
    
    user_choice = input("\nSelect method:\n1. Darcy's Law\n2. Productivity Index\n3. Vogel's\nEnter choice (1-3): ").strip()
    
    if user_choice == "1":
        print("\n--- Darcy's Law Calculation ---")
        try:
            k = float(input("Enter permeability (mD): "))
            A = float(input("Enter cross-sectional area (cm²): "))
            dP = float(input("Enter pressure difference (atm): "))
            mu = float(input("Enter viscosity (cP): "))
            L = float(input("Enter length (cm): "))
            
            result = calculator.darcy_law_flow_rate(k, A, dP, mu, L)
            print(f"\nFlow Rate: {result:.4f} cm³/s")
        except ValueError as e:
            print(f"Error: {e}")
    
    elif user_choice == "2":
        print("\n--- Productivity Index Calculation ---")
        try:
            pi = float(input("Enter Productivity Index (bbl/day/psi): "))
            Pr = float(input("Enter reservoir pressure (psi): "))
            Pwf = float(input("Enter flowing pressure (psi): "))
            
            result = calculator.productivity_index_method(pi, Pr, Pwf)
            print(f"\nFlow Rate: {result:.2f} bbl/day")
        except ValueError as e:
            print(f"Error: {e}")
    
    elif user_choice == "3":
        print("\n--- Vogel's Method Calculation ---")
        try:
            AOF = float(input("Enter Absolute Open Flow (bbl/day): "))
            Pr = float(input("Enter reservoir pressure (psi): "))
            Pwf = float(input("Enter flowing pressure (psi): "))
            
            result = calculator.vogel_method(AOF, Pr, Pwf)
            print(f"\nFlow Rate: {result:.2f} bbl/day")
        except ValueError as e:
            print(f"Error: {e}")
    
    else:
        print("Invalid choice!")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
