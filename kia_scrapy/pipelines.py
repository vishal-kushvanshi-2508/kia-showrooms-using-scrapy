# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
import mysql.connector
from mysql.connector import Error

class KiaScrapyPipeline:
    
    def __init__(self):
        # Database configuration
        self.host = "localhost"
        self.user = "root"
        self.password = "actowiz"  # replace with your MySQL password
        self.port = "3306"
        self.database = "kia_scrapy"

    def open_spider(self, spider):
        """Runs when spider starts"""
        try:
            # Connect to MySQL server
            self.conn = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                port=self.port
            )
            self.cursor = self.conn.cursor()

            # Create database if not exists
            self.cursor.execute(f"CREATE DATABASE IF NOT EXISTS {self.database}")
            self.conn.database = self.database


            # ================================
            #  1. Create all_category table
            # ================================
            self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS kia_location_url (
                id INT AUTO_INCREMENT PRIMARY KEY,
                state_name VARCHAR(255),
                city_name VARCHAR(255),
                location_url TEXT,
                status VARCHAR(50) DEFAULT 'pending'
                
            )
            """)

            self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS kia_detail (
                id INT AUTO_INCREMENT PRIMARY KEY,
                dealer_id VARCHAR(255),
                dealerName VARCHAR(255),
                dealerType VARCHAR(255),
                website_link TEXT,
                email TEXT,
                address VARCHAR(255),
                phone_no VARCHAR(255),
                stateName VARCHAR(255),
                stateCode VARCHAR(255),
                cityName VARCHAR(255),
                cityCode VARCHAR(255)
            )
            """)
            self.conn.commit()
        except Error as e:
            spider.logger.error(f"Error connecting to MySQL: {e}")


    def process_item(self, item, spider):



        # -------------------------------
        # Insert into all_category
        # -------------------------------
        if item.get("type") == "kia_location_url":
            query = """
            INSERT INTO kia_location_url (state_name, city_name, location_url, status)
            VALUES (%s, %s, %s, %s)
            
            """

            values = (
                item.get("state_name"),
                item.get("city_name"),
                item.get("location_url"),
                item.get("status", "pending")
            )

            self.cursor.execute(query, values)
            self.conn.commit()

        elif item.get("type") == "kia_detail":
            query = """
            INSERT INTO kia_detail (dealer_id, dealerName, dealerType, website_link, email, address, phone_no, stateName, stateCode, cityName, cityCode)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s )
            
            """

            values = (
                item.get("dealer_id"),
                item.get("dealerName"),
                item.get("dealerType"),
                item.get("website_link"),
                item.get("email"),
                item.get("address"),
                item.get("phone_no"),
                item.get("stateName"),
                item.get("stateCode"),
                item.get("cityName"),
                item.get("cityCode")
            )

            self.cursor.execute(query, values)
            self.conn.commit()

        return item



