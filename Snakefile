# === CONFIG ===
config = {
    "climate_cities": []  # Add cities here if you want to re-run parse_climate
}

# === RULE: default target ===
rule all:
    input:
        "results/agriculture_clean.csv"
        # Uncomment below if you want to re-enable climate parsing as part of full pipeline
        # "results/parsed_climate.csv"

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
        expand("data/raw/{city}.txt", city=config["climate_cities"])
    output:
        "results/parsed_climate.csv"
    shell:
        "python src/parse_climate.py 'data/raw/*.txt' {output}"
rule merge_agriculture_climate:
    input:
        agri="outputs/agriculture_clean.csv",
        climate="outputs/climate_clean.csv"
    output:
        "outputs/agri_climate_merged.csv"
    script:
        "src/merge_agri_climate.py"

# === RULE: Exploratory Data Analysis ===
rule eda:
    input:
        merged="outputs/agri_climate_merged.csv",
        script="src/eda_analysis.py"
    output:
        eda_dir=directory("outputs/eda")
    shell:
        """
        python {input.script} -i {input.merged} -o {output.eda_dir}
        """

