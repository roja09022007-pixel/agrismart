import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="lahya@70",
        database="agrismart_v2"
    )

    print("ROOT CONNECTION SUCCESS")

except Exception as e:
    print(e)