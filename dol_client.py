import json
import requests
from dataclasses import dataclass, field
from typing import Dict, Any, Optional

# ====================================================================
# 1A. DOLIBARR CONFIG JSON (dolibarr_config.json)
# ====================================================================

dolibarr_config_json = """
{
    "DOLIBARR_URL": "http://localhost/api/index.php", 
    "DOLIBARR_API_KEY": "AKASHA_TEK_API_KEY_0909",
}
"""

# ====================================================================
# 1B. DOLIBARR CONFIGURATION CLASS
# ====================================================================

@dataclass
class DolibarrConfig:
    """Stores API credentials and external ERP identifiers."""
    DOLIBARR_URL: str
    DOLIBARR_API_KEY: str

# ====================================================================
# 1C. DOLIBARR CLIENT CLASS
# ====================================================================

class DolibarrClient:
    """Handles all REST API interactions with the Dolibarr ERP system."""
    def __init__(self, config: DolibarrConfig):
        self.config = config
        self.headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
            "DOLAPIKEY": self.config.DOLIBARR_API_KEY
        }
        
    def get_api_endpoint(self, path: str) -> str:
        """Helper to construct the full API URL."""
        base = self.config.DOLIBARR_URL.rstrip('/')
        return f"{base}/{path.lstrip('/')}"
        
    def _post_request(self, endpoint: str, payload: Dict[str, Any]) -> Optional[int]:
        """Generic private method to execute POST requests and handle responses."""
        url = self.get_api_endpoint(endpoint)
        try:
            response = requests.post(url, headers=self.headers, json=payload, timeout=15)
            
            if response.status_code == 200:
                # Mock ID for placeholder credentials/localhost testing
                if 'localhost' in self.config.DOLIBARR_URL and self.config.DOLIBARR_API_KEY == "AKASHA_TEK_API_KEY_0909":
                    return 999 
                return response.json()
            else:
                print(f"❌ Dolibarr API Error {response.status_code} on {endpoint}.")
                print(f"   Response: {response.text[:200]}...")
                return None
        except requests.exceptions.RequestException as e:
            print(f"❌ Connection Error during API call to {endpoint}: {e}")
            return None

    def test_connectivity(self) -> bool:
        """Tests connectivity by hitting the thirdparties endpoint."""
        print(f"\n--- Testing API Connectivity to {self.config.DOLIBARR_URL} ---")
        endpoint = "thirdparties"
        url = self.get_api_endpoint(endpoint)
        try:
            response = requests.get(url, headers=self.headers, timeout=5)
            if response.status_code == 200:
                print("✅ API Connection Test successful (Status 200 OK).")
                return True
            else:
                print(f"⚠️ API Connection Test failed (Status {response.status_code}). Check key and URL.")
                return False
        except requests.exceptions.RequestException as e:
            print(f"❌ API Connection Test FAILED: {e}")
            return False

if __name__ == "__main__":
    # Example usage
    config = DolibarrConfig(
        DOLIBARR_URL="http://localhost/api/index.php",
        DOLIBARR_API_KEY="j0UevYDClIn2Pu5R0291KcyGc6yX1wM2",
    )
    client = DolibarrClient(config)
    client.test_connectivity()