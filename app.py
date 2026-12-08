from fastapi import FastAPI, HTTPException, Request
import sqlite3

app = FastAPI(title="Hardened User API")

# Fix 1: Add defensive HTTP security headers to every response
@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Cache-Control"] = "no-store"
    return response

@app.get("/users")
def get_user(username: str):
    try:
        with sqlite3.connect(":memory:") as conn:
            conn.execute("CREATE TABLE users (id INT, username TEXT, role TEXT)")
            conn.execute("INSERT INTO users VALUES (1, 'admin', 'superuser')")
            # Fix 2: Parameterized query prevents SQL Injection
            result = conn.execute(
                "SELECT id, username, role FROM users WHERE username = ?",
                (username,)
            ).fetchall()
        return {"user": result}
    except Exception:
        # Fix 3: Generic error prevents stack trace leakage
        raise HTTPException(status_code=400, detail="Invalid request")





