import csv, json

def load_mapping(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def validate_row(row, required):
    errors = []
    for col in required:
        if col not in row or row[col].strip() == "":
            errors.append(f"Missing required field: {col}")
    return errors

def map_row(row, mapping):
    output = {}
    for src, tgt in mapping.items():
        output[tgt] = row.get(src, "").strip()
    return output

def convert(csv_path, map_path, required, out_path):
    mapping = load_mapping(map_path)
    required = [r.strip() for r in required]

    results = []
    errors = []

    with open(csv_path, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for i, row in enumerate(reader, start=2):
            er = validate_row(row, required)
            if er:
                errors.append({"row": i, "errors": er, "data": row})
            results.append(map_row(row, mapping))

    output = {"data": results, "errors": errors}

    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(output, f, indent=2)

    print("✔ Conversion completed!")
    print(f"✔ Output saved in: {out_path}")

# Run program
csv_file = "orders.csv"
mapping_file = "mapping.json"
required_fields = ["order_id", "amount"]
output_file = "output.json"

convert(csv_file, mapping_file, required_fields, output_file)
