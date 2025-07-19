import pandas as pd

# load full agri table
ag = pd.read_csv("data/raw/Agricultural_data.csv")

# filter for Potsdam, years 2018 & 2019
ag_ex = ag[(ag["district"] == "Potsdam") & (ag["year"].isin([2018, 2019]))]

# write out
ag_ex.to_csv("data/example/agri/Agricultural_data_potsdam_example.csv", index=False)
print(f"Wrote {len(ag_ex)} rows to data/example/agri/Agricultural_data_potsdam_example.csv")

