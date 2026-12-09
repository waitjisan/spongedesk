import random

def simulate_campaign(creator, cost, value_per_conversion, runs=1000, seed=None):
    """Simulate a campaign multiple times and summarize profit outcomes."""
    profitable_runs = 0
    total_profit = 0
    ran = []
    final_dict = {'runs': 0,
                  'worst': None,
                  'average': 0,
                  'best': None,
                  'chance_profitable': 0}

    if seed is not None:
        random.seed(seed)

    for _ in range(runs):
        reach = creator.followers * (0.20 + random.random() * 0.30)
        clicks = reach * (0.01 + random.random() * 0.02)
        conversions = clicks * (0.02 + random.random() * 0.04)
        profit = conversions * value_per_conversion - cost
        ran.append((reach, clicks, conversions, profit))

    for reach, clicks, conversions, profit in ran:
        final_dict['runs'] += 1
        total_profit += profit

        if profit > 0:
            profitable_runs += 1

        if final_dict['worst'] is None or final_dict['worst'] > profit:
            final_dict['worst'] = profit

        if final_dict['best'] is None or final_dict['best'] < profit:
            final_dict['best'] = profit

    final_dict['worst'] = round(final_dict['worst'], 2)
    final_dict['average'] = round(total_profit / runs, 2)
    final_dict['best'] = round(final_dict['best'], 2)
    final_dict['chance_profitable'] = round((profitable_runs / runs) * 100, 1)

    return final_dict