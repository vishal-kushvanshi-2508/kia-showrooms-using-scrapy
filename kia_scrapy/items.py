# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class KiaScrapyItem(scrapy.Item):
    # define the fields for your item here like:
    # name = scrapy.Field()

    type = scrapy.Field()
    state_name = scrapy.Field()
    city_name = scrapy.Field()
    location_url = scrapy.Field()
    
    # kia detail variable

    dealer_id = scrapy.Field()
    dealerName = scrapy.Field()
    dealerType = scrapy.Field()
    website_link = scrapy.Field()
    email = scrapy.Field()
    address = scrapy.Field()
    phone_no = scrapy.Field()
    stateName = scrapy.Field()
    stateCode = scrapy.Field()
    cityName = scrapy.Field()
    cityCode = scrapy.Field()