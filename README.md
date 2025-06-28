# 🌾 Climate Impact on Agriculture in Germany (1980–2020)

In this project  named "Sun,Rain & Grain", we investigate the impact of seasonal rainfall and temperature on crop yields across different regions in Germany. Using weather data from the DWD Climate Data Center and agricultural production data, we build a reproducible Snakemake workflow to process, merge, and analyze the data. Our goal is to determine how seasonal climate variability influences agricultural output over time.

## Project Idea

The goal is to explore how variables like temperature, precipitation, and sunshine duration impact:

- Crop yields over time and across regions  
- The distribution of crop types  
- Potential shifts in planting/harvesting patterns  

We will combine long-term climate data from major DWD stations (1980–2020) with crop yield data aggregated at the district level (1979–2021). The analysis includes exploratory data analysis, correlation modeling, and climate-agriculture interaction studies.

## Repository Structure

```text
Sun Rain and Grain/
├── data/
│   └── raw/                 # Raw climate data (.txt) from DWD and crop data from Thünen
├── results/                 # Processed and merged datasets
├── notebooks/               # Jupyter notebooks for data exploration and modeling
├── src/                     # Python scripts and utilities
├── docs/                    # Planning, UML diagrams, and requirements
├── README.md                # Project description and instructions
├── .gitignore               # Files to ignore in version control
├── LICENSE                  # Project license
├── CONTRIBUTING.md          # Contribution guidelines
├── CONDUCT.md               # Contributor Code of Conduct
└── Snakefile                # Main workflow file
```

## Data Sources

- **Climate Data**: [DWD Climate Data Center](https://opendata.dwd.de/climate_environment/CDC/)
- **Agricultural Data**: [Thünen Institute](https://doi.org/10.3220/DATA20231117103252-0)

Both datasets are licensed under [CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Getting Started

To run this project, make sure to have Snakemake and Python installed. This can install them via:

```bash
conda create -n crop-weather python=3.11 snakemake
conda activate crop-weather

To run the workflow:
snakemake --cores 1

Clone this repository and set up the environment:

```bash
git clone https://gitup.uni-potsdam.de/khanal/group-5-name-tbd.git
cd group-5-name-tbd
```
## Workflow Overview
This Snakemake workflow includes three main steps:

    1.Parse Agriculture Data
    Input: data/raw/Agricultural_data.csv
    Output: results/agriculture_clean.csv
    Description: Cleans and structures crop yield data for analysis.

    2.Parse Climate Data
    Input: All .txt climate station files in data/raw/
    Output: results/parsed_climate.csv
    Description: Combines and aggregates raw weather data by year and station, computing mean temperature and total rainfall.

    3.Merge Datasets
    Inputs: The cleaned agriculture and climate CSVs
    Output: results/agri_climate_merged.csv
    Description: Merges climate and agriculture data by district and year for joint analysis.


## Output Files
    After running the workflow, one will get:
    - results/agriculture_clean.csv — Cleaned crop yield data per district and year.
    - results/parsed_climate.csv — Aggregated climate statistics per station and year.
    - results/agri_climate_merged.csv — Merged dataset of agriculture and climate data, ready for analysis.

## Reproducibility
The Snakemake workflow automatically detects changes in input data or scripts. If you modify any of the raw files or processing scripts, running:

    "snakemake --cores 1"

##  How to Contribute

- Please read the [CONTRIBUTING.md](./CONTRIBUTING.md) for guidelines on how to contribute to this project.  
- See our [CODE OF CONDUCT](./CONDUCT.md) for expected behavior in this project.

##  Example: Load Climate Data (Pandas)

```python
import pandas as pd

df = pd.read_csv("data/raw/kl_Potsdam.txt", sep=";", skiprows=1)
df['MESS_DATUM'] = pd.to_datetime(df['MESS_DATUM'], format='%Y%m%d')
df[['TMK', 'RSK', 'SDK']].describe()
```

##  License

This project is licensed under the MIT License (see \`LICENSE\`).  
The datasets are reused under [CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/), crediting DWD and Thünen Institute.

##  Group 5: Sun Rain and Grain (Research Software Engineering)

- Poshan Khanal  
- Qazi Novera Tansue Nasa  
- Joudi Alzaeem

