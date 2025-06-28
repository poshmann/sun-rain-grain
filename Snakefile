# === RULE: default target ===
rule all:
    input:
        "results/agriculture_clean.csv",
        "results/parsed_climate.csv",
        "results/agri_climate_merged.csv"

# === RULE: Parse Agriculture Data ===
rule parse_agriculture:
    input:
        "data/raw/Agricultural_data.csv"
    output:
        "results/agriculture_clean.csv"
    script:
        "src/parse_agriculture.py"

# === RULE: Parse Climate Data ===
rule parse_climate:
    input:
        expand("data/raw/{station}", station=[
            "Frankfurt_01424_19851101_20241231_.txt",
            "Tegel_00430_19630101_20210505.txt",
            "bremen_00691_18900101_20241231.txt",
            "hannover_02014_19360101_20241231.txt",
            "koeln_02667_19570701_20241231.txt",
            "leipzig_02932_19340101_20241231.txt",
            "munich_01262_19920517_20241231.txt",
            "potsdam_0398718930101_20241231.txt",
            "stuttgart_04931_19530101_20241231.txt"
        ])
    output:
        "results/parsed_climate.csv"
    shell:
        "python src/parse_climate.py -i {input} -o {output}"

# === RULE: Merge Agri & Climate Data ===
rule merge_datasets:
    input:
        agri="results/agriculture_clean.csv",
        climate="results/parsed_climate.csv"
    output:
        "results/agri_climate_merged.csv"
    script:
        "src/merge_agri_climate.py"

