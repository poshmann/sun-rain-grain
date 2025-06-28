import pandas as pd
import os

# Paths to cleaned datasets
agri_path = os.path.join('outputs', 'agriculture_clean.csv')
climate_path = os.path.join('outputs', 'climate_clean.csv')

# Output path
output_path = os.path.join('outputs', 'agri_climate_merged.csv')

def main():
    # Load datasets
    agri = pd.read_csv(agri_path)
    climate = pd.read_csv(climate_path)

    # Merge on 'district' and 'year'
    merged = pd.merge(agri, climate, on=['district', 'year'], how='inner')

    # Save the merged file
    merged.to_csv(output_path, index=False)
    print(f"✅ Merged file saved at {output_path}")

if __name__ == "__main__":
    main()
