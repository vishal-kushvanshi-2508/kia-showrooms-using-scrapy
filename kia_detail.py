

import requests
from urllib.parse import urlparse, parse_qs
import json
import os
from store_data_database import *
# -------------------- CONFIG --------------------
API_URL = "https://www.kia.com/api/kia2_in/findAdealer.getDealerList.do"

HEADERS = {
    "accept": "application/json, text/javascript, */*; q=0.01",
    "content-type": "application/x-www-form-urlencoded; charset=UTF-8",
    "origin": "https://www.kia.com",
    "referer": "https://www.kia.com/",
    "user-agent": "Mozilla/5.0",
    "x-requested-with": "XMLHttpRequest"
}

FOLDER = r"D:\vishal_kushvanshi\kia_request\kia_detail_page"
os.makedirs(FOLDER, exist_ok=True)

# -------------------- MAIN LOGIC --------------------

def process_kia_data(list_data : list):

    kia_detail_data_list = []
    for row in list_data:
        kia_location_id = row.get("id")
        location_url = row.get("location_url")
        print("kia location ", kia_location_id, " url : ", location_url)

        try:
            # Extract state & city from URL
            parsed = urlparse(location_url)
            params = parse_qs(parsed.query)

            state = params.get("state", [""])[0]
            city = params.get("city", [""])[0]

            payload = {
                "state": state,
                "city": city,
                "dealerType": "A"
            }

            # API Request
            response = requests.post(API_URL, headers=HEADERS, data=payload)

            if response.status_code != 200:
                print(f" Bad Status: {response.status_code}")
                continue

            json_data = response.json()

            # Save JSON
            file_path = os.path.join(FOLDER, f"kia_detail_{kia_location_id}.json")
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(json_data, f, ensure_ascii=False, indent=4)

            # Extract dealer data
            kia_store_list = json_data.get("data", [])

            for dealer in kia_store_list:
                dealer_data = {
                    "dealer_id": dealer.get("id"),
                    "dealerName": dealer.get("dealerName"),
                    "dealerType": dealer.get("dealerType"),
                    "website_link": dealer.get("website"),
                    "email": dealer.get("email"),
                    "phone_no": dealer.get("phone1"),
                    "stateName": dealer.get("stateName"),
                    "stateCode": dealer.get("stateCode"),
                    "cityName": dealer.get("cityName"),
                    "cityCode": dealer.get("cityCode"),
                }

                # Combine address
                address = " ".join(filter(None, [
                    dealer.get("address1"),
                    dealer.get("address2"),
                    dealer.get("address3")
                ])).strip()

                dealer_data["address"] = address

                kia_detail_data_list.append(dealer_data)

                # print("dealer_data", dealer_data)  # You can insert into DB here

            #  Mark success after processing

            if len(kia_detail_data_list) >= 200:
                insert_kia_detail_table(list_data=kia_detail_data_list)
                print("inserted data length : ", len(kia_detail_data_list))
                kia_detail_data_list.clear()
            
            # update status
            update_kia_location_url_status(kia_location_id, "success" )


        except Exception as e:
            print(f" Error: {e}")
            update_kia_location_url_status(kia_location_id, "pending")
        # break
    
    # data insert for kia_detail
    insert_kia_detail_table(list_data=kia_detail_data_list)
    print("inserted data length : ", len(kia_detail_data_list))


