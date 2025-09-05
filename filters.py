# filters.py - Configurable filter system
import os

class FilterEngine:
    def __init__(self):
        self.min_liquidity = int(os.getenv("MIN_LIQUIDITY", 10000))
        self.min_volume = int(os.getenv("MIN_VOLUME", 1000))
        self.max_change = float(os.getenv("MAX_CHANGE", 50))
        self.min_change = float(os.getenv("MIN_CHANGE", -50))

    def is_token_valid(self, token_data):
        return (
            token_data["liquidity"] >= self.min_liquidity and
            token_data["volume"] >= self.min_volume and
            self.min_change <= token_data["change24h"] <= self.max_change
        )
