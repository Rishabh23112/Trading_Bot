import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

class BinanceClient:
    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")

        if not self.api_key or not self.api_secret:
            raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET must be set in .env file")
        
        try:
            self.client = Client(self.api_key, self.api_secret, testnet=True)
            self.client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi'
           
            self.client.futures_ping()
        except Exception as e:
            raise ConnectionError(f"Failed to connect to Binance Futures Testnet: {str(e)}")

    def get_client(self):
        return self.client

    
