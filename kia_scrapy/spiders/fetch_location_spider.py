import scrapy
import json
from kia_scrapy.items import KiaScrapyItem
import os

class FetchLocationSpiderSpider(scrapy.Spider):
    name = "fetch_location_spider"
    # allowed_domains = ["www.kia.com"]
    # start_urls = ["https://www.kia.com/in/buy/find-a-dealer.html"]


    def start_requests(self):
        print("------second------")

        location_api = r"https://www.kia.com/api/kia2_in/findAdealer.getStateCity.do"
                
        yield scrapy.Request(
            url=location_api,
            callback=self.parse,
            meta={
                "location_api": location_api
            }
        )


    def parse(self, response):
        
        response_data = response.json()   # BEST way

        start_base_url = r"https://www.kia.com/in/buy/find-a-dealer/result.html?state="

        # SAVE PRODUCT JSON
        # D:\vishal_kushvanshi\scrapy\kia_stores_branches
        folder = r"D:\vishal_kushvanshi\scrapy\kia_stores_branches\kia_location_page"
        os.makedirs(folder, exist_ok=True)

        with open(f"{folder}\\kia_location_page.json", "w", encoding="utf-8") as f:
            json.dump(response_data, f, ensure_ascii=False)

        state_city_list = response_data.get("data").get("stateAndCity")

        for dict_data in state_city_list:
            state_name = dict_data.get("val1").get("value") 
            state_key = dict_data.get("val1").get("key") 
            city_list = dict_data.get("val2")

            for city_dict_data in city_list:
                city_name = city_dict_data.get("value") 
                city_key = city_dict_data.get("key")

                location_url = start_base_url + state_key + r"&city=" + city_key

                items = KiaScrapyItem()
                items["type"] = "kia_location_url"
                items["state_name"] = state_name
                items["city_name"] = city_name
                items["location_url"] = location_url

                yield items
