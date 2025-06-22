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
