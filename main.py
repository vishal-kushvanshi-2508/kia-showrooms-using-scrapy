
from extract_data import *
import time
from store_data_database import *
from kia_detail import *



def main():
    # create table for kia_location_url
    create_kia_location_url_table()
    print("table and db create")

    # extract_store_urls data  
    extract_store_urls()

    # fetch_kia_location_url_table data 
    kia_location_list = fetch_kia_location_url_table()

    # crete table kia_detail
    create_kia_detail_table()

    # call process_kia_data
    process_kia_data(list_data= kia_location_list)


if __name__ == "__main__":
    start = time.time()
    main()
    end = time.time()
    print("time different  : ", end - start)





