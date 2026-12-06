class Creator:
    """A class made for adding creators"""

    def __init__(self, name, platform, niche, followers, engagement, country, rate_per_post):
        """Use Creator(name, platform, ...) to add a creator"""
        self.name = name
        self.platform = platform
        self.niche = niche
        self.followers = followers
        self.engagement = engagement
        self.country = country
        self.rate_per_post = rate_per_post

    def engaged_audience(self):
        """Use this to find our the creator's engaged audience"""
        return int(self.followers * self.engagement / 100)

    def __str__(self):
        """For users, not that important"""
        return f"{self.name} ({self.platform}, {self.followers:,} followers)"

    def __repr__(self):
        """For devs who want to know how a creator was added"""
        return f"Creator(name='{self.name}', platform='{self.platform}', niche='{self.niche}', followers={self.followers})"