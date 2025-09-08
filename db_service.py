import mysql.connector
from mysql.connector import Error
import json
import os
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'database': os.getenv('DB_NAME', 'scraped_database'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', ''),
    'port': int(os.getenv('DB_PORT', 3306))
}


def get_connection():
    """Membuat koneksi ke database MySQL"""
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None


def init_db():
    """Membuat tabel jika belum ada"""
    connection = get_connection()
    if not connection:
        return

    try:
        cursor = connection.cursor()

        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_CONFIG['database']}")
        cursor.execute(f"USE {DB_CONFIG['database']}")

        create_table_query = """
                             CREATE TABLE IF NOT EXISTS scraped_data \
                             ( \
                                 id \
                                 INT \
                                 AUTO_INCREMENT \
                                 PRIMARY \
                                 KEY, \
                                 telp \
                                 VARCHAR \
                             ( \
                                 255 \
                             ),
                                 title TEXT,
                                 contact_type VARCHAR \
                             ( \
                                 50 \
                             ),
                                 created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                                 ) \
                             """
        cursor.execute(create_table_query)
        connection.commit()
        print("Database and table initialized successfully")

    except Error as e:
        print(f"Error initializing database: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()


def insert_data(response_text: str, title: str, contact_type: str):
    """Menyimpan data baru ke tabel"""
    try:
        response_data = json.loads(response_text)
        telp = response_data.get('text', response_text)
    except json.JSONDecodeError:
        telp = response_text

    connection = get_connection()
    if not connection:
        return

    try:
        cursor = connection.cursor()
        insert_query = """
                       INSERT INTO scraped_data (telp, title, contact_type)
                       VALUES (%s, %s, %s) \
                       """
        cursor.execute(insert_query, (telp, title, contact_type))
        connection.commit()
        print(f"Inserted: {title} - {contact_type} - {telp}")

    except Error as e:
        print(f"Error inserting data: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()


def get_all_data():
    """Mengambil semua data"""
    connection = get_connection()
    if not connection:
        return []

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM scraped_data ORDER BY created_at DESC")
        rows = cursor.fetchall()
        return rows

    except Error as e:
        print(f"Error fetching data: {e}")
        return []
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def test_connection():
    """Test koneksi database"""
    connection = get_connection()
    if connection and connection.is_connected():
        db_info = connection.get_server_info()
        print(f"Successfully connected to MySQL Server version {db_info}")
        connection.close()
        return True
    else:
        print("Failed to connect to MySQL")
        return False