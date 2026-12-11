from models.creator import Creator
from models.brand import Brand
from tools.matcher import rank_creators
from tools.quote import Quote
from tools.simulator import simulate_campaign
from storage import save_creators, load_creators


DATA_FILE = "data/creators.txt"


def seed_creators():
    return [
        Creator("Jisan", "YouTube", "tech", 50000, 4.0, "BD", 400.0),
        Creator("Priya", "TikTok", "fashion", 120000, 6.5, "IN", 900.0),
        Creator("Tanvir", "YouTube", "gaming", 80000, 5.0, "BD", 600.0),
        Creator("Farah", "Instagram", "tech", 20000, 7.5, "BD", 250.0),
        Creator("Kenji", "YouTube", "tech", 200000, 3.0, "JP", 1500.0),
    ]


def main():
    creators = load_creators(DATA_FILE)
    if not creators:
        creators = seed_creators()
        save_creators(creators, DATA_FILE)
        print("No saved creators found: created the starter list.")

    brand = Brand("ShieldVPN", "tech", ["YouTube", "Instagram"], 1000.0, ["BD", "IN"], 25000)
    ranked = rank_creators(creators, brand)

    print(f"Top matches for {brand.name}:")
    for score, creator, reasons in ranked[:3]:
        print(f"{score:>3}  {creator}")
        for reason in reasons:
            print(f"     {reason}")

    top_creator = ranked[0][1]
    quote = Quote(top_creator, 2)
    quote.add_on("Usage rights", 100.0)
    quote.add_discount(10)
    quote.add_discount(5)
    print(quote)

    cost = quote.total()
    summary = simulate_campaign(top_creator, cost, 50.0, 1000, seed=42)
    print(f"Simulated {summary['runs']} campaigns for {top_creator.name} (cost ${cost:.2f}):")
    print(
        f"  worst ${summary['worst']:.2f}"
        f" | average ${summary['average']:.2f}"
        f" | best ${summary['best']:.2f}"
    )
    print(f"  chance of profit: {summary['chance_profitable']:.1f}%")


if __name__ == "__main__":
    main()