class Brand:
    """Represents a brand and its campaign requirements."""

    def __init__(self, name, niche, platforms, budget, countries, min_followers=10000):
        """Initialize a Brand with campaign budget, targeting criteria, and minimum follower threshold.
        
        Args:
        name (str): The brand's name.
        niche (str): Target content category or industry (e.g., 'tech').
        platforms (list[str]): Preferred social media platforms (e.g., ['YouTube', 'Instagram']).
        budget (float): Total campaign budget.
        countries (list[str]): Target country codes (e.g., ['BD', 'US']).
        min_followers (int, optional): Minimum follower count required for creators. Defaults to 10000."""
        
        self.name = name
        self.niche = niche
        self.platforms = platforms
        self.budget = budget
        self.countries = countries
        self.min_followers = min_followers

    def __repr__(self):
        """Return a developer-friendly string representation of the brand."""
        return f"Brand(name='{self.name}', niche='{self.niche}', budget={self.budget})"