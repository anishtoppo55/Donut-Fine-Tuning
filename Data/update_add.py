import json
import os

BASE_PATH = os.path.abspath("Data/donut_data/images")

def update_paths(input_file, output_file):
    with open(input_file, "r") as f:
        data = json.load(f)

    for item in data:
        filename = os.path.basename(item["image"])
        item["image"] = os.path.join(BASE_PATH, filename)

    with open(output_file, "w") as f:
        json.dump(data, f, indent=2)

    print(f"Updated: {output_file}")


# Run for all splits
update_paths("Data/donut_data/train.json", "Data/donut_data/train_updated.json")
update_paths("Data/donut_data/val.json", "Data/donut_data/val_updated.json")
update_paths("Data/donut_data/test.json", "Data/donut_data/test_updated.json")