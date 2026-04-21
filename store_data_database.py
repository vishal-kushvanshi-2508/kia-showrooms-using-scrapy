

from typing import List, Tuple
import json
import mysql.connector # Must include .connector


table_name = "kia_location_url"
DB_CONFIG = {
    "host" : "localhost",
    "user" : "root",
    "password" : "actowiz",
    "port" : "3306",
    "database" : "kia_request_db"
}

def get_connection():
    try:
        ## here ** is unpacking DB_CONFIG dictionary.
        connection = mysql.connector.connect(**DB_CONFIG)
        ## it is protect to autocommit
        connection.autocommit = False
        return connection
    except Exception as e:
        print(f"Database connection failed: {e}")
        raise

def create_db():
    connection = get_connection()
    # connection = mysql.connector.connect(**DB_CONFIG)
    cursor = connection.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS kia_request_db;")
    connection.commit()
    connection.close()
# create_db()


def create_kia_location_url_table():
    connection = get_connection()
    cursor = connection.cursor()
    try:
        query =  f"""
                CREATE TABLE IF NOT EXISTS {table_name}(
                id INT AUTO_INCREMENT PRIMARY KEY,
                state_name VARCHAR(200),
                city_name VARCHAR(200),
                location_url TEXT,
                status VARCHAR(100)
        ); """
        cursor.execute(query)
        connection.commit()
    except Exception as e:
        print("Table creation failed")
        if connection:
            connection.rollback()
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()

batch_size_length = 100
def data_commit_batches_wise(connection, cursor, sql_query : str, sql_query_value: List[Tuple], batch_size: int = batch_size_length ):
    ## this is save data in database batches wise.
    batch_count = 0
    for index in range(0, len(sql_query_value), batch_size):
        batch = sql_query_value[index: index + batch_size]
        cursor.executemany(sql_query, batch)
        batch_count += 1
        connection.commit()
    return batch_count


def insert_kia_location_url_table(list_data : list):
    connection = get_connection()
    cursor = connection.cursor()
    dict_data = list_data[0]
    columns = ", ".join(list(dict_data.keys()))
    values = "".join([len(dict_data.keys()) * '%s,']).strip(',')
    parent_sql = f"""INSERT INTO {table_name} ({columns}) VALUES ({values})"""
    try:
        product_values = []
        for dict_data in list_data:
            product_values.append( (
                dict_data.get("state_name"),
                dict_data.get("city_name"),
                dict_data.get("location_url"),
                dict_data.get("status", "pending")
            ))

        try:
            batch_count = data_commit_batches_wise(connection, cursor, parent_sql, product_values)
            print(f"Parent batches executed count={batch_count}")
        except Exception as e:
            print(f"batch can not. Error : {e} ")

        cursor.close()
        connection.close()

    except Exception as e:
        ## this exception execute when error occur in try block and rollback until last save on database .
        connection.rollback()
        # print(f"Transaction failed, rolled back. Error: {e}")
        print("Transaction failed. Rolling back")
    except:
        print("except error raise ")
    finally:
        connection.close()


def fetch_kia_location_url_table():
    connection = get_connection()
    cursor = connection.cursor()
    query = f"SELECT * FROM {table_name} WHERE status = 'pending' ;"
 
    cursor.execute(query)
    rows = cursor.fetchall()

    result = []
    for row in rows:
        data = {
            "id": row[0],
            "state_name": row[1],
            "city_name": row[2],
            "location_url": row[3],
            "status": row[4]
        }
        result.append(data)

    cursor.close()
    connection.close()
    return result

def update_kia_location_url_status(kia_location_id, status):
    connection = get_connection()
    cursor = connection.cursor()
    sql_query = f"UPDATE {table_name} SET status = %s  WHERE id = %s ;"
    values = (status, kia_location_id)
    cursor.execute(sql_query, values)
    connection.commit()
    cursor.close()
    connection.close()




# second table 
kia_detail_table_name = "kia_detail"

def create_kia_detail_table():
    connection = get_connection()
    cursor = connection.cursor()
    try:
        query =  f"""
                CREATE TABLE IF NOT EXISTS {kia_detail_table_name}(
                id INT AUTO_INCREMENT PRIMARY KEY,
                dealer_id VARCHAR(255),
                dealerName VARCHAR(255),
                dealerType VARCHAR(255),
                website_link TEXT,
                email TEXT,
                phone_no VARCHAR(255),
                stateName VARCHAR(255),
                stateCode VARCHAR(255),
                cityName VARCHAR(255),
                cityCode VARCHAR(255),
                address VARCHAR(255)

        ); """
        cursor.execute(query)
        connection.commit()
    except Exception as e:
        print("Table creation failed")
        if connection:
            connection.rollback()
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()




def insert_kia_detail_table(list_data : list):
    print("-----insert_movie_details_table--------")
    connection = get_connection()
    cursor = connection.cursor()
    dict_data = list_data[0]
    columns = ", ".join(list(dict_data.keys()))
    values = "".join([len(dict_data.keys()) * '%s,']).strip(',')
    parent_sql = f"""INSERT INTO {kia_detail_table_name} ({columns}) VALUES ({values})"""
    try:
        product_values = []
        for dict_data in list_data:
            product_values.append( (
                dict_data.get("dealer_id"),
                dict_data.get("dealerName"),
                dict_data.get("dealerType"),
                dict_data.get("website_link"),
                dict_data.get("email"),
                dict_data.get("phone_no"),
                dict_data.get("stateName"),
                dict_data.get("stateCode"),
                dict_data.get("cityName"),
                dict_data.get("cityCode"),
                dict_data.get("address")
            ))

        try:
            batch_count = data_commit_batches_wise(connection, cursor, parent_sql, product_values)
            print(f"Parent batches executed count={batch_count}")
        except Exception as e:
            print(f"batch can not. Error : {e} ")

        cursor.close()
        connection.close()

    except Exception as e:
        ## this exception execute when error occur in try block and rollback until last save on database .
        connection.rollback()
        # print(f"Transaction failed, rolled back. Error: {e}")
        print("Transaction failed. Rolling back")
    except:
        print("except error raise ")
    finally:
        connection.close()