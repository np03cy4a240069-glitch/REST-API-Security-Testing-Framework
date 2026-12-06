import os
from fastapi import FastAPI

# MODE=vulnerable or MODE=hardened (planted flaws are added in iteration 2)
MODE = os.getenv("MODE", "vulnerable")

app = FastAPI(title="Customer Management Test API", version="0.1.0")


@app.get("/health")
def health():
    return {"status": "ok", "mode": MODE}