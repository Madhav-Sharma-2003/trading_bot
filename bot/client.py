import os
from dotenv import load_dotenv
from binance.client import Client
from bot.logging_config import setup_logger

load_dotenv()
logger = setup_logger("client")


def get_client() -> Client:
    api_key = os.getenv("API_KEY")
    api_secret = os.getenv("API_SECRET")

    if not api_key or not api_secret:
        logger.error("API_KEY or API_SECRET missing from .env")
        raise ValueError("API_KEY and API_SECRET must be set in .env file")

    client = Client(
        api_key,
        api_secret,
        testnet=False  
    )

    # Override URLs manually for USDT-M Futures Testnet
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
    client.FUTURES_TESTNET_URL = "https://testnet.binancefuture.com/fapi"

    logger.info("Binance testnet client initialized")
    return client