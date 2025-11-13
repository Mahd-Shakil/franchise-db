import mysql.connector
from mysql.connector import Error

def connect_db():
    """ Connect to the MySQL database server """
    conn = None
    try:
        # Replace the placeholder values with your MySQL credentials
        conn = mysql.connector.connect(
            host='database_host',        # Or your database host
            user='mysql_username',    # Your MySQL username
            password='mysql_password',# Your MySQL password
            database='franchise_db'
        )
        if conn.is_connected():
            print('Connected to MySQL database')
            return conn
    except Error as e:
        print(e)
        return None
