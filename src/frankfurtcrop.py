import pandas as pd
import os

# Create folder if it doesn't exist
os.makedirs("frankfurt/figure", exist_ok=True)

# Explicitly define the correct column names
columns = [
    'STATIONS_ID', 'MESS_DATUM', 'QN_3', 'FX', 'FM', 'QN_4', 'RSK', 'RSKF',
    'SDK', 'SHK_TAG', 'NM', 'VPM', 'PM', 'TMK', 'UPM', 'TXK', 'TNK', 'TGK', 'eor'
]

# Full path to Frankfurt .txt file (adjust if necessary)
climate_path = "/Volumes/learning/RSE/group/Git.up/group-5-name-tbd/data/raw/Frankfurt_01424_19851101_20241231_.txt"

# Read the file with NO header and manually set column names
climate_df = pd.read_csv(climate_path, sep=';', header=None, names=columns, skiprows=1)


# Remove whitespace around column names (just in case)
climate_df.columns = climate_df.columns.str.strip()

# Print column names to verify
print("Columns:", climate_df.columns.tolist())

# Convert MESS_DATUM to datetime
climate_df['MESS_DATUM'] = pd.to_datetime(climate_df['MESS_DATUM'], format='%Y%m%d')

# Replace missing values
climate_df.replace(-999, pd.NA, inplace=True)

# Add YEAR column
climate_df['YEAR'] = climate_df['MESS_DATUM'].dt.year

# Aggregate annually: mean temperature, total rainfall, total sunshine
annual_climate = climate_df.groupby('YEAR').agg({
    'TMK': 'mean',
    'RSK': 'sum',
    'SDK': 'sum'
}).reset_index()

# Print result
print("\nAnnual Climate Summary:")
print(annual_climate.head())


# Load agricultural yield data
agri_path = "/Volumes/learning/RSE/group/Git.up/group-5-name-tbd/data/raw/Agricultural_data.csv"
agri_df = pd.read_csv(agri_path)

# Preview the dataset
print("Agricultural Data Sample:")
print(agri_df.head())

print("Agricultural Data Columns:", agri_df.columns.tolist())

# Merge datasets on year
merged_df = pd.merge(agri_df, annual_climate, left_on='year', right_on='YEAR')

# Preview merged data
print("\nMerged Data:")
print(merged_df.head())


# correlation between temperature, rainfall, sunshine, and yield
import seaborn as sns
import matplotlib.pyplot as plt

# Filter out rows with missing crop values
clean_df = merged_df.dropna(subset=['value'])


# Create a heatmap of correlations
corr = clean_df[['value', 'TMK', 'RSK', 'SDK']].corr()
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Between Crop Yield and Climate Variables")
plt.savefig("frankfurt/figure/fra_correlation_heatmap.png", dpi=300, bbox_inches='tight')
plt.close()

#Plot crop yield vs. climate variables
sns.scatterplot(data=clean_df, x='TMK', y='value', hue='var')
plt.title("Crop Yield vs Mean Temperature")
plt.xlabel("Mean Annual Temperature (°C)")
plt.ylabel("Crop Yield")
plt.show()
plt.savefig("frankfurt/figure/fra_crop yield vs. climate variables.png", dpi=300, bbox_inches='tight')
plt.close()

#Focus on Frankfurt or a specific crop
frankfurt_df = clean_df[clean_df['district'].str.contains("Frankfurt")]
wheat_df = clean_df[clean_df['var'].str.lower().str.contains("wheat")]

# Analyze crop yield by rainfall

# Bin rainfall into categories
frankfurt_df['RSK_bin'] = pd.cut(frankfurt_df['RSK'], bins=5)  # 5 rainfall ranges

# Group by rainfall range and crop type
rainfall_group = frankfurt_df.groupby(['RSK_bin', 'var'])['value'].mean().reset_index()

# Sort within each bin
top_crops_by_rainfall = rainfall_group.sort_values(['RSK_bin', 'value'], ascending=[True, False])

# Show top crops per rainfall range
print(top_crops_by_rainfall)

# Bin sunshine into categories
frankfurt_df['SDK_bin'] = pd.cut(frankfurt_df['SDK'], bins=5)

# Group by sunshine range and crop
sunshine_group = frankfurt_df.groupby(['SDK_bin', 'var'])['value'].mean().reset_index()

# Sort and display
top_crops_by_sunshine = sunshine_group.sort_values(['SDK_bin', 'value'], ascending=[True, False])

print(top_crops_by_sunshine)

top_crops_by_rainfall.to_csv("frankfurt/figure/top_crops_by_rainfall.csv", index=False)
top_crops_by_sunshine.to_csv("frankfurt/figure/top_crops_by_sunshine.csv", index=False)

#visualize
import seaborn as sns
sns.barplot(data=top_crops_by_rainfall, x='RSK_bin', y='value', hue='var')
plt.xticks(rotation=45)
plt.title("Average Yield by Rainfall Range in Frankfurt")
plt.savefig("frankfurt/figure/yield_by_rainfall_frankfurt.png", dpi=300, bbox_inches='tight')
plt.close()
