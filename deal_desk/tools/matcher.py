def score_match(creator, brand):
    """It scores and provides reasons for a brand considering to sponsor a creator"""

    score = 0
    reasons = []

    if creator.niche == brand.niche:
        score += 40
        reasons.append(f"+40 niche match ({creator.niche})")
    else:
        reasons.append(f"+0 niche mismatch ({creator.niche} vs {brand.niche})")

    for p in brand.platforms:
        if p == creator.platform:
            score += 20
            reasons.append(f"+20 platform match ({creator.platform})")
            break
        else:
            reasons.append(f"+0 platform not wanted ({creator.platform})")

    for c in brand.countries:
        if c == creator.country:
            score += 15
            reasons.append(f"+15 country match ({creator.country})")
            break
        else:
            reasons.append(f"+0 country not targeted ({creator.country})")

    if creator.followers >= brand.min_followers:
        score += 15
        reasons.append(f"+15 audience big enough ({creator.followers:,} followers)")
    else:
        reasons.append(f"+0 audience too small ({creator.followers:,} followers)")

    if creator.rate_per_post <= brand.budget:
        score += 10
        reasons.append(f"+10 rate within budget (${creator.rate_per_post:.0f})")
    else:
        reasons.append(f"+0 rate over budget (${creator.rate_per_post:.0f})")

    return score, reasons


def by_score(item):
    return item[0]


def rank_creators(creators, brand):
    results = []
    for creator in creators:
        score, reasons = score_match(creator, brand)
        results.append((score, creator, reasons))
    ranked = sorted(results, key=by_score, reverse=True)
    return ranked