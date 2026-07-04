# Techno-Economic Analysis (TEA) - Demo Output

This document provides a summary of the cost analysis and production metrics for 3D printing a **13kg Catalyst Support Load**. This data was generated using our offline TEA modeling tools to project the economics of scaling up advanced ceramic 3D printing.

## 📊 Production Metrics (13kg Scale-Up)
| Metric | Value |
|--------|-------|
| **Target Mass** | 13.0 kg |
| **Total Pieces Required** | 4,038 pieces |
| **Printer Throughput** | 0.0135 kg/hr |
| **Total Print Time** | 961.5 hours |
| **Furnace Batch Capacity** | 8.85 kg / run |
| **Print Time to Fill Furnace** | 654.4 hours |

## 💰 Cost Breakdown (Standardized Economic Rates)
The total estimated cost for the scaled production is **$541.59 per kg** (which equates to **$7.32 per operational printing hour**). 

Here is the detailed breakdown of the underlying operational expenditures (OPEX):

| Category | Cost Item | Estimated Cost | Notes |
|----------|-----------|----------------|-------|
| **Material** | Printing Material | $4.14 / hr | Extruded filament cost ($306/kg) scaled by throughput |
| **Machine** | Depreciation | $0.24 / hr | Hardware cost amortized over operational lifespan |
| **Machine** | Maintenance | $0.05 / hr | Routine maintenance and replacement parts |
| **Machine** | Energy Consumption | $0.01 / hr | Based on 0.105 kW power draw at $0.12/kWh |
| **Labor** | Machine Setup | $1.00 / hr | Job initiation, material loading, bed calibration |
| **Labor** | Post-processing | $1.00 / hr | Support removal, finishing, and cleaning |
| **Labor** | QA/QC Inspection | $0.67 / hr | Quality assurance validation and tolerance checks |
| **Post-Processing**| Heat Treatment | $0.005 / hr | Prorated continuous furnace cycle cost ($3.24/batch) |
| **General** | Scrap/Waste (5%) | $0.21 / hr | Failed prints or unusable material fraction |

---
*Note: This is a static demonstration output intended for GitHub visualization. The proprietary cost models and raw pricing spreadsheets are managed offline.*
