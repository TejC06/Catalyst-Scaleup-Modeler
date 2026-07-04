# Release Notes: v1.0.0

## 13kg Pilot-to-Plant TEA Model

This release provides a complete, mathematical Techno-Economic Analysis (TEA) and physical reaction modeling toolkit for transitioning laboratory catalyst batches to industrial-scale continuous production.

### ✨ Key Features
- **PFR Kinetics Modeling**: Introduced `kinetics_model.py` utilizing `scipy.integrate.solve_ivp` (RK45 method) to accurately track reactant conversion and pressure drop down the length of the catalyst bed.
- **Front-End Loading (FEL) Economics**: The `EconomicModel` calculates highly accurate OPEX and CAPEX metrics, utilizing the industrial "six-tenths rule" to determine levelized unit costs ($/kg).
- **Interactive Jupyter Case Study**: A comprehensive notebook (`scaleup_case_study.ipynb`) mapping out the exact pilot-to-plant transition for a 13kg catalyst support load, including dynamic economy of scale visualizations.
- **Demo TEA Output**: Added a static, pre-rendered cost breakdown (`TEA_Cost_Analysis_Demo.md`) for quick reference on GitHub.
