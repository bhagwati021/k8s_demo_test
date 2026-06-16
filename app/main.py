from fastapi import FastAPI
import psycopg2, os

app = FastAPI()
DB_URL = os.getenv("DATABASE_URL", "postgresql://postgres:password@postgres-service:5432/demo")

@app.get("/")
def root():
    return {"message": "Hello from Kubernetes!", "version": "1.0"}

@app.get("/healthz")
def health():
    return {"status": "ok"}

@app.get("/items")
def items():
    conn = psycopg2.connect(DB_URL)
    cur = conn.cursor()
    cur.execute("SELECT id, name FROM items LIMIT 10")
    rows = cur.fetchall()
    conn.close()
    return {"items": [{"id": r[0], "name": r[1]} for r in rows]}