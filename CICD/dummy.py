import requests
import os

ACCOUNT_ID = "trainingvelagajaswanth-BGYVIT"

API_TOKEN = "bbf143d1-11e6-4a8f-abc7-c37cc49fdff6"

auth = (f"token:{API_TOKEN}", "")  # Correct authentication

BASE_URL = "https://api.boomi.com/api/rest/v1"

# Create export folder
os.makedirs("exported_components", exist_ok=True)

# Step 1: Query components
query_url = f"{BASE_URL}/{ACCOUNT_ID}/Component/query"

payload = {
    "Query": {
        "queryType": "Component",
        "expression": {
            "operator": "AND",
            "nestedExpression": []
        }
    }
}

headers = {
    "Content-Type": "application/json",
    "Accept": "application/xml"
}

response = requests.post(query_url, json=payload, auth=auth, headers=headers)

print("Status:", response.status_code)
print(response.text)
