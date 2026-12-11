# Spongedesk

A lightweight Python CLI tool for matching brands with creators, pricing multi-post sponsorships, and running Monte Carlo campaign risk simulations.

## What it does

- **Matches creators to a brand** (`tools/matcher.py`): scores each creator on niche, platform, country, follower count, and budget, with a breakdown of why each score happened.
- **Builds deal quotes** (`tools/quote.py`): calculates base post pricing, add-ons, sequential discounts, Spongesor's 10% fee, and creator payout.
- **Simulates campaign risk** (`tools/simulator.py`): runs a 1,000-trial Monte Carlo simulation over reach, click-through rate, and conversion rate to estimate worst, average, best profit, and chance of breaking even.
- **Persists creator data** (`storage.py`): stores creators in a plain comma-separated text file (`data/creators.txt`) so edits survive between runs.

## Project structure

```text
deal-desk/
└── deal_desk/
    ├── main.py
    ├── storage.py
    ├── tests.py
    ├── data/
    │   └── creators.txt
    ├── models/
    │   ├── brand.py
    │   └── creator.py
    └── tools/
        ├── matcher.py
        ├── quote.py
        └── simulator.py
```

## Run it

Requires Python 3 (standard library only, no third-party packages).

```bash
cd deal_desk
python main.py
```

On the first run, `main.py` creates `data/creators.txt` with five starter creators. On later runs, it loads from that file—edit a creator's follower count or rate in `data/creators.txt` and run `python main.py` again to see the ranking update.

## Run tests

```bash
cd deal_desk
python tests.py
```

## Example output

```text
Top matches for ShieldVPN:
100  Jisan (YouTube, 50,000 followers)
     +40 niche match (tech)
     +20 platform match (YouTube)
     +15 country match (BD)
     +15 audience big enough (50,000 followers)
     +10 rate within budget (\$400)

Quote for Jisan (2 posts)
  Base: 2 x \$400.00
  + Usage rights: \$100.00
  Discounts: 10%, 5%
  Total: \$769.50
  Spongesor fee (10%): \$76.95
  Creator payout: \$692.55

Simulated 1000 campaigns for Jisan (cost \$769.50):
  worst \$-603.17 | average \(-68.19 \vert{} best\)1192.xx
  chance of profit: 35.8%
```

## Simulation assumptions

Each simulated run draws independently from uniform ranges:

| Metric | Range |
| :--- | :--- |
| Reach | 20%–50% of followers |
| Clicks | 1%–3% of reach |
| Conversions | 2%–6% of clicks |

These ranges are fixed heuristics for exploring variance, not historical ad benchmarks.
