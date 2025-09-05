# transaction_executor.py - Handles buy transactions
class TransactionExecutor:
    def execute_buy(self, token_address, amount, price):
        try:
            print(f"Buying {amount} of {token_address} at {price}")
            # Placeholder for Photon + GMGN API call
            return True
        except Exception as e:
            print(f"Transaction failed: {e}")
            return False
