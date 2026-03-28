# Bangladesh Flood Risk Analysis

A comprehensive flood risk assessment for Bangladesh districts using the IPCC (Intergovernmental Panel on Climate Change) risk assessment framework.

## Overview

This project analyzes flood vulnerability across 64 districts of Bangladesh using multiple datasets including:
- Demographics (population, age distribution, gender)
- Flood exposure data
- Coping capacity indicators
- Vulnerability indices
- Cyclone exposure

The analysis implements the IPCC risk framework: **Risk = Hazard × Exposure × Vulnerability**

## Data Source

Data is sourced from [HDX (Humanitarian Data Exchange)](https://data.humdata.org/) - Bangladesh administrative level 2 data.

### Dataset Files

| File | Description |
|------|-------------|
| `BGD_ADM2_coping.xls` | Coping capacity indicators |
| `BGD_ADM2_demographics.xls` | Demographic data |
| `BGD_ADM2_flood_exposure.xls` | Flood exposure metrics |
| `BGD_ADM2_vulnerability.xls` | Vulnerability indicators |
| `BGD_ADM2_cyclone_exposure.xls` | Cyclone exposure data |
| `BGD_ADM2_rural_population.xls` | Rural population data |
| `BGD_ADM2_facilities.xls` | Healthcare and education facilities |
| `bgd_admin2.*` | Shapefiles for mapping |

## Project Structure

```
flood/
├── data/                    # Raw data files
│   ├── BGD_ADM2_*.xls
│   └── bgd_admin2.*
├── src/
│   └── analysis.py          # Main analysis script
├── output/                  # Generated outputs
│   ├── *.png               # Visualizations
│   └── *.xlsx              # Results data
├── docs/
│   └── REPORT.md           # Detailed analysis report
├── requirements.txt        # Python dependencies
└── README.md               # This file
```

## Installation

```bash
pip install -r requirements.txt
```

## Usage

Run the analysis:

```bash
cd src
python analysis.py
```

## Key Findings

- **64 districts** analyzed across Bangladesh
- Vulnerability indices calculated using IPCC methodology
- Risk categories: Low, Medium, High, Very High
- Child vulnerability analysis for top 10 most at-risk districts

## Output Files

- `stacked_bar_vulnerability.png` - Distribution of districts by vulnerability level
- `child_flood_vulnerable_districts_top10.png` - Top 10 districts with highest child flood vulnerability
- `risk_index_results.xlsx` - Complete risk index results for all districts

## Methodology

### IPCC Risk Framework

The analysis follows the IPCC framework:

1. **Hazard**: Flood exposure indicators
2. **Exposure**: Population and infrastructure exposed
3. **Vulnerability**: Sensitivity factors (children, elderly, women)
4. **Adaptive Capacity**: Healthcare access, education, coping mechanisms

### Vulnerability Index Formula

```
Vulnerability = (Exposure Score × Sensitivity Score) / Adaptive Capacity
```

### Risk Index Formula

```
Risk = Hazard Score × Exposure Score × Vulnerability Index
```

## License

This project is for educational and research purposes. Data is sourced from HDX under the Creative Commons license.

## Author

Created for Bangladesh Flood Risk Analysis Project
