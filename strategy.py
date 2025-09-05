# strategy.py - Trading strategy logic
class TradingStrategy:
    def should_buy(self, token_data):
        return token_data["price"] < 2  # Example rule

    def should_sell(self, token_data):
        return token_data["price"] > 5  # Example rule
