import mysql.connector

conn = None

def connect():
    global conn
    if conn is None or not conn.is_connected():
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="actowiz",
            database="dominos"
        ) 
    return conn


# FOR CREATE TABLE
def create(table_name: str):
    query = f"""
        CREATE TABLE IF NOT EXISTS {table_name} (
            restarent_id VARCHAR(50) NOT NULL,
            restaurant_name VARCHAR(255),
            slug VARCHAR(255),
            address VARCHAR(255),
            phone_number VARCHAR(50),
            hours TEXT
        );"""
    conn = connect()
    cursor = conn.cursor()
    cursor.execute(query)
    conn.commit()

""" WITHOUT BATCHES DATABASE FOR SINGLE FILE """
def insert_into_db(table_name: str, data: dict):
    cols = ",".join(list(data.keys()))
    vals = ",".join(['%s'] * len(data.keys()))
    query = f"""INSERT IGNORE INTO {table_name} ({cols}) VALUES ({vals})"""
    conn = connect()
    cursor = conn.cursor()
    cursor.execute(query, tuple(data.values()))
    conn.commit()


def create_dominos_table():
    query = """
        CREATE TABLE IF NOT EXISTS dominos_restaurants (
            id INT AUTO_INCREMENT PRIMARY KEY,
            Name VARCHAR(255),
            City VARCHAR(100),
            Brand_name VARCHAR(255),
            Full_address TEXT,
            Delivery_time VARCHAR(50),
            Cost VARCHAR(100),
            Hours VARCHAR(100),
            Good_for TEXT,
            Phone_number VARCHAR(50),
            store_url VARCHAR(500),
            menu_url TEXT
        );"""
    conn = connect()
    cursor = conn.cursor()
    cursor.execute(query)
    conn.commit()


if __name__ == "__main__":
    connect()
    print("DB connection OK")