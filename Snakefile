rule parse_climate:
    input:
        expand("data/raw/{city}.txt", city=config["climate_cities"])
    output:
        "results/parsed_climate.csv"
    shell:
        "python src/parse_climate.py 'data/raw/*.txt' {output}"
rule parse_agriculture:
    input:
        "data/raw/Agricultural_data.csv"
    output:
        "results/agriculture_clean.csv"
    script:
        "src/parse_agriculture.py"

