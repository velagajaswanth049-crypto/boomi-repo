import requests
import json
import os
import base64


# Boomi credentials
ACCOUNT_ID = "trainingvelagajaswanth-BGYVIT"
USERNAME = "jaswanth.velaga@tcs.com"
TOKEN = "bbf143d1-11e6-4a8f-abc7-c37cc49fdff6"     # Use API Token, not password
AUTH = f"BOOMI_TOKEN.{USERNAME}"

BASE_URL = "https://api.boomi.com/api/rest/v1"
id = "17298519-d41f-46eb-9b2b-5a7cb5af14b6"
auth = (AUTH,TOKEN)

# Create export folder
os.makedirs("exported_components", exist_ok=True)

# Step 1: Get component list
query_url = f"{BASE_URL}/{ACCOUNT_ID}/Component/{id}"
headers = {
    "Accept": "application/xml"
}

response = requests.get(query_url,auth=auth)
if response.status_code == 200:
    print(response.text)
else:
    print(f"Error: {response.status_code}")
    print(response.text)

# print("STATUS:", response.status_code)
# print("RESPONSE TEXT:", response.text)
# components = response.json().get("result", [])

# print(f"Found {len(components)} components")

# # Step 2: Export each component
# for comp in components:
#     comp_id = comp["id"]
#     comp_name = comp.get("name", comp_id)

#     export_url = f"{BASE_URL}/{ACCOUNT_ID}/Component/{comp_id}/export"

#     xml_response = requests.get(export_url, auth=auth)

#     file_path = f"exported_components/{comp_name}_{comp_id}.xml"
#     with open(file_path, "wb") as f:
#         f.write(xml_response.content)

#     print(f"Exported: {file_path}")
