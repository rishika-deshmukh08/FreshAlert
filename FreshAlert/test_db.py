import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Noyar@0007",
    database="food_tracker_db",
    port=3307
)

print("Database connected successfully")

db.close()