from models.creator import Creator

def save_creators(creators, path):
    with open(path, 'w') as f:
        for creator in creators:
            f.write(f"{creator.name},{creator.platform},{creator.niche},{creator.followers},{creator.engagement},{creator.country},{creator.rate_per_post}\n")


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

    