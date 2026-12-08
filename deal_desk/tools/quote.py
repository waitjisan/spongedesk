class Quote:
    """Calculates pricing, discounts, fees, and formatted summaries for a creator deal."""

    fee_rate = 0.10

    def __init__(self, creator, posts=1):
        self.add_ons = []
        self.discounts = []
        self.creator = creator
        self.posts = posts

    def add_on(self, name, price):
        self.add_ons.append((name, price))

    def add_discount(self, percent):
        self.discounts.append(percent)

    def subtotal(self):
        total = self.creator.rate_per_post * self.posts
        for name, price in self.add_ons:
            total += price
        return total

    def total(self):
        amount = self.subtotal()
        for percent in self.discounts:
            amount *= 1 - percent / 100
        return round(amount, 2)

    def spongesor_fee(self):
        return round(self.total() * self.fee_rate, 2)

    def creator_payout(self):
        return round(self.total() - self.spongesor_fee(), 2)

    def __str__(self):
        lines = [
            f"Quote for {self.creator.name} ({self.posts} posts)",
            f"  Base: {self.posts} x ${self.creator.rate_per_post:.2f}",
        ]
        for name, price in self.add_ons:
            lines.append(f"  + {name}: ${price:.2f}")
        if self.discounts:
            for d in self.discounts:
                discount_text = ", ".join([f"{d}%" for d in self.discounts])
            lines.append(f"  Discounts: {discount_text}")
        lines.append(f"  Total: ${self.total():.2f}")
        lines.append(f"  Spongesor fee ({self.fee_rate * 100:.0f}%): ${self.spongesor_fee():.2f}")
        lines.append(f"  Creator payout: ${self.creator_payout():.2f}")
        return "\n".join(lines)