import yaml

def load_danger_objects():
    with open("configs/danger_objects.yaml", "r") as file:
        data = yaml.safe_load(file)

    return data["danger_objects"]