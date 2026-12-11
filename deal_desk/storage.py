import os
from models.creator import Creator

def save_creators(creators, path):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)

    with open(path, "w") as f:
        for creator in creators:
            f.write(
                f"{creator.name},{creator.platform},{creator.niche},"
                f"{creator.followers},{creator.engagement},{creator.country},"
                f"{creator.rate_per_post}\n"
            )

def load_creators(path):
    creator = []

    try:
        with open(path) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(",")
                creator.append(Creator(parts[0], parts[1], parts[2], int(parts[3]), float(parts[4]), parts[5], float(parts[6])))

    except FileNotFoundError:
        return []

    return creator

    