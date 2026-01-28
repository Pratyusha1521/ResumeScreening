import mysql.connector
from mysql.connector import Error

def get_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",          # change if needed
            password="Pari@123",  # change this
            database="resume_screening"
        )
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None
