import mysql.connector

try:
    mydb = mysql.connector.connect(
        host="localhost",
        user="alz_user",
        password="AlzPass123!",
        database="alzheimers"
    )
    print("✅ Database connected!")
except mysql.connector.Error as err:
    print(f"❌ Error: {err}")
