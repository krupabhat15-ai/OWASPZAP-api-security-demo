from fastapi import FastAPI
import sqlite3

app = FastAPI(title="Vulnerable User API")

@app.get("/users")
def get_user(username: str):
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (id INT, username TEXT, role TEXT)")
    conn.execute("INSERT INTO users VALUES (1, 'admin', 'superuser')")
    # Intentionally vulnerable SQL query for ZAP to catch
    query = f"SELECT * FROM users WHERE username = '{username}'"
    result = conn.execute(query).fetchall()
    return {"user": result}
