from fastapi import FastAPI  # pyright: ignore[reportMissingImports]
import mysql.connector  # pyright:ignore[reportMissingImports]
from pydantic import BaseModel  # pyright: ignore[reportMissingImports]
app = FastAPI()

# api for checking if the api is working or not
@app.get("/")
def greet():
    return {
            "result": "Welcome to Day 03"
        }

# Database connection checking
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="2706",
    database="Student"
)
print("Database connected successfully!!!!")

cursor = connection.cursor()

query = """
INSERT INTO Students (name, email, course)
VALUES (%s, %s, %s)
"""

values = ("Surabhi", "swara@gmail.com", "MCA")

cursor.execute(query, values)

connection.commit()

print("Student inserted successfully")