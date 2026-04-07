import scrapy
from urllib.parse import urlparse, parse_qs
import json
import mysql.connector
import os

class KiaDetailSpider(scrapy.Spider):
    name = "kia_detail"
    # allowed_domains = ["www.kia.com"]
    # start_urls = ["https://www.kia.com/in/buy/find-a-dealer.html"]

    def handle_http_error(self, failure):
        request = failure.request

        url = request.url
        # category_name = request.meta.get("category_name")

        # Detect error type
        error_type = type(failure.value).__name__

        self.logger.error(
            f"HTTP ERROR: {url} | TYPE: {error_type}"
        )

    def update_kia_location_status(self, status,  kia_location_id):
        try:
            connection = mysql.connector.connect(
                host="localhost",
                user="root",
                password="actowiz",
                database="kia_scrapy",
                port="3306"
            )

            cursor = connection.cursor()
            cursor.execute(
                "UPDATE kia_location_url SET status=%s WHERE id=%s",
                (status, kia_location_id,)
            )
            connection.commit()

            self.logger.info(f" Updated category {kia_location_id}")

        except mysql.connector.Error as e:
            self.logger.error(f" DB Update Error: {e}")

        cursor.close()
        connection.close()


    # Fetch all categories from DB
    def fetch_kia_location(self):
        print("------first------")

        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="actowiz",
            database="kia_scrapy",
            port="3306"
        )

        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM kia_location_url WHERE status='pending'")
        rows = cursor.fetchall()

        cursor.close()
        connection.close()
        return rows
    

    headers = {
        "accept": "application/json, text/javascript, */*; q=0.01",
        "content-type": "application/x-www-form-urlencoded; charset=UTF-8",
        "origin": "https://www.kia.com",
        "referer": "https://www.kia.com/",
        "user-agent": "Mozilla/5.0",
        "x-requested-with": "XMLHttpRequest"
    }

    def start_requests(self):
        print("------SECOND------")

        api_url = "https://www.kia.com/api/kia2_in/findAdealer.getDealerList.do"

        rows = self.fetch_kia_location()  # Fetch all pending categories

        for row in rows:
            kia_location_id = row.get("id")
            state_name = row.get("state_name")
            city_name = row.get("city_name")
            location_url = row.get("location_url")
            try:
                
                parsed = urlparse(location_url)
                params = parse_qs(parsed.query)

                state = params.get("state", [""])[0]
                city = params.get("city", [""])[0]
                print("9 data ; ", state, city , location_url)

                data = {
                    "state": state,
                    "city": city,
                    "dealerType": "A"
                }

                yield scrapy.FormRequest(
                    url=api_url,
                    formdata=data,
                    headers=self.headers,
                    callback=self.parse,
                    meta={
                        "state_key": state,
                        "city_key": city, 
                        "kia_location_id" : kia_location_id
                    }
                )

                ## here update all category
                self.update_kia_location_status("success", kia_location_id) 

            except Exception as e:
                self.logger.error(f"1 parse Error: {e}")
                self.update_kia_location_status("pending", kia_location_id)  

    def parse(self, response):
        print("------third------")

        state = response.meta.get("state_key")
        city = response.meta.get("city_key")
        kia_location_id = response.meta.get("kia_location_id")

        if response.status != 200:
            self.logger.error(f"BAD STATUS {response.status}: {response.url}")
            self.update_kia_location_status("pending", kia_location_id)  
            return   #  stop processing

        try:
            json_data = response.json()

             # SAVE PRODUCT JSON
            # D:\vishal_kushvanshi\scrapy\kia_stores_branches
            folder = r"D:\vishal_kushvanshi\scrapy\kia_stores_branches\kia_detail_page"
            os.makedirs(folder, exist_ok=True)

            with open(f"{folder}\\kia_detail{kia_location_id}.json", "w", encoding="utf-8") as f:
                json.dump(json_data, f, ensure_ascii=False)

            kia_store_list = json_data.get("data")

            for dict_data in kia_store_list: 
                dealer_id = dict_data.get("id")
                dealerName = dict_data.get("dealerName")
                dealerType = dict_data.get("dealerType")

                website_link = dict_data.get("website")
                email = dict_data.get("email")

                address1 = dict_data.get("address1")
                address2 = dict_data.get("address2")
                address3 = dict_data.get("address3")
                address = (address1 or "") + " " + (address2 or "") + " " + (address3 or "")
                address = address.strip()

                phone_no = dict_data.get("phone1")

                cityName = dict_data.get("cityName")
                cityCode = dict_data.get("cityCode")
                stateName = dict_data.get("stateName")
                stateCode = dict_data.get("stateCode")

                yield {
                    "type" : "kia_detail",
                    "dealer_id": dealer_id,
                    "dealerName": dealerName,
                    "dealerType": dealerType,
                    "website_link": website_link,
                    "email" : email,
                    "address": address,
                    "phone_no": phone_no,
                    "stateName": stateName,
                    "stateCode": stateCode,
                    "cityName": cityName,
                    "cityCode": cityCode
                    
                }

        except Exception as e:
            self.logger.error(f"1 parse Error: {e}")
            self.update_kia_location_status("pending", kia_location_id) 



    
