



import requests
import json
import os
from urllib.parse import urlencode
from store_data_database import *



# API URL
location_api = "https://www.kia.com/api/kia2_in/findAdealer.getStateCity.do"

# Base URL
base_url = "https://www.kia.com/in/buy/find-a-dealer/result.html"

def extract_store_urls():
    # Folder to save JSON
    folder = r"D:\vishal_kushvanshi\kia_request\kia_location_page"
    os.makedirs(folder, exist_ok=True)

    # Step 1: Call API
    response = requests.get(location_api)
    response.raise_for_status()

    data = response.json()

    # Save API response
    with open(f"{folder}\\kia_location_page.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

    # Step 2: Extract state & city and generate URLs
    state_city_list = data.get("data", {}).get("stateAndCity", [])

    all_results = []

    for state_data in state_city_list:
        state_name = state_data.get("val1", {}).get("value")
        state_key = state_data.get("val1", {}).get("key")

        for city_data in state_data.get("val2", []):
            city_name = city_data.get("value")
            city_key = city_data.get("key")

            #  Create query params properly
            params = {
                "state": state_key,
                "city": city_key
            }

            full_url = f"{base_url}?{urlencode(params)}"

            # print("full_url : ",full_url)

            result = {
                "state_name": state_name,
                "city_name": city_name,
                "location_url": full_url,
                "status": "pending"
            }

            all_results.append(result)
    
    insert_kia_location_url_table(list_data=all_results)

    print(" Done: All URLs generated and saved.", len(all_results))