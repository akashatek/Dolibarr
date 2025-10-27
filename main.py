import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv();

dolibarr_url = os.getenv("DOLIBARR_URL");
dolibarr_api_key = os.getenv("DOLIBARR_API_KEY");

try:
    dolibarr = Dolibarr(dolibarr_url, dolibarr_api_key)
    products = dolibarr.get_products()
    for product in products:
        print(f"Product ID: {product['id']}, Label: {product['label']}")
except Exception as e:
    print(f"Error interacting with Dolibarr: {e}")