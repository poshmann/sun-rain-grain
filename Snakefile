# Snakefile

configfile: "config.yaml"

CITIES = config["cities"]

rule all:
    input:
        "outputs/agriculture_clean.csv",
        "outputs/parsed_climate.csv",
        "outputs/agri_climate_merged.csv",
        directory("outputs/eda"),
        "outputs/results/model_summary.txt",
        "outputs/results/city_climate_clusters.png"

# === RULE: Parse Agriculture ===
rule parse_agriculture:
    input:
        "data/raw/Agricultural_data.csv"
    output:
        "outputs/agriculture_clean.csv"
    shell:
        "python src/parse_agriculture.py -i {input} -o {output}"

# === RULE: Parse Climate ===
rule parse_climate:
    input:
        expand("data/raw/{city}", city=[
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
        "outputs/parsed_climate.csv"
    shell:
        "python src/parse_climate.py -i {input} -o {output}"

# === RULE: Merge Datasets ===
rule merge_agriculture_climate:
    input:
        agri="outputs/agriculture_clean.csv",
        climate="outputs/parsed_climate.csv"
    output:
        "outputs/agri_climate_merged.csv"
    shell:
        """
        python src/merge_agri_climate.py \
            -a {input.agri} \
            -c {input.climate} \
            -o {output}
        """

# === RULE: Exploratory Data Analysis ===
rule eda:
    input:
        merged="outputs/agri_climate_merged.csv"
    output:
        directory("outputs/eda")
    shell:
        "python src/eda_analysis.py -i {input.merged} -o {output}"

# === RULE: Model Analysis ===
rule model_analysis:
    input:
        merged="outputs/agri_climate_merged.csv"
    output:
        summary="outputs/results/model_summary.txt"
    params:
        outdir="outputs/results"
    shell:
        "python src/model_analysis.py -i {input.merged} -o {params.outdir}"

# === RULE: Climate Clustering ===
rule climate_clustering:
    input:
        merged="outputs/agri_climate_merged.csv"
    output:
        clusters="outputs/results/city_climate_clusters.png"
    params:
        outdir="outputs/results"
    shell:
        "python src/climate_clustering.py -i {input.merged} -o {params.outdir}"

